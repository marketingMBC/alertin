# WOKY «Pebble» · disco Ø108 × 30 mm, anillo de luz alrededor de la cara, PTT en arco sobre el canto izquierdo,
# clip de chaleco. Electrónica del producto v2 (RADIO-INTELIGENTE.md §2.3).
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b -P variante_pebble.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_build import *

A = args()
V = Variante('pebble'); M = V.M
N = 'pebble'

# ---------------------------------------------------------------- parámetros
R_EXT = 54.0                      # Ø108
o = circ(0, 0, R_EXT)
y0, y1, ys = -15.0, 15.0, 9.0      # espesor 30; la tapa trasera mide 6 mm
RF, CH = 5.0, 2.5
w = MEC['pared']
ang = lambda a, r: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
R_JEFE = R_EXT - (w + 7.0)
JEFES = [ang(0, R_JEFE), ang(230, R_JEFE), ang(310, R_JEFE)]     # 3 tornillos, lejos de antenas, NFC y PTT
PARL = (0.0, 6.0)                 # centro del parlante 40 mm
NFC = (0.0, -31.0)                # centro de la bobina NFC
CARA_R, CARA_PEST = 47.45, 48.7
CLIP_T = [(-6.0, -24.0), (6.0, -24.0)]

# ---------------------------------------------------------------- carcasa
fr, ta = cuerpo_estandar(N, o, y0, y1, ys, RF, CH, JEFES)
# abertura de la cara de cristal
restar(fr, cil('_abertura', 0, 0, CARA_R + 0.15, y0 - 1, y0 + w + 0.6, k=128))
# PTT en arco: canto izquierdo, 45° de arco (≈ 42 mm), se aprieta con guante
restar(fr, sector('_ptt_hueco', 0, 0, 47.6, 57, 167.5, 212.5, -7.0, 3.6, n=64))
# puertos de micrófono (Ø1,0) en el canto superior, a ±12,5 mm (25 mm entre sí)
mics = [(-12.5, math.sqrt(47.5 ** 2 - 12.5 ** 2)), (12.5, math.sqrt(47.5 ** 2 - 12.5 ** 2))]
cort = []
for i, (x, z) in enumerate(mics):
    d = Vector((x, 0, z)).normalized()
    cort.append(cil_eje('_mic%d' % i, (d.x * 47.0, 5.5, d.z * 47.0), (d.x * 57.0, 5.5, d.z * 57.0), 0.5, k=16))
restar(fr, *cort)
# tapa: columnas con inserto para el clip + pasadas de los pines pogo de carga
columnas_inserto_tapa(ta, CLIP_T, ys, y1)
restar(ta, *[cil('_pogo%d' % i, x, -40, 1.25, ys - 1, y1 + 1, k=24) for i, x in enumerate((-6, 6))])
# marca de los contactos de carga (bajo relieve 0,4 mm)
restar(ta, anillo('_marca_pogo', O(0, -40, 22, 8, 4), 0, 0.8, y1 - 0.4, y1 + 1, k=12))

V.pieza(fr, M['naranja_pastel'], (-90, 0, 0), 'ASA naranja pastel · cara a la vista hacia arriba', -6)
V.pieza(ta, M['arena'], (-90, 0, 0), 'ASA arena · cara trasera sobre la cama', 3.4)

# cara de cristal (PETG translúcido esmerilado): rejilla, ALERTÍN en bajo relieve, ícono NFC en relieve
cara = lente(N + '-cara', 0, 0, CARA_R, CARA_PEST, y0, w)
trasladar(cara, (0, 0.0, 0))
restar(cara, *grilla_agujeros('_rej', PARL[0], PARL[1], 14.0, 3.0, 1.6, y0 - 1, y0 + w + 2, k=12))
txt = texto_malla('_marca', 'ALERTÍN', 3.6, 0, 33.0, y0 - 1, y0 + 0.6)
restar(cara, txt)
pintar_caras(cara, M['negro'], lambda c: c.y > y0 + 0.05 and c.y < y0 + 0.65 and abs(c.x) < 16 and 28 < c.z < 38)
sumar(cara, icono_nfc('_nfc', NFC[0] - 1.5, NFC[1], y0 - 0.5, y0 + 0.1))
V.pieza(cara, M['translucido'], (-90, 0, 0), 'PETG translúcido natural · cara a la vista hacia arriba', -5)

# máscara negra: tapa la vista de la electrónica y deja ver solo la banda de luz (r 44-47,5)
mas = cil(N + '-mascara', 0, 0, 44.0, y0 + w + 1.25, y0 + w + 2.05, k=128)
restar(mas, *grilla_agujeros('_rejm', PARL[0], PARL[1], 14.0, 3.0, 2.4, y0, y0 + 6, k=12))
V.pieza(mas, M['negro'], (-90, 0, 0), 'PETG negro · plano', -4.3)

# PTT en arco con pestaña interior que lo retiene
p1 = sector(N + '-ptt', 0, 0, 49.5, 51.4, 164, 216, -6.7, 1.0, n=64)        # pestaña bajo el chaflán del reborde
sumar(p1, sector('_pttcap', 0, 0, 51.3, 54.9, 168, 212, -6.7, 3.3, n=64))
V.pieza(p1, M['naranja'], (90, 0, 0), 'ASA naranja · acostado sobre su cara plana (y-)', -1.2)

cam = camara_parlante(N + '-camara-parlante', PARL[0], PARL[1], 20.2, y0 + 4.4, -0.8)
V.pieza(cam, M['negro'], (-90, 0, 0), 'PETG negro · fondo sobre la cama', -1.8)

clip = clip_chaleco(N + '-clip', 0, -32, 34, y1 + 0.05, tornillos=CLIP_T, lengua_desde=-14)
V.pieza(clip, M['negro'], (0, 90, 0), 'PETG negro · de canto (perfil en U sobre la cama)', 5.0)

# ---------------------------------------------------------------- electrónica (producto v2)
E = V.e
yf = y0 + w + 2.1                                  # detrás de la máscara
E(sector('Anillo LED (14× WS2812-2020)', 0, 0, 45.0, 47.0, -60, 240, -10.4, -10.2, n=96), M['pcb'], -3.7)
leds = []
for i in range(14):
    a = -60 + 300 * (i + 0.5) / 14
    x, z = ang(a, 46.0)
    l = caja('_led%d' % i, x - 1, x + 1, -11.3, -10.4, z - 1, z + 1, r=0.2)
    girar(l, 'Y', -a, (x, 0, z)); leds.append(l)
E(unir_objetos(leds, 'LEDs del anillo'), M['led'], -3.9, etiqueta=False, hero=True)
E(anillo('Bobina NFC 26×14', O(NFC[0], NFC[1], 26, 14, 3), 0, 1.6, -10.7, -10.5), M['cobre'], -3.3)
E(caja('Ferrita NFC', NFC[0] - 14, NFC[0] + 14, -10.45, -10.15, NFC[1] - 8, NFC[1] + 8, r=1.5), M['ferrita'], -3.0, etiqueta=False)
sp = cil('Parlante 40 mm', PARL[0], PARL[1], 20.0, -10.6, -5.2, k=64)
sumar(sp, cil('_iman', PARL[0], PARL[1], 9.0, -5.3, -2.2, k=48))
E(sp, M['parlante'], -2.4)
pcb = cil('PCB principal', 0, 0, 46.0, -0.4, 1.2, k=128)
intersectar(pcb, caja('_corte', -60, 60, -5, 5, -60, 10.0))   # zona de antenas libre de cobre sobre z=10
restar(pcb, *[cil('_mue%d' % i, x, z, 4.3, -3, 3, k=32) for i, (x, z) in enumerate(JEFES)])
E(pcb, M['pcb'], 0)
# cara delantera de la PCB
E(caja('Controlador NFC PN7150', -2.5, 2.5, -1.3, -0.45, -29.5, -24.5), M['negro'], -0.6, etiqueta=False)
sw = caja('Pulsador PTT (lateral)', -46.0, -42.0, -2.4, -0.45, -3.0, 3.0)
sumar(sw, caja('_vastago', -48.2, -45.9, -1.9, -0.95, -1.0, 1.0))
E(sw, M['metal'], -0.6)
# cara trasera de la PCB
E(caja('ESP32-S3-MINI-1U', -38.7, -23.3, 1.25, 3.65, -5.7, 9.7), M['metal'], 0.7)
E(caja('Módem 4G Cat-1', 22.15, 39.85, 1.25, 3.65, -5.9, 9.9), M['metal'], 0.7)
E(caja('LoRa SX1262 (opcional)', 4.5, 17.5, 1.25, 3.25, -3.0, 9.5), M['metal'], 0.7)
E(caja('Elemento seguro ATECC608C', -9.5, -6.5, 1.25, 1.85, 5.0, 7.0), M['negro'], 0.7)
E(caja('Amplificador MAX98357A', -15.5, -12.5, 1.25, 2.15, -0.5, 2.5), M['negro'], 0.7, etiqueta=False)
E(caja('Medidor MAX17048', -17.0, -15.0, 1.25, 1.85, 5.0, 7.0), M['negro'], 0.7, etiqueta=False)
E(caja('Cargador (pogo)', 19.0, 23.0, 1.25, 2.25, -26.0, -22.0), M['negro'], 0.7, etiqueta=False)
E(caja('Batería LiPo 38×28×7', -22.0, 16.0, 1.6, 8.6, -32.0, -4.0, r=2.0), M['bateria'], 1.8)
E(unir_objetos([cil('_pg%d' % i, x, -40, 1.0, 1.25, y1 - 0.3, k=16) for i, x in enumerate((-6, 6))], 'Pines pogo de carga'), M['metal'], 2.2)
# antenas FPC pegadas al canto superior, lejos de la mano, la batería y la PCB
E(sector('Antena LTE (FPC)', 0, 0, 51.3, 51.6, 70, 110, -7.0, 1.0, n=48), M['kapton'], -1.0)
E(sector('Antena WiFi/BT 2,4 GHz (FPC)', 0, 0, 51.3, 51.6, 130, 150, -7.0, 1.0, n=24), M['kapton'], -1.0)
E(sector('Antena LoRa 915 MHz (FPC)', 0, 0, 51.3, 51.6, 30, 50, -7.0, 1.0, n=24), M['kapton'], -1.0)
mm = []
for i, (x, z) in enumerate(mics):
    d = Vector((x, 0, z)).normalized(); t = Vector((d.z, 0, -d.x))
    c = Vector((x, 0, z))
    m = caja('Micrófono MEMS %d' % (i + 1), -1.75, 1.75, 4.2, 6.8, -0.5, 0.5, r=0.2)
    girar(m, 'Y', -math.degrees(math.atan2(d.z, d.x)) + 90); trasladar(m, (c.x, 0, c.z))
    E(m, M['metal'], 0.4, etiqueta=(i == 0))

# luz del anillo para el render (franja emisiva continua detrás de la pestaña de la cara)
luz = sector('Luz del anillo (render)', 0, 0, 45.2, 47.2, -60, 240, -11.5, -11.35, n=96)
asignar(luz, M['led']); mover_a(luz, V.c_ren); V.extra_hero.append(luz)

# ---------------------------------------------------------------- verificación, medidas, exportación
V.verificar_y_exportar()
V.medir([
    ('NFC ↔ antena LTE', 'Bobina NFC 26×14', 'Antena LTE (FPC)', '≥ 15'),
    ('NFC ↔ antena WiFi/BT', 'Bobina NFC 26×14', 'Antena WiFi/BT 2,4 GHz (FPC)', '≥ 15'),
    ('NFC ↔ antena LoRa', 'Bobina NFC 26×14', 'Antena LoRa 915 MHz (FPC)', '≥ 15'),
    ('NFC ↔ parlante (imán)', 'Bobina NFC 26×14', 'Parlante 40 mm', '≥ 10'),
    ('NFC ↔ batería', 'Bobina NFC 26×14', 'Batería LiPo 38×28×7', '≥ 10 o ferrita'),
    ('NFC ↔ LED más cercano', 'Bobina NFC 26×14', 'LEDs del anillo', '≥ 10'),
    ('Micrófono 1 ↔ micrófono 2 (borde a borde; centros a 25)', 'Micrófono MEMS 1', 'Micrófono MEMS 2', '20-40 entre centros'),
    ('Micrófono ↔ parlante', 'Micrófono MEMS 1', 'Parlante 40 mm', 'máximo posible'),
    ('Módem ↔ batería', 'Módem 4G Cat-1', 'Batería LiPo 38×28×7', '≥ 5 + PCB entre medio'),
    ('Antena LTE ↔ PCB', 'Antena LTE (FPC)', 'PCB principal', '≥ 15'),
    ('Antena WiFi ↔ PCB', 'Antena WiFi/BT 2,4 GHz (FPC)', 'PCB principal', '≥ 15'),
    ('Antena LoRa ↔ PCB', 'Antena LoRa 915 MHz (FPC)', 'PCB principal', '≥ 15'),
    ('Antena LTE ↔ antena WiFi', 'Antena LTE (FPC)', 'Antena WiFi/BT 2,4 GHz (FPC)', 'máximo'),
    ('Antena LTE ↔ antena LoRa', 'Antena LTE (FPC)', 'Antena LoRa 915 MHz (FPC)', 'máximo'),
    ('Antenas ↔ batería', 'Antena LTE (FPC)', 'Batería LiPo 38×28×7', 'máximo'),
])
V.colisiones(extra=[('Anillo LED (14× WS2812-2020)', 'LEDs del anillo'), (N + '-frente', N + '-trasera'), (N + '-frente', N + '-cara')])
V.tam_etiqueta = 3.6
V.explotar(paso=21.0)
V.informe(dict(dimensiones_mm=[108, 108, 30], bobina_bajo_superficie_mm=round(-10.7 - y0, 1), mic_centros_mm=25.0, bateria='38×28×7 mm ≈ 1.000 mAh [I]'))
V.guardar()
if not A['sin_render']:
    V.renders(muestras=A['muestras'])
    V.guardar()
print('[ok] pebble')
