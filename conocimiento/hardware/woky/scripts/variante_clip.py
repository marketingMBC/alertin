# WOKY «Clip» · compacto de solapa o pecho 54 × 108 × 24 mm, PTT frontal grande con la bobina NFC alrededor
# (se toca la tarjeta sobre el botón), imán al chaleco con placa del otro lado de la tela.
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b -P variante_clip.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_build import *

A = args()
V = Variante('clip'); M = V.M
N = 'clip'

# ---------------------------------------------------------------- parámetros
o = O(0, 54, 54, 108, 16)
y0, y1, ys = -12.0, 12.0, 7.0
RF, CH = 4.0, 2.0
w = MEC['pared']
PTT = (0.0, 30.0)                 # PTT frontal Ø30, bobina NFC alrededor (r 21-23) con ferrita detrás
PARL = (0.0, 77.0)                # parlante 28 mm [I]
JEFES = [(-17.8, 62.0), (17.8, 62.0)]
MICS = [(-11.0, 100.0), (11.0, 100.0)]
LUZ = (0.0, 100.0)                # punto de estado (guía de luz)
IMANES = [(-14.0, 76.0), (14.0, 76.0)]

# ---------------------------------------------------------------- carcasa
fr, ta = cuerpo_estandar(N, o, y0, y1, ys, RF, CH, JEFES, jefe_largo=9.0)
restar(fr, cil('_ptt_hueco', PTT[0], PTT[1], 15.2, y0 - 1, y0 + w + 0.6, k=128),
       *grilla_agujeros('_rej', PARL[0], PARL[1], 10.0, 2.8, 1.5, y0 - 1, y0 + w + 1, k=12),
       *[cil('_mic%d' % i, x, z, 0.5, y0 - 1, y0 + w + 1, k=16) for i, (x, z) in enumerate(MICS)],
       cil('_luz', LUZ[0], LUZ[1], 2.15, y0 - 1, y0 + w + 1, k=32),
       prisma_z('_usb', 0, -4.6, 9.4, 3.8, 1.7, -2.0, 7.0))
# aro en relieve que marca la zona NFC alrededor del PTT + ALERTÍN en bajo relieve
sumar(fr, anillo('_aro_nfc', circ(PTT[0], PTT[1], 22.5), 0, 1.0, y0 - 0.4, y0 + 0.1, k=32))
restar(fr, texto_malla('_marca', 'ALERTÍN', 4.0, 0, 60.0, y0 - 1, y0 + 0.7))
pintar_caras(fr, M['negro'], lambda c: y0 + 0.05 < c.y < y0 + 0.65 and abs(c.x) < 13 and 56 < c.z < 64)
# tapa: torres para 2 imanes Ø10×3 (quedan 0,8 mm de piel por fuera)
sumar(ta, *[cil('_ti%d' % i, x, z, 6.5, ys + 0.4, y1 - w + 0.2, k=32) for i, (x, z) in enumerate(IMANES)])
restar(ta, *[cil('_pi%d' % i, x, z, 5.1, ys + 0.2, y1 - 0.8, k=32) for i, (x, z) in enumerate(IMANES)])
V.pieza(fr, M['naranja_pastel'], (-90, 0, 0), 'ASA naranja pastel · cara a la vista hacia arriba', -6)
V.pieza(ta, M['arena'], (-90, 0, 0), 'ASA arena · cara trasera sobre la cama', 3.4)

pt = cil(N + '-ptt', PTT[0], PTT[1], 15.0, y0 - 0.5, y0 + w, k=128)
sumar(pt, cil('_pest', PTT[0], PTT[1], 18.0, y0 + w - 0.05, y0 + w + 1.2, k=128))
sumar(pt, icono_nfc('_nfc', PTT[0] - 1.5, PTT[1], y0 - 1.0, y0 - 0.4, esc=1.15))
V.pieza(pt, M['naranja'], (-90, 0, 0), 'ASA naranja · cara a la vista hacia arriba', -5)
gl = cil(N + '-punto-luz', LUZ[0], LUZ[1], 2.0, y0, y0 + w, k=32)
sumar(gl, cil('_glp', LUZ[0], LUZ[1], 3.2, y0 + w - 0.05, y0 + w + 0.6, k=32))
V.pieza(gl, M['translucido'], (-90, 0, 0), 'PETG translúcido · cabeza arriba', -5)
cam = camara_parlante(N + '-camara-parlante', PARL[0], PARL[1], 14.2, y0 + 2.45, -1.0, pared=1.2, fondo=1.0)
V.pieza(cam, M['negro'], (-90, 0, 0), 'PETG negro · fondo sobre la cama', -1.8)
tp = prisma_z(N + '-tapon-usb', 0, -4.6, 8.8, 3.2, 1.4, -0.05, 3.0)
sumar(tp, prisma_z('_tpf', 0, -4.6, 13.0, 6.5, 3.0, -1.9, 0.0))
V.pieza(tp, M['negro'], (0, 0, 0), 'TPU 95A negro · pestaña sobre la cama', -0.2)
# placa imán: va por dentro del chaleco, la tela queda apretada entre la tapa y la placa
pl = prisma(N + '-placa-iman', O(0, 76, 46, 24, 10), y1 + 2.0, y1 + 6.4, k=24)
restar(pl, *[cil('_pp%d' % i, x, z, 5.1, y1 + 2.8, y1 + 7.4, k=32) for i, (x, z) in enumerate(IMANES)])
V.pieza(pl, M['negro'], (90, 0, 0), 'PETG negro · cara lisa sobre la cama', 5.0)

# ---------------------------------------------------------------- electrónica
E = V.e
E(anillo('Bobina NFC alrededor del PTT (Ø46)', circ(PTT[0], PTT[1], 23.0), 0, 2.0, -9.6, -9.4), M['cobre'], -3.3)
fe = cil('Ferrita NFC (disco)', PTT[0], PTT[1], 23.5, -8.35, -8.05, k=96)
restar(fe, cil('_fh', PTT[0], PTT[1], 4.5, -9, -7, k=32))
E(fe, M['ferrita'], -3.0)
sw = caja('Pulsador PTT', -3.0, 3.0, -8.2, -4.95, 27.0, 33.0)
E(sw, M['metal'], -2.2)
E(prisma('PCB principal', O(0, 31, 46, 50, 6), -4.9, -3.3, k=12), M['pcb'], 0)
E(caja('Controlador NFC PN7150', 10.0, 15.0, -5.75, -4.95, 8.0, 13.0), M['negro'], -0.6, etiqueta=False)
E(caja('Conector USB-C', -4.5, 4.5, -6.2, -3.0, 6.0, 13.4, r=1.2), M['metal'], -0.6)
E(caja('Módem 4G Cat-1', 1.15, 18.85, -3.25, -0.85, 38.1, 53.9), M['metal'], 0.7)
E(caja('ESP32-S3-MINI-1U', -19.7, -4.3, -3.25, -0.85, 38.3, 53.7), M['metal'], 0.7)
E(caja('Elemento seguro ATECC608C', -16.0, -13.0, -3.25, -2.65, 30.0, 32.0), M['negro'], 0.7)
E(caja('Amplificador MAX98357A', 13.0, 16.0, -3.25, -2.35, 30.0, 33.0), M['negro'], 0.7, etiqueta=False)
E(caja('Batería LiPo 36×20×5', -18.0, 18.0, -0.6, 4.4, 9.0, 29.0, r=2.0), M['bateria'], 1.8)
sp = cil('Parlante 28 mm', PARL[0], PARL[1], 14.0, -9.55, -5.1, k=48)
sumar(sp, cil('_iman', PARL[0], PARL[1], 6.5, -5.2, -2.2, k=32))
E(sp, M['parlante'], -2.4)
E(caja('Antena LTE (FPC)', -14.0, 14.0, -7.5, -0.8, 104.0, 104.3), M['kapton'], -1.0)
E(caja('Antena WiFi/BT 2,4 GHz (FPC)', 24.4, 24.7, -7.5, -1.0, 78.0, 91.0), M['kapton'], -1.0)
fx = caja('Flex de micrófonos y LED', -14.0, 14.0, -8.9, -8.7, 97.0, 103.0)
E(fx, M['pcb'], -2.0, etiqueta=False)
for i, (x, z) in enumerate(MICS):
    E(caja('Micrófono MEMS %d' % (i + 1), x - 1.75, x + 1.75, -9.75, -8.9, z - 1.3, z + 1.3, r=0.2), M['metal'], -2.6, etiqueta=(i == 0))
E(caja('LED de estado', LUZ[0] - 1, LUZ[0] + 1, -9.15, -8.9, LUZ[1] - 1, LUZ[1] + 1, r=0.2), M['led'], -2.6, etiqueta=False, hero=True)
E(unir_objetos([cil('_im%d' % i, x, z, 5.0, ys + 0.3, ys + 3.3, k=32) for i, (x, z) in enumerate(IMANES)], 'Imanes N52 Ø10×3'), M['metal'], 3.0)

# ---------------------------------------------------------------- cierre
V.verificar_y_exportar()
V.medir([
    ('NFC ↔ antena LTE', 'Bobina NFC alrededor del PTT (Ø46)', 'Antena LTE (FPC)', '≥ 15'),
    ('NFC ↔ antena WiFi/BT', 'Bobina NFC alrededor del PTT (Ø46)', 'Antena WiFi/BT 2,4 GHz (FPC)', '≥ 15'),
    ('NFC ↔ parlante (imán)', 'Bobina NFC alrededor del PTT (Ø46)', 'Parlante 28 mm', '≥ 10'),
    ('NFC ↔ pulsador PTT (metal dentro del lazo)', 'Bobina NFC alrededor del PTT (Ø46)', 'Pulsador PTT', '≥ 10'),
    ('NFC ↔ batería (detrás de la ferrita)', 'Bobina NFC alrededor del PTT (Ø46)', 'Batería LiPo 36×20×5', 'ferrita entre medio'),
    ('NFC ↔ conector USB-C (detrás de la ferrita)', 'Bobina NFC alrededor del PTT (Ø46)', 'Conector USB-C', 'ferrita entre medio'),
    ('NFC ↔ imanes', 'Bobina NFC alrededor del PTT (Ø46)', 'Imanes N52 Ø10×3', '≥ 10'),
    ('Micrófono 1 ↔ micrófono 2 (borde a borde; centros a 22)', 'Micrófono MEMS 1', 'Micrófono MEMS 2', '20-40 entre centros'),
    ('Micrófono ↔ parlante', 'Micrófono MEMS 1', 'Parlante 28 mm', 'máximo posible'),
    ('Módem ↔ batería', 'Módem 4G Cat-1', 'Batería LiPo 36×20×5', '≥ 10'),
    ('Antena LTE ↔ PCB', 'Antena LTE (FPC)', 'PCB principal', '≥ 15'),
    ('Antena WiFi ↔ PCB', 'Antena WiFi/BT 2,4 GHz (FPC)', 'PCB principal', '≥ 15'),
    ('Antena LTE ↔ antena WiFi', 'Antena LTE (FPC)', 'Antena WiFi/BT 2,4 GHz (FPC)', 'máximo'),
    ('Antena LTE ↔ parlante', 'Antena LTE (FPC)', 'Parlante 28 mm', '≥ 10'),
])
V.colisiones(extra=[(N + '-frente', N + '-trasera'), (N + '-frente', N + '-ptt'), (N + '-frente', N + '-punto-luz'),
                    (N + '-frente', N + '-tapon-usb'), ('PCB principal', 'Conector USB-C'), ('Flex de micrófonos y LED', 'Micrófono MEMS 1'),
                    ('Flex de micrófonos y LED', 'Micrófono MEMS 2'), ('Flex de micrófonos y LED', 'LED de estado'),
                    (N + '-trasera', 'Imanes N52 Ø10×3'), ('PCB principal', 'Pulsador PTT')])
V.tam_etiqueta = 3.0
V.dir_explotada = (-1.0, -0.42, 0.40)
V.explotar(paso=16.0)
V.informe(dict(dimensiones_mm=[54, 108, 24], bobina_bajo_superficie_mm=round(-9.6 - y0, 1), mic_centros_mm=22.0,
               bateria='36×20×5 mm ≈ 450 mAh [I]'))
V.guardar()
if not A['sin_render']:
    V.renders(hero_dir=(-0.55, -1.0, 0.30), muestras=A['muestras'])
    V.guardar()
print('[ok] clip')
