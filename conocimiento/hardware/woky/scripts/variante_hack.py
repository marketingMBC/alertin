# WOKY «Hack v0» · carcasa que envuelve una ESP32-S3-BOX-3 real (61 × 66 × 16,6 mm, ficha de Espressif) y le suma
# PTT industrial de 22 mm, lector NFC PN532 (módulo V3, 42,7 × 40,4 × 4 mm), batería con cargador y anillo LED.
# Es lo que se imprime el 12-13 dic para el Hack CChC. Estadio 82 × 200 × 46 mm.
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b -P variante_hack.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_build import *

A = args()
V = Variante('hack'); M = V.M
N = 'hack'

# ---------------------------------------------------------------- cotas de compra (fuente en DISENO-WOKY.md)
BOX3 = dict(W=61.0, H=66.0, D=16.6, R=8.0)       # [V] ficha Espressif 61×66×16,6; radio de esquina [I]
PN532 = dict(W=42.7, H=40.4, D=4.0)              # [V snippet] revendedores; Elechouse V4 = misma forma que V3
HOLG = 0.3                                       # holgura por lado alrededor de la BOX-3
VENTANA_MARGEN = 2.0                             # cuánto tapa el marco el borde de la BOX-3 (parámetro: si tapa los micrófonos, bajarlo)

# ---------------------------------------------------------------- parámetros
o = O(0, 100, 82, 200, 41)                       # semicírculos con centro en z=41 y z=159
y0, y1, ys = -23.0, 23.0, 16.0
RF, CH = 6.0, 3.0
w = MEC['pared']
BOXC = (0.0, 99.0)                               # centro de la BOX-3 (z 66-132)
NFC = (0.0, 165.0)                               # centro del PN532 (z 144,8-185,2)
PTT = (0.0, 30.0)
LENTE_R, LENTE_PEST = 24.0, 26.5
JEFES = [(-29.8, 30.0), (29.8, 30.0), (-31.8, 140.0), (31.8, 140.0)]
CLIP_T = [(-6.0, 60.0), (6.0, 60.0)]
POSTES = [(-27.0, 75.0), (27.0, 75.0), (-27.0, 123.0), (27.0, 123.0)]
y_box0 = y0 + w + 0.2                            # cara de la BOX-3 (0,2 mm de espuma contra el marco)
y_box1 = y_box0 + BOX3['D']

# ---------------------------------------------------------------- carcasa
fr, ta = cuerpo_estandar(N, o, y0, y1, ys, RF, CH, JEFES)
# marco que ubica la BOX-3 (pared 1,4 mm, 5 mm de alto) y bolsillo del PN532
sumar(fr, anillo('_marco_box', O(BOXC[0], BOXC[1], BOX3['W'] + 2 * HOLG, BOX3['H'] + 2 * HOLG, BOX3['R'] + HOLG), -1.4, 0, y0 + w - 0.2, y0 + w + 5.0, k=16),
      anillo('_marco_nfc', O(NFC[0], NFC[1], PN532['W'] + 0.6, PN532['H'] + 0.6, 1.0), -1.6, 0, y0 + w - 0.2, y0 + w + 2.6, k=8))
restar(fr,
       prisma('_ventana', O(BOXC[0], BOXC[1], BOX3['W'] - 2 * VENTANA_MARGEN, BOX3['H'] - 2 * VENTANA_MARGEN, BOX3['R'] - 1.0), y0 - 1, y0 + w + 0.5, k=16),
       cil('_lente', PTT[0], PTT[1], LENTE_R + 0.15, y0 - 1, y0 + w + 0.6, k=128),
       *[cil('_mic%d' % i, x, BOXC[1] + BOX3['H'] / 2 - 1.0, 0.75, y0 - 1, y0 + w + 1, k=16) for i, x in enumerate((-9, 9))],
       prisma_x('_usb', 11.5, 106.5, 3.8, 9.6, 1.7, 31.5, 44.0),          # USB-C del cargador, costado derecho
       prisma_x('_interruptor', -3.0, 128.0, 2.8, 9.0, 1.2, 33.0, 44.0))   # interruptor deslizante, costado derecho
restar(fr, texto_malla('_marca', 'ALERTÍN', 4.2, 0, 138.6, y0 - 1, y0 + 0.6))
pintar_caras(fr, M['negro'], lambda c: y0 + 0.05 < c.y < y0 + 0.65 and abs(c.x) < 18 and 133 < c.z < 144)
sumar(fr, icono_nfc('_nfc', NFC[0] - 2.0, NFC[1], y0 - 0.5, y0 + 0.1, esc=1.5))
# tapa: postes que empujan la BOX-3 contra el marco (con 0,4 mm para espuma) + columnas del clip
sumar(ta, *[cil('_poste%d' % i, x, z, 3.0, y_box1 + 0.4, y1 - w + 0.2, k=32) for i, (x, z) in enumerate(POSTES)])
columnas_inserto_tapa(ta, CLIP_T, ys, y1)
V.pieza(fr, M['naranja_pastel'], (-90, 0, 0), 'ASA naranja pastel · cara a la vista hacia arriba', -6)
V.pieza(ta, M['arena'], (-90, 0, 0), 'ASA arena · cara trasera sobre la cama', 3.4)
le = lente(N + '-lente', PTT[0], PTT[1], LENTE_R, LENTE_PEST, y0, w, hueco_r=11.15)
V.pieza(le, M['translucido'], (-90, 0, 0), 'PETG translúcido natural · cara a la vista hacia arriba', -5)
clip = clip_chaleco(N + '-clip', 0, 54, 150, y1 + 0.05, tornillos=CLIP_T, lengua_desde=70)
V.pieza(clip, M['negro'], (0, 90, 0), 'PETG negro · de canto (perfil en U sobre la cama)', 5.0)

# ---------------------------------------------------------------- electrónica (compras del hack)
E = V.e
bx = prisma('ESP32-S3-BOX-3', O(BOXC[0], BOXC[1], BOX3['W'], BOX3['H'], BOX3['R']), y_box0, y_box1, k=16)
E(bx, M['box3'], -2.6, hero=True)
pant = plano_imagen('Pantalla BOX-3 (render)', BOXC[0], BOXC[1] + 4.0, 48.96, 36.72, y_box0 - 0.02, IMG_MARCA, 2.2)
mover_a(pant, V.c_ren); V.extra_hero.append(pant)
E(caja('ESP32-S3-BOX-3-BREAD [I]', -30.5, 30.5, -15.6, -4.2, 48.0, 65.6, r=1.0), M['pcb'], -1.4)
pn = caja('Lector NFC PN532 V3', NFC[0] - PN532['W'] / 2, NFC[0] + PN532['W'] / 2, y0 + w + 0.2, y0 + w + 1.8, NFC[1] - PN532['H'] / 2, NFC[1] + PN532['H'] / 2, r=1.0)
sumar(pn, caja('_chip', -5, 5, y0 + w + 1.75, y0 + w + 3.0, NFC[1] - 12, NFC[1] - 2),
      caja('_header', -10.2, 10.2, y0 + w + 1.75, y0 + w + 4.2, NFC[1] - PN532['H'] / 2 + 0.6, NFC[1] - PN532['H'] / 2 + 3.2))
E(pn, M['pcb'], -3.3)
E(caja('Ferrita NFC', NFC[0] - 22, NFC[0] + 22, y0 + w + 4.4, y0 + w + 4.7, NFC[1] - 21, NFC[1] + 21, r=1.5), M['ferrita'], -2.4)
bot = cil('Botón PTT industrial 22 mm', PTT[0], PTT[1], 15.0, y0 - 2.5, y0, k=64)           # bisel
sumar(bot, cil('_cap', PTT[0], PTT[1], 11.0, y0 - 4.5, y0 - 2.45, k=64))
E(bot, M['negro'], -7.2, hero=True)
cap = cil('Tapa PTT naranja', PTT[0], PTT[1], 10.6, y0 - 4.55, y0 - 2.5, k=64)
E(cap, M['naranja'], -7.6, etiqueta=False, hero=True)
cuerpo = cil('Cuerpo y contacto del PTT [I]', PTT[0], PTT[1], 13.0, y0 + w + 1.25, 17.0, k=48)
E(cuerpo, M['metal'], -1.0)
E(anillo('Tuerca PTT', circ(PTT[0], PTT[1], 15.0), 0, 3.6, y0 + w + 1.25, y0 + w + 4.2, k=24), M['metal'], -2.0, etiqueta=False)
E(anillo('Anillo LED 16× WS2812 (Ø44,5)', circ(PTT[0], PTT[1], 22.25), 0, 6.5, y0 + w + 2.05, y0 + w + 3.65, k=24), M['pcb'], -3.7)
leds = []
for i in range(16):
    a = math.radians(360 * i / 16); x, z = PTT[0] + 19.0 * math.cos(a), PTT[1] + 19.0 * math.sin(a)
    leds.append(caja('_led%d' % i, x - 1.2, x + 1.2, y0 + w + 1.25, y0 + w + 2.05, z - 1.2, z + 1.2, r=0.2))
E(unir_objetos(leds, 'LEDs del anillo'), M['led'], -3.9, etiqueta=False, hero=True)
E(caja('Batería LiPo 40×60×8', -20.0, 20.0, 7.0, 15.0, 69.0, 129.0, r=2.0), M['bateria'], 1.8)
cg = caja('Cargador/elevador 5 V con USB-C [I]', 20.5, 33.0, 8.0, 10.0, 95.0, 118.0, r=0.5)
sumar(cg, prisma_x('_usbc', 11.5, 106.5, 3.0, 8.6, 1.2, 31.0, 38.0, k=8))
E(cg, M['pcb'], 1.0)
E(caja('Interruptor deslizante [I]', 31.0, 38.6, -5.0, -1.0, 124.5, 131.5, r=0.5), M['metal'], -1.0)

luz = anillo('Luz del anillo (render)', circ(PTT[0], PTT[1], 23.0), 0, 8.5, y0 + w + 1.22, y0 + w + 1.28, k=32)
asignar(luz, M['led']); mover_a(luz, V.c_ren); V.extra_hero.append(luz)

# ---------------------------------------------------------------- cierre
V.verificar_y_exportar()
V.medir([
    ('PN532 ↔ BOX-3 (antena WiFi dentro de la BOX-3)', 'Lector NFC PN532 V3', 'ESP32-S3-BOX-3', '≥ 10 (TI) / 15 (Espressif)'),
    ('PN532 ↔ batería', 'Lector NFC PN532 V3', 'Batería LiPo 40×60×8', '≥ 10'),
    ('PN532 ↔ cargador', 'Lector NFC PN532 V3', 'Cargador/elevador 5 V con USB-C [I]', '≥ 10'),
    ('PN532 ↔ interruptor', 'Lector NFC PN532 V3', 'Interruptor deslizante [I]', '≥ 10'),
    ('PN532 ↔ anillo LED', 'Lector NFC PN532 V3', 'Anillo LED 16× WS2812 (Ø44,5)', '≥ 10'),
    ('BOX-3 ↔ carcasa frontal (holgura mínima)', 'ESP32-S3-BOX-3', N + '-frente', '0,2-0,3'),
    ('BOX-3 ↔ postes de la tapa (espuma)', 'ESP32-S3-BOX-3', N + '-trasera', '0,4'),
    ('BOX-3 ↔ batería', 'ESP32-S3-BOX-3', 'Batería LiPo 40×60×8', '≥ 5'),
    ('Cuerpo PTT ↔ tapa', 'Cuerpo y contacto del PTT [I]', N + '-trasera', '≥ 2'),
    ('Cuerpo PTT ↔ BREAD', 'Cuerpo y contacto del PTT [I]', 'ESP32-S3-BOX-3-BREAD [I]', '≥ 2'),
])
V.colisiones(extra=[(N + '-frente', N + '-trasera'), (N + '-frente', N + '-lente'),
                    ('Botón PTT industrial 22 mm', 'Tapa PTT naranja'), ('Botón PTT industrial 22 mm', N + '-lente'),
                    ('Botón PTT industrial 22 mm', N + '-frente'), ('Cuerpo y contacto del PTT [I]', N + '-lente'),
                    ('Cuerpo y contacto del PTT [I]', 'Tuerca PTT'), ('Tuerca PTT', N + '-lente'),
                    ('Anillo LED 16× WS2812 (Ø44,5)', 'LEDs del anillo'), ('Lector NFC PN532 V3', 'Ferrita NFC')])
V.tam_etiqueta = 4.2
V.dir_explotada = (-1.0, -0.45, 0.35)
V.explotar(paso=20.0)
V.informe(dict(dimensiones_mm=[82, 200, 46], box3_mm=[BOX3['W'], BOX3['H'], BOX3['D']], holgura_box3_mm=HOLG,
               pn532_mm=[PN532['W'], PN532['H'], PN532['D']], ventana_margen_mm=VENTANA_MARGEN,
               bateria='40×60×8 mm ≈ 2.500 mAh [I]'))
V.guardar()
if not A['sin_render']:
    V.renders(hero_dir=(-0.5, -1.0, 0.28), muestras=A['muestras'])
    V.guardar()
print('[ok] hack')
