# Formulario dinámico de ideas

Formulario web para registrar ideas de innovación en servicio al cliente. La interfaz es `public/index.html` (copia de `Formulario dinámico de ideas.html`). Al pulsar **Enviar idea**, la idea se guarda como un archivo JSON privado en Vercel Blob.

## Estructura

```
public/index.html   Interfaz del formulario (sitio estático)
api/ideas.js        Función serverless: POST guarda una idea, GET las lista (protegido)
vercel.json         Configuración de Vercel
package.json        Dependencia @vercel/blob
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
3. Crea el almacenamiento: en el panel de Vercel, entra al proyecto → **Storage** → **Create** → **Blob**, elige acceso **Private** y conéctalo al proyecto. Vercel crea sola la variable `BLOB_READ_WRITE_TOKEN`.
4. Crea la clave de administración para consultar las ideas: **Settings → Environment Variables** → `ADMIN_TOKEN` = una cadena larga y aleatoria (por ejemplo, la salida de `openssl rand -hex 32`).
5. Publica en producción:
   ```bash
   vercel --prod
   ```

También puedes subir la carpeta a un repositorio de GitHub e importarlo en vercel.com/new: cada push se despliega solo.

## Consultar las ideas recibidas

```bash
curl -H "Authorization: Bearer $ADMIN_TOKEN" https://TU-PROYECTO.vercel.app/api/ideas
```

La respuesta trae `{ total, ideas: [...] }`, ordenadas por fecha. Cada idea tiene `id`, `recibida`, `perfil`, `objetivos` y `respuestas`. Los archivos también se ven en el panel de Vercel, en **Storage → Blob**.

## Desarrollo local

```bash
npm install
vercel link        # una vez
vercel env pull    # trae BLOB_READ_WRITE_TOKEN y ADMIN_TOKEN
vercel dev         # http://localhost:3000
```

Sin `BLOB_READ_WRITE_TOKEN`, el envío responde OK pero **no guarda** la idea: el formulario avisa a la persona para que copie el JSON.
