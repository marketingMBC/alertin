#!/bin/bash
# ver_video.sh <url_youtube> <carpeta_salida> [n_cuadros=12]
# Baja el video a <=480p, saca cuadros en cambios de escena + cuadros parejos, baja subtítulos (es/en) a subs.txt,
# guarda título/canal/fecha/duración en info.txt y BORRA el video.
url="$1"; out="$2"; n="${3:-12}"
mkdir -p "$out"; cd "$out" || exit 1
yt-dlp -q --no-playlist --no-warnings -f 'bv*[height<=480][ext=mp4]/b[height<=480]/worst' -o 'video.%(ext)s' \
  --print-to-file '%(title)s | %(uploader)s | %(upload_date)s | %(duration)ss' info.txt --no-simulate "$url" 2>yt_err.log
yt-dlp -q --no-warnings --skip-download --write-auto-subs --write-subs --sub-langs 'es,es-419,en' --convert-subs vtt -o 'subs.%(ext)s' "$url" 2>/dev/null
v=$(ls video.mp4 video.webm video.mkv 2>/dev/null | head -1)
if [ -z "$v" ]; then echo "SIN VIDEO: $(head -c 300 yt_err.log)"; exit 2; fi
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v" | cut -d. -f1)
ffmpeg -loglevel error -i "$v" -vf "select='gt(scene,0.30)',scale=960:-2" -fps_mode vfr -frames:v "$n" escena_%02d.jpg
step=$(( dur / (n+1) )); [ "$step" -lt 1 ] && step=1
for i in $(seq 1 "$n"); do ffmpeg -loglevel error -ss $((i*step)) -i "$v" -frames:v 1 -vf scale=960:-2 "parejo_$(printf %02d "$i").jpg"; done
for s in *.vtt; do [ -f "$s" ] || continue; grep -v -E '^(WEBVTT|Kind|Language|[0-9:.]+ -->|$)' "$s" | sed 's/<[^>]*>//g' | awk '!seen[$0]++' > subs.txt; break; done
rm -f "$v" *.vtt yt_err.log
echo "OK $(cat info.txt 2>/dev/null) · $(ls *.jpg 2>/dev/null | wc -l | tr -d ' ') cuadros · subs $( [ -s subs.txt ] && wc -w < subs.txt | tr -d ' ' || echo 0) palabras"
