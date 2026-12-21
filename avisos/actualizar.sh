#!/usr/bin/env bash
# Lee los avisos con tres intentos. Si el SENAMHI no responde, conserva la última lectura y solo da error
# cuando esa lectura tiene más de 6 horas (la página también lo avisa a partir de ese momento).
set -u
cd "$(dirname "$0")/.."; mkdir -p salida
espera="${ESPERA:-60}"; anterior="${ANTERIOR:-https://raw.githubusercontent.com/pabloterrazasn-esp/terranava-datos-abiertos/avisos/avisos.json}"
if [ "${PROGRAMADA:-false}" = true ] && curl -fsS -m 30 "$anterior" | python3 -c '
import json, sys, datetime as d
m = (d.datetime.now(d.timezone.utc) - d.datetime.fromisoformat(json.load(sys.stdin)["consultado"])).total_seconds() / 60
print(f"Lectura anterior: hace {m:.0f} minutos"); sys.exit(m >= 45)'; then echo "nuevo=no" >> "${GITHUB_OUTPUT:-/dev/null}"; exit 0; fi
for i in 1 2 3; do
  if python3 avisos/leer_avisos.py --salida salida/avisos.json; then echo "nuevo=si" >> "${GITHUB_OUTPUT:-/dev/null}"; exit 0; fi
  echo "Intento $i sin éxito"; [ "$i" -lt 3 ] && sleep "$espera"
done
rm -f salida/avisos.json; echo "nuevo=no" >> "${GITHUB_OUTPUT:-/dev/null}"
curl -fsS -m 30 "$anterior" -o /tmp/anterior.json || { echo "Sin lectura anterior"; exit 1; }
python3 - <<'P'
import json, sys, datetime as d
h = (d.datetime.now(d.timezone.utc) - d.datetime.fromisoformat(json.load(open("/tmp/anterior.json"))["consultado"])).total_seconds() / 3600
print(f"La última lectura tiene {h:.1f} horas"); sys.exit(h > 6)
P
