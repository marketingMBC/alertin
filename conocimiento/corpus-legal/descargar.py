#!/usr/bin/env python3
"""Baja el texto vigente de las fuentes P0 desde el servicio XML de LeyChile (BCN).

Uso: python3 -I descargar.py [slug ...]
Escribe fuentes/<slug>.xml y estado-descarga.json (idNorma, fechaVersion, bytes, error).
Ruta principal: www.leychile.cl/Consulta/obtxml?opt=7&<idLey|idNorma>=<n>
Alternativas si falla: nuevo.leychile.cl/servicios/Consulta/obtxml y el HTML de bcn.cl/leychile/navegar.
"""
import json, re, sys, time, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
UA = {"User-Agent": "Alertín-corpus-legal/0.1 (descarga de normas públicas; uso de investigación)"}
RUTAS = [
    "https://www.leychile.cl/Consulta/obtxml?opt=7&{p}={v}",
    "https://nuevo.leychile.cl/servicios/Consulta/obtxml?opt=7&{p}={v}",
]
HTML = "https://www.bcn.cl/leychile/navegar?{p}={v}"


def get(url, timeout=90):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def bajar(f):
    errores = []
    for plantilla in RUTAS:
        url = plantilla.format(p=f["param"], v=f["valor"])
        for intento in range(2):  # a veces responde una página API-KEY; reintentar una vez
            try:
                st, data = get(url)
                if data.lstrip().startswith(b"<?xml") and b"<Norma" in data[:2000]:
                    (BASE / "fuentes" / f"{f['slug']}.xml").write_bytes(data)
                    head = data[:3000].decode("utf-8", "replace")
                    m = re.search(r'normaId="(\d+)"[^>]*fechaVersion="([\d-]+)"', head)
                    return {"ok": True, "formato": "xml", "url": url, "bytes": len(data),
                            "idNorma": m.group(1) if m else None,
                            "fechaVersion": m.group(2) if m else None, "errores": errores}
                errores.append(f"{url}: HTTP {st}, respuesta no XML ({len(data)} bytes)")
            except Exception as e:  # noqa: BLE001
                errores.append(f"{url}: {type(e).__name__}: {e}")
            time.sleep(2)
    url = HTML.format(p=f["param"], v=f["valor"])
    try:
        st, data = get(url)
        (BASE / "fuentes" / f"{f['slug']}.html").write_bytes(data)
        return {"ok": False, "formato": "html", "url": url, "bytes": len(data),
                "errores": errores + ["solo HTML de navegar (se arma con JS: revisar si trae texto)"]}
    except Exception as e:  # noqa: BLE001
        errores.append(f"{url}: {type(e).__name__}: {e}")
    return {"ok": False, "errores": errores}


def main():
    fuentes = json.loads((BASE / "fuentes.json").read_text())
    pedir = set(sys.argv[1:])
    est_path = BASE / "estado-descarga.json"
    estado = json.loads(est_path.read_text()) if est_path.exists() else {}
    for f in fuentes:
        if pedir and f["slug"] not in pedir:
            continue
        r = bajar(f)
        r["descargado"] = time.strftime("%Y-%m-%d")
        estado[f["slug"]] = r
        print(f["slug"], "OK" if r["ok"] else "FALLA", r.get("idNorma"), r.get("fechaVersion"), r.get("bytes"))
        time.sleep(1.5)
    est_path.write_text(json.dumps(estado, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
