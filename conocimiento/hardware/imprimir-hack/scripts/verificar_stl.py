#!/usr/bin/env python3
"""Alertín · verificación independiente de Blender de cada STL y 3MF, y estimación de gramos y horas.

Por pieza: suelda vértices (1e-4 mm), exige que cada arista la compartan exactamente 2 triángulos con orientación
opuesta (cerrada, manifold, normales coherentes), 1 cuerpo, volumen con signo > 0 (normales hacia afuera), apoyada
en z = 0 y dentro de la cama de specs.json (con 10 mm de margen). En el 3MF revisa unit="millimeter" y la misma
cantidad de triángulos que el STL.

Estimación [I] (no reemplaza al laminador del lab): cáscara = área × 0,9 mm (2 perímetros de 0,45 y 4 capas
de 0,2) + interior × relleno; gramos = volumen extruido × densidad (PLA 1,24 · PETG 1,27); horas a 3 mm³/s
efectivos (impresora de lab tipo Prusa MK3S / Ender 3, capa 0,2) + 4 min por pieza; en Bambu P1S/X1 ≈ × 0,45.

Uso:  python3 verificar_stl.py            (sale con código 1 si alguna pieza falla; escribe piezas.json)
Sin dependencias: python3 del sistema.
"""
import os, sys, struct, zipfile, re, json
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISPOSITIVOS = ['probeta', 'walkie', 'camara', 'lentes']
DENS = {'PLA': 1.24, 'PETG': 1.27, 'PETG translúcido': 1.27, 'TPU': 1.21}
Q = 3.0              # mm³/s efectivos
CASCARA = 0.9        # mm

def leer_stl(ruta):
    with open(ruta, 'rb') as f:
        f.read(80); n = struct.unpack('<I', f.read(4))[0]
        tris = []
        for _ in range(n):
            d = struct.unpack('<12fH', f.read(50))
            tris.append((d[3:6], d[6:9], d[9:12]))
    return tris

def analizar(tris, tol=1e-4):
    idx = {}; V = []
    def key(p):
        k = tuple(round(c / tol) for c in p)
        if k not in idx: idx[k] = len(V); V.append(p)
        return idx[k]
    T = [tuple(key(p) for p in t) for t in tris]
    dirig = defaultdict(int); und = defaultdict(int); degen = 0
    for a, b, c in T:
        if a == b or b == c or a == c: degen += 1; continue
        for u, v in ((a, b), (b, c), (c, a)):
            dirig[(u, v)] += 1; und[(min(u, v), max(u, v))] += 1
    abiertas = sum(1 for n in und.values() if n == 1)
    no_manifold = sum(1 for n in und.values() if n > 2)
    mal = sum(1 for (u, v), n in dirig.items() if n > 1 or dirig.get((v, u), 0) != 1)
    padre = list(range(len(V)))
    def raiz(x):
        while padre[x] != x: padre[x] = padre[padre[x]]; x = padre[x]
        return x
    for a, b, c in T:
        for u, v in ((a, b), (b, c)):
            ru, rv = raiz(u), raiz(v)
            if ru != rv: padre[ru] = rv
    cuerpos = len({raiz(v) for t in T for v in t})
    vol = 0.0; area = 0.0
    for a, b, c in T:
        (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = V[a], V[b], V[c]
        vol += (x1 * (y2 * z3 - y3 * z2) - x2 * (y1 * z3 - y3 * z1) + x3 * (y1 * z2 - y2 * z1)) / 6.0
        ux, uy, uz = x2 - x1, y2 - y1, z2 - z1; vx, vy, vz = x3 - x1, y3 - y1, z3 - z1
        cx, cy, cz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        area += 0.5 * (cx * cx + cy * cy + cz * cz) ** 0.5
    xs = [p[0] for p in V]; ys = [p[1] for p in V]; zs = [p[2] for p in V]
    return dict(tri=len(T), abiertas=abiertas, no_manifold=no_manifold, mal_orientadas=mal, degeneradas=degen,
                cuerpos=cuerpos, vol=vol, area=area, dims=(max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)), zmin=min(zs))

def revisar_3mf(ruta):
    with zipfile.ZipFile(ruta) as z:
        x = z.read('3D/3dmodel.model').decode('utf-8')
    return re.search(r'unit="([a-z]+)"', x).group(1), x.count('<triangle ')

def main():
    fallas = 0; filas = []
    for dev in DISPOSITIVOS:
        d = os.path.join(BASE, dev)
        if not os.path.isdir(os.path.join(d, 'stl')): continue
        specs = json.load(open(os.path.join(d, 'specs.json')))
        cama = specs.get('impresora', {}).get('cama_mm', [220, 220, 250])
        med = json.load(open(os.path.join(d, 'medidas.json')))
        meta = {m['pieza']: m for m in med['mallas']}
        for f in sorted(os.listdir(os.path.join(d, 'stl'))):
            if not f.endswith('.stl'): continue
            nom = f[:-4]
            r = analizar(leer_stl(os.path.join(d, 'stl', f)))
            u, nt = revisar_3mf(os.path.join(d, '3mf', nom + '.3mf'))
            cabe = r['dims'][0] <= cama[0] - 10 and r['dims'][1] <= cama[1] - 10 and r['dims'][2] <= cama[2]
            ok = (r['abiertas'] == 0 and r['no_manifold'] == 0 and r['mal_orientadas'] == 0 and r['vol'] > 0
                  and r['cuerpos'] == 1 and u == 'millimeter' and nt == r['tri'] and abs(r['zmin']) < 1e-3 and cabe)
            fallas += 0 if ok else 1
            m = meta.get(nom, {})
            mat = m.get('material', 'PETG'); rel = m.get('relleno', 0.2)
            cas = min(r['vol'], r['area'] * CASCARA)
            ext = cas + max(r['vol'] - cas, 0) * rel
            g = ext / 1000 * DENS.get(mat, 1.25)
            h = (ext / Q + 240) / 3600
            filas.append(dict(dispositivo=dev, pieza=nom, ok=ok, tri=r['tri'], abiertas=r['abiertas'], no_manifold=r['no_manifold'],
                              mal_orientadas=r['mal_orientadas'], cuerpos=r['cuerpos'], vol_cm3=round(r['vol'] / 1000, 2),
                              caja_mm=[round(x, 1) for x in r['dims']], cabe_en_cama=cabe, unidad_3mf=u,
                              material=mat, relleno=rel, gramos=round(g, 1), horas=round(h, 2),
                              cantidad=m.get('cantidad', 1), repuestos=m.get('repuestos', 0), orientacion=m.get('orientacion', ''),
                              nota=m.get('nota', '')))
    print('| Dispositivo | Pieza | Triángulos | Abiertas | No manifold | Mal orientadas | Cuerpos | Vol. cm³ | Caja de impresión mm | Cabe | 3MF | g | h | Resultado |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for x in filas:
        print('| %s | %s | %d | %d | %d | %d | %d | %.1f | %.1f × %.1f × %.1f | %s | %s | %.0f | %.1f | %s |' % (
            x['dispositivo'], x['pieza'], x['tri'], x['abiertas'], x['no_manifold'], x['mal_orientadas'], x['cuerpos'], x['vol_cm3'],
            *x['caja_mm'], 'sí' if x['cabe_en_cama'] else 'NO', x['unidad_3mf'], x['gramos'], x['horas'], 'OK' if x['ok'] else 'FALLA'))
    print('\n%d piezas, %d con falla' % (len(filas), fallas))
    json.dump(filas, open(os.path.join(BASE, 'piezas.json'), 'w'), ensure_ascii=False, indent=1)
    return 1 if fallas else 0

if __name__ == '__main__':
    sys.exit(main())
