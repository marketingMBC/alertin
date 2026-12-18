# Alertín · clip de lentes: XIAO ESP32-S3 Sense + LiPo pequeña sobre la patilla de lentes de seguridad.
# Diseño propio (la idea de una cápsula en la patilla viene de OpenGlass; no se copia su geometría).
# Ejes locales: la patilla corre a lo largo de X, la cámara mira a -X; la cara exterior de la cápsula es -Y y la
# patilla queda en +Y (lado de la cabeza). Z arriba.
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P gen_lentes.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alertin_kit import *
from alertin_lib import _obj_de

A = args()
S = leer_specs(os.path.join(BASE, 'lentes', 'specs.json'))
D = Dispositivo('lentes', S); M = D.M
N = 'lentes'
mec = S['mec']; w = mec['pared']; hol = mec['holgura']; F = fij(mec)
C = S['caja']; L, Hh = C['largo'], C['alto']
X = S['xiao']; xw, xh = X['placa']; xd = X['alto_pila']
BA = S['bateria']; bL, bH, bT = BA['dims']
PT = S['patilla']; CAM = S['camara']

o = O(0, 0, L, Hh, C['radio_esquina'])
y0 = -(w + hol + xw + 0.4)                     # cara exterior
ys = 0.0                                       # plano de cierre (la tapa-clip apoya acá)
yL = ys + C['tapa_esp']                        # cara de la tapa que toca la patilla
xa = -L / 2 + w + 0.3                          # cara del XIAO (lado cámara)
yc = y0 + w + hol + xw / 2                     # centro de la placa a lo ancho
camy, camz = yc + X['lente_offset'][0], 0.0 + X['lente_offset'][1]
TORN = [(L / 2 - 4.2, 6.0), (L / 2 - 4.2, -6.0)]

# ---------------------------------------------------------------- cápsula (copa abierta hacia la cabeza)
cap = copa_frontal(N + '-capsula', o, y0, ys, w, C['canto'])
# tope del XIAO (detrás de la pila) y cuna de la batería
sumar(cap, caja('_tope_x', xa + xd + 0.3, xa + xd + 1.5, y0 + w - 0.2, ys - 0.6, -Hh / 2 + w - 0.2, -Hh / 2 + w + 4.0, r=0.3),
      caja('_tope_x2', xa + xd + 0.3, xa + xd + 1.5, y0 + w - 0.2, ys - 0.6, Hh / 2 - w - 4.0, Hh / 2 - w + 0.2, r=0.3))
# jefes para los tornillos (autorroscante M2 desde la tapa)
sumar(cap, *[cil('_jefe%d' % i, x, z, 2.4, y0 + w - 0.2, ys - 0.3, k=24) for i, (x, z) in enumerate(TORN)])
restar(cap, *[cil('_pil%d' % i, x, z, F['agujero_d'] / 2, ys - F['prof'], ys + 1, k=16) for i, (x, z) in enumerate(TORN)])
# ventana de cámara con bisel hundido (cara -X), micrófono, USB-C abajo, pulsador arriba
restar(cap, cil_x('_ventana', camy, camz, CAM['ventana_d'] / 2, -L / 2 - 1, xa + 1.0, k=48))
restar(cap, cil_x('_bisel', camy, camz, CAM['bisel_d'] / 2, -L / 2 - 1, -L / 2 + CAM['bisel_prof'], k=48))
restar(cap, *[cil_x('_mic%d' % i, camy + dy, -8.0, 0.55, -L / 2 - 1, xa + 0.5, k=12) for i, dy in enumerate((-2.0, 2.0))])
restar(cap, caja('_usb', xa + X['usb_desde_frente'] - 2.2, xa + X['usb_desde_frente'] + 2.2, yc - 5.0, yc + 5.0, -Hh / 2 - 1, -Hh / 2 + w + 0.5, r=1.6))
restar(cap, cil_z('_boton', xa + xd + 10.0, (y0 + ys) / 2, S['boton']['agujero_d'] / 2, Hh / 2 - w - 1, Hh / 2 + 1, k=24))
booleano(cap, [texto_malla('_marca', 'Alertín', 4.2, 8.0, 0.0, y0 - 1, y0 + 0.45)], 'DIFFERENCE', auto=True)
pintar_caras(cap, M['tinta'], lambda c: y0 + 0.05 < c.y < y0 + 0.5 and abs(c.z) < 4 and -14 < c.x < 30)
D.pieza(cap, M['carcasa'], (90, 0, 0), 'PETG o PLA blanco · cara exterior sobre la cama', capa=-1.6, relleno=0.30,
        nota='Crítica: ventana y USB-C', material='PETG')

# ---------------------------------------------------------------- tapa-clip, una por grosor de patilla
def tapa_clip(t):
    nom = '%s-tapa-clip-p%d' % (N, round(t))
    tp = prisma(nom, O(0, 0, L - 2 * hol, Hh - 2 * hol, C['radio_esquina'] - hol), ys, yL, k=24)
    # labios superior e inferior con diente (abrazan la patilla)
    h = PT['alto']; lb = PT['labio']; dn = PT['diente']; Lc = PT['largo_clip']
    for s in (1, -1):
        z_in = s * (h / 2 + 0.1)
        z_out = s * (h / 2 + 0.1 + lb)
        lab = caja('_labio%d' % s, -Lc / 2, Lc / 2, yL - 0.2, yL + t + 0.1 + 1.4, min(z_in, z_out), max(z_in, z_out), r=0.4)
        # diente triangular (chaflán de entrada hacia afuera)
        y_a, y_b = yL + t + 0.1, yL + t + 0.1 + 1.4
        verts = []
        for x in (-Lc / 2, Lc / 2):
            verts += [(x, y_a, z_in + 0.05 * s), (x, y_b, z_in + 0.05 * s), (x, y_b, z_in - s * dn)]
        faces = [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]
        die = _obj_de('_diente%d' % s, verts, faces)
        sumar(tp, lab, die)
    restar(tp, *[cil('_pas%d' % i, x, z, F['paso_d'] / 2, ys - 2, yL + 1, k=16) for i, (x, z) in enumerate(TORN)])
    restar(tp, *[cil('_cab%d' % i, x, z, F['cabeza_d'] / 2, yL - F['cabeza_prof'], yL + 1, k=24) for i, (x, z) in enumerate(TORN)])
    return tp

tapas = []
for t in PT['grosores']:
    tp = tapa_clip(t)
    D.pieza(tp, M['tinta'], (-90, 0, 0), 'PETG negro · cara de la patilla hacia arriba (labios verticales, sin soportes)',
            capa=1.6, repuestos=0, relleno=1.0, nota='imprimir solo la del grosor medido; las otras quedan de repuesto', material='PETG')
    tapas.append(tp)
tap_ref = tapas[len(tapas) // 2]
for tp in tapas:
    if tp is not tap_ref:
        D.ocultas_hero.append(tp.name)
        tp.hide_viewport = True

# ---------------------------------------------------------------- electrónica y lentes (referencia)
E = D.e
E(caja('XIAO ESP32-S3 Sense (pila 15 mm)', xa, xa + xd, y0 + w + hol, y0 + w + hol + xw, -xh / 2, xh / 2, r=0.8), M['pcb'], -0.6)
E(cil_x('Lente cámara', camy, camz, 3.2, xa - 1.2, xa + 0.6, k=32), M['lente_cam'], -0.6, etiqueta=False)
E(caja('LiPo %g×%g×%g' % (bL, bH, bT), xa + xd + 2.0, xa + xd + 2.0 + bL, ys - 0.4 - bT, ys - 0.4, -bH / 2, bH / 2, r=1.0), M['bateria'], -0.2)
t_ref = PT['grosores'][len(PT['grosores']) // 2]
pat = caja('Patilla de lentes (referencia %g mm)' % t_ref, -70.0, 60.0, yL + 0.05, yL + t_ref, -PT['alto'] / 2, PT['alto'] / 2, r=1.5)
E(pat, M['montura'], 2.6, hero=True)
lente_vis = caja('Mica lentes (referencia)', -74.0, -70.0, yL - 4.0, yL + 60.0, -22.0, 18.0, r=8.0)
asignar(lente_vis, M['lentes']); mover_a(lente_vis, D.c_ren); D.extra_hero.append(lente_vis)

# ---------------------------------------------------------------- cierre
D.verificar_y_exportar()
D.medir([('XIAO ↔ batería', 'XIAO ESP32-S3 Sense (pila 15 mm)', 'LiPo %g×%g×%g' % (bL, bH, bT), '≥ 0,5'),
         ('XIAO ↔ cápsula', 'XIAO ESP32-S3 Sense (pila 15 mm)', N + '-capsula', '0,2-0,4'),
         ('Batería ↔ tapa', 'LiPo %g×%g×%g' % (bL, bH, bT), tap_ref.name, '≥ 0,2')])
D.colisiones(permitidos=[(N + '-capsula', t.name) for t in tapas] + [(a.name, b.name) for a in tapas for b in tapas if a is not b] +
             [('XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara'), ('Lente cámara', N + '-capsula')] +
             [('Patilla de lentes (referencia %g mm)' % t_ref, t.name) for t in tapas])
# peso estimado (cáscara casi maciza por ser delgada: 100 % de las paredes, relleno 30 % del resto)
dens = 1.27
vol = {r['pieza']: r['volumen_mm3'] for r in D.chequeos}
g_imp = (vol[N + '-capsula'] + vol[tap_ref.name]) / 1000 * dens
P = S['pesos_compra_g']
g_tot = g_imp + P['xiao_sense'] + P['bateria'] + P['tornillos']
print('[peso] impreso %.1f g · total %.1f g (objetivo < %d g)' % (g_imp, g_tot, S['peso_objetivo_g']))
D.tam_etiqueta = 2.2
D.dir_explotada = (-0.8, -1.0, 0.45)
D.explotar(paso=12.0)
D.informe(dict(dimensiones_mm=[L, Hh, round(yL - y0, 1)], peso_impreso_g=round(g_imp, 1), peso_total_g=round(g_tot, 1),
               peso_objetivo_g=S['peso_objetivo_g'], grosores_patilla=PT['grosores']))
D.guardar()
if not A['sin_render']:
    D.renders(hero_dir=(-0.75, -1.0, 0.4), muestras=A['muestras'], dist_hero=3.4)
    D.guardar()
print('[ok] lentes')
