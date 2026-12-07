#!/bin/zsh
# Capturas de referencia a 1440 y 390 px (chromium headless de Playwright). Uso: zsh ui-kit/src/capturas.sh [archivo.html ...]
B=~/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell
KIT=${0:A:h:h}
OUT=$KIT/capturas
files=("$@"); [[ ${#files} -eq 0 ]] && files=($KIT/pantallas/*.html)
for f in $files; do
  n=${f:t:r}
  for w in 1440 390; do
    h=$($B --headless --hide-scrollbars --virtual-time-budget=3000 --window-size=$w,900 --dump-dom "file://$f" 2>/dev/null | grep -o 'data-h="[0-9]*"' | head -1 | grep -o '[0-9]*')
    [[ -z $h ]] && h=3000
    $B --headless --hide-scrollbars --virtual-time-budget=3000 --window-size=$w,$h --screenshot=$OUT/$n-$w.png "file://$f" 2>/dev/null
    echo "$n $w x $h"
  done
done
