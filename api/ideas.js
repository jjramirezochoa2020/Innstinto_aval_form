// POST /api/ideas  → guarda una idea (JSON) en Vercel Blob.
// GET  /api/ideas  → lista todas las ideas; requiere el header "Authorization: Bearer <ADMIN_TOKEN>".
// GET  /api/ideas?formato=xlsx → las mismas ideas como archivo de Excel (una fila por idea).
import { put, list, get } from "@vercel/blob";
import ExcelJS from "exceljs";
import { randomUUID } from "node:crypto";

const PREFIX = "ideas/";
const MAX_BYTES = 100_000;

export default async function handler(req, res) {
  // Al conectar un Blob store, Vercel agrega BLOB_STORE_ID (y credenciales OIDC);
  // BLOB_READ_WRITE_TOKEN solo existe si se pidió un token de lectura/escritura.
  const hasStore = Boolean(process.env.BLOB_STORE_ID || process.env.BLOB_READ_WRITE_TOKEN);

  if (req.method === "POST") {
    const body = typeof req.body === "string" ? safeParse(req.body) : req.body;
    if (!body || typeof body !== "object" || !Array.isArray(body.objetivos) || !body.objetivos.length || typeof body.respuestas !== "object") {
      return res.status(400).json({ error: "Formato de idea no válido" });
    }
    if (JSON.stringify(body).length > MAX_BYTES) return res.status(413).json({ error: "La idea es demasiado grande" });

    const recibida = new Date().toISOString();
    const id = `${recibida.slice(0, 10)}-${randomUUID().slice(0, 8)}`;
    const record = { id, recibida, perfil: body.perfil ?? null, objetivos: body.objetivos, respuestas: body.respuestas };

    if (!hasStore) {
      console.warn("Blob store no conectado; idea no almacenada:", JSON.stringify(record));
      return res.status(200).json({ ok: true, stored: false, id });
    }
    try {
      await put(`${PREFIX}${id}.json`, JSON.stringify(record, null, 2), {
        access: "private", contentType: "application/json", addRandomSuffix: true,
      });
    } catch (err) {
      console.error("No se pudo guardar la idea en Blob:", err, JSON.stringify(record));
      return res.status(500).json({ error: "No se pudo guardar la idea. Intenta de nuevo en unos minutos." });
    }
    return res.status(201).json({ ok: true, stored: true, id });
  }

  if (req.method === "GET") {
    const admin = process.env.ADMIN_TOKEN;
    if (!admin || req.headers.authorization !== `Bearer ${admin}`) return res.status(401).json({ error: "No autorizado" });
    if (!hasStore) return res.status(503).json({ error: "Almacenamiento no configurado" });
    const blobs = [];
    let cursor;
    do {
      const page = await list({ prefix: PREFIX, cursor });
      blobs.push(...page.blobs);
      cursor = page.hasMore ? page.cursor : undefined;
    } while (cursor);
    const ideas = await Promise.all(blobs.map(async b => {
      const r = await get(b.pathname, { access: "private" });
      return r && r.statusCode === 200 ? new Response(r.stream).json() : null;
    }));
    const ok = ideas.filter(Boolean);
    ok.sort((a, b) => String(a.recibida).localeCompare(String(b.recibida)));
    if (req.query?.formato === "xlsx") {
      const buf = await toXlsx(ok);
      const fecha = new Date().toISOString().slice(0, 10);
      res.setHeader("Content-Type", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet");
      res.setHeader("Content-Disposition", `attachment; filename="ideas-${fecha}.xlsx"`);
      res.setHeader("Cache-Control", "no-store");
      return res.status(200).send(Buffer.from(buf));
    }
    return res.status(200).json({ total: ok.length, ideas: ok });
  }

  res.setHeader("Allow", "GET, POST");
  return res.status(405).json({ error: "Método no permitido" });
}

// Una fila por idea: id, fecha, objetivos, el perfil y cada respuesta (mismas columnas que "Copiar fila para Excel").
export async function toXlsx(ideas) {
  const keys = (pick) => { const seen = new Set(); ideas.forEach(i => Object.keys(pick(i) || {}).forEach(k => seen.add(k))); return [...seen]; };
  const perfilKeys = keys(i => i.perfil);
  const respKeys = keys(i => i.respuestas);
  const cell = (v) => Array.isArray(v) ? v.join("; ") : (v ?? "");

  const wb = new ExcelJS.Workbook();
  wb.creator = "INNSTINTO DIGITAL";
  const ws = wb.addWorksheet("Ideas", { views: [{ state: "frozen", ySplit: 1, xSplit: 1 }] });
  ws.columns = [
    { header: "id", key: "id", width: 22 },
    { header: "recibida", key: "recibida", width: 20 },
    { header: "objetivos", key: "objetivos", width: 22 },
    ...perfilKeys.map(k => ({ header: k, key: "p_" + k, width: 16 })),
    ...respKeys.map(k => ({ header: k, key: "r_" + k, width: ["problema", "propuesta"].includes(k) ? 60 : 24 })),
  ];
  for (const i of ideas) {
    const row = { id: i.id, recibida: i.recibida ? new Date(i.recibida) : "", objetivos: cell(i.objetivos) };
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
