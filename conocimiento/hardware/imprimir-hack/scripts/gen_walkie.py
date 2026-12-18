# Alertín · módulo walkie (de cinturón, entre la radio y su micrófono de solapa)
# XIAO ESP32-S3 Sense con cámara al frente · CONSULTA 22 mm con anillo LED · CAPTURA 16 mm arriba · NFC · parlante
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P gen_walkie.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alertin_kit import *

A = args()
S = leer_specs(os.path.join(BASE, 'walkie', 'specs.json'))
D = Dispositivo('walkie', S); M = D.M
N = 'walkie'
mec = S['mec']; w = mec['pared']; hol = mec['holgura']
C = S['caja']
W, H, P = C['ancho'], C['alto'], C['fondo']
o = O(0, H / 2, W, H, C['radio_esquina'])
y0, y1, ys = -P / 2, P / 2, C['y_cierre']
yi0 = y0 + w                                  # cara interior del frente
xin = W / 2 - w                               # cara interior lateral
zt = H - w                                    # cara interior superior

# ---------------------------------------------------------------- posiciones
NF = S['nfc']; nW, nH = NF['bolsillo']; nfz = NF['centro_z']
nb = NF['_presets'][NF['modelo']]
CO = S['consulta']; cz = CO['centro_z']
CA = S['captura']; cax = CA['x']; cay = (y0 + ys) / 2 + 0.5
PA = S['parlante']; px, pz = PA['centro']; pr = PA['d'] / 2
CAM = S['camara']; ang = CAM['angulo_deg']
X = S['xiao']; xw, xh = X['placa']; xd = X['alto_pila']
BA = S['bateria']; bL, bH, bT = BA['dims']; bx, bz = BA['centro']
xia_x1 = xin - 0.6; xia_x0 = xia_x1 - xh                  # 21 mm a lo largo de X, USB-C hacia el costado derecho
xia_z = CAM['ventana'][1]
if CAM['tipo'] == 'sense_directa':
    camx, camz = (xia_x0 + xia_x1) / 2 + X['lente_offset'][0], xia_z + X['lente_offset'][1]
else:
    camx, camz = CAM['ventana']
JEFES = [(-26.0, 54.0), (26.0, 54.0), (-24.0, 145.5), (24.0, 145.5)]
CLIP_T = [(-12.0, 97.0), (12.0, 97.0)]

# ---------------------------------------------------------------- carcasa
fr, ta = cuerpo(N, o, y0, y1, ys, C['canto_frontal'], C['chaflan_trasero'], JEFES, mec, jefe_largo=ys - (y0 + w) + 0.3)

# frente: bolsillo NFC, asiento inclinado del XIAO, aro del parlante
sumar(fr, anillo('_marco_nfc', O(0, nfz, nW, nH, 1.0), -1.6, 0, yi0 - 0.2, yi0 + 2.6, k=8),
      anillo('_aro_parl', circ(px, pz, pr + 0.3), -1.6, 0, yi0 - 0.2, yi0 + PA['fondo'] - 1.0, k=32))
cuna = caja('_cuna', xia_x0 - 2.2, xin + 0.2, yi0 - 0.2, yi0 + 9.0, xia_z - xw / 2 - 2.2, xia_z + xw / 2 + 2.2, r=0.5)
hueco = caja('_xiao_h', xia_x0 - hol, xia_x1 + hol, yi0 + 0.4, yi0 + 0.4 + xd + 10, xia_z - xw / 2 - hol, xia_z + xw / 2 + hol, r=0.3)
girar(hueco, 'X', -ang, pivote=(camx, yi0 + 0.4, camz))
sumar(fr, cuna); restar(fr, hueco)

# aberturas del frente
d_cam = Vector((0, -math.cos(math.radians(ang)), math.sin(math.radians(ang))))
p_in = Vector((camx, yi0 + 2.0, camz))
cortes = [
    cil('_difusor', 0, cz, CO['difusor_r'] + 0.15, y0 - 1, yi0 + 0.6, k=128),
    cil_eje('_ventana_cam', p_in, p_in + d_cam * 12, CAM['ventana_d'] / 2, k=48),
    cil('_bisel_cam', camx, camz, CAM['bisel_d'] / 2, y0 - 1, y0 + CAM['bisel_prof'], k=64),
    *[cil('_mic%d' % i, camx + dx, camz - 11.0, 0.6, y0 - 1, yi0 + 1, k=12) for i, dx in enumerate((-2.0, 2.0))],
    
    prisma_x('_usb', yi0 + 0.4 + X['usb_desde_frente'], xia_z, 4.4, 10.4, 2.0, xin - 0.6, W / 2 + 1),       # USB-C del XIAO (carga)
    prisma_x('_interruptor', -2.0, S['interruptor']['z'], S['interruptor']['ranura'][1], S['interruptor']['ranura'][0], 1.0, xin - 1, W / 2 + 1),
]
for i, cxx in enumerate(S['cables']['x']):        # pasacables en la línea de cierre (media caña en cada pieza)
    cortes.append(cil_z('_cab%d' % i, cxx, ys + 0.37, S['cables']['d'] / 2, zt - 3.7, H + 1, k=32))
for c_ in cortes:
    restar(fr, c_)
ranuras = []                                     # rejilla del parlante: ranuras horizontales (limpias y sin soportes)
for i in range(-3, 4):
    zr = pz + i * PA['paso'] * 1.3
    half = math.sqrt(max((pr - 3.0) ** 2 - (zr - pz) ** 2, 0))
    if half > 3:
        ranuras.append(caja('_ran%d' % i, px - half, px + half, y0 - 1, yi0 + 0.5, zr - PA['agujero'] / 2 - 0.2, zr + PA['agujero'] / 2 + 0.2, r=1.0))
restar(fr, *ranuras)
# collar de CAPTURA (se siente con guante: anillo alto con 3 nervios)
col = anillo('_collar', circ(cax, cay, CA['collar_d_ext'] / 2), 0, (CA['collar_d_ext'] - CA['boton_agujero_d']) / 2 - 0.6, -(CA['collar_alto'] + 0.3), 0, k=32)
girar(col, 'X', -90); trasladar(col, (0, 0, H - 0.3))
sumar(fr, col)
sumar(fr, *[cil_z('_nervio%d' % i, cax + (CA['collar_d_ext'] / 2 - 1.2) * math.cos(math.radians(90 + 120 * i)),
                  cay + (CA['collar_d_ext'] / 2 - 1.2) * math.sin(math.radians(90 + 120 * i)), 1.1, H + CA['collar_alto'] - 0.4, H + CA['collar_alto'] + 1.0, k=16) for i in range(CA['nervios'])])

restar(fr, cil_z('_captura', cax, cay, CA['boton_agujero_d'] / 2, zt - 2, H + CA['collar_alto'] + 2, k=64))

# grabados (cara a la vista): marca, CONSULTA, CAPTURA, ícono NFC
T = S['texto']
restar(fr, texto_malla('_marca', T['marca'], 6.5, 0, 12.5, y0 - 1, y0 + 0.6),
       texto_malla('_consulta', T['consulta'], 3.4, 0, cz - CO['difusor_r'] - 3.6, y0 - 1, y0 + 0.5),
       texto_malla('_captura', T['captura'], 3.0, cax, H - 6.5, y0 - 1, y0 + 0.5))
pintar_caras(fr, M['tinta'], lambda c: y0 + 0.05 < c.y < y0 + 0.65 and abs(c.x) < 32 and (c.z < 17 or abs(c.z - (cz - CO['difusor_r'] - 3.6)) < 2.5 or c.z > H - 9))
sumar(fr, icono_nfc('_nfc', 0.0, nfz + 6.0, y0 - 0.5, y0 + 0.1, esc=1.2))

# tapa: postes que empujan el NFC, cuna de la batería, columnas del clip, pasacables
ynfc = yi0 + nb[2] + 0.3
sumar(ta, *[cil('_poste%d' % i, x, z, 2.6, ynfc + 3.0, y1 - w + 0.2, k=24) for i, (x, z) in enumerate([(-26, 11), (26, 11), (-26, 43), (26, 43)])])
ybt = BA['y_tras']
sumar(ta, anillo('_cuna_bat', O(bx, bz, bL + 1.0, bH + 1.0, 2.0), -1.6, 0, ybt - 4.0, y1 - w + 0.2, k=8))
columnas_inserto(ta, CLIP_T, y1, mec)
restar(ta, *[cil_z('_cabt%d' % i, cxx, ys + 0.37, S['cables']['d'] / 2, zt - 3.7, H + 1, k=32) for i, cxx in enumerate(S['cables']['x'])])
# puentes para amarra plástica (alivio de tensión de los cables)
sumar(ta, *[caja('_amarra%d' % i, cxx - 4.5, cxx + 4.5, y1 - w - 6.0, y1 - w + 0.2, zt - 12.0, zt - 8.0, r=0.5) for i, cxx in enumerate(S['cables']['x'])])

D.pieza(fr, M['carcasa'], (90, 0, 0), 'PETG blanco · cara a la vista sobre la cama (sin soportes)', capa=-3.0, repuestos=0, relleno=0.20,
        nota='Crítica: ventana cámara, bolsillo NFC, CONSULTA y CAPTURA', material='PETG')
D.pieza(ta, M['tapa'], (-90, 0, 0), 'PETG gris claro · cara trasera sobre la cama', capa=2.6, relleno=0.20, material='PETG')
le = lente_anular(N + '-difusor', 0, cz, CO['difusor_r'], CO['difusor_pestana_r'], y0, w, hueco_r=CO['boton_agujero_d'] / 2)
D.pieza(le, M['difusor'], (90, 0, 0), 'PETG translúcido natural · cara a la vista sobre la cama', capa=-5.5, repuestos=1, relleno=1.0, material='PETG translúcido')
CL = S['clip']
clip = clip_u(N + '-clip', 0, 60.0, 60.0 + CL['largo'], y1 + 0.05, CL['ancho'], CL['abertura'], tornillos=CLIP_T, lengua_desde=70.0, mec=mec)
D.pieza(clip, M['tinta'], (0, 90, 0), 'PETG negro · de canto (perfil en U sobre la cama)', capa=4.5, repuestos=1, relleno=1.0, material='PETG')
# tapa de lente: tapón que calza en el bisel sobre el visor de acrílico
prof_libre = CAM['bisel_prof'] - CAM['visor_esp']
tl = cil(N + '-tapa-lente', camx, camz, CAM['bisel_d'] / 2 - 0.15, y0 - 0.05, y0 + prof_libre - 0.1, k=64)
sumar(tl, cil('_cabeza', camx, camz, CAM['bisel_d'] / 2 + 2.0, y0 - 1.6, y0, k=64),
      caja('_lengueta', camx - 3.0, camx + 3.0, y0 - 1.6, y0, camz - CAM['bisel_d'] / 2 - 6.0, camz, r=1.0))
D.pieza(tl, M['tinta'], (90, 0, 0), 'PETG negro · cabeza sobre la cama', capa=-7.5, repuestos=2, relleno=1.0, material='PETG')

# ---------------------------------------------------------------- electrónica (placeholders para medir)
E = D.e
E(caja('Lector NFC %s' % NF['modelo'], -nb[0] / 2, nb[0] / 2, yi0 + 0.2, yi0 + 0.2 + nb[2], nfz - nb[1] / 2, nfz + nb[1] / 2, r=1.0), M['pcb'], -1.8)
xi = caja('XIAO ESP32-S3 Sense (pila 15 mm)', xia_x0, xia_x1, yi0 + 0.5, yi0 + 0.5 + xd, xia_z - xw / 2, xia_z + xw / 2, r=0.8)
girar(xi, 'X', -ang, pivote=(camx, yi0 + 0.4, camz)); E(xi, M['pcb'], -0.8)
lc = cil_eje('Lente cámara', p_in + d_cam * (-1.0), p_in + d_cam * 1.4, 3.2, k=32); E(lc, M['lente_cam'], -0.8, etiqueta=False)
E(cil('Parlante Ø%d' % PA['d'], px, pz, pr, yi0 + 0.2, yi0 + PA['fondo'], k=64), M['parlante'], -1.6)
bot = cil('CONSULTA 22 mm (bisel)', 0, cz, 14.0, y0 - 2.5, y0, k=64); E(bot, M['metal'], -7.0, hero=True)
E(cil('Tapa CONSULTA', 0, cz, 10.6, y0 - 4.5, y0 - 2.45, k=64), M['ambar'], -7.4, etiqueta=False, hero=True)
E(cil('Cuerpo CONSULTA', 0, cz, 12.0, yi0 + 1.25 + 3.0, yi0 + 1.2 + CO['prof_tras_panel'], k=48), M['metal'], -1.0)
E(anillo('Tuerca CONSULTA', circ(0, cz, CO['tuerca_r']), 0, 3.6, yi0 + 1.25, yi0 + 1.25 + 3.0, k=24), M['metal'], -2.0, etiqueta=False)
AL = CO['anillo_led']
E(anillo('Anillo LED %d× WS2812' % AL['leds'], circ(0, cz, AL['d_ext'] / 2), 0, (AL['d_ext'] - AL['d_int']) / 2, yi0 + 1.3, yi0 + 2.9, k=24), M['pcb'], -3.5)
luz = anillo('Luz del anillo (render)', circ(0, cz, CO['difusor_r'] - 0.5), 0, 8.0, y0 - 0.08, y0 - 0.02, k=48)
asignar(luz, M['led']); mover_a(luz, D.c_ren); D.extra_hero.append(luz)
cb = cil_z('CAPTURA 16 mm (bisel)', cax, cay, 9.5, H, H + 2.2, k=48); E(cb, M['metal'], 0, hero=True)
E(cil_z('Tapa CAPTURA', cax, cay, 6.5, H + 2.2, H + 3.6, k=48), M['tinta'], 0, etiqueta=False, hero=True)
E(cil_z('Cuerpo CAPTURA', cax, cay, 8.0, zt - CA['prof_tras_panel'], zt - 1.0, k=48), M['metal'], 0)
E(caja('LiPo %g×%g×%g' % (bL, bH, bT), bx - bL / 2, bx + bL / 2, ybt - bT, ybt, bz - bH / 2, bz + bH / 2, r=2.0), M['bateria'], 1.4)
E(caja('Amplificador MAX98357A', -27.0, -9.0, 1.0, 4.0, 95.0, 106.0, r=0.5), M['pcb'], 0.4)
E(caja('Interruptor deslizante', xin - 7.5, xin - 0.2, -4.0, 0.0, S['interruptor']['z'] - 4.3, S['interruptor']['z'] + 4.3, r=0.4), M['metal'], 0.0)
E(caja('Bahía PCB Martín (códec + relé de paso)', -22.0, 22.0, -2.0, 14.0, 15.0, 39.0, r=1.0), M['pcb'], 0.9)

# ---------------------------------------------------------------- cierre
D.verificar_y_exportar()
D.medir([
    ('NFC ↔ batería (metal cerca de la antena)', 'Lector NFC %s' % NF['modelo'], 'LiPo %g×%g×%g' % (bL, bH, bT), '≥ 10'),
    ('NFC ↔ anillo LED', 'Lector NFC %s' % NF['modelo'], 'Anillo LED %d× WS2812' % AL['leds'], '≥ 5'),
    ('NFC ↔ bahía PCB', 'Lector NFC %s' % NF['modelo'], 'Bahía PCB Martín (códec + relé de paso)', '≥ 3 (sin metal en la cara del NFC)'),
    ('XIAO ↔ carcasa frontal', 'XIAO ESP32-S3 Sense (pila 15 mm)', N + '-frente', '0,2-0,5'),
    ('XIAO ↔ batería', 'XIAO ESP32-S3 Sense (pila 15 mm)', 'LiPo %g×%g×%g' % (bL, bH, bT), '≥ 2'),
    ('Cuerpo CONSULTA ↔ tapa', 'Cuerpo CONSULTA', N + '-trasera', '≥ 1'),
    ('Cuerpo CAPTURA ↔ batería', 'Cuerpo CAPTURA', 'LiPo %g×%g×%g' % (bL, bH, bT), '≥ 1'),
    ('Cuerpo CAPTURA ↔ parlante', 'Cuerpo CAPTURA', 'Parlante Ø%d' % PA['d'], '≥ 1'),
])
D.colisiones(permitidos=[(N + '-frente', N + '-trasera'), (N + '-frente', N + '-difusor'), (N + '-frente', N + '-tapa-lente'),
                         (N + '-trasera', N + '-clip'), ('CONSULTA 22 mm (bisel)', 'Tapa CONSULTA'), ('CONSULTA 22 mm (bisel)', N + '-difusor'),
                         ('Cuerpo CONSULTA', 'Tuerca CONSULTA'), ('Cuerpo CONSULTA', N + '-difusor'), ('Tuerca CONSULTA', N + '-difusor'),
                         ('CAPTURA 16 mm (bisel)', 'Tapa CAPTURA'), ('CAPTURA 16 mm (bisel)', N + '-frente'), ('Cuerpo CAPTURA', N + '-frente'),
                         ('CAPTURA 16 mm (bisel)', 'Cuerpo CAPTURA'), ('XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara'),
                         ('Lente cámara', N + '-frente'), (N + '-tapa-lente', 'Lente cámara'), ('Parlante Ø%d' % PA['d'], N + '-frente'),
                         ('Lector NFC %s' % NF['modelo'], N + '-frente'), ('Interruptor deslizante', N + '-frente'),
                         ('LiPo %g×%g×%g' % (bL, bH, bT), N + '-trasera')])
D.tam_etiqueta = 3.6
D.dir_explotada = (-1.0, -0.22, 0.32)
D.ocultas_hero = [N + '-tapa-lente']
D.explotar(paso=18.0)
D.informe(dict(dimensiones_mm=[W, H, P], camara=dict(tipo=CAM['tipo'], angulo_deg=ang, ventana=[round(camx, 1), round(camz, 1)]),
               nfc=NF['modelo'], bateria=BA['_tipo']))
D.guardar()
if not A['sin_render']:
    D.renders(hero_dir=(-0.5, -1.0, 0.3), muestras=A['muestras'])
    D.guardar()
print('[ok] walkie')
