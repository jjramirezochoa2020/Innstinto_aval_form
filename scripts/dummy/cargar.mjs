// Carga las ideas de prueba (scripts/dummy/ideas-dummy.json) al almacenamiento, como lote "dummy",
// o las borra todas.
//
//   ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://tu-proyecto.vercel.app
//   ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://tu-proyecto.vercel.app --borrar
//
// Requiere Node 18 o superior.
import { readFile } from "node:fs/promises";

const [base, flag] = process.argv.slice(2);
const token = process.env.ADMIN_TOKEN;
if (!base || !/^https?:\/\//.test(base) || !token) {
  console.error("Uso: ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://tu-proyecto.vercel.app [--borrar]");
  process.exit(1);
}
const api = new URL("/api/ideas", base).toString();
const auth = { Authorization: `Bearer ${token}` };

// 1. Verificar la clave antes de enviar nada: con una clave incorrecta la API guardaría las ideas como reales.
const check = await fetch(`${api}?lote=dummy`, { headers: auth });
if (check.status === 401) { console.error("La clave ADMIN_TOKEN no es correcta. No se envió nada."); process.exit(1); }
if (!check.ok) { console.error(`La API respondió ${check.status}: ${await check.text()}`); process.exit(1); }
const existentes = (await check.json()).total;

if (flag === "--borrar") {
  const r = await fetch(`${api}?lote=dummy`, { method: "DELETE", headers: auth });
  const j = await r.json();
  if (!r.ok) { console.error("No se pudo borrar:", j.error); process.exit(1); }
  console.log(`Borradas ${j.borradas} ideas del lote "dummy".`);
  process.exit(0);
}

if (existentes > 0) {
  console.error(`Ya hay ${existentes} ideas en el lote "dummy". Bórralas primero con --borrar para no duplicarlas.`);
  process.exit(1);
}

// 2. Enviar las ideas, de a 3 a la vez (Blob admite unas 15 escrituras por segundo), reintentando errores pasajeros.
const enviar = async (idea) => {
  for (let intento = 1; ; intento++) {
    const r = await fetch(api, { method: "POST", headers: { ...auth, "Content-Type": "application/json" }, body: JSON.stringify(idea) });
    if ((r.status === 429 || r.status >= 500) && intento < 4) { await new Promise(res => setTimeout(res, 1000 * 2 ** intento)); continue; }
    return { r, j: await r.json().catch(() => ({})) };
  }
};
const ideas = JSON.parse(await readFile(new URL("./ideas-dummy.json", import.meta.url), "utf8"));
let ok = 0;
const fallas = [];
for (let i = 0; i < ideas.length; i += 3) {
  await Promise.all(ideas.slice(i, i + 3).map(async (idea, k) => {
    const { r, j } = await enviar(idea);
    if (r.ok && j.stored && j.lote === "dummy") ok++;
    else fallas.push({ n: i + k + 1, titulo: idea.respuestas.titulo, status: r.status, respuesta: j });
  }));
  process.stdout.write(`\rEnviadas ${Math.min(i + 3, ideas.length)}/${ideas.length}`);
}
console.log(`\nGuardadas: ${ok}/${ideas.length}`);
if (fallas.length) { console.error("Fallaron:", JSON.stringify(fallas, null, 1)); process.exit(1); }
