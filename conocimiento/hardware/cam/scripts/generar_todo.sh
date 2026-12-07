#!/bin/zsh
# Alertín Cam · regenera todo desde cero: carcasas C920 y Pi, mini-grúa, STL/3MF verificados, GLB, medidas y renders.
# Uso:  ./generar_todo.sh            (con renders, 48-64 muestras; ≈ 8 min en un M1/M2)
#       ./generar_todo.sh --rapido   (sin renders; ≈ 2 min)
# Corre en serie: una sola instancia de Blender a la vez (la máquina tiene falla de placa: nada en paralelo).
set -e
cd "$(dirname "$0")"
BL=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
EXTRA=""; [[ "$1" == "--rapido" ]] && EXTRA="--sin-render"
for v in c920 pi; do
  echo "== cam-pluma $v"; "$BL" -b --factory-startup -P cam_pluma.py -- $v $EXTRA 2>&1 | grep -E "\[(malla|medida|choques|viñeteo|glb|ok)\]|Error|Traceback"
done
echo "== mini-grua"; "$BL" -b --factory-startup -P mini_grua.py -- $EXTRA 2>&1 | grep -E "\[(malla|medida|choques|glb|ok)\]|Error|Traceback"
python3 verificar_stl.py ../imprimir
python3 verificar_glb.py ../glb
python3 tablas_doc.py
