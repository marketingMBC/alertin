# Alertín · mini-grúa torre para la maqueta de losa (demo «un avance, tres ojos», Hack CChC 18-20 dic 2026).
# Mástil y pluma HÍBRIDOS: núcleo de tubo cuadrado de aluminio 20 × 20 × 1,5 mm (comprado) + revestimiento de celosía
# impreso en tramos que se encastran (sin soportes, cama ≤ 220 × 220). Base con lastre, contrapeso, carro deslizable
# que cuelga la Alertín Cam Pluma (C920) con la lente a ≈ 1,05 m sobre la losa.
# Regenerar:  Blender -b --factory-startup -P mini_grua.py [-- --sin-render] [--muestras=48]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cam_lib import *
import cam_pluma as CP
from woky_lib import _obj_de

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SIN_RENDER = '--sin-render' in A
MU = int(next((x.split('=')[1] for x in A if x.startswith('--muestras=')), 48))

# ---------------------------------------------------------------- parámetros (mm)
NUC, NUC_E, NUC_H = 20.0, 1.5, 20.5        # tubo de aluminio 20×20×1,5 [I disponibilidad] · agujero con 0,25 por lado
B, BH, BR = 210.0, 40.0, 14.0              # base: cabe en cama 220×220
S, HT, N_TRAMOS = 64.0, 179.0, 6           # tramo de mástil: sección 64×64, alto 179
WT, CH = 2.0, 7.0                          # pared de celosía y cordón
LS, N_PLUMA, LC = 170.0, 3, 150.0          # tramos de pluma (×3) y contrapluma (×1)
TRI = ((-32.0, 0.0), (32.0, 0.0), (0.0, 60.0))   # sección de la pluma (base en el riel)
RIEL = 36.0                                # ala del riel hasta ±36, 2,5 de espesor
Z_LOSA = 47.0                              # tope de la losa de la maqueta sobre la mesa [I]: base MDF 30 + losa 20 - 3
Z_CAB = BH + N_TRAMOS * HT                 # 1114
TUBO_ZL = 54.2                             # centro del tubo de la pluma en la cabeza
TUBO_Z = Z_CAB + TUBO_ZL                   # 1168,2
R_IN = 19.2                                # radio inscrito de la sección: el tubo va en el incentro
RIEL_Z = TUBO_Z - R_IN                     # 1149
X_CARRO = 410.0                            # sobre el centro de la losa de 600 × 600 [I]
X_PUNTA = 32.0 + N_PLUMA * LS              # 542
NUC_LARGO = Z_CAB + 40.0                   # 1154: apoya en el fondo de la base; 1 mm de aire bajo el techo del encaje
TUBO_X0, TUBO_X1 = -238.0, X_PUNTA         # tubo de la pluma 780 mm
TUERCA_SEG = 6.0                           # contratuerca de mariposa 1/4" entre carro y cámara
P920, _ = CP.params_c920()

K = Kit('mini-grua'); M = K.M
CARP = 'mini-grua'

def cortar_paredes(obj, paredes, z0, z1, barra=3.5):
    cort = []
    for i, (P0, P1, Nn, m0, m1) in enumerate(paredes):
        P0, P1, Nn = Vector((P0[0], P0[1], 0)), Vector((P1[0], P1[1], 0)), Vector((Nn[0], Nn[1], 0)).normalized()
        U = Vector((0, 0, 1)).cross(Nn).normalized()
        va, vb = 0.0, (P1 - P0).dot(U)
        lo, hi = min(va, vb) + m0, max(va, vb) - m1
        polis = rombos_pared(lo, hi, z0, z1, barra)
        cort += cortadores_pared('_v%d' % i, polis, P0, U, (0, 0, 1), Nn, -(WT + 0.6), 0.6)
    restar(obj, *cort)
    return len(cort)

# ================================================================= tramo de mástil
def tramo_mastil(nom):
    t = caja_z(nom, -S / 2, S / 2, -S / 2, S / 2, 0, HT)
    a, c = S / 2 - WT, S / 2 - CH
    cruz = [(-c, -a), (c, -a), (c, -c), (a, -c), (a, c), (c, c), (c, a), (-c, a), (-c, c), (-a, c), (-a, -c), (-c, -c)]
    restar(t, poli_prisma('_int', cruz, 3.0, HT - 3.0))
    sumar(t, caja_z('_vaina', -12.25, 12.25, -12.25, 12.25, 2.9, HT - 2.9))
    canal, canal_cut = canal_cable('_canal', -34.0, -34.0, 225, 0.6, HT - 0.6)
    pc = S / 2 - CH / 2
    sumar(t, canal, *[cil_z('_pin%d' % i, x, y, 2.5, HT - 0.1, HT + 5.0, k=32) for i, (x, y) in enumerate(((pc, pc), (-pc, pc), (pc, -pc), (-pc, -pc)))])
    restar(t, caja_z('_nuc', -NUC_H / 2, NUC_H / 2, -NUC_H / 2, NUC_H / 2, -1, HT + 6), canal_cut,
           *[cil_z('_hpin%d' % i, x, y, 2.8, -1, 6.0, k=32) for i, (x, y) in enumerate(((pc, pc), (-pc, pc), (pc, -pc), (-pc, -pc)))])
    h = S / 2
    paredes = [((h, -h), (h, h), (1, 0), CH + 1.5, CH + 1.5), ((-h, h), (-h, -h), (-1, 0), CH + 1.5, CH + 1.5),
               ((h, h), (-h, h), (0, 1), CH + 1.5, CH + 1.5), ((-h, -h), (h, -h), (0, -1), CH + 1.5, CH + 1.5)]
    n = cortar_paredes(t, paredes, 3.5, HT - 3.5)
    return t, n

# ================================================================= tramo de pluma (sección triangular con rieles)
def seccion_pluma():
    (ax, ay), (bx, by), (cx, cy) = TRI
    xs = bx - 2.5 * (bx - cx) / (cy - by)
    return [(-RIEL, 0.0), (RIEL, 0.0), (RIEL, 2.5), (xs, 2.5), (cx, cy), (-xs, 2.5), (-RIEL, 2.5)]

def tramo_pluma(nom, L):
    t = poli_prisma(nom, seccion_pluma(), 0, L)
    I = Vector((0, R_IN)); s = (R_IN - WT) / R_IN
    inner = [tuple(I + (Vector(v) - I) * s) for v in TRI]
    restar(t, poli_prisma('_int', inner, 3.0, L - 3.0))
    sumar(t, caja_z('_vaina', -12.25, 12.25, R_IN - 12.25, R_IN + 12.25, 2.9, L - 2.9))
    canal, canal_cut = canal_cable('_canal', 0.0, 63.0, 90, 0.6, L - 0.6)
    sumar(t, canal)
    restar(t, caja_z('_tubo', -NUC_H / 2, NUC_H / 2, R_IN - NUC_H / 2, R_IN + NUC_H / 2, -1, L + 1), canal_cut)
    (ax, ay), (bx, by), (cx, cy) = TRI
    ln = math.hypot(cx - ax, cy - ay)
    paredes = [((ax, ay), (cx, cy), (-(cy - ay) / ln, (cx - ax) / ln), 9.0, 9.0),
               ((bx, by), (cx, cy), ((cy - by) / ln, (bx - cx) / ln), 9.0, 9.0),
               ((-24.0, 0.0), (24.0, 0.0), (0, -1), 0.0, 0.0)]
    n = cortar_paredes(t, paredes, 3.5, L - 3.5)
    return t, n

# ================================================================= base con lastre y fondo
def base():
    b = prisma_z('mg-base', 0, 0, B, B, BR, 0, BH)
    restar(b, prisma_z('_cav', 0, 0, B - 6, B - 6, BR - 3, -1, BH - 4.0))
    cols = [caja_z('_col', -14.25, 14.25, -14.25, 14.25, 0, BH - 3.9)]
    for i, (x0, x1, y0, y1) in enumerate(((14.0, B / 2 - 2.5, -1.5, 1.5), (-(B / 2 - 2.5), -14.0, -1.5, 1.5),
                                          (-1.5, 1.5, 14.0, B / 2 - 2.5), (-1.5, 1.5, -(B / 2 - 2.5), -14.0))):
        cols.append(caja_z('_cost%d' % i, x0, x1, y0, y1, 0.5, BH - 3.9))
    BOS = [(x, y) for x in (-93.0, 93.0) for y in (-93.0, 93.0)]
    cols += [cil_z('_bos%d' % i, x, y, 5.0, 0.4, BH - 3.9, k=40) for i, (x, y) in enumerate(BOS)]
    sumar(b, *cols)
    t = texto_malla('_marca', 'ALERTÍN', 9.6, 0.0, -70.0, -(BH + 1.0), -(BH - 0.6))
    girar(t, 'X', -90)
    restar(b, caja_z('_nuc', -NUC_H / 2, NUC_H / 2, -NUC_H / 2, NUC_H / 2, -1, BH + 1), t,
           *[cil_z('_ins%d' % i, x, y, M3_INSERTO_D / 2, -1, M3_INSERTO_PROF, k=24) for i, (x, y) in enumerate(BOS)])
    f = prisma_z('mg-base-fondo', 0, 0, B, B, BR, 0, 3.0)
    restar(f, *[cil_z('_p%d' % i, x, y, M3_PASO / 2, -1, 4, k=24) for i, (x, y) in enumerate(BOS)],
           *[cil_z('_c%d' % i, x, y, 3.25, -1, 1.8, k=32) for i, (x, y) in enumerate(BOS)])
    return b, f, BOS

# ================================================================= cabeza (une mástil y pluma) con cúspide
def tronco_z(nom, a0, a1, z0, z1):
    v = [(-a0, -a0, z0), (a0, -a0, z0), (a0, a0, z0), (-a0, a0, z0), (-a1, -a1, z1), (a1, -a1, z1), (a1, a1, z1), (-a1, a1, z1)]
    f = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return _obj_de(nom, v, f)

def cabeza():
    c = caja_z('mg-cabeza', -S / 2, S / 2, -S / 2, S / 2, 0, 80.0)
    canal, canal_cut = canal_cable('_canal', -34.0, -34.0, 225, 0.6, 79.4)
    sumar(c, tronco_z('_cusp', 20.0, 7.0, 79.9, 165.0), canal)
    yz = [(-NUC_H / 2, TUBO_ZL - NUC_H / 2), (NUC_H / 2, TUBO_ZL - NUC_H / 2), (NUC_H / 2, TUBO_ZL + NUC_H / 2),
          (0.0, TUBO_ZL + NUC_H), (-NUC_H / 2, TUBO_ZL + NUC_H / 2)]          # techo a dos aguas: sin puente sobre el tubo
    tubo = poli_prisma('_tubo', yz, -S / 2 - 1, S / 2 + 1, matriz_ejes((0, 1, 0), (0, 0, 1), (1, 0, 0)))
    pc = S / 2 - CH / 2
    restar(c, tubo, canal_cut, caja_z('_nuc', -NUC_H / 2, NUC_H / 2, -NUC_H / 2, NUC_H / 2, -1, 41.0),
           *[cil_z('_hpin%d' % i, x, y, 2.8, -1, 6.0, k=32) for i, (x, y) in enumerate(((pc, pc), (-pc, pc), (pc, -pc), (-pc, -pc)))],
           cil_eje('_ins_tubo', (0, -S / 2 - 1, TUBO_ZL), (0, -NUC_H / 2 + 0.5, TUBO_ZL), M3_INSERTO_D / 2, k=24),
           cil_eje('_ins_nuc', (0, -S / 2 - 1, 22.0), (0, -NUC_H / 2 + 0.5, 22.0), M3_INSERTO_D / 2, k=24),
           cil_eje('_tirante', (0, -12, 150.0), (0, 12, 150.0), 1.6, k=16))
    return c

# ================================================================= contrapeso, tapa, punta y carro
def contrapeso():
    zc, hz = -35.0, 102.0
    c = prisma_x('mg-contrapeso', 0.0, zc, 64.0, hz, 6.0, 0.0, 60.0)
    BOS = [(25.0, -79.0), (-25.0, -79.0)]
    sumar(c, *[cil_eje('_bos%d' % i, (2.9, y, z), (59.6, y, z), 4.5, k=32) for i, (y, z) in enumerate(BOS)])
    t1 = texto_malla('_t1', 'ALERTÍN', 7.2, 30.0, zc, -33.0, -31.4)
    t2 = texto_malla('_t2', 'ALERTÍN', 7.2, 30.0, zc, -33.0, -31.4); girar(t2, 'Z', 180, (30.0, 0, 0))
    INS = BOS + [(0.0, 13.0)]
    restar(c, caja('_tubo', -1.0, 57.5, -NUC_H / 2, NUC_H / 2, -NUC_H / 2, NUC_H / 2, r=0.05),
           caja('_cav', 3.0, 61.0, -29.0, 29.0, -83.0, -14.0, r=2.0), t1, t2,
           *[cil_eje('_ins%d' % i, (60 - M3_INSERTO_PROF, y, z), (61, y, z), M3_INSERTO_D / 2, k=24) for i, (y, z) in enumerate(INS)],
           cil_eje('_apriete', (30.0, 0, 17.0), (30.0, 0, NUC_H / 2 - 0.5), M3_INSERTO_D / 2, k=24))
    tp = prisma_x('mg-contrapeso-tapa', 0.0, zc, 64.0, hz, 6.0, 0.0, 3.0)
    restar(tp, *[cil_eje('_p%d' % i, (-1, y, z), (4, y, z), M3_PASO / 2, k=24) for i, (y, z) in enumerate(INS)],
           *[cil_eje('_c%d' % i, (1.6, y, z), (4, y, z), 3.25, k=32) for i, (y, z) in enumerate(INS)])
    return c, tp

def punta():
    p = poli_prisma('mg-punta', [(-39.0, -9.0), (39.0, -9.0), (39.0, 4.0), (0.0, 66.0), (-39.0, 4.0)], 0, 4.0)
    sumar(p, caja_z('_tapon', -8.25, 8.25, R_IN - 8.25, R_IN + 8.25, 3.9, 19.0))
    return p

def carro():
    pr = [(-40, -8), (40, -8), (40, 5.6), (32.6, 5.6), (32.6, 2.8), (36.4, 2.8), (36.4, -0.4), (-36.4, -0.4),
          (-36.4, 2.8), (-32.6, 2.8), (-32.6, 5.6), (-40, 5.6)]
    c = poli_prisma('mg-carro', [(float(x), float(y)) for x, y in pr], 0, 50.0)
    canal, canal_cut = canal_cable('_canal', -43.0, -2.0, 180, 0.5, 49.5)
    sumar(c, canal)
    hx = hex_z('_cabeza14', 0, 0, TUERCA_14_AF + 0.3, -0.5, 4.7, rot=90)        # cabeza hexagonal 1/4" (7/16") embutida
    hx.data.transform(matriz_ejes((1, 0, 0), (0, 0, 1), (0, -1, 0), (0, 0, 25.0)))
    restar(c, canal_cut, hx, cil_eje('_paso14', (0, -9, 25.0), (0, 0.5, 25.0), PASO_14 / 2, k=40),
           cil_eje('_bloqueo', (33.0, -9, 25.0), (33.0, 0.5, 25.0), M3_INSERTO_D / 2, k=24))
    return c

# ================================================================= construir y exportar piezas (orientación de impresión)
print('[paso] base'); b, f, BOS = base()
K.pieza(b, M['arena'], (180, 0, 0), 'PETG o ASA arena · cara superior (con ALERTÍN) sobre la cama', CARP)
K.pieza(f, M['negro'], (0, 0, 0), 'PETG negro · plano', CARP)
print('[paso] tramo'); tm, nt = tramo_mastil('mg-mastil-tramo')
K.pieza(tm, M['naranja_pastel'], (0, 0, 0), 'PETG naranja pastel · de pie (como va en la torre), sin soportes', CARP, copias=N_TRAMOS)
print('[paso] cabeza'); cb = cabeza()
K.pieza(cb, M['naranja_pastel'], (0, 0, 0), 'PETG naranja pastel · de pie, sin soportes (agujero del tubo con techo a dos aguas)', CARP)
print('[paso] pluma'); tp_, npl = tramo_pluma('mg-pluma-tramo', LS)
K.pieza(tp_, M['naranja_pastel'], (0, 0, 0), 'PETG naranja pastel · de pie (eje de la pluma vertical), sin soportes', CARP, copias=N_PLUMA)
tc_, _ = tramo_pluma('mg-contrapluma-tramo', LC)
K.pieza(tc_, M['naranja_pastel'], (0, 0, 0), 'PETG naranja pastel · de pie, sin soportes', CARP)
print('[paso] contrapeso'); cp, cpt = contrapeso()
K.pieza(cp, M['arena'], (0, -90, 0), 'PETG arena · cara interior sobre la cama, boca del lastre hacia arriba', CARP)
K.pieza(cpt, M['negro'], (0, -90, 0), 'PETG negro · plano', CARP)
pu = punta()
K.pieza(pu, M['negro'], (0, 0, 0), 'PETG negro · placa sobre la cama, tapón hacia arriba', CARP)
ca = carro()
K.pieza(ca, M['negro'], (0, 0, 0), 'PETG negro · perfil sobre la cama (los labios del riel salen sin soportes)', CARP)
K.verificar_y_exportar()

# ================================================================= montaje
def pon(o, Mx): o.matrix_world = Mx; return o
pon(f, Matrix.Translation((0, 0, -3.0)))
tramos = [tm]
for i in range(1, N_TRAMOS):
    c = tm.copy(); c.name = 'mg-mastil-tramo.%d' % (i + 1); K.c_imp.objects.link(c); tramos.append(c)
for i, t in enumerate(tramos): pon(t, Matrix.Translation((0, 0, BH + i * HT)))
pon(cb, Matrix.Translation((0, 0, Z_CAB)))
plumas = [tp_]
for i in range(1, N_PLUMA):
    c = tp_.copy(); c.name = 'mg-pluma-tramo.%d' % (i + 1); K.c_imp.objects.link(c); plumas.append(c)
for i, t in enumerate(plumas): pon(t, matriz_ejes((0, 1, 0), (0, 0, 1), (1, 0, 0), (32.0 + i * LS, 0, RIEL_Z)))
pon(tc_, matriz_ejes((0, -1, 0), (0, 0, 1), (-1, 0, 0), (-32.0, 0, RIEL_Z)))
pon(pu, matriz_ejes((0, -1, 0), (0, 0, 1), (-1, 0, 0), (X_PUNTA + 4.0, 0, RIEL_Z)))
pon(ca, matriz_ejes((0, 1, 0), (0, 0, 1), (1, 0, 0), (X_CARRO - 25.0, 0, RIEL_Z)))
pon(cp, matriz_ejes((-1, 0, 0), (0, -1, 0), (0, 0, 1), (-32.0 - LC, 0, TUBO_Z)))
pon(cpt, matriz_ejes((-1, 0, 0), (0, -1, 0), (0, 0, 1), (-32.0 - LC - 60.0, 0, TUBO_Z)))

# aluminio (comprado)
def tubo_cuadrado(nom, eje, a, b, cen):
    if eje == 'z':
        t = caja_z(nom, cen[0] - NUC / 2, cen[0] + NUC / 2, cen[1] - NUC / 2, cen[1] + NUC / 2, a, b)
        restar(t, caja_z('_i', cen[0] - NUC / 2 + NUC_E, cen[0] + NUC / 2 - NUC_E, cen[1] - NUC / 2 + NUC_E, cen[1] + NUC / 2 - NUC_E, a - 1, b + 1))
    else:
        t = caja(nom, a, b, cen[0] - NUC / 2, cen[0] + NUC / 2, cen[1] - NUC / 2, cen[1] + NUC / 2, r=0.6)
        restar(t, caja('_i', a - 1, b + 1, cen[0] - NUC / 2 + NUC_E, cen[0] + NUC / 2 - NUC_E, cen[1] - NUC / 2 + NUC_E, cen[1] + NUC / 2 - NUC_E, r=0.3))
    return t
nucleo = K.eq(tubo_cuadrado('Núcleo mástil · tubo Al 20×20×1,5 × %d' % NUC_LARGO, 'z', 0.0, NUC_LARGO, (0, 0)), M['aluminio'])
tubo = K.eq(tubo_cuadrado('Pluma · tubo Al 20×20×1,5 × %d' % (TUBO_X1 - TUBO_X0), 'x', TUBO_X0, TUBO_X1, (0, TUBO_Z)), M['aluminio'])

# cámara C920 colgada del carro (perno 1/4" embutido en el carro + mariposa)
print('[paso] cámara')
_, _, cam_objs, cam_cuerpo = CP.construir(K, 'c920', exportar_piezas=False)
y1c, zc_t = P920['y1'], P920['tuerca_xz'][1]
Mcam = (Matrix.Translation((X_CARRO, 0, RIEL_Z - 8.0 - TUERCA_SEG)) @ Matrix.Rotation(math.radians(90), 4, 'Z')
        @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation((0, -y1c, -zc_t)))
cam_list = list(cam_objs.values()) + [e['obj'] for e in K.equipo if e['obj'] not in (nucleo, tubo)]
for o in cam_list: o.matrix_world = Mcam
perno = K.eq(cil_z('Perno 1/4"-20 × 3/4" (cabeza hex.)', X_CARRO, 0, 3.15, RIEL_Z - 8.0 - TUERCA_SEG - 2.2 - 0.99 - 5.5, RIEL_Z - 4.7, k=24), M['metal'])
mari = K.eq(cil_z('Mariposa 1/4"-20 (contratuerca)', X_CARRO, 0, 7.5, RIEL_Z - 8.0 - TUERCA_SEG, RIEL_Z - 8.05, k=6), M['metal'])

# maqueta de losa (referencia, no se imprime)
mq = []
mq.append(caja_z('Maqueta · base MDF 600×600×30 [I]', X_CARRO - 300, X_CARRO + 300, -300, 300, -3.0, 27.0))
mq.append(caja_z('Maqueta · losa (hormigón)', X_CARRO - 280, X_CARRO + 280, -280, 280, 27.0, Z_LOSA))
mq.append(caja_z('Maqueta · paño con moldaje', X_CARRO - 270, X_CARRO - 90, -270, 270, Z_LOSA - 0.05, Z_LOSA + 1.2))
fe = [caja_z('_fx%d' % i, X_CARRO - 80, X_CARRO + 90, -270 + i * 30, -267 + i * 30, Z_LOSA, Z_LOSA + 3.5) for i in range(19)]
fe += [caja_z('_fy%d' % i, X_CARRO - 80 + i * 28.3, X_CARRO - 77 + i * 28.3, -270, 270, Z_LOSA + 3.0, Z_LOSA + 6.0) for i in range(7)]
mq.append(unir_objetos(fe, 'Maqueta · paño con fierro'))
for o, m in zip(mq, (M['mdf'], M['losa'], M['moldaje'], M['fierro'])):
    mover_a(o, K.c_ren if False else K.c_eq); asignar(o, m)
maqueta = mq

# ================================================================= verificaciones del montaje
K.medir([('Carro ↔ tramo de pluma (deslizamiento)', ca.name, plumas[2].name, '0,3-0,4'),
         ('Tubo de la pluma ↔ vaina del tramo', tubo.name, tp_.name, '0,25'),
         ('Núcleo ↔ vaina del tramo de mástil', nucleo.name, tm.name, '0,25'),
         ('Núcleo ↔ cabeza (encaje)', nucleo.name, cb.name, '0,25 lateral · 1,0 arriba'),
         ('Tapón de la punta ↔ interior del tubo', pu.name, tubo.name, '0 (apoyo de la placa) · 0,25 lateral'),
         ('Carcasa de la cámara ↔ carro', cam_objs['trasera'].name, ca.name, '≥ 5 (mariposa)'),
         ('Visera ↔ losa (aire bajo la cámara)', cam_objs['visera'].name, mq[1].name, '≈ 1.000')])
choques = []
for a_ in (nucleo, tubo):
    for p in [x['obj'] for x in K.piezas] + tramos[1:] + plumas[1:]:
        if (a_, p) in ((nucleo, f), (tubo, pu)): continue      # apoyo a propósito: núcleo sobre el fondo, tapón de la punta
        if choca(a_, p): choques.append((a_.name, p.name))
for p in [tp_] + plumas[1:]:
    if choca(ca, p): choques.append((ca.name, p.name))
for o in cam_list:
    for p in [ca] + plumas + [tubo]:
        if choca(o, p): choques.append((o.name, p.name))
K.extra['choques'] = choques
print('[choques]', choques)
lente_z = (Mcam @ Vector((0, 0.0, CP.C920['LENTE_Z']))).z
print('[medida] lente de la C920 a %.1f mm sobre la mesa, %.1f mm sobre la losa' % (lente_z, lente_z - Z_LOSA))

# ================================================================= estabilidad (masas desde las mallas)
def vol_cdm(o):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); bmesh.ops.triangulate(bm, faces=bm.faces)
    V = 0.0; C = Vector()
    for fc in bm.faces:
        a_, b_, c_ = [v.co for v in fc.verts]
        dv = a_.dot(b_.cross(c_)) / 6.0
        V += dv; C += dv * (a_ + b_ + c_) / 4.0
    bm.free()
    return V, (C / V if V else Vector())
PETG = 1.27e-3                     # g/mm³
LLENADO = {'mg-base': 0.45, 'mg-base-fondo': 0.8, 'mg-cabeza': 0.45, 'mg-contrapeso': 0.5, 'mg-contrapeso-tapa': 0.8}
masas = []
for o in [x['obj'] for x in K.piezas] + tramos[1:] + plumas[1:]:
    base_n = o.name.split('.')[0]
    V, C = vol_cdm(o); masas.append((o.name, V * PETG * LLENADO.get(base_n, 0.85), C))
for o in (nucleo, tubo):
    V, C = vol_cdm(o); masas.append((o.name, V * 2.70e-3, C))
cam_imp = sum(vol_cdm(o)[0] for o in cam_objs.values()) * PETG * 0.85
pc_cam = Mcam @ Vector((0, 12.0, 9.35))
masas.append(('Alertín Cam Pluma impresa', cam_imp, pc_cam))
masas.append(('Logitech C920 con cable [V 162 g]', 162.0, pc_cam))
masas.append(('Tornillería del carro y la cámara [I]', 30.0, Vector((X_CARRO, 0, RIEL_Z - 10))))
V_BASE = (B - 6) ** 2 - (4 - math.pi) * (BR - 3) ** 2 - 28.5 ** 2 - 4 * 3 * (B / 2 - 2.5 - 14) - 4 * math.pi * 25
V_BASE *= (BH - 4.0)
V_CP = 57.0 * 58.0 * 69.0 - 2 * math.pi * 4.5 ** 2 * 57
LASTRES = {'vacío': 0.0, 'arena seca (1,6 kg/L) [I]': 1.6e-3, 'tuercas/golillas de acero (≈ 4,0 kg/L) [I]': 4.0e-3}
def escenario(x_carro, lastre_base, lastre_cp):
    mm = [(n, m, c.copy()) for n, m, c in masas]
    dx = x_carro - X_CARRO
    for i, (n, m, c) in enumerate(mm):
        if n.startswith(('Alertín Cam', 'Logitech', 'Tornillería', 'mg-carro')): mm[i] = (n, m, c + Vector((dx, 0, 0)))
    mm.append(('lastre base', V_BASE * LASTRES[lastre_base], Vector((0, 0, (BH - 4) / 2))))
    mm.append(('lastre contrapeso', V_CP * LASTRES[lastre_cp], Vector((-32 - LC - 31.5, 0, TUBO_Z - 48.5))))
    Mt = sum(m for _, m, _ in mm); G = sum((c * m for _, m, c in mm), Vector()) / Mt
    h_emp = RIEL_Z                                   # empujón a la altura de la pluma (peor caso razonable)
    a = B / 2
    F = lambda d: Mt / 1000 * 9.81 * d / h_emp
    return dict(x_carro=x_carro, lastre_base=lastre_base, lastre_contrapeso=lastre_cp, masa_total_kg=round(Mt / 1000, 2),
                cdm_mm=[round(G.x, 1), round(G.y, 1), round(G.z, 1)],
                dentro_de_la_base=abs(G.x) < a and abs(G.y) < a, margen_x_mm=round(a - abs(G.x), 1),
                empujon_vuelca_N=dict(hacia_mas_x=round(F(a - G.x), 2), hacia_menos_x=round(F(a + G.x), 2), lateral=round(F(a - abs(G.y)), 2)))
esc = []
for xc in (150.0, X_CARRO, 520.0):
    for lb in LASTRES:
        for lc in ('vacío', 'tuercas/golillas de acero (≈ 4,0 kg/L) [I]'):
            esc.append(escenario(xc, lb, lc))
for e in esc:
    if e['x_carro'] in (X_CARRO, 520.0): print('[estabilidad]', json.dumps(e, ensure_ascii=False))
K.extra['estabilidad'] = dict(masas_g=[(n, round(m, 1), [round(c.x, 1), round(c.y, 1), round(c.z, 1)]) for n, m, c in masas],
                              volumen_lastre_base_L=round(V_BASE / 1e6, 3), volumen_lastre_contrapeso_L=round(V_CP / 1e6, 3),
                              escenarios=esc)
K.informe(dict(parametros=dict(alto_total_mm=round(Z_CAB + 165, 1), lente_sobre_losa_mm=round(lente_z - Z_LOSA, 1),
                               lente_sobre_mesa_mm=round(lente_z, 1), alcance_carro_mm=[110, 520], x_carro_render=X_CARRO,
                               nucleo_largo_mm=NUC_LARGO, tubo_pluma_largo_mm=TUBO_X1 - TUBO_X0, rombos_por_tramo_mastil=nt,
                               rombos_por_tramo_pluma=npl, z_losa_mm=Z_LOSA)))
K.guardar()

# ================================================================= GLB y renders
todos_imp = [x['obj'] for x in K.piezas] + tramos[1:] + plumas[1:]
cam_vis = cam_list + [perno, mari]
grua = todos_imp + [nucleo, tubo] + cam_vis
K.exportar_glb(grua + maqueta, os.path.join(RAIZ_CAM, 'glb', 'mini-grua.glb'))
desp = {f.name: (0, 0, -140), b.name: (0, 0, -70), cb.name: (0, 0, 70 + 40 * N_TRAMOS), tc_.name: (-60, 0, 70 + 40 * N_TRAMOS),
        cp.name: (-140, 0, 70 + 40 * N_TRAMOS), cpt.name: (-200, 0, 70 + 40 * N_TRAMOS), pu.name: (120, 0, 70 + 40 * N_TRAMOS),
        ca.name: (60, 0, 0 + 40 * N_TRAMOS - 10), tubo.name: (0, 0, 70 + 40 * N_TRAMOS + 140), nucleo.name: (-260, 0, 0)}
for i, t in enumerate(tramos): desp[t.name] = (0, 0, 40 * i)
for i, t in enumerate(plumas): desp[t.name] = (40 * (i + 1), 0, 70 + 40 * N_TRAMOS)
for o in cam_vis: desp[o.name] = (60, 0, 40 * N_TRAMOS - 90)
K.exportar_glb(grua, os.path.join(RAIZ_CAM, 'glb', 'mini-grua-explotada.glb'), desplaz=desp)
if not SIN_RENDER:
    K.render(grua + maqueta, os.path.join(RAIZ_CAM, 'renders', 'mini-grua-hero.png'), (-0.75, -1.0, 0.42), lente=45,
             w=1400, h=1700, muestras=MU, dist_f=3.4)
    for o in grua:
        if o.name in desp: o.matrix_world = Matrix.Translation(Vector(desp[o.name])) @ o.matrix_world
    K.render(grua, os.path.join(RAIZ_CAM, 'renders', 'mini-grua-explotada.png'), (-0.8, -1.0, 0.35), lente=45,
             w=1500, h=1700, muestras=MU, dist_f=3.4)
    for o in grua:
        if o.name in desp: o.matrix_world = Matrix.Translation(-Vector(desp[o.name])) @ o.matrix_world
    K.render(cam_vis + [ca] + plumas[2:3] + [pu], os.path.join(RAIZ_CAM, 'renders', 'mini-grua-detalle-carro.png'),
             (-0.6, -1.0, -0.25), lente=60, w=1600, h=1100, muestras=MU, dist_f=3.0, piso=False)
print('[ok] mini-grua')
