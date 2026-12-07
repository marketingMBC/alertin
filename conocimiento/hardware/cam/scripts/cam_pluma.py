# Alertín Cam Pluma · carcasa que envuelve la cámara real y cuelga de una tuerca 1/4"-20 (carro de la mini-grúa o trípode).
# Variante «c920»: Logitech C920 / C920s / C920e (94 × 29 × 24 mm [V], con la pinza plegada: 43,3 mm de alto [V]).
# Variante «pi»:   Raspberry Pi Camera Module 2 / 3 (placa 25 × 24 mm [V], agujeros M2 a 21 × 12,5 mm [V snippet]).
# Regenerar:  Blender -b --factory-startup -P cam_pluma.py -- c920|pi [--sin-render] [--muestras=48]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cam_lib import *

def campo(pupila_y, y_fin, hfov, vfov, margen=4.0, r_pupila=2.0, minimo=(0, 0)):
    """Semiapertura necesaria en y_fin para no viñetear el campo (con margen angular)."""
    d = pupila_y - y_fin
    return (max(minimo[0], r_pupila + d * math.tan(math.radians(hfov / 2 + margen))),
            max(minimo[1], r_pupila + d * math.tan(math.radians(vfov / 2 + margen))))

# ================================================================= C920
C920 = dict(W=94.0, H=29.0, D=24.0, R=12.0,     # [V] 94 × 29 × 24 (soporte Logitech, C920 y C920e); radio [I]
            H_CON_PINZA=43.3,                    # [V] alto con la pinza plegada (ficha Logitech C920e)
            HFOV=70.42, VFOV=43.3, DFOV=78.0,    # [V] soporte Logitech
            LENTE_Z=14.5,                        # [I] centro del lente = centro del cuerpo
            PUPILA_Y=1.5)                        # [I] pupila 1,5 mm detrás de la cara del cuerpo
HOLG = 0.3

def params_c920():
    w = MEC['pared']
    y0 = -(w + 2.9); ys, y1 = 27.0, 32.0 + w
    yv = y0 - 14.0
    hx, hz = campo(C920['PUPILA_Y'], yv, C920['HFOV'], C920['VFOV'])
    N = 'cam-pluma'
    return dict(
        nombre=N, contorno=O(0, 9.35, 113.0, 52.3, 14.0), y0=y0, ys=ys, y1=y1, rf=5.0, ch=2.5,
        jefes=[(-51.0, 18.0), (51.0, 18.0), (-51.0, -4.0), (51.0, -4.0)],
        lente_xz=(0.0, C920['LENTE_Z']), anillo_r=16.0, anillo_pest=18.5, anillo_hueco=12.0,
        ap_base=(9.0, 9.0, 8.95), ap_fin=(round(hx, 2), round(hz, 2), 2.5), y_visera=yv, visera_fl=15.0,
        textos=[dict(txt='ALERTÍN', alto=4.2, x=-36.5, z=9.35, ancho=26)],
        topes_frente=lambda: [caja('_tope%d' % i, x0, x0 + 1.4, y0 + w - 0.2, 6.0, 4.0, 25.0, r=0.4)
                              for i, x0 in enumerate((C920['W'] / 2 + HOLG, -C920['W'] / 2 - HOLG - 1.4))],
        extra_frente_sumar=lambda: [caja('_amarra', 56.2, 61.0, ys - 9.0, ys - 0.3, 9.6, 21.0, r=1.0)],
        cortes_frente=lambda: [prisma_x('_cable', ys - 2.75, 7.0, 6.5, 4.6, 1.5, 50.0, 62.0),
                               caja('_tunel', 57.2, 59.2, ys - 7.0, ys - 3.0, 5.0, 26.0, r=0.3)],
        tuerca_xz=(0.0, 9.35), jefe_tuerca_r=9.0, jefe_tuerca_alto=6.8,
        postes_trasera=lambda: [cil('_poste%d' % i, x, C920['LENTE_Z'], 3.0, C920['D'] + 0.4, y1 - w + 0.2, k=32)
                                for i, x in enumerate((-25.0, 25.0))],
    ), N

def equipo_c920(K):
    M = K.M
    cu = prisma('Logitech C920 (94×29×24)', O(0, C920['LENTE_Z'], C920['W'], C920['H'], C920['R']), 0, C920['D'], k=16)
    K.eq(cu, M['c920'])
    K.eq(cil('Lente C920 [I]', 0, C920['LENTE_Z'], 7.0, -0.3, 0.05, k=48), M['vidrio'])
    K.eq(caja('Pinza plegada C920 [I]', -32, 32, 1.0, 18.0, -(C920['H_CON_PINZA'] - C920['H']), -0.05, r=2.0), M['c920'])
    return cu

# ================================================================= Raspberry Pi Camera
PICAM = dict(W=25.0, H=23.86, T=1.0,            # [V] placa 25 × 24 (documentación Raspberry Pi)
             MOD=8.5, ALTO_V2=9.0, ALTO_V3=11.5, # [V] 25 × 24 × 9 (v2) / 11,5 (v3); módulo 8,5 × 8,5 [I]
             AGUJ=((-10.5, 7.46), (10.5, 7.46), (-10.5, -5.04), (10.5, -5.04)),   # [V snippet] 21 × 12,5 mm, Ø 2,2
             TOP=9.46,                           # [I] borde superior a 9,46 mm sobre el centro del lente
             HFOV=66.0, VFOV=48.8,               # peor caso entre v2 (62,2 × 48,8) y v3 (66 × 41) [V]
             PUPILA_Y=1.0)

def params_pi():
    w = MEC['pared']
    y0 = -(w + 2.9); ys, y1 = 14.0, 22.0 + w
    yv = y0 - 8.0
    hx, hz = campo(PICAM['PUPILA_Y'], yv, PICAM['HFOV'], PICAM['VFOV'], r_pupila=1.5)
    yb = PICAM['ALTO_V3'] - PICAM['T']           # cara frontal de la placa (módulo v3 de 10,5 mm)
    N = 'cam-pi'
    return dict(
        nombre=N, contorno=O(0, 0, 44.4, 44.4, 10.0), y0=y0, ys=ys, y1=y1, rf=3.0, ch=2.0,
        jefes=[(-16.7, 8.0), (16.7, 8.0), (-16.7, -8.0), (16.7, -8.0)],
        lente_xz=(0.0, 0.0), anillo_r=12.5, anillo_pest=14.0, anillo_hueco=8.6,
        ap_base=(5.0, 5.0, 4.95), ap_fin=(round(hx, 2), round(hz, 2), 2.0), y_visera=yv, visera_fl=10.5,
        textos=[dict(txt='ALERTÍN', alto=3.4, x=0.0, z=-16.2, ancho=24, espaciado=1.15)],
        cortes_frente=lambda: [caja('_ffc', -9.0, 9.0, ys - 4.5, ys + 0.5, -23.0, -16.0, r=0.4)],
        tuerca_xz=(0.0, 0.0), jefe_tuerca_r=8.5, jefe_tuerca_alto=6.8,
        postes_trasera=lambda: [cil('_sep%d' % i, x, z, 2.75, yb + PICAM['T'] + 0.1, y1 - w + 0.2, k=32)
                                for i, (x, z) in enumerate(PICAM['AGUJ'])],
        cortes_trasera=lambda: [cil('_m2_%d' % i, x, z, M2_AUTORROSCANTE / 2, yb + PICAM['T'] - 1.0, yb + PICAM['T'] + 6.0, k=16)
                                for i, (x, z) in enumerate(PICAM['AGUJ'])],
    ), N

def equipo_pi(K):
    M = K.M
    yb = PICAM['ALTO_V3'] - PICAM['T']
    pl = caja('Raspberry Pi Camera v3 (placa 25×24)', -12.5, 12.5, yb, yb + PICAM['T'], PICAM['TOP'] - PICAM['H'], PICAM['TOP'], r=1.0)
    K.eq(pl, M['pcb'])
    K.eq(caja('Módulo óptico Pi Cam [I]', -4.25, 4.25, 0.3, yb + 0.02, -4.25, 4.25, r=0.5), M['negro'])
    K.eq(cil('Lente Pi Cam', 0, 0, 3.0, 0.0, 0.32, k=32), M['vidrio'])
    K.eq(caja('Cinta FFC 15 pines', -8.0, 8.0, yb + PICAM['T'] + 0.1, yb + PICAM['T'] + 0.3, -21.5, PICAM['TOP'] - PICAM['H'] - 0.05, r=0.05), M['kapton'])
    return pl

# ================================================================= construir (lo usa también mini_grua.py)
def construir(K, variante, exportar_piezas=True):
    P, N = params_c920() if variante == 'c920' else params_pi()
    car = carcasa_camara(P, K.M)
    objs = {}
    for obj, mat, rot, txt, capa in car['piezas']:
        if exportar_piezas: K.pieza(obj, mat, rot, txt, N, capa=capa)
        else:
            mover_a(obj, K.c_imp)
            if not obj.data.materials: asignar(obj, mat)
            else:
                for i, m in enumerate(obj.data.materials):
                    if m is None or m.name.startswith('_base'): obj.data.materials[i] = mat
        objs[obj.name.split('-')[-1]] = obj
    cuerpo = equipo_c920(K) if variante == 'c920' else equipo_pi(K)
    return P, N, objs, cuerpo

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    var = 'pi' if 'pi' in a else 'c920'
    sin_render = '--sin-render' in a
    mu = int(next((x.split('=')[1] for x in a if x.startswith('--muestras=')), 48))
    K = Kit('cam-pluma-c920' if var == 'c920' else 'cam-pluma-pi')
    P, N, objs, cuerpo = construir(K, var)
    K.verificar_y_exportar()
    fr, ta, an, vi = objs['frente'], objs['trasera'], objs['anillo'], objs['visera']
    if var == 'c920':
        hf, vf, py, lz = C920['HFOV'], C920['VFOV'], C920['PUPILA_Y'], C920['LENTE_Z']
        K.medir([('Cuerpo C920 ↔ frente (holgura mínima)', cuerpo.name, fr.name, '0,2-0,3'),
                 ('Cuerpo C920 ↔ postes de la tapa (espuma)', cuerpo.name, ta.name, '0,4'),
                 ('Cuerpo C920 ↔ pestaña de la visera (espuma)', cuerpo.name, vi.name, '0,5'),
                 ('Pestaña visera ↔ pestaña anillo (apoyo)', vi.name, an.name, '0 (contacto)')])
        perm = [(fr.name, ta.name), (fr.name, an.name), (an.name, vi.name), (cuerpo.name, 'Lente C920 [I]'),
                ('Lente C920 [I]', vi.name)]
    else:
        hf, vf, py, lz = PICAM['HFOV'], PICAM['VFOV'], PICAM['PUPILA_Y'], 0.0
        K.medir([('Placa Pi ↔ separadores (apoyo)', 'Raspberry Pi Camera v3 (placa 25×24)', ta.name, '0,1'),
                 ('Módulo óptico ↔ pestaña de la visera', 'Módulo óptico Pi Cam [I]', vi.name, '≥ 0,3'),
                 ('Placa Pi ↔ frente', 'Raspberry Pi Camera v3 (placa 25×24)', fr.name, '≥ 0,5'),
                 ('Pestaña visera ↔ pestaña anillo (apoyo)', vi.name, an.name, '0 (contacto)')])
        perm = [(fr.name, ta.name), (fr.name, an.name), (an.name, vi.name), ('Módulo óptico Pi Cam [I]', 'Lente Pi Cam'),
                ('Raspberry Pi Camera v3 (placa 25×24)', 'Módulo óptico Pi Cam [I]'),
                ('Raspberry Pi Camera v3 (placa 25×24)', 'Cinta FFC 15 pines')]
    K.colisiones(perm)
    rv = rayos_vineteo((0, py, lz), (0, -1, 0), (0, 0, 1), hf, vf, [fr, vi, an, ta])
    print('[viñeteo]', rv)
    K.extra['vineteo'] = rv
    K.informe(dict(parametros=dict(contorno_mm=[P['contorno']['W'], P['contorno']['H']], y0=P['y0'], y1=P['y1'],
                                   y_visera=P['y_visera'], apertura_base=P['ap_base'], apertura_fin=P['ap_fin'],
                                   largo_total_mm=round(P['y1'] - P['y_visera'], 1))))
    K.guardar()
    # explotada (copias desplazadas a lo largo del eje del lente)
    paso = 16.0 if var == 'c920' else 9.0
    desp = {p['obj'].name: (0, p['capa'] * paso, 0) for p in K.piezas}
    visibles = [p['obj'] for p in K.piezas] + [e['obj'] for e in K.equipo]
    pref = 'cam-pluma' if var == 'c920' else 'cam-pluma-pi'
    K.exportar_glb(visibles, os.path.join(RAIZ_CAM, 'glb', pref + '.glb'))
    K.exportar_glb(visibles, os.path.join(RAIZ_CAM, 'glb', pref + '-explotada.glb'), desplaz=desp)
    if not sin_render:
        K.render(visibles, os.path.join(RAIZ_CAM, 'renders', pref + '-hero.png'), (-0.55, -1.0, 0.45), lente=70, muestras=mu)
        for o in K.c_imp.objects:
            if o.name in desp: o.location = Vector(desp[o.name])
        K.render(visibles, os.path.join(RAIZ_CAM, 'renders', pref + '-explotada.png'), (-1.0, -0.55, 0.5), lente=50,
                 w=1900, h=1150, muestras=mu, dist_f=3.6)
        for o in K.c_imp.objects: o.location = Vector((0, 0, 0))
    print('[ok]', var)
