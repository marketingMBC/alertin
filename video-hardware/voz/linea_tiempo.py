#!/usr/bin/env python3
"""Arma la línea de tiempo: aplica atempo a cada toma, encadena con pausas y escribe tiempos.json + locucion.wav."""
import json, subprocess, pathlib
AQUI = pathlib.Path(__file__).parent
TEMPO = 1.06; PRE = 0.8; GAP = 0.35; GAP_CAP = 0.8; FINAL = 4.0; SR = 48000
L = [l for l in json.load(open(AQUI/"lineas.json")) if l["id"] != "c1b"]
(AQUI/"wav").mkdir(exist_ok=True)
t = PRE; out = []; prev = None
for l in L:
    if prev is not None: t += GAP_CAP if l["cap"] != prev else GAP
    src = AQUI/"tomas"/f"{l['id']}.mp3"; dst = AQUI/"wav"/f"{l['id']}.wav"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(src),"-af",f"atempo={TEMPO},silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse","-ar",str(SR),"-ac","1",str(dst)],check=True)
    d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(dst)]))
    al = json.load(open(AQUI/"tomas"/f"{l['id']}.json"))["alignment"]
    # palabras con tiempos (escalados por el tempo; el recorte del silencio inicial es mínimo)
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    off = st[0] if st else 0
    words=[]; cur=""; ws=None
    for c,a,b in zip(chars,st,en):
        if c.strip()=="" :
            if cur: words.append({"w":cur,"s":round(t+(ws-off)/TEMPO,3),"e":round(t+(pb-off)/TEMPO,3)}); cur=""
            continue
        if not cur: ws=a
        cur+=c; pb=b
    if cur: words.append({"w":cur,"s":round(t+(ws-off)/TEMPO,3),"e":round(t+(pb-off)/TEMPO,3)})
    out.append({"id":l["id"],"cap":l["cap"],"texto":l["texto"],"inicio":round(t,3),"dur":round(d,3),"fin":round(t+d,3),"palabras":words})
    t += d; prev = l["cap"]
total = round(t + FINAL, 3)
json.dump({"total":total,"fps":30,"lineas":out}, open(AQUI/"tiempos.json","w"), ensure_ascii=False, indent=1)
# locución completa
inputs=[]; filt=[]
for i,o in enumerate(out):
    inputs += ["-i", str(AQUI/"wav"/f"{o['id']}.wav")]
    ms=int(o["inicio"]*1000); filt.append(f"[{i}]adelay={ms}|{ms}[a{i}]")
filt.append("".join(f"[a{i}]" for i in range(len(out)))+f"amix=inputs={len(out)}:normalize=0,apad=whole_dur={total}[o]")
subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",";".join(filt),"-map","[o]","-ar",str(SR),str(AQUI/"locucion.wav")],check=True)
caps={}
for o in out: caps.setdefault(o["cap"],[o["inicio"],o["fin"]]); caps[o["cap"]][1]=o["fin"]
print("total",total); [print(k,v) for k,v in caps.items()]
for o in out: print(o["id"],o["inicio"],o["fin"])
