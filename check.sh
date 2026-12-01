#!/bin/bash
# Comprobación rápida antes de dar por buena una versión. Sale con error si algo falla.
set -e
cd "$(dirname "$0")"
node -e "
const h=require('fs').readFileSync('index.html','utf8');
const m=h.match(/<script>([\s\S]*)<\/script>/)[1];
new Function(m.replace(/load\(\);render\(\);\s*\$/,''));
const need=['hoy','ruta','apr','bib','dl','muro','tal','cer','asi','ins','herr','log','ing','mas'];
for(const k of need){if(!h.includes('data-v=\"'+k+'\"'))throw new Error('falta pestaña '+k)}
if(!/\/\*CHANGELOG\*\/.*\/\*END\*\//s.test(h))throw new Error('falta marcador CHANGELOG');
if(!/\/\*VAULT\*\/.*\/\*END\*\//s.test(h))throw new Error('falta marcador VAULT');
console.log('sintaxis y estructura ok')"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if [ -x "$CH" ]; then
  D=$(mktemp -d)
  OUT=$("$CH" --headless=new --user-data-dir="$D" --disable-gpu --virtual-time-budget=4000 --dump-dom "file://$PWD/index.html" 2>/dev/null)
  echo "$OUT" | grep -qE "Buenos días|Buenas (tardes|noches)" || { echo "FALLO: la pestaña Hoy no se pinta"; exit 1; }
  echo "$OUT" | grep -q "Novedades de la app" || { echo "FALLO: falta el bloque Novedades"; exit 1; }
  echo "render en Chrome headless ok"
fi
