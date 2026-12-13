# Formulario dinámico de ideas

Formulario web para registrar ideas de innovación en servicio al cliente. La interfaz es `public/index.html` (copia de `Formulario dinámico de ideas.html`). Al pulsar **Enviar idea**, la idea se guarda como un archivo JSON privado en Vercel Blob.

## Estructura

```
public/index.html   Interfaz del formulario (sitio estático)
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

1 GB de almacenamiento y 2.000 operaciones avanzadas al mes (cada idea guardada usa una; cada consulta de la lista, otra). Al superar un límite no se cobra, pero Blob deja de responder hasta que pasen 30 días. Para unos cientos de ideas al mes sobra.
