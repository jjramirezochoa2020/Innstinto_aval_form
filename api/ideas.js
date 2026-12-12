// POST /api/ideas  → guarda una idea (JSON) en Vercel Blob.
// GET  /api/ideas  → lista todas las ideas; requiere el header "Authorization: Bearer <ADMIN_TOKEN>".
import { put, list, get } from "@vercel/blob";
import { randomUUID } from "node:crypto";

const PREFIX = "ideas/";
const MAX_BYTES = 100_000;

export default async function handler(req, res) {
  const hasStore = Boolean(process.env.BLOB_READ_WRITE_TOKEN);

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
      console.warn("BLOB_READ_WRITE_TOKEN no configurado; idea no almacenada:", JSON.stringify(record));
      return res.status(200).json({ ok: true, stored: false, id });
    }
    await put(`${PREFIX}${id}.json`, JSON.stringify(record, null, 2), {
      access: "private", contentType: "application/json", addRandomSuffix: true,
    });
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
    return res.status(200).json({ total: ok.length, ideas: ok });
  }

  res.setHeader("Allow", "GET, POST");
  return res.status(405).json({ error: "Método no permitido" });
}

function safeParse(s) { try { return JSON.parse(s); } catch { return null; } }
