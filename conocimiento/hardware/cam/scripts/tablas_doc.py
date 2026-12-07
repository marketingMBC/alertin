#!/usr/bin/env python3
"""Alertín Cam · inserta la tabla de verificación de mallas (verificar_stl.py) en DISENO-CAM.md y en cada LEEME-IMPRESION.md,
entre las marcas <!-- TABLA --> ... <!-- /TABLA -->. Uso: python3 tablas_doc.py"""
import os, re, io, contextlib, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import verificar_stl as vs
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    cod = vs.main(os.path.join(RAIZ, 'imprimir'))
tabla = buf.getvalue().strip()
def poner(ruta, txt):
    s = open(ruta).read()
    bloque = '<!-- TABLA -->\n' + txt + '\n<!-- /TABLA -->'
    s = re.sub(r'<!-- TABLA -->.*?<!-- /TABLA -->', bloque, s, flags=re.S) if '<!-- /TABLA -->' in s else s.replace('<!-- TABLA -->', bloque)
    open(ruta, 'w').write(s)
poner(os.path.join(RAIZ, 'DISENO-CAM.md'), tabla)
lineas = tabla.splitlines()
for var in ('cam-pluma', 'cam-pi', 'mini-grua'):
    filas = [l for l in lineas[2:] if l.startswith('| %s |' % var)]
    txt = '## Verificación de mallas (verificar_stl.py)\n\n' + '\n'.join(lineas[:2] + filas)
    poner(os.path.join(RAIZ, 'imprimir', var, 'LEEME-IMPRESION.md'), txt)
print(tabla.splitlines()[-1]); sys.exit(cod)
