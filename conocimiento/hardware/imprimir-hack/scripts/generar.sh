#!/bin/zsh
# Alertín · regenera piezas imprimibles: modelos, .blend, STL/3MF verificados, medidas y renders.
# Uso:  ./generar.sh                 todo, con renders (≈ 6-8 min en un Mac M)
#       ./generar.sh walkie          un dispositivo (probeta | walkie | camara | lentes)
#       ./generar.sh --rapido [dev]  sin renders (≈ 30 s por dispositivo)
# Un Blender a la vez (en serie). Los parámetros viven en <dispositivo>/specs.json.
set -e
cd "$(dirname "$0")"
BL=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
EXTRA=""; [[ "$1" == "--rapido" ]] && { EXTRA="--sin-render"; shift; }
DEVS=($@); (( ${#DEVS} )) || DEVS=(probeta walkie camara lentes)
for d in $DEVS; do
  echo "== $d"
  "$BL" -b --factory-startup -P gen_$d.py -- $EXTRA --muestras=64 2>&1 | grep -E "\[(medida|choques|peso|ok)\]|Error|Traceback" || true
  rm -f ../$d/*.blend1(N)
done
python3 verificar_stl.py
