#!/usr/bin/env python3
"""Graba cada línea con ElevenLabs (with-timestamps). Uso: grabar.py [ids...]  · caché por hash del texto+voz+modelo."""
import json, os, sys, base64, hashlib, urllib.request, pathlib
AQUI = pathlib.Path(__file__).parent
VOZ = os.environ.get("VOZ_ID", "dQ0C8BEdKF2odmELvNee")   # «David - Clear, Warm and Patient» (biblioteca ElevenLabs, latino neutro)
MODELO = os.environ.get("MODELO", "eleven_multilingual_v2")
KEY = os.environ["ELEVENLABS_API_KEY"]
lineas = json.load(open(AQUI / "lineas.json"))
ids = sys.argv[1:]
out = AQUI / "tomas"; out.mkdir(exist_ok=True)
for l in lineas:
    if ids and l["id"] not in ids: continue
    h = hashlib.sha1((l["texto"] + VOZ + MODELO).encode()).hexdigest()[:10]
    mp3 = out / f"{l['id']}.mp3"; js = out / f"{l['id']}.json"
    if js.exists() and json.load(open(js)).get("hash") == h:
        print("cache", l["id"]); continue
    body = {"text": l["texto"], "model_id": MODELO, "language_code": "es",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.15, "use_speaker_boost": True, "speed": 1.08}}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}/with-timestamps?output_format=mp3_44100_192",
        data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        print("ERROR", l["id"], e.code, e.read()[:400]); sys.exit(1)
    mp3.write_bytes(base64.b64decode(r["audio_base64"]))
    al = r.get("alignment") or {}
    json.dump({"hash": h, "voz": VOZ, "modelo": MODELO, "texto": l["texto"], "alignment": al}, open(js, "w"), ensure_ascii=False)
    print("ok", l["id"], al.get("character_end_times_seconds", [0])[-1])
