// POST /api/ideas  → guarda una idea (JSON) en Vercel Blob.
// GET  /api/ideas  → lista todas las ideas; requiere el header "Authorization: Bearer <ADMIN_TOKEN>".
// GET  /api/ideas?formato=xlsx → las mismas ideas como archivo de Excel (una fila por idea).
//      Ambos aceptan ?lote=<nombre> para traer solo un lote (p. ej. ?lote=dummy).
// DELETE /api/ideas?lote=<nombre> → borra todas las ideas de ese lote (requiere ADMIN_TOKEN).
// Lotes: solo un POST con ADMIN_TOKEN puede marcar una idea con "lote" (p. ej. datos de prueba);
// se guarda en ideas/<lote>/ para poder listarlo o borrarlo de una vez.
// Pre formulario (/preformulario): envía {"formulario":"pre", ...} y se guarda aparte, en pre/.
//      GET y DELETE lo consultan con ?formulario=pre (p. ej. /api/ideas?formulario=pre&formato=xlsx).
import { put, list, get, del } from "@vercel/blob";
import ExcelJS from "exceljs";
import { randomUUID } from "node:crypto";

const PREFIXES = { ideas: "ideas/", pre: "pre/" };
const MAX_BYTES = 100_000;
const LOTE_RE = /^[a-z0-9-]{1,30}$/;

export default async function handler(req, res) {
  // Al conectar un Blob store, Vercel agrega BLOB_STORE_ID (y credenciales OIDC);
  // BLOB_READ_WRITE_TOKEN solo existe si se pidió un token de lectura/escritura.
  const hasStore = Boolean(process.env.BLOB_STORE_ID || process.env.BLOB_READ_WRITE_TOKEN);
  const admin = process.env.ADMIN_TOKEN;
  const isAdmin = Boolean(admin) && req.headers.authorization === `Bearer ${admin}`;
  const loteParam = typeof req.query?.lote === "string" ? req.query.lote : "";
  if (loteParam && !LOTE_RE.test(loteParam)) return res.status(400).json({ error: "Lote no válido" });
  const formParam = typeof req.query?.formulario === "string" ? req.query.formulario : "ideas";
  if (!PREFIXES[formParam]) return res.status(400).json({ error: "Formulario no válido" });

  if (req.method === "POST") {
    const body = typeof req.body === "string" ? safeParse(req.body) : req.body;
    const pre = body?.formulario === "pre";
    const valid = body && typeof body === "object" && body.respuestas && typeof body.respuestas === "object" && !Array.isArray(body.respuestas)
      && (pre || (Array.isArray(body.objetivos) && body.objetivos.length));
    if (!valid) return res.status(400).json({ error: "Formato de idea no válido" });
    if (JSON.stringify(body).length > MAX_BYTES) return res.status(413).json({ error: "La idea es demasiado grande" });

    const recibida = new Date().toISOString();
    const id = `${recibida.slice(0, 10)}-${randomUUID().slice(0, 8)}`;
    const lote = isAdmin && typeof body.lote === "string" && LOTE_RE.test(body.lote) ? body.lote : null;
    const record = pre
      ? { id, recibida, formulario: "pre", ...(lote && { lote }), perfil: body.perfil ?? null, respuestas: body.respuestas }
      : { id, recibida, ...(lote && { lote }), perfil: body.perfil ?? null, objetivos: body.objetivos, respuestas: body.respuestas };

    if (!hasStore) {
      console.warn("Blob store no conectado; idea no almacenada:", JSON.stringify(record));
      return res.status(200).json({ ok: true, stored: false, id });
    }
    try {
      await put(`${PREFIXES[pre ? "pre" : "ideas"]}${lote ? lote + "/" : ""}${id}.json`, JSON.stringify(record, null, 2), {
        access: "private", contentType: "application/json", addRandomSuffix: true,
      });
    } catch (err) {
      console.error("No se pudo guardar la idea en Blob:", err, JSON.stringify(record));
      return res.status(500).json({ error: "No se pudo guardar la idea. Intenta de nuevo en unos minutos." });
    }
    return res.status(201).json({ ok: true, stored: true, id, ...(lote && { lote }) });
  }

  if (req.method === "DELETE") {
    if (!isAdmin) return res.status(401).json({ error: "No autorizado" });
    if (!hasStore) return res.status(503).json({ error: "Almacenamiento no configurado" });
    if (!loteParam) return res.status(400).json({ error: "Indica el lote a borrar: ?lote=<nombre>" });
    const blobs = await listAll(`${PREFIXES[formParam]}${loteParam}/`);
    for (let i = 0; i < blobs.length; i += 100) await del(blobs.slice(i, i + 100).map(b => b.url));
    return res.status(200).json({ ok: true, formulario: formParam, lote: loteParam, borradas: blobs.length });
  }

  if (req.method === "GET") {
    if (!isAdmin) return res.status(401).json({ error: "No autorizado" });
    if (!hasStore) return res.status(503).json({ error: "Almacenamiento no configurado" });
    const prefix = PREFIXES[formParam];
    const blobs = await listAll(loteParam ? `${prefix}${loteParam}/` : prefix);
    const ideas = await mapLimit(blobs, 5, b => retry(async () => {
      const r = await get(b.pathname, { access: "private" });
      return r && r.statusCode === 200 ? new Response(r.stream).json() : null;
    }));
    const ok = ideas.filter(Boolean);
    ok.sort((a, b) => String(a.recibida).localeCompare(String(b.recibida)));
    if (req.query?.formato === "xlsx") {
      const pre = formParam === "pre";
      const buf = await toXlsx(ok, pre ? { sheet: "Preformulario", objetivos: false } : {});
      const fecha = new Date().toISOString().slice(0, 10);
      res.setHeader("Content-Type", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet");
      res.setHeader("Content-Disposition", `attachment; filename="${pre ? "preformulario" : "ideas"}-${fecha}.xlsx"`);
      res.setHeader("Cache-Control", "no-store");
      return res.status(200).send(Buffer.from(buf));
    }
    return res.status(200).json({ total: ok.length, ideas: ok });
  }

  res.setHeader("Allow", "GET, POST, DELETE");
  return res.status(405).json({ error: "Método no permitido" });
}

async function listAll(prefix) {
  const blobs = [];
  let cursor;
  do {
    const page = await list({ prefix, cursor });
    blobs.push(...page.blobs);
    cursor = page.hasMore ? page.cursor : undefined;
  } while (cursor);
  return blobs;
}

// Reintenta ante errores pasajeros (p. ej. el límite de operaciones por segundo de Blob).
async function retry(fn, tries = 4) {
  for (let i = 1; ; i++) {
    try { return await fn(); } catch (err) {
      if (i >= tries) throw err;
      await new Promise(r => setTimeout(r, 500 * 2 ** i));
    }
  }
}

// Como Promise.all, pero con a lo sumo `n` lecturas a la vez (límite de operaciones de Blob).
async function mapLimit(items, n, fn) {
  const out = new Array(items.length);
  let next = 0;
  await Promise.all(Array.from({ length: Math.min(n, items.length) }, async () => {
    while (next < items.length) { const i = next++; out[i] = await fn(items[i]); }
  }));
  return out;
}

// Una fila por idea: id, fecha, objetivos, el perfil (columnas perfil_*) y cada respuesta
// (mismas columnas que "Copiar fila para Excel"). El pre formulario no lleva columna de objetivos.
export async function toXlsx(ideas, { sheet = "Ideas", objetivos = true } = {}) {
  const keys = (pick) => { const seen = new Set(); ideas.forEach(i => Object.keys(pick(i) || {}).forEach(k => seen.add(k))); return [...seen]; };
  const perfilKeys = keys(i => i.perfil);
  const respKeys = keys(i => i.respuestas);
  const cell = (v) => Array.isArray(v)
    ? v.map(x => x && typeof x === "object" ? (x.cargo ? `${x.nombre ?? ""} (${x.cargo})` : `${x.nombre ?? ""}`) : x).join("; ")
    : (v ?? "");

  const wb = new ExcelJS.Workbook();
  wb.creator = "INNSTINTO DIGITAL";
  const ws = wb.addWorksheet(sheet, { views: [{ state: "frozen", ySplit: 1, xSplit: 1 }] });
  ws.columns = [
    { header: "id", key: "id", width: 22 },
    { header: "recibida", key: "recibida", width: 20 },
    { header: "lote", key: "lote", width: 10 },
    ...(objetivos ? [{ header: "objetivos", key: "objetivos", width: 22 }] : []),
    ...perfilKeys.map(k => ({ header: "perfil_" + k, key: "p_" + k, width: 16 })),
    ...respKeys.map(k => ({ header: k, key: "r_" + k, width: ["problema", "propuesta", "idea"].includes(k) ? 60 : 24 })),
  ];
  for (const i of ideas) {
    const row = { id: i.id, recibida: i.recibida ? new Date(i.recibida) : "", lote: i.lote ?? "", ...(objetivos && { objetivos: cell(i.objetivos) }) };
    perfilKeys.forEach(k => { row["p_" + k] = cell(i.perfil?.[k]); });
    respKeys.forEach(k => { row["r_" + k] = cell(i.respuestas?.[k]); });
    ws.addRow(row);
  }
  ws.getColumn("recibida").numFmt = "yyyy-mm-dd hh:mm";
  const head = ws.getRow(1);
  head.font = { bold: true, color: { argb: "FFFFFFFF" } };
  head.fill = { type: "pattern", pattern: "solid", fgColor: { argb: "FF0B1F3A" } };
  ws.autoFilter = { from: { row: 1, column: 1 }, to: { row: 1, column: ws.columnCount } };
  return wb.xlsx.writeBuffer();
}

function safeParse(s) { try { return JSON.parse(s); } catch { return null; } }
