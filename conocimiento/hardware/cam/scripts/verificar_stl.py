#!/usr/bin/env python3
"""Alertín Cam (copia de WOKY) · verificación independiente de Blender de cada STL y 3MF de imprimir/.
Para cada pieza: suelda vértices (1e-4 mm), comprueba que cada arista la compartan exactamente 2 triángulos
con orientación opuesta (cerrada = watertight, manifold y normales coherentes), cuenta cuerpos sueltos y
calcula el volumen con signo (positivo = normales hacia afuera). Para el 3MF revisa unit="millimeter" y que
tenga la misma cantidad de triángulos que el STL.
Uso:  python3 verificar_stl.py ../imprimir     (sale con código 1 si alguna pieza falla)
Sin dependencias: corre con el python3 del sistema.
"""
import os, sys, struct, zipfile, re
from collections import defaultdict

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
    dirig = defaultdict(int); und = defaultdict(int)
    degen = 0
    for a, b, c in T:
        if a == b or b == c or a == c: degen += 1; continue
        for u, v in ((a, b), (b, c), (c, a)):
            dirig[(u, v)] += 1; und[(min(u, v), max(u, v))] += 1
    abiertas = sum(1 for e, n in und.items() if n == 1)
    no_manifold = sum(1 for e, n in und.items() if n > 2)
    mal_orientadas = sum(1 for (u, v), n in dirig.items() if n > 1 or dirig.get((v, u), 0) != 1)
    # cuerpos (componentes conectadas por aristas)
    padre = list(range(len(V)))
    def raiz(x):
        while padre[x] != x: padre[x] = padre[padre[x]]; x = padre[x]
        return x
    for a, b, c in T:
        for u, v in ((a, b), (b, c)):
            ru, rv = raiz(u), raiz(v)
            if ru != rv: padre[ru] = rv
    usados = {v for t in T for v in t}
    cuerpos = len({raiz(v) for v in usados})
    vol = 0.0
    for a, b, c in T:
        (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = V[a], V[b], V[c]
        vol += (x1 * (y2 * z3 - y3 * z2) - x2 * (y1 * z3 - y3 * z1) + x3 * (y1 * z2 - y2 * z1)) / 6.0
    xs = [p[0] for p in V]; ys = [p[1] for p in V]; zs = [p[2] for p in V]
    dims = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
    return dict(tri=len(T), abiertas=abiertas, no_manifold=no_manifold, mal_orientadas=mal_orientadas,
                degeneradas=degen, cuerpos=cuerpos, vol=vol, dims=dims, zmin=min(zs))

def revisar_3mf(ruta):
    with zipfile.ZipFile(ruta) as z:
        x = z.read('3D/3dmodel.model').decode('utf-8')
    unidad = re.search(r'unit="([a-z]+)"', x).group(1)
    return unidad, x.count('<triangle '), x.count('<vertex ')

def main(base):
    fallas = 0; filas = []
    for var in sorted(os.listdir(base)):
        d = os.path.join(base, var)
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            if not f.endswith('.stl'): continue
            r = analizar(leer_stl(os.path.join(d, f)))
            u, nt, nv = revisar_3mf(os.path.join(d, f[:-4] + '.3mf'))
            ok = (r['abiertas'] == 0 and r['no_manifold'] == 0 and r['mal_orientadas'] == 0 and r['vol'] > 0
                  and r['cuerpos'] == 1 and u == 'millimeter' and nt == r['tri'] and abs(r['zmin']) < 1e-3)
            fallas += 0 if ok else 1
            filas.append((var, f[:-4], r, u, ok))
    print('| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for var, p, r, u, ok in filas:
        print('| %s | %s | %d | %d | %d | %d | %d | %.1f | %.1f × %.1f × %.1f | %s | %s |' % (
            var, p, r['tri'], r['abiertas'], r['no_manifold'], r['mal_orientadas'], r['cuerpos'], r['vol'] / 1000,
            r['dims'][0], r['dims'][1], r['dims'][2], u, 'OK' if ok else 'FALLA'))
    print('\n%d piezas, %d con falla' % (len(filas), fallas))
    return 1 if fallas else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'imprimir')))
