#!/bin/sh
# Convierte scripts/dummy/borradores-dummy.json en scripts/dummy/ideas-dummy.json usando la lógica real del formulario
# (Chrome sin interfaz). Uso: sh scripts/dummy/armar_ideas.sh
set -e
cd "$(dirname "$0")/../.."
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
PORT=8767
python3 -m http.server "$PORT" --bind 127.0.0.1 >/dev/null 2>&1 & SRV=$!
trap 'kill $SRV' EXIT
sleep 1
PROFILE="$(mktemp -d)"
"$CHROME" --headless=new --disable-gpu --user-data-dir="$PROFILE" --virtual-time-budget=900000 --dump-dom \
  "http://127.0.0.1:$PORT/scripts/dummy/armar.html" 2>/dev/null > "$PROFILE/dom.html"
python3 -I - "$PROFILE/dom.html" scripts/dummy/ideas-dummy.json <<'PY'
import html, json, re, sys
raw = re.search(r'<pre id="out">(.*?)</pre>', open(sys.argv[1], encoding="utf-8").read(), re.S).group(1)
data = json.loads(html.unescape(raw))
if data["errores"]:
    print("Borradores con respuestas faltantes:", json.dumps(data["errores"], ensure_ascii=False, indent=1)); sys.exit(1)
json.dump([{**i, "lote": "dummy"} for i in data["ideas"]], open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(data['ideas'])} ideas → {sys.argv[2]}")
PY
rm -rf "$PROFILE"
