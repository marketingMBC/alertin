#!/usr/bin/env python3
"""Imprime la tabla de piezas del PLAN-IMPRESION.md desde piezas.json (correr después de verificar_stl.py)."""
import json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = json.load(open(os.path.join(BASE, 'piezas.json')))
PRIO = {'probeta': 0, 'walkie': 1, 'camara': 2, 'lentes': 3}
F.sort(key=lambda x: (PRIO[x['dispositivo']], x['pieza']))
print('| # | Dispositivo | Pieza (STL/3MF) | Material | Orientación en la cama | Relleno | Caja mm | g c/u | h c/u | Cant. + rep. | Total g | Total h |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
tg = th = 0; tgm = thm = 0
for i, x in enumerate(F, 1):
    n = x['cantidad'] + x['repuestos']
    if x['pieza'].startswith('lentes-tapa-clip'):
        n = 1  # se imprime solo la del grosor medido
    g = x['gramos'] * n; h = x['horas'] * n
    tg += g; th += h
    tgm += x['gramos'] * x['cantidad']; thm += x['horas'] * x['cantidad']
    print('| %d | %s | `%s` | %s | %s | %d %% | %s | %.0f | %.1f | %d + %d | %.0f | %.1f |' % (
        i, x['dispositivo'], x['pieza'], x['material'], x['orientacion'], round(x['relleno'] * 100),
        ' × '.join('%.0f' % v for v in x['caja_mm']), x['gramos'], x['horas'], x['cantidad'],
        (0 if x['pieza'].startswith('lentes-tapa-clip') else x['repuestos']), g, h))
print('\n**Total con repuestos: %.0f g · %.1f h** (impresora tipo Prusa MK3S/Ender 3). Sin repuestos: %.0f g · %.1f h. En Bambu P1S/X1 ≈ %.1f h.' % (tg, th, tgm, thm, th * 0.45))
