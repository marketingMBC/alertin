# WOKY «Classic» · walkie vertical tipo estadio 62 × 136 (+ joroba de antena hasta 145) × 32 mm.
# PTT lateral izquierdo, antenas internas en el abultamiento superior, lente de luz alrededor del parlante.
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b -P variante_classic.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_build import *

A = args()
V = Variante('classic'); M = V.M
N = 'classic'

# ---------------------------------------------------------------- parámetros
o = O(0, 68, 62, 136, 31)                     # estadio: semicírculos con centro en z=31 y z=105
y0, y1, ys = -16.0, 16.0, 10.0
RF, CH = 5.0, 2.5
w = MEC['pared']
JOROBA = O(0, 130, 40, 30, 15)                # abultamiento superior: alberga LTE (adelante) y LoRa (atrás)
PARL = (0.0, 40.0)
NFC = (0.0, 84.0)
LENTE_R, LENTE_PEST = 23.0, 25.0
JEFES = [(-10.9, 12.1), (10.9, 12.1), (-21.5, 108.8), (21.5, 108.8)]
CLIP_T = [(-6.0, 36.0), (6.0, 36.0)]
MICS = [(-12.0, 100.0), (12.0, 100.0)]

# ---------------------------------------------------------------- carcasa
fr, ta = cuerpo_estandar(N, o, y0, y1, ys, RF, CH, JEFES)
# joroba de antena: losa redondeada unida y vaciada (pared 2,2 mm)
sumar(fr, losa('_joroba', JOROBA, -13.0, 7.0, 4.0, 4.0))
# el vaciado baja hasta z=107 para abrirse a la cavidad principal (si no, queda un hueco cerrado dentro de la pared)
restar(fr, losa('_joroba_in', O(0, 124.9, 40 - 2 * w, 35.8, 15 - w), -13.0 + w, 7.0 - w, 1.8, 1.8))
# lente de luz alrededor del parlante
restar(fr, cil('_abertura', PARL[0], PARL[1], LENTE_R + 0.15, y0 - 1, y0 + w + 0.6, k=128))
# PTT lateral izquierdo (36 × 12 mm, para guante)
restar(fr, prisma_x('_ptt_hueco', -4.0, 80.0, 12.0, 36.0, 6.0, -34.0, -27.0))
# micrófonos al frente, arriba (24 mm entre sí), lejos del parlante
restar(fr, *[cil('_mic%d' % i, x, z, 0.5, y0 - 1, y0 + w + 1, k=16) for i, (x, z) in enumerate(MICS)])
# USB-C abajo
restar(fr, prisma_z('_usb', 0, -1.3, 9.4, 3.8, 1.7, -2.0, 7.0))
# ALERTÍN en bajo relieve abajo, ícono NFC en relieve sobre la bobina
restar(fr, texto_malla('_marca', 'ALERTÍN', 3.6, 0, 11.0, y0 - 1, y0 + 0.6))
pintar_caras(fr, M['negro'], lambda c: y0 + 0.05 < c.y < y0 + 0.65 and abs(c.x) < 12 and 8.3 < c.z < 13.8)
sumar(fr, icono_nfc('_nfc', NFC[0] - 1.5, NFC[1], y0 - 0.5, y0 + 0.1, esc=1.1))
columnas_inserto_tapa(ta, CLIP_T, ys, y1)
V.pieza(fr, M['naranja_pastel'], (-90, 0, 0), 'ASA naranja pastel · cara a la vista hacia arriba', -6)
V.pieza(ta, M['arena'], (-90, 0, 0), 'ASA arena · cara trasera sobre la cama', 3.4)

le = lente(N + '-lente', PARL[0], PARL[1], LENTE_R, LENTE_PEST, y0, w)
restar(le, *grilla_agujeros('_rej', PARL[0], PARL[1], 15.0, 3.0, 1.6, y0 - 1, y0 + w + 2, k=12))
V.pieza(le, M['translucido'], (-90, 0, 0), 'PETG translúcido natural · cara a la vista hacia arriba', -5)
mas = cil(N + '-mascara', PARL[0], PARL[1], 20.5, y0 + w + 1.25, y0 + w + 2.05, k=96)
restar(mas, *grilla_agujeros('_rejm', PARL[0], PARL[1], 15.0, 3.0, 2.4, y0, y0 + 6, k=12))
V.pieza(mas, M['negro'], (-90, 0, 0), 'PETG negro · plano', -4.3)

pt = prisma_x(N + '-ptt', -4.0, 80.0, 11.4, 35.4, 5.7, -32.0, -28.5)
sumar(pt, prisma_x('_pest', -4.5, 80.0, 13.4, 39.4, 6.7, -28.6, -27.0))
V.pieza(pt, M['naranja'], (0, 90, 0), 'ASA naranja · pestaña sobre la cama', -1.2)
cam = camara_parlante(N + '-camara-parlante', PARL[0], PARL[1], 20.2, y0 + 4.4, -1.8)
V.pieza(cam, M['negro'], (-90, 0, 0), 'PETG negro · fondo sobre la cama', -1.8)
tp = prisma_z(N + '-tapon-usb', 0, -1.3, 8.8, 3.2, 1.4, -0.05, 3.0)
sumar(tp, prisma_z('_tpf', 0, -1.3, 13.0, 6.5, 3.0, -1.9, 0.0))
V.pieza(tp, M['negro'], (0, 0, 0), 'TPU 95A negro · pestaña sobre la cama', -0.2)
clip = clip_chaleco(N + '-clip', 0, 30, 110, y1 + 0.05, tornillos=CLIP_T, lengua_desde=46)
V.pieza(clip, M['negro'], (0, 90, 0), 'PETG negro · de canto (perfil en U sobre la cama)', 5.0)

# ---------------------------------------------------------------- electrónica
E = V.e
E(anillo('Anillo LED (12× WS2812-2020)', circ(PARL[0], PARL[1], 23.8), 0, 2.0, -11.4, -11.2, k=24), M['pcb'], -3.7)
leds = []
for i in range(12):
    a = math.radians(360 * i / 12); x, z = PARL[0] + 23.0 * math.cos(a), PARL[1] + 23.0 * math.sin(a)
    leds.append(caja('_led%d' % i, x - 0.8, x + 0.8, -12.3, -11.4, z - 0.8, z + 0.8, r=0.2))
E(unir_objetos(leds, 'LEDs del anillo'), M['led'], -3.9, etiqueta=False, hero=True)
E(anillo('Bobina NFC 30×18', O(NFC[0], NFC[1], 30, 18, 3), 0, 1.6, -13.7, -13.5), M['cobre'], -3.3)
E(caja('Ferrita NFC', NFC[0] - 16, NFC[0] + 16, -13.45, -13.15, NFC[1] - 10, NFC[1] + 10, r=1.5), M['ferrita'], -3.0, etiqueta=False)
sp = cil('Parlante 40 mm', PARL[0], PARL[1], 20.0, -11.6, -6.2, k=64)
sumar(sp, cil('_iman', PARL[0], PARL[1], 9.0, -6.3, -3.2, k=48))
E(sp, M['parlante'], -2.4)
pcb = prisma('PCB principal', O(0, 54.5, 50, 81, 6), -1.4, 0.2, k=12)
restar(pcb, *[cil('_mue%d' % i, x, z, 4.3, -3, 3, k=32) for i, (x, z) in enumerate(JEFES)])
E(pcb, M['pcb'], 0)
E(caja('Controlador NFC PN7150', -2.5, 2.5, -2.3, -1.45, 77.5, 82.5), M['negro'], -0.6, etiqueta=False)
sw = caja('Pulsador PTT (lateral)', -25.0, -22.0, -4.4, -1.45, 77.0, 83.0)
sumar(sw, caja('_vastago', -26.0, -24.9, -3.4, -2.4, 79.0, 81.0))
E(sw, M['metal'], -0.6)
E(caja('Conector USB-C', -4.5, 4.5, -2.9, 0.3, 6.6, 14.0, r=1.2), M['metal'], -0.6)
E(caja('Módem 4G Cat-1', 1.15, 18.85, 0.25, 2.65, 78.1, 93.9), M['metal'], 0.7)
E(caja('ESP32-S3-MINI-1U', -20.7, -5.3, 0.25, 2.65, 78.3, 93.7), M['metal'], 0.7)
E(caja('LoRa SX1262 (opcional)', -20.5, -7.5, 0.25, 2.25, 61.5, 74.5), M['metal'], 0.7)
E(caja('Elemento seguro ATECC608C', 12.5, 15.5, 0.25, 0.85, 69.0, 71.0), M['negro'], 0.7)
E(caja('Amplificador MAX98357A', 12.5, 15.5, 0.25, 1.15, 62.5, 65.5), M['negro'], 0.7, etiqueta=False)
E(caja('Cargador + medidor', 8.0, 14.0, 0.25, 1.25, 20.0, 26.0), M['negro'], 0.7, etiqueta=False)
E(caja('Batería LiPo 42×50×7', -21.0, 21.0, 2.8, 9.8, 18.0, 68.0, r=2.0), M['bateria'], 1.8)
E(caja('Antena LTE (FPC)', -14.0, 14.0, -10.6, -10.3, 126.0, 136.0), M['kapton'], -1.0)
E(caja('Antena LoRa 915 MHz (FPC)', -14.0, 14.0, 4.2, 4.5, 126.0, 136.0), M['kapton'], 1.0)
E(caja('Antena WiFi/BT 2,4 GHz (FPC)', -8.0, 8.0, -13.5, -13.2, 110.0, 116.0), M['kapton'], -1.6)
for i, (x, z) in enumerate(MICS):
    E(caja('Micrófono MEMS %d' % (i + 1), x - 1.75, x + 1.75, -13.6, -12.6, z - 1.3, z + 1.3, r=0.2), M['metal'], -2.0, etiqueta=(i == 0))

luz = anillo('Luz del anillo (render)', circ(PARL[0], PARL[1], 23.0), 0, 2.2, -12.55, -12.42, k=24)
asignar(luz, M['led']); mover_a(luz, V.c_ren); V.extra_hero.append(luz)

# ---------------------------------------------------------------- cierre
V.verificar_y_exportar()
V.medir([
    ('NFC ↔ antena LTE', 'Bobina NFC 30×18', 'Antena LTE (FPC)', '≥ 15'),
    ('NFC ↔ antena WiFi/BT', 'Bobina NFC 30×18', 'Antena WiFi/BT 2,4 GHz (FPC)', '≥ 15'),
    ('NFC ↔ antena LoRa', 'Bobina NFC 30×18', 'Antena LoRa 915 MHz (FPC)', '≥ 15'),
    ('NFC ↔ parlante (imán)', 'Bobina NFC 30×18', 'Parlante 40 mm', '≥ 10'),
    ('NFC ↔ batería', 'Bobina NFC 30×18', 'Batería LiPo 42×50×7', '≥ 10 o ferrita'),
    ('NFC ↔ LED más cercano', 'Bobina NFC 30×18', 'LEDs del anillo', '≥ 10'),
    ('NFC ↔ módem (detrás de la ferrita)', 'Bobina NFC 30×18', 'Módem 4G Cat-1', 'ferrita entre medio'),
    ('Micrófono 1 ↔ micrófono 2 (borde a borde; centros a 24)', 'Micrófono MEMS 1', 'Micrófono MEMS 2', '20-40 entre centros'),
    ('Micrófono ↔ parlante', 'Micrófono MEMS 1', 'Parlante 40 mm', 'máximo posible'),
    ('Módem ↔ batería', 'Módem 4G Cat-1', 'Batería LiPo 42×50×7', '≥ 10'),
    ('Antena LTE ↔ PCB', 'Antena LTE (FPC)', 'PCB principal', '≥ 15'),
    ('Antena WiFi ↔ PCB', 'Antena WiFi/BT 2,4 GHz (FPC)', 'PCB principal', '≥ 15'),
    ('Antena LoRa ↔ PCB', 'Antena LoRa 915 MHz (FPC)', 'PCB principal', '≥ 15'),
    ('Antena LTE ↔ antena LoRa', 'Antena LTE (FPC)', 'Antena LoRa 915 MHz (FPC)', 'máximo'),
    ('Antena LTE ↔ antena WiFi', 'Antena LTE (FPC)', 'Antena WiFi/BT 2,4 GHz (FPC)', 'máximo'),
    ('Antenas ↔ batería', 'Antena WiFi/BT 2,4 GHz (FPC)', 'Batería LiPo 42×50×7', 'máximo'),
])
V.colisiones(extra=[('Anillo LED (12× WS2812-2020)', 'LEDs del anillo'), (N + '-frente', N + '-trasera'),
                    (N + '-frente', N + '-lente'), (N + '-frente', N + '-tapon-usb'), ('PCB principal', 'Conector USB-C')])
V.tam_etiqueta = 3.4
V.dir_explotada = (-1.0, -0.42, 0.40)
V.explotar(paso=21.0)
V.informe(dict(dimensiones_mm=[62, 145, 32], bobina_bajo_superficie_mm=round(-13.7 - y0, 1), mic_centros_mm=24.0,
               bateria='42×50×7 mm ≈ 2.200 mAh [I]'))
V.guardar()
if not A['sin_render']:
    V.renders(hero_dir=(-0.62, -1.0, 0.30), muestras=A['muestras'])
    V.guardar()
print('[ok] classic')
