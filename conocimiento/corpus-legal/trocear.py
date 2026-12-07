#!/usr/bin/env python3
"""Parte cada XML de LeyChile en un registro por artículo: articulos/<slug>.jsonl.

Uso: python3 -I trocear.py
Campos: norma, articulo, texto, version (fechaVersion del artículo), url (navegar con idParte),
        idNorma, idParte, tipo, ruta (Libro > Título > Capítulo ...), derogado, transitorio,
        version_norma (fechaVersion de la norma completa), descargado.
Encabezados (Libro, Título, Capítulo, Párrafo) no se emiten: van en `ruta`.
"""
import json, re
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parent
NS = "{http://www.leychile.cl/esquemas}"
CONTENEDORES = {"Libro", "Título", "Capítulo", "Párrafo", "Parágrafo", "Doble Articulado"}
RX_ART = re.compile(r"^\s*\"?\s*(ART[IÍ]CULO|Art[ií]culo|Art\.)\s+([^.\-–:]{1,40}?)\s*[.\-–:]", re.M)


def limpio(t):
    t = (t or "").replace("\xa0", " ")
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()


def nombre(ef, texto):
    md = ef.find(f"{NS}Metadatos")
    if md is not None:
        np_ = md.find(f"{NS}NombreParte")
        if np_ is not None and np_.get("presente") == "si" and limpio(np_.text):
            return limpio(np_.text)
    m = RX_ART.search(texto[:300])
    return m.group(2).strip() if m else None


def titulo_cont(ef, texto):
    md = ef.find(f"{NS}Metadatos")
    if md is not None:
        tp = md.find(f"{NS}TituloParte")
        if tp is not None and tp.get("presente") == "si" and limpio(tp.text):
            return limpio(tp.text)
    return limpio(texto).split("\n")[0][:120] if limpio(texto) else ef.get("tipoParte")


def recorrer(nodo, ruta, ctx, out):
    efs = nodo.find(f"{NS}EstructurasFuncionales")
    if efs is None:
        return
    for ef in efs.findall(f"{NS}EstructuraFuncional"):
        tipo = ef.get("tipoParte")
        texto = limpio(ef.findtext(f"{NS}Texto"))
        if tipo in CONTENEDORES:
            nueva = ruta + ([titulo_cont(ef, texto)] if tipo != "Doble Articulado" else [])
            recorrer(ef, nueva, ctx, out)
            continue
        if texto:
            idp = ef.get("idParte")
            out.append({
                "norma": ctx["nombre"], "articulo": nombre(ef, texto), "texto": texto,
                "version": ef.get("fechaVersion"),
                "url": f"https://www.bcn.cl/leychile/navegar?idNorma={ctx['idNorma']}&idParte={idp}",
                "idNorma": ctx["idNorma"], "idParte": idp, "tipo": tipo, "ruta": " > ".join(ruta),
                "derogado": ef.get("derogado") == "derogado", "transitorio": ef.get("transitorio") == "transitorio",
                "version_norma": ctx["version_norma"], "descargado": ctx["descargado"],
            })
        recorrer(ef, ruta, ctx, out)  # artículos que contienen otros (OGUC: ARTICULO PRIMERO)


def main():
    fuentes = json.loads((BASE / "fuentes.json").read_text())
    estado = json.loads((BASE / "estado-descarga.json").read_text())
    resumen = {}
    for f in fuentes:
        x = BASE / "fuentes" / f"{f['slug']}.xml"
        if not x.exists():
            resumen[f["slug"]] = "sin XML"
            continue
        root = ET.parse(x).getroot()
        ctx = {"nombre": f["nombre"], "idNorma": root.get("normaId"),
               "version_norma": root.get("fechaVersion"), "descargado": estado.get(f["slug"], {}).get("descargado")}
        out = []
        recorrer(root, [], ctx, out)
        with open(BASE / "articulos" / f"{f['slug']}.jsonl", "w", encoding="utf-8") as fh:
            for r in out:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        sin = sum(1 for r in out if not r["articulo"])
        resumen[f["slug"]] = {"registros": len(out), "vigentes": sum(not r["derogado"] for r in out), "sin_numero": sin}
        print(f["slug"], resumen[f["slug"]])
    (BASE / "articulos" / "_resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
