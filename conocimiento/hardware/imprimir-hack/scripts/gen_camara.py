# Alertín · cámara de obra: XIAO ESP32-S3 Sense + LiPo + botón, con tuerca 1/4" (trípode), 2 imanes atrás,
# clip para el ala del casco y base para mirar una maqueta en la demo.
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P gen_camara.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alertin_kit import *

A = args()
S = leer_specs(os.path.join(BASE, 'camara', 'specs.json'))
D = Dispositivo('camara', S); M = D.M
N = 'camara'
mec = S['mec']; w = mec['pared']; hol = mec['holgura']
C = S['caja']; W, H, P = C['ancho'], C['alto'], C['fondo']
o = O(0, H / 2, W, H, C['radio_esquina'])
y0, y1, ys = -P / 2, P / 2, C['y_cierre']
yi0 = y0 + w; xin = W / 2 - w; zt = H - w
X = S['xiao']; xw, xh = X['placa']; xd = X['alto_pila']; xz = X['centro_z']
CAM = S['camara']; ang = CAM['angulo_deg']
BO = S['boton']; BA = S['bateria']; bL, bH, bT = BA['dims']
TR = S['tripode']; IM = S['imanes']
xia_x1 = xin - 0.6; xia_x0 = xia_x1 - xh
camx, camz = (xia_x0 + xia_x1) / 2 + X['lente_offset'][0], xz + X['lente_offset'][1]
cay = (y0 + ys) / 2
JEFES = [(-13.0, 6.5), (13.0, 6.5), (-12.0, 43.0), (12.0, 43.0)]

fr, ta = cuerpo(N, o, y0, y1, ys, C['canto_frontal'], C['chaflan_trasero'], JEFES, mec, jefe_d=7.0, jefe_largo=ys - yi0 + 0.3)

# asiento del XIAO (inclinable) y bloque de la tuerca 1/4"
cuna = caja('_cuna', xia_x0 - 2.0, xin + 0.2, yi0 - 0.2, yi0 + 8.0, xz - xw / 2 - 2.0, xz + xw / 2 + 2.0, r=0.5)
hueco = caja('_xiao_h', xia_x0 - hol, xia_x1 + hol, yi0 + 0.4, yi0 + 0.4 + xd + 10, xz - xw / 2 - hol, xz + xw / 2 + hol, r=0.3)
girar(hueco, 'X', -ang, pivote=(camx, yi0 + 0.4, camz))
yt = (yi0 + ys - 1.5) / 2
bloque = caja('_bloque_14', -8.5, 8.5, yi0 - 0.2, ys - 1.5, w - 0.2, w + 7.5, r=1.0)
sumar(fr, cuna, bloque); restar(fr, hueco)
restar(fr, hex_z('_tuerca', 0, yt, TR['tuerca_af'] + 2 * 0.15, w + 1.0, w + 7.6, punta_x=False))
restar(fr, cil_z('_rosca', 0, yt, TR['paso_d'] / 2, -1, w + 2.5, k=32))

d_cam = Vector((0, -math.cos(math.radians(ang)), math.sin(math.radians(ang))))
p_in = Vector((camx, yi0 + 2.0, camz))
cortes = [cil_eje('_ventana_cam', p_in, p_in + d_cam * 12, CAM['ventana_d'] / 2, k=48),
          cil('_bisel_cam', camx, camz, CAM['bisel_d'] / 2, y0 - 1, y0 + CAM['bisel_prof'], k=64),
          *[cil('_mic%d' % i, camx + dx, camz - 11.5, 0.6, y0 - 1, yi0 + 1, k=12) for i, dx in enumerate((-2.0, 2.0))],
          prisma_x('_usb', yi0 + 0.4 + X['usb_desde_frente'], xz, 4.4, 10.4, 2.0, xin - 0.6, W / 2 + 1),
          prisma_x('_interruptor', -4.0, 30.0, 3.2, 9.0, 1.0, -W / 2 - 1, -xin + 0.6),
          cil_z('_boton', BO['x'], cay, BO['agujero_d'] / 2, zt - 2, H + 2, k=64)]
for c_ in cortes:
    restar(fr, c_)
booleano(fr, [texto_malla('_marca', 'Alertín', 4.6, 0, 42.0, y0 - 1, y0 + 0.5)], 'DIFFERENCE', auto=True)
pintar_caras(fr, M['tinta'], lambda c: y0 + 0.05 < c.y < y0 + 0.55 and 38 < c.z < 46 and abs(c.x) < 14)

# tapa: bolsillos de imán (abiertos hacia afuera) y cuna de la batería
yb = BA['y_tras']
sumar(ta, *[cil('_boss_im%d' % i, x, z, IM['d'] / 2 + 2.0, y1 - w - 1.6, y1 - w + 0.2, k=48) for i, (x, z) in enumerate(IM['pos'])])
restar(ta, *[cil('_iman%d' % i, x, z, IM['d'] / 2 + IM['holgura'], y1 - IM['alto'] - 0.2, y1 + 1, k=48) for i, (x, z) in enumerate(IM['pos'])])
sumar(ta, anillo('_cuna_bat', O(0, BA['centro_z'], bL + 1.0, bH + 1.0, 2.0), -1.4, 0, yb - 2.5, y1 - w - 1.4, k=8))

D.pieza(fr, M['carcasa'], (90, 0, 0), 'PETG blanco · cara a la vista sobre la cama', capa=-2.6, relleno=0.25,
        nota='Crítica: asiento XIAO, ventana, tuerca 1/4"', material='PETG')
D.pieza(ta, M['tapa'], (-90, 0, 0), 'PETG gris claro · cara trasera sobre la cama', capa=2.2, relleno=0.25, material='PETG')
prof_libre = CAM['bisel_prof'] - CAM['visor_esp']
tl = cil(N + '-tapa-lente', camx, camz, CAM['bisel_d'] / 2 - 0.15, y0 - 0.05, y0 + prof_libre - 0.1, k=64)
sumar(tl, cil('_cabeza', camx, camz, CAM['bisel_d'] / 2 + 2.0, y0 - 1.6, y0, k=64),
      caja('_lengueta', camx - 3.0, camx + 3.0, y0 - 1.6, y0, camz - CAM['bisel_d'] / 2 - 6.0, camz, r=1.0))
D.pieza(tl, M['tinta'], (90, 0, 0), 'PETG negro · cabeza sobre la cama', capa=-5.0, repuestos=2, relleno=1.0, material='PETG')

# ---------------------------------------------------------------- clip para el ala del casco (imanes + repisa)
CC = S['clip_casco']
ya = y1 + 0.05
clip = clip_u(N + '-clip-casco', 0, -4.0, H - 6.0, ya, CC['ancho'], CC['abertura'], e1=5.0, e2=3.0, lengua_desde=H - 6.0 - CC['largo'] + 18)
sumar(clip, caja('_repisa', -CC['ancho'] / 2, CC['ancho'] / 2, ya - CC['repisa'], ya + 0.5, -4.0, 0.0, r=1.0),
      caja('_labio_rep', -CC['ancho'] / 2, CC['ancho'] / 2, ya - CC['repisa'], ya - CC['repisa'] + 2.0, -4.0, 2.0, r=0.8))
restar(clip, *[cil('_iman_c%d' % i, x, z, IM['d'] / 2 + IM['holgura'], ya - 1, ya + IM['alto'] + 0.2, k=48) for i, (x, z) in enumerate(IM['pos'])])
D.pieza(clip, M['tinta'], (0, 90, 0), 'PETG negro · de canto (perfil en U sobre la cama)', capa=4.5, repuestos=1, relleno=1.0, material='PETG')

# ---------------------------------------------------------------- base para mirar la maqueta (demo)
BM = S['base_maqueta']; bx0 = 110.0
bw, bd, bh = BM['base']
base = girar(prisma_z(N + '-base-maqueta', bx0, 0, bw, bd, 8.0, 0.0, bh), 'Z', 0)
post = prisma_z('_poste', bx0, 14.0, BM['poste'], BM['poste'], 3.0, bh - 0.5, BM['alto_cabezal'] - 4.0)
cab = caja('_cabezal', bx0 - 20.0, bx0 + 20.0, -3.0, 4.0, -18.0, 18.0, r=4.0)
restar(cab, *[cil('_iman_b%d' % i, bx0 + x, z - 30.0, IM['d'] / 2 + IM['holgura'], -4.0, -3.0 + IM['alto'] + 0.2, k=48) for i, (x, z) in enumerate(IM['pos'])])
girar(cab, 'X', BM['inclinacion_deg'], pivote=(bx0, 0, 0))
trasladar(cab, (0, 14.0, BM['alto_cabezal']))
sumar(base, post, cab)
D.pieza(base, M['carcasa'], (0, 0, 0), 'PETG o PLA blanco · base sobre la cama (cabezal a 35°, sin soportes)', capa=0.0, relleno=0.15, material='PLA')
D.ocultas_hero = [N + '-base-maqueta', N + '-clip-casco', N + '-tapa-lente']

# ---------------------------------------------------------------- electrónica
E = D.e
xi = caja('XIAO ESP32-S3 Sense (pila 15 mm)', xia_x0, xia_x1, yi0 + 0.5, yi0 + 0.5 + xd, xz - xw / 2, xz + xw / 2, r=0.8)
girar(xi, 'X', -ang, pivote=(camx, yi0 + 0.4, camz)); E(xi, M['pcb'], -0.8)
E(cil_eje('Lente cámara', p_in + d_cam * (-1.0), p_in + d_cam * 1.4, 3.2, k=32), M['lente_cam'], -0.8, etiqueta=False)
E(caja('LiPo %g×%g×%g' % (bL, bH, bT), -bL / 2, bL / 2, yb - bT, yb, BA['centro_z'] - bH / 2, BA['centro_z'] + bH / 2, r=1.5), M['bateria'], 1.2)
E(cil_z('Botón 12 mm', BO['x'], cay, 7.5, H, H + 2.0, k=48), M['metal'], 0, hero=True)
E(cil_z('Cuerpo botón', BO['x'], cay, 6.5, zt - BO['prof_tras_panel'], zt - 1.0, k=32), M['metal'], 0)
E(hex_z('Tuerca 1/4"-20', 0, yt, TR['tuerca_af'], w + 1.2, w + 1.2 + TR['tuerca_alto'], punta_x=False), M['metal'], -0.4)
for i, (x, z) in enumerate(IM['pos']):
    E(cil('Imán Ø10×3 #%d' % (i + 1), x, z, IM['d'] / 2, y1 - IM['alto'], y1, k=32), M['iman'], 1.5 if i == 0 else 1.5, etiqueta=(i == 0))

D.verificar_y_exportar()
D.medir([('XIAO ↔ batería', 'XIAO ESP32-S3 Sense (pila 15 mm)', 'LiPo %g×%g×%g' % (bL, bH, bT), '≥ 1'),
         ('Cuerpo botón ↔ XIAO', 'Cuerpo botón', 'XIAO ESP32-S3 Sense (pila 15 mm)', '≥ 1'),
         ('Cuerpo botón ↔ batería', 'Cuerpo botón', 'LiPo %g×%g×%g' % (bL, bH, bT), '≥ 1'),
         ('Tuerca ↔ XIAO', 'Tuerca 1/4"-20', 'XIAO ESP32-S3 Sense (pila 15 mm)', '≥ 1')])
D.colisiones(permitidos=[(N + '-frente', N + '-trasera'), (N + '-frente', N + '-tapa-lente'), ('Botón 12 mm', N + '-frente'),
                         ('Botón 12 mm', 'Cuerpo botón'), ('Cuerpo botón', N + '-frente'), ('XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara'),
                         ('Lente cámara', N + '-frente'), (N + '-tapa-lente', 'Lente cámara'), ('Tuerca 1/4"-20', N + '-frente'),
                         ('Imán Ø10×3 #1', N + '-trasera'), ('Imán Ø10×3 #2', N + '-trasera'), (N + '-trasera', N + '-clip-casco'),
                         ('Imán Ø10×3 #1', N + '-clip-casco'), ('Imán Ø10×3 #2', N + '-clip-casco'), ('LiPo %g×%g×%g' % (bL, bH, bT), N + '-trasera')])
D.tam_etiqueta = 2.4
D.dir_explotada = (-1.0, -0.6, 0.35)
D.explotar(paso=12.0)
D.informe(dict(dimensiones_mm=[W, H, P], camara=dict(angulo_deg=ang, ventana=[round(camx, 1), round(camz, 1)]), bateria=BA['_tipo']))
D.guardar()
if not A['sin_render']:
    D.renders(hero_dir=(-0.55, -1.0, 0.3), muestras=A['muestras'])
    # vista del kit completo (cámara + clip + base)
    # kit: cámara en la base de maqueta y clip de casco al lado (posiciones de presentación)
    import copy as _c
    cam_obj = [p['obj'] for p in D.piezas]
    vis = [N + '-frente', N + '-trasera', N + '-clip-casco', N + '-base-maqueta', 'Botón 12 mm', 'Lente cámara']
    D.render_extra('camara-kit.png', vis, (-0.6, -1.0, 0.45), dist=3.2)
    D.guardar()
print('[ok] camara')
