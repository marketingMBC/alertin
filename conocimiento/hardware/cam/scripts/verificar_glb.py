#!/usr/bin/env python3
"""Alertín Cam · revisa cada GLB de ../glb sin Blender: tamaño (< 8 MB), caja total en metros a partir de los
accesores POSITION y de las transformaciones de los nodos (escala/rotación nula = vértices ya en metros), eje Y
como alto (Y arriba), cantidad de mallas, triángulos y materiales PBR con color.
Uso: python3 verificar_glb.py ../glb"""
import json, struct, sys, os

def leer(ruta):
    with open(ruta, 'rb') as f:
        mag, ver, largo = struct.unpack('<III', f.read(12))
        assert mag == 0x46546C67, 'no es GLB'
        n, t = struct.unpack('<II', f.read(8))
        return json.loads(f.read(n))

def main(base):
    falla = 0
    print('| GLB | MB | Mallas | Triángulos | Materiales | Ancho X m | Alto Y m | Fondo Z m | Nodos con escala/rotación | Resultado |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for f in sorted(os.listdir(base)):
        if not f.endswith('.glb'): continue
        r = os.path.join(base, f); g = leer(r); mb = os.path.getsize(r) / 1e6
        mn = [1e9] * 3; mx = [-1e9] * 3; tri = 0
        for m in g['meshes']:
            for p in m['primitives']:
                a = g['accessors'][p['attributes']['POSITION']]
                for i in range(3): mn[i] = min(mn[i], a['min'][i]); mx[i] = max(mx[i], a['max'][i])
                tri += g['accessors'][p['indices']]['count'] // 3 if 'indices' in p else a['count'] // 3
        nodos_tr = sum(1 for n in g['nodes'] if 'scale' in n or 'rotation' in n or 'matrix' in n)
        mats = g.get('materials', [])
        con_color = sum(1 for m in mats if 'pbrMetallicRoughness' in m)
        dims = [mx[i] - mn[i] for i in range(3)]
        ok = mb < 8 and nodos_tr == 0 and con_color == len(mats) and max(dims) < 3
        falla += 0 if ok else 1
        print('| %s | %.2f | %d | %d | %d | %.3f | %.3f | %.3f | %d | %s |' % (f, mb, len(g['meshes']), tri, len(mats), dims[0], dims[1], dims[2], nodos_tr, 'OK' if ok else 'FALLA'))
    return 1 if falla else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'glb')))
