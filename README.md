# Formulario dinámico de ideas

Formulario web para registrar ideas de innovación en servicio al cliente. La interfaz es `public/index.html` (copia de `Formulario dinámico de ideas.html`). Al pulsar **Enviar idea**, la idea se guarda como un archivo JSON privado en Vercel Blob.

## Estructura

```
public/index.html   Interfaz del formulario (sitio estático)
public/preformulario.html  Pre formulario: versión corta con 10 preguntas (/preformulario)
public/admin.html   Página para descargar las ideas en Excel (requiere ADMIN_TOKEN)
api/ideas.js        Función serverless: POST guarda una idea; GET las lista en JSON o Excel (protegido)
vercel.json         Configuración de Vercel
package.json        Dependencias @vercel/blob y exceljs
```

## Desplegar en Vercel

1. Instala la CLI e inicia sesión:
   ```bash
   npm i -g vercel
   vercel login
   ```
2. Desde esta carpeta, crea y despliega el proyecto (acepta los valores por defecto; no hay paso de build):
   ```bash
   vercel
   ```
3. Crea el almacenamiento (una sola vez). En el panel de Vercel: proyecto → **Storage** → **Create Storage** → **Blob** → **Continue** → acceso **Private**, y conéctalo al proyecto en todos los entornos. O desde la terminal:
   ```bash
   vercel blob create-store ideas-formulario --access private --yes
   ```
   El acceso **Private** no se puede cambiar después de crear el store. Al conectarlo, Vercel agrega `BLOB_STORE_ID` y las credenciales OIDC; la función las usa sin configurar nada más.
4. Crea la clave de administración para consultar las ideas: **Settings → Environment Variables** → `ADMIN_TOKEN` = una cadena larga y aleatoria (por ejemplo, la salida de `openssl rand -hex 32`).
5. Publica en producción:
   ```bash
   vercel --prod
   ```

También puedes subir la carpeta a un repositorio de GitHub e importarlo en vercel.com/new: cada push se despliega solo.

## Pre formulario

`https://TU-PROYECTO.vercel.app/preformulario` es una versión corta con la misma estructura y marca: tus datos y tu equipo (contacto, participantes y sponsor opcional), la idea en 40 a 200 palabras guiada por tres preguntas (problema, a quién afecta, qué propones) y nueve preguntas de una opción (objetivo, clientes, canal, frecuencia, cómo sabe que es un problema, complejidad, si conoce un factor legal o de manejo de información que la condicione, si existe algo parecido y si quiere llevarla al taller). Tiene la misma ayuda (ⓘ) por pregunta, borrador en el navegador y ejemplo de solo lectura en `/preformulario?ejemplo=1`.

Sus envíos se guardan aparte, en `pre/` del Blob store, con `"formulario": "pre"`. Para descargarlos, en `/admin` elige **Pre formulario**, o usa `GET /api/ideas?formulario=pre&formato=xlsx`. El perfil del pre formulario trae `objetivo`, `n_participantes`, `tiene_sponsor`, `palabras_idea` y `respuestas_no_se` (cuántas de las preguntas de «Sobre tu idea» respondió con «No sé»).

## Descargar las ideas en Excel

Abre `https://TU-PROYECTO.vercel.app/admin`, escribe la clave `ADMIN_TOKEN` y pulsa **Descargar Excel**. Se baja `ideas-AAAA-MM-DD.xlsx` con una fila por idea: `id`, fecha de recepción, objetivos, el perfil (impacto, evidencia, canal, tiempo…) y cada respuesta. Las respuestas con varias opciones van separadas por «; ». El archivo se genera en el momento, así que siempre trae todas las ideas recibidas hasta ese instante.

La clave viaja en un encabezado, no en la URL. La opción «Recordar la clave» la guarda solo en ese navegador.

Desde la terminal:

```bash
curl -H "Authorization: Bearer $ADMIN_TOKEN" -o ideas.xlsx "https://TU-PROYECTO.vercel.app/api/ideas?formato=xlsx"
```

## Consultar las ideas recibidas (JSON)

```bash
curl -H "Authorization: Bearer $ADMIN_TOKEN" https://TU-PROYECTO.vercel.app/api/ideas
```

La respuesta trae `{ total, ideas: [...] }`, ordenadas por fecha. Cada idea tiene `id`, `recibida`, `perfil`, `objetivos` y `respuestas`. Los archivos también se ven en el panel de Vercel, en **Storage → Blob**.

## Ideas de prueba (lote dummy)

`scripts/dummy/` trae 300 ideas ficticias para probar el modelo antes de tener ideas reales:

| Categoría | Ideas | Qué tienen |
|---|---|---|
| normal | 135 (45 %) | Ideas coherentes y realistas |
| similar | 75 (25 %) | 25 grupos de 3 ideas que dicen lo mismo con otras palabras, de entidades distintas |
| ambiciosa | 60 (20 %) | Alcance o metas poco realistas, impacto alto en todo, cifras grandiosas sin fuente y plazos optimistas |
| inconsistente | 30 (10 %) | Respuestas que se contradicen entre sí o con el texto (canal, segmento, plazos, cifras, etc.) |

La respuesta correcta de cada idea está en `scripts/dummy/etiquetas-dummy.csv` (categoría, grupo de similitud y motivo), unida por título. Esa etiqueta **no** se sube al almacenamiento: el modelo no la ve.

Las ideas se guardan en `ideas/dummy/`, llevan `lote: "dummy"` (columna `lote` en el Excel) y se cargan o borran de una vez:

```bash
# Cargar las 300 ideas (la API debe estar desplegada)
ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://TU-PROYECTO.vercel.app

# Borrarlas todas cuando empiecen las ideas reales
ADMIN_TOKEN=<clave> node scripts/dummy/cargar.mjs https://TU-PROYECTO.vercel.app --borrar
```

`TU-PROYECTO` es un ejemplo: usa el dominio de tu proyecto (Vercel → Overview → Domains). Antes de enviar la clave, el script comprueba sin ella que esa URL responda como esta API; si no, se detiene.

Cada idea trae también participantes, presupuesto y ahorro. Las ambiciosas tienen montos irreales (presupuestos ínfimos o astronómicos, ahorros desmedidos) y dos inconsistentes suman contradicciones con esos montos.

Solo las solicitudes con `ADMIN_TOKEN` pueden marcar una idea con lote, así que el formulario público no puede crear ideas dummy. El Excel de un solo lote: `GET /api/ideas?formato=xlsx&lote=dummy`.

Para regenerar los datos: `python3 scripts/dummy/generar_borradores.py` (semillas escritas a mano en ese archivo y en `semillas_extra.py`; el resto al azar con semilla fija) y luego `sh scripts/dummy/armar_ideas.sh`, que pasa cada borrador por el formulario real en Chrome sin interfaz para obtener el mismo JSON que este envía.

## Desarrollo local

```bash
npm install
vercel link        # una vez
vercel env pull    # trae BLOB_STORE_ID, el token OIDC y ADMIN_TOKEN
vercel dev         # http://localhost:3000
```

El token OIDC que trae `vercel env pull` es temporal: si el envío local falla por credenciales, vuelve a ejecutar `vercel env pull`.

Sin un Blob store conectado, el envío responde OK pero **no guarda** la idea: el formulario avisa a la persona para que copie el JSON.

## Límites del plan gratuito (Hobby)

1 GB de almacenamiento, 2.000 operaciones avanzadas y 10.000 simples al mes. Cada idea guardada usa una avanzada; cada descarga del Excel o de la lista usa una avanzada más una simple por idea guardada (con 300 ideas, unas 30 descargas al mes). Al superar un límite no se cobra, pero Blob deja de responder hasta que pasen 30 días.
