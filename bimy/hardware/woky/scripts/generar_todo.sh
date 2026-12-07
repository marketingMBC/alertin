#!/bin/zsh
# WOKY · regenera todo desde cero: modelos, .blend, STL/3MF verificados, medidas y renders.
# Uso:  ./generar_todo.sh            (con renders, 160 muestras; ≈ 15 min en un M1/M2)
#       ./generar_todo.sh --rapido   (sin renders; ≈ 3 min)
# Corre las variantes en serie (una sola instancia de Blender a la vez).
set -e
cd "$(dirname "$0")"
BL=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
EXTRA=""; [[ "$1" == "--rapido" ]] && EXTRA="--sin-render"
for v in hack pebble classic clip; do
  echo "== $v"; "$BL" -b --factory-startup -P variante_$v.py -- $EXTRA 2>&1 | grep -E "\[(malla|medida|choques|ok)\]|Error|Traceback"
done
[[ -z "$EXTRA" ]] && "$BL" -b --factory-startup -P comparativa.py 2>&1 | grep -E "\[ok\]|Error|Traceback"
python3 verificar_stl.py ../imprimir
