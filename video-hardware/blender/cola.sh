#!/bin/zsh
# Renderiza tomas en serie (una a la vez) y las codifica. Uso: cola.sh toma1 toma2 …
D=${0:A:h}; F=/private/tmp/claude-501/s/685566699244/scratchpad/fuentes/imprimir-hack
export MONTSERRAT=$F/scripts/fuentes/Montserrat-Bold.ttf FUENTES_HW=$F
B=/Applications/Blender.app/Contents/MacOS/Blender
cd $D
for t in "$@"; do
  mkdir -p out/$t
  case $t in
    gancho|despiece|armado) $B -b $F/walkie/walkie.blend --python walkie_escena.py -- $t out/$t/f_ > out/$t.log 2>&1 ;;
    cerebro) $B -b --factory-startup --python cerebro_escena.py -- out/$t/f_ > out/$t.log 2>&1 ;;
    camara) $B -b $F/camara/camara.blend --python dispositivos_escena.py -- camara out/$t/f_ > out/$t.log 2>&1 ;;
    lentes) $B -b $F/lentes/lentes.blend --python dispositivos_escena.py -- lentes out/$t/f_ > out/$t.log 2>&1 ;;
    impresion|cierre) $B -b --factory-startup --python impresion_cierre.py -- $t out/$t/f_ > out/$t.log 2>&1 ;;
  esac
  echo "$t render $(ls out/$t/f_*.png | wc -l) cuadros"; ./codificar.sh $t
done
