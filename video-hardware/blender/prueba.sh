#!/bin/zsh
# Cuadros de prueba de una toma. Uso: prueba.sh toma f1,f2,…
D=${0:A:h}; F=/private/tmp/claude-501/s/685566699244/scratchpad/fuentes/imprimir-hack
export MONTSERRAT=$F/scripts/fuentes/Montserrat-Bold.ttf FUENTES_HW=$F
B=/Applications/Blender.app/Contents/MacOS/Blender; t=$1; cd $D; mkdir -p out/prueba; rm -f out/prueba/${t}_*
case $t in
  gancho|despiece|armado) $B -b $F/walkie/walkie.blend --python walkie_escena.py -- $t out/prueba/${t}_ --prueba $2 ;;
  cerebro) $B -b --factory-startup --python cerebro_escena.py -- out/prueba/${t}_ --prueba $2 ;;
  camara|lentes) $B -b $F/$t/$t.blend --python dispositivos_escena.py -- $t out/prueba/${t}_ --prueba $2 ;;
  impresion|cierre) $B -b --factory-startup --python impresion_cierre.py -- $t out/prueba/${t}_ --prueba $2 ;;
esac 2>&1 | grep -E "Error|in <module>|line [0-9]+, in|^\w+Error" | grep -v RNAMeta
ls out/prueba/${t}_prueba_* 2>/dev/null
