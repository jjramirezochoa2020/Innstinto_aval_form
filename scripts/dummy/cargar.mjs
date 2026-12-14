// Carga las ideas de prueba (scripts/dummy/ideas-dummy.json) al almacenamiento, como lote "dummy",
// o las borra todas.
//
//   ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://<tu-dominio>.vercel.app
//   ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://<tu-dominio>.vercel.app --borrar
//
// La URL es la de TU proyecto (Vercel → Overview → Domains). Antes de enviar la clave, el script
// comprueba que esa URL responda como esta API; si no, se detiene sin enviarla.
// Requiere Node 18 o superior.
import { readFile } from "node:fs/promises";

const USO = "Uso: ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://<tu-dominio>.vercel.app [--borrar]";
const fallar = (msg) => { console.error(msg); process.exit(1); };

const [base, flag] = process.argv.slice(2);
const token = process.env.ADMIN_TOKEN;
if (!base || !token) fallar(USO);
if (flag && flag !== "--borrar") fallar(`Opción desconocida: ${flag}\n${USO}`);

let url;
try { url = new URL(base); } catch { fallar(`La URL no es válida: ${base}\n${USO}`); }
const local = ["localhost", "127.0.0.1"].includes(url.hostname);
if (url.protocol !== "https:" && !local) fallar("Usa una URL https:// para no enviar la clave sin cifrar.");
if (/tu-proyecto|tu-dominio|example|ejemplo/i.test(url.hostname)) {
  fallar(`«${url.hostname}» es la URL de ejemplo de las instrucciones, no la de tu proyecto.\nCópiala de Vercel → tu proyecto → Overview → Domains.`);
}
const api = new URL("/api/ideas", url).toString();
const auth = { Authorization: `Bearer ${token}` };

// Lee la respuesta como JSON; si es otra cosa (p. ej. la página HTML de otro sitio), devuelve null.
const leer = async (r) => { try { return JSON.parse(await r.text()); } catch { return null; } };

// 1. Comprobar, SIN enviar la clave, que la URL es esta API: sin clave, GET /api/ideas responde 401 con JSON.
let probe;
try { probe = await fetch(`${api}?lote=dummy`); } catch (err) { fallar(`No se pudo conectar con ${url.origin}: ${err.cause?.code || err.message}`); }
const pj = await leer(probe);
if (probe.status !== 401 || !pj || typeof pj.error !== "string") {
  fallar(`${url.origin} no parece ser tu proyecto: /api/ideas respondió ${probe.status} ${pj ? "" : "con algo que no es la API (¿otro sitio?)"}.\n` +
         "Revisa la URL en Vercel → Overview → Domains y que el último despliegue esté en Ready. No se envió la clave.");
}

// 2. Verificar la clave antes de enviar ideas: con una clave incorrecta la API guardaría las ideas como reales.
const check = await fetch(`${api}?lote=dummy`, { headers: auth });
const cj = await leer(check);
if (check.status === 401) fallar("La clave ADMIN_TOKEN no es correcta. No se envió nada.");
if (!check.ok || !cj) fallar(`La API respondió ${check.status}${cj?.error ? `: ${cj.error}` : ""}`);
const existentes = cj.total;

if (flag === "--borrar") {
  const r = await fetch(`${api}?lote=dummy`, { method: "DELETE", headers: auth });
  const j = await leer(r);
  if (!r.ok) fallar(`No se pudo borrar: ${j?.error || r.status}`);
  console.log(`Borradas ${j.borradas} ideas del lote "dummy".`);
  process.exit(0);
}

if (existentes > 0) {
  console.error(`Ya hay ${existentes} ideas en el lote "dummy". Bórralas primero con --borrar para no duplicarlas.`);
  process.exit(1);
}

// 3. Enviar las ideas, de a 3 a la vez (Blob admite unas 15 escrituras por segundo), reintentando errores pasajeros.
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
