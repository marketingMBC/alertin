# Alertín · video hardware · escena del walkie (gancho, despiece, armado)
# Uso: Blender -b <fuentes>/walkie/walkie.blend --python walkie_escena.py -- <toma> <salida_png_prefijo> [--prueba N]
import bpy, sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_video import *
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
TOMA = argv[0] if argv else 'gancho'
SALIDA = argv[1] if len(argv) > 1 else '/tmp/alertin_'
PRUEBA = [int(v) for v in argv[argv.index('--prueba') + 1].split(',')] if '--prueba' in argv else None
FUENTE_MONT = os.environ.get('MONTSERRAT', '')

sc = bpy.context.scene
M = mats_elec()
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT') or o.name.startswith('Etiqueta'): bpy.data.objects.remove(o)

# ---------------------------------------------------------------- piezas: vacío por pieza + delta de despiece
PIEZAS = ['walkie-frente', 'walkie-trasera', 'walkie-difusor', 'walkie-clip', 'walkie-tapa-lente',
          'Lector NFC RC522', 'XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara', 'Parlante Ø36',
          'CONSULTA 22 mm (bisel)', 'Tapa CONSULTA', 'Cuerpo CONSULTA', 'Tuerca CONSULTA', 'Anillo LED 16× WS2812',
          'CAPTURA 16 mm (bisel)', 'Tapa CAPTURA', 'Cuerpo CAPTURA', 'LiPo 50×34×10', 'Amplificador MAX98357A',
          'Interruptor deslizante']
bpy.context.view_layer.update()
E = {}; DELTA = {}
for n in PIEZAS:
    b = bpy.data.objects[n]; x = bpy.data.objects.get(n + ' (explotada)')
    DELTA[n] = (centro_mundo(x) - centro_mundo(b)) if x else Vector()
for o in list(bpy.data.objects):
    if o.name.endswith('(explotada)'): bpy.data.objects.remove(o)
ocultar(bpy.data.objects['Bahía PCB Martín (códec + relé de paso)'])
for n in PIEZAS:
    b = bpy.data.objects[n]; E[n] = envolver(b, 'E·' + n)
bpy.context.view_layer.update()

# materiales de plástico para botones y tuerca
for n in ('Cuerpo CONSULTA', 'Cuerpo CAPTURA', 'Tuerca CONSULTA'):
    o = bpy.data.objects[n]; o.hide_render = False; o.hide_viewport = False
    o.data.materials.clear(); o.data.materials.append(M['negro'])
bpy.data.objects['Interruptor deslizante'].hide_render = False
bpy.data.objects['Tapa CAPTURA'].data.materials.clear(); bpy.data.objects['Tapa CAPTURA'].data.materials.append(M['tinta'])

# reemplazos detallados (se cuelgan del vacío de cada pieza)
def colgar(raiz, n, rot=(0, 0, 0), modo='XYZ'):
    raiz.parent = E[n]; raiz.location = (0, 0, 0); raiz.rotation_mode = modo; raiz.rotation_euler = rot
    ocultar(bpy.data.objects[n])
    return raiz

colgar(pn532('PN532', M), 'Lector NFC RC522')
colgar(max98357('MAX98357A', M), 'Amplificador MAX98357A')
colgar(parlante('Parlante', M), 'Parlante Ø36')
colgar(lipo('LiPo', M, (50, 10, 34)), 'LiPo 50×34×10')
ring, LEDS = anillo_led('Anillo', M); colgar(ring, 'Anillo LED 16× WS2812')
xr = colgar(xiao('XIAO', M), 'XIAO ESP32-S3 Sense (pila 15 mm)', (math.radians(-12), math.radians(90), 0), 'YXZ')
# alinear el lente de la XIAO con la ventana del modelo
bpy.context.view_layer.update()
lente_obj = bpy.data.objects['Lente cámara']
objetivo = centro_mundo(lente_obj); actual = bpy.data.objects['XIAO·lente'].matrix_world.translation
xr.location = E['XIAO ESP32-S3 Sense (pila 15 mm)'].matrix_world.inverted().to_3x3() @ (objetivo - actual) + Vector((0, 0, 0))
ocultar(lente_obj)
# el resplandor del anillo viaja con el difusor
glow = bpy.data.objects.get('Luz del anillo (render)')
if glow:
    mw = glow.matrix_world.copy(); glow.parent = E['walkie-difusor']; glow.matrix_world = mw
m_glow = bpy.data.materials.get('LED ámbar encendido')
if m_glow:
    bb = m_glow.node_tree.nodes['Principled BSDF']; bb.inputs['Emission Strength'].default_value = 7.0
    bb.inputs['Emission Color'].default_value = srgb('#FFB551')
GLOW_MAT = m_glow
bpy.context.view_layer.update()

# ---------------------------------------------------------------- radio, solapa y cable de paso
def radio(nombre, loc):
    r = vacio(nombre, loc)
    caja(nombre + '·cuerpo', (58, 36, 118), (0, 0, 59), M['gris'], 7, r, seg=5)
    caja(nombre + '·frente', (50, 2, 62), (0, -18.2, 42), M['negro'], 3, r)
    for i in range(7):
        caja(nombre + f'·rejilla{i}', (38, 1.2, 2.2), (0, -19.4, 22 + i * 6), M['acero'], 0.8, r)
    caja(nombre + '·pantalla', (34, 1.2, 16), (0, -18.8, 92), mat('Pantalla radio', '#1E2A2C', 0.1, emis=0.6, emis_hex='#9FB7AE'), 1.5, r)
    cilindro(nombre + '·antena', 5.5, 70, (14, 4, 152), 'Z', M['negro'], r2=3.8, parent=r, bevel=1)
    cilindro(nombre + '·perilla', 7, 12, (-14, 2, 124), 'Z', M['negro'], parent=r, bevel=1)
    caja(nombre + '·PTT', (4, 14, 30), (-30.5, -2, 78), M['negro'], 1.5, r)
    caja(nombre + '·tapa jack', (4, 12, 22), (30.5, -2, 96), M['negro'], 1.5, r)
    return r

def solapa(nombre, loc, rot=(0, 0, 0)):
    s = vacio(nombre, loc); s.rotation_euler = rot
    caja(nombre + '·cuerpo', (36, 18, 62), (0, 0, 31), M['gris'], 6, s, seg=4)
    for i in range(5):
        caja(nombre + f'·ranura{i}', (22, 1.2, 1.8), (0, -9.2, 40 + i * 4.2), M['negro'], 0.6, s)
    caja(nombre + '·PTT', (24, 3, 16), (0, -9.5, 18), M['negro'], 3, s)
    caja(nombre + '·clip', (14, 4, 40), (0, 11, 34), M['acero'], 1.5, s)
    return s

RADIO = radio('Radio FRS', (-150, 30, 0))
SOLAPA = solapa('Micrófono de solapa', (140, -10, 0), (0, 0, math.radians(-15)))
cab = M['cable_negro']
CABLE_A = curva('Cable radio→módulo', [(-119.5, 26, 96), (-95, 10, 40), (-60, -5, 6), (-28, 8, 3), (-28, 8, 12)], 2.4, cab)
CABLE_B = curva('Cable módulo→solapa', [(-10, 8, 12), (-10, 8, 3), (40, -20, 4), (110, -25, 6), (140, -10, 4)], 2.4, cab)
# empalme interno (paso directo): tres hilos de colores entre dos termorretráctiles
pas = vacio('Paso directo')
for x in (-28, -10):
    cilindro(f'Termo {x}', 3.2, 9, (x, 8, 15), 'Z', M['kapton'], parent=pas)
for i, (col, dz) in enumerate(((M['cable_rojo'], 0), (mat('Hilo blanco', '#EDEAE4', 0.4), 3.2), (mat('Hilo verde', '#3F8F4F', 0.4), 6.4))):
    c = curva(f'Hilo {i}', [(-28, 8 + (i - 1) * 1.2, 19.5), (-24, 8 + (i - 1) * 1.6, 26 + dz), (-14, 8 + (i - 1) * 1.6, 26 + dz), (-10, 8 + (i - 1) * 1.2, 19.5)], 0.7, col)
    c.parent = pas
# pulso que recorre el cable de la radio a la solapa (sin pasar por la electrónica)
PULSO = cilindro('Pulso', 3.3, 10, (0, 0, 0), 'Z', mat('Pulso ámbar', '#FFB551', 0.3, emis=25), seg=24)
PULSO.scale = (0, 0, 0)

def ruta_pulso(f0, f1):
    """Mueve el pulso por el cable A, el paso directo y el cable B entre f0 y f1."""
    ruta = Vector  # noqa
    pts = []
    for cu in (CABLE_A, None, CABLE_B):
        if cu is None:
            pts += [Vector((-28, 8, 19)), Vector((-24, 8, 29)), Vector((-14, 8, 29)), Vector((-10, 8, 19))]
            continue
        sp = cu.data.splines[0]
        for a, b in zip(sp.bezier_points[:-1], sp.bezier_points[1:]):
            for t in [i / 8 for i in range(8)]:
                p0, p1, p2, p3 = a.co, a.handle_right, b.handle_left, b.co
                pts.append((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)
        pts.append(sp.bezier_points[-1].co.copy())
    n = len(pts)
    clave(PULSO, f0 - 1, scale=(0, 0, 0))
    for i, p in enumerate(pts):
        f = f0 + (f1 - f0) * i / (n - 1)
        PULSO.location = p; PULSO.keyframe_insert('location', frame=f)
        if i == 0: clave(PULSO, f, scale=(1, 1, 1))
    clave(PULSO, f1 + 1, scale=(0, 0, 0))
    if PULSO.animation_data:
        for fc in PULSO.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

# power bank (energía recomendada) y tarjeta NFC
PB = vacio('Power bank', (0, 175, 0))
caja('Power bank·cuerpo', (68, 16, 122), (0, 0, 61), mat('Power bank', '#3A3734', 0.4), 6, PB, seg=4)
for i in range(4):
    caja(f'Power bank·led{i}', (2.4, 1, 2.4), (-9 + i * 6, -8.2, 106), M['ambar_emis'], 0.3, PB)
caja('Power bank·USB-C', (9, 6, 3.4), (0, 0, 122.5), M['acero'], 1.0, PB)
PB.scale = (0, 0, 0)
TARJ = vacio('Tarjeta NFC', (0, -260, 60))
caja('Tarjeta·plástico', (54, 0.8, 85.6), (0, 0, 0), mat('Tarjeta blanca', '#FBF8F3', 0.35), 3.5, TARJ, seg=4)
caja('Tarjeta·franja', (54.1, 0.9, 14), (0, 0, 30), mat('Franja ámbar', '#FFB551', 0.4), 0.0, TARJ)
if FUENTE_MONT and os.path.exists(FUENTE_MONT):
    fnt = bpy.data.fonts.load(FUENTE_MONT)
    cu = bpy.data.curves.new('Tarjeta·texto', 'FONT'); cu.body = 'CAPATAZ'; cu.font = fnt; cu.size = 7.5; cu.align_x = 'CENTER'
    t = bpy.data.objects.new('Tarjeta·texto', cu); sc.collection.objects.link(t); t.parent = TARJ
    t.rotation_euler = (math.radians(90), 0, 0); t.location = (0, -0.6, 6); t.data.materials.append(M['tinta'])
TARJ.scale = (0, 0, 0)

# ---------------------------------------------------------------- estudio, cámara
estudio(sc)
luces(sc, centro=(0, 0, 80))
CAM, MIRA = camara(lens=50, fstop=5.6)

def sec(t):
    return int(round(t * FPS))

def despiece(f0, f1, factor=1.0, piezas=None):
    for n in (piezas or PIEZAS):
        clave(E[n], f0, location=E[n].location.copy())
    for n in (piezas or PIEZAS):
        base = E[n]['base'] if 'base' in E[n] else E[n].location.copy()
        E[n].location = base + DELTA[n] * factor
        E[n].keyframe_insert('location', frame=f1)
for n in PIEZAS:
    E[n]['base'] = list(E[n].location)

def poner(n, f, factor, extra=Vector()):
    base = Vector(E[n]['base'])
    E[n].location = base + DELTA[n] * factor + extra; E[n].keyframe_insert('location', frame=f)

def poner_todas(f, factor):
    for n in PIEZAS: poner(n, f, factor)

def led_brillo(f, valor):
    m = M['led_off']; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Emission Color'].default_value = srgb('#FFB551'); b.inputs['Emission Strength'].default_value = valor
    b.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    if GLOW_MAT:
        g = GLOW_MAT.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        g.default_value = 1.5 + valor * 0.45; g.keyframe_insert('default_value', frame=f)

ANCLAS = {}
def ancla(nombre, n, off=(0, 0, 0)):
    a = vacio('A·' + nombre, parent=E[n]); a.location = off; ANCLAS[nombre] = a

# ---------------------------------------------------------------- tomas
def toma_gancho():
    N = sec(9.8)
    ocultar(bpy.data.objects['walkie-tapa-lente'])
    poner_todas(0, 0.0)
    led_brillo(0, 0.0); led_brillo(sec(2.0), 0.0); led_brillo(sec(3.2), 18.0); led_brillo(sec(5.0), 6.0); led_brillo(sec(6.5), 18.0)
    recorrido(CAM, MIRA, [
        (0, (-60, -520, 150), (-10, 10, 80), 40),
        (sec(4.5), (-180, -430, 210), (-20, 10, 75), 42),
        (N, (-260, -330, 260), (-15, 10, 70), 45)])
    ancla('walkie', 'walkie-frente', (0, -16, 40)); a = vacio('A·radio', (-150, 10, 135)); ANCLAS['radio'] = a
    return N

def toma_despiece():
    T0 = 39.3
    def F(t): return sec(t - T0)
    N = F(122.85)
    poner_todas(0, 0.0); poner_todas(F(40.6), 0.0); poner_todas(F(43.6), 1.0)
    # resaltar: la pieza nombrada sale un poco más hacia la cámara
    foco = [  # (pieza, t_ini, t_fin, empuje): la pieza nombrada sale hacia el lado de la cámara
        ('XIAO ESP32-S3 Sense (pila 15 mm)', 44.2, 55.9, Vector((62, -10, 14))),
        ('Tapa CONSULTA', 56.3, 64.9, Vector((80, 0, 0))), ('CONSULTA 22 mm (bisel)', 56.3, 64.9, Vector((80, 0, 0))),
        ('Cuerpo CONSULTA', 56.3, 64.9, Vector((80, -60, 0))), ('Tuerca CONSULTA', 56.3, 64.9, Vector((80, -60, 0))),
        ('CAPTURA 16 mm (bisel)', 65.3, 73.7, Vector((40, 0, 40))), ('Tapa CAPTURA', 65.3, 73.7, Vector((40, 0, 48))), ('Cuerpo CAPTURA', 65.3, 73.7, Vector((40, 0, 30))),
        ('Amplificador MAX98357A', 74.1, 81.0, Vector((75, 0, 10))), ('Parlante Ø36', 74.1, 81.0, Vector((75, -30, 10))),
        ('Lector NFC RC522', 81.4, 90.4, Vector((80, -20, 10))),
        ('Anillo LED 16× WS2812', 90.8, 96.5, Vector((75, -10, 0))),
        ('LiPo 50×34×10', 96.9, 106.8, Vector((60, 20, 20)))]
    for n, a, b, v in foco:
        poner(n, F(a) - 6, 1.0); poner(n, F(a) + 10, 1.0, v); poner(n, F(b) - 6, 1.0, v); poner(n, F(b) + 8, 1.0)
    poner_todas(F(107.4), 1.0); poner_todas(F(109.6), 0.6)
    for n in PIEZAS:
        if E[n].animation_data: suavizar(E[n])
    # LED: apagado, luego persecución ámbar en la escena del anillo
    led_brillo(0, 0); led_brillo(F(90.5), 0); led_brillo(F(91.6), 14); led_brillo(F(93.4), 4); led_brillo(F(94.6), 14); led_brillo(F(96.6), 3); led_brillo(F(98), 0)
    # tarjeta NFC entra hacia el lector
    sc.frame_set(F(85.4)); bpy.context.view_layer.update()
    nfc = centro_mundo(bpy.data.objects['PN532·placa'])
    clave(TARJ, F(82.6), location=nfc + Vector((-30, -170, 30)), scale=(0, 0, 0), rotation_euler=(0, math.radians(-25), math.radians(-20)))
    clave(TARJ, F(83.4), scale=(1, 1, 1))
    clave(TARJ, F(85.4), location=nfc + Vector((0, -22, 0)), rotation_euler=(0, 0, 0))
    clave(TARJ, F(89.8), location=nfc + Vector((0, -22, 0)), scale=(1, 1, 1))
    clave(TARJ, F(90.6), scale=(0, 0, 0))
    suavizar(TARJ)
    # power bank
    xu = bpy.data.objects['XIAO·USB-C']
    clave(PB, F(98.0), scale=(0, 0, 0), location=Vector((10, 190, 0)))
    clave(PB, F(99.0), scale=(1, 1, 1))
    clave(PB, F(106.6), scale=(1, 1, 1)); clave(PB, F(107.4), scale=(0, 0, 0)); suavizar(PB)
    # cable USB-C del power bank a la XIAO (aparece con el power bank)
    sc.frame_set(F(100)); bpy.context.view_layer.update()
    pu = xu.matrix_world.translation.copy()
    cu = curva('Cable USB-C', [Vector((10, 190, 124)), Vector((10, 150, 190)), pu + Vector((20, -10, 40)), pu + Vector((0, 0, 4))], 1.6, mat('Cable USB blanco', '#EEEAE2', 0.45))
    cu.data.bevel_factor_mapping_end = 'SPLINE'
    cu.data.bevel_factor_end = 0.0; cu.data.keyframe_insert('bevel_factor_end', frame=F(99.0))
    cu.data.bevel_factor_end = 1.0; cu.data.keyframe_insert('bevel_factor_end', frame=F(100.6))
    cu.data.keyframe_insert('bevel_factor_end', frame=F(106.4))
    cu.data.bevel_factor_end = 0.0; cu.data.keyframe_insert('bevel_factor_end', frame=F(107.2))
    # pulso por el cable de la radio (paso directo)
    ruta_pulso(F(113.5), F(117.5)); ruta_pulso2 = None
    # cámara: encuadres calculados sobre la posición real de cada pieza en ese instante
    DIR = Vector((1.0, -0.62, 0.52)).normalized()
    def cen(nombres, f):
        sc.frame_set(f); bpy.context.view_layer.update()
        return sum((E[n].matrix_world.translation for n in nombres), Vector()) / len(nombres)
    def enc(f, nombres, d, lens, dirv=None, off=Vector()):
        t = cen(nombres, f) + off; dv = (dirv or DIR).normalized()
        return (f, tuple(t + dv * d), tuple(t), lens)
    TODAS = ['walkie-frente', 'walkie-trasera', 'walkie-clip', 'Tapa CONSULTA']
    def mid(f0, f1): return (F(f0) + F(f1)) // 2
    X = ['XIAO ESP32-S3 Sense (pila 15 mm)']; CON = ['Tapa CONSULTA', 'CONSULTA 22 mm (bisel)', 'Cuerpo CONSULTA', 'Tuerca CONSULTA']
    CAP = ['Tapa CAPTURA', 'CAPTURA 16 mm (bisel)', 'Cuerpo CAPTURA']; AMP = ['Amplificador MAX98357A', 'Parlante Ø36']
    claves = [
        (0, (-260, -330, 260), (-15, 10, 70), 45),
        enc(F(43.9), TODAS, 560, 40, off=Vector((0, 0, 0))),
        enc(F(44.6), TODAS, 560, 40),
        enc(F(46.2), X, 190, 50, Vector((1.0, -0.5, 0.4))), enc(F(48.6), X, 175, 50, Vector((1.0, -0.5, 0.4))),
        enc(F(50.2), X, 120, 55, Vector((0.35, -1.0, 0.2))), enc(F(55.6), X, 110, 55, Vector((0.35, -1.0, 0.2))),
        enc(mid(56.3, 64.9), CON[:2], 230, 50, Vector((1.0, -0.7, 0.35))), enc(F(57.6), CON[:2], 230, 50, Vector((1.0, -0.7, 0.35))), enc(F(64.6), CON[:2], 215, 50, Vector((1.0, -0.7, 0.35))),
        enc(F(66.6), CAP, 200, 50, Vector((0.9, -0.7, 0.8))), enc(F(73.4), CAP, 190, 50, Vector((0.9, -0.7, 0.8))),
        enc(F(75.4), AMP, 230, 48, Vector((1.0, -0.6, 0.35))), enc(F(80.8), AMP, 220, 48, Vector((1.0, -0.6, 0.35))),
        enc(F(82.6), ['Lector NFC RC522'], 260, 45, Vector((0.9, -0.9, 0.35)), Vector((0, -25, 0))), enc(F(90.0), ['Lector NFC RC522'], 250, 45, Vector((0.9, -0.9, 0.35)), Vector((0, -25, 0))),
        enc(F(91.6), ['Anillo LED 16× WS2812'], 190, 50, Vector((1.0, -0.8, 0.3))), enc(F(96.2), ['Anillo LED 16× WS2812'], 180, 50, Vector((1.0, -0.8, 0.3))),
        enc(F(97.8), ['LiPo 50×34×10'], 470, 36, Vector((1.0, -0.55, 0.45)), Vector((0, 30, 10))), enc(F(106.4), ['LiPo 50×34×10'], 460, 36, Vector((1.0, -0.55, 0.45)), Vector((0, 30, 10))),
        (F(109.0), (-190, -420, 250), (-5, 0, 55), 30),
        (F(116.0), (-175, -430, 235), (-5, 0, 55), 30),
        (N, (-165, -435, 228), (-5, 0, 55), 30)]
    recorrido(CAM, MIRA, claves)
    # radio, solapa y cables exteriores: fuera de cuadro mientras la cámara recorre el despiece por el lado
    for o in [RADIO, SOLAPA, CABLE_A, CABLE_B] + [c for c in bpy.data.objects if c.parent in (RADIO, SOLAPA)]:
        for f, hide in ((0, False), (F(44.2), False), (F(44.3), True), (F(107.0), True), (F(107.1), False)):
            o.hide_render = hide; o.keyframe_insert('hide_render', frame=f)

    # anclas para etiquetas
    ancla('xiao', 'XIAO ESP32-S3 Sense (pila 15 mm)'); ancla('lente', 'XIAO ESP32-S3 Sense (pila 15 mm)', (0, -12, 6))
    ancla('consulta', 'Tapa CONSULTA'); ancla('captura', 'Tapa CAPTURA')
    ancla('amp', 'Amplificador MAX98357A'); ancla('parlante', 'Parlante Ø36'); ancla('nfc', 'Lector NFC RC522')
    ancla('anillo', 'Anillo LED 16× WS2812', (0, 0, 22)); ancla('lipo', 'LiPo 50×34×10'); ancla('frente', 'walkie-frente', (0, 0, 60))
    ancla('trasera', 'walkie-trasera', (0, 0, 60)); ancla('clip', 'walkie-clip')
    for nm, loc in (('radio', (-150, 10, 135)), ('solapa', (140, -20, 70)), ('paso', (-19, 8, 30)), ('powerbank', (10, 190, 100))):
        ANCLAS[nm] = vacio('A·' + nm, loc)
    return N

def toma_armado():
    T0 = 142.2
    ocultar(bpy.data.objects['walkie-tapa-lente'])
    def F(t): return sec(t - T0)
    N = F(156.4)
    orden = [  # (piezas, t) en el orden del guion
        (['Tapa CONSULTA', 'CONSULTA 22 mm (bisel)', 'Cuerpo CONSULTA', 'Tuerca CONSULTA', 'Anillo LED 16× WS2812', 'walkie-difusor',
          'CAPTURA 16 mm (bisel)', 'Tapa CAPTURA', 'Cuerpo CAPTURA'], 143.3),
        (['XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara', 'walkie-tapa-lente'], 145.6),
        (['Lector NFC RC522'], 147.6),
        (['Parlante Ø36', 'Amplificador MAX98357A'], 149.6),
        (['LiPo 50×34×10', 'Interruptor deslizante'], 151.4),
        (['walkie-trasera'], 153.6), (['walkie-clip'], 154.9)]
    poner_todas(0, 1.0)
    poner('walkie-frente', 0, 1.0); poner('walkie-frente', F(143.0), 1.0); poner('walkie-frente', F(144.4), 0.0)
    for ps, t in orden:
        for n in ps:
            poner(n, F(t) - 2, 1.0); poner(n, F(t) + 22, 0.0)
    for n in PIEZAS:
        if E[n].animation_data: suavizar(E[n])
    led_brillo(0, 0); led_brillo(F(155.0), 0); led_brillo(F(156.0), 16)
    recorrido(CAM, MIRA, [
        (0, (-165, -435, 228), (-5, 0, 55), 30),
        (F(145.0), (-260, -420, 250), (0, -40, 80), 34),
        (F(151.0), (-360, -300, 230), (0, -20, 80), 36),
        (N, (-220, -360, 190), (0, 0, 80), 42)])
    return N

TOMAS = {'gancho': toma_gancho, 'despiece': toma_despiece, 'armado': toma_armado}
N = TOMAS[TOMA]()
bpy.context.view_layer.update(); hornear_modificadores()
preparar_render(sc, N, SALIDA)
exportar_anclas(sc, ANCLAS, SALIDA.rstrip('_/') + '-anclas.json')
if '--rango' in argv:
    i = argv.index('--rango'); sc.frame_start = int(argv[i + 1]); sc.frame_end = int(argv[i + 2])
if PRUEBA is not None:
    for _f in PRUEBA:
        sc.frame_set(_f); sc.render.filepath = SALIDA + f'prueba_{_f:04d}.png'; bpy.ops.render.render(write_still=True)
elif '--blend' in argv:
    bpy.ops.wm.save_as_mainfile(filepath=SALIDA + 'escena.blend')
else:
    bpy.ops.render.render(animation=True)
