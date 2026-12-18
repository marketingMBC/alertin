# Alertín · video hardware · tomas de la cámara de obra y de los lentes
# Uso: Blender -b <fuentes>/camara/camara.blend --python dispositivos_escena.py -- camara <salida> [--prueba N]
#      Blender -b <fuentes>/lentes/lentes.blend --python dispositivos_escena.py -- lentes <salida> [--prueba N]
import bpy, sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_video import *
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
TOMA = argv[0]; SALIDA = argv[1]
PRUEBA = [int(v) for v in argv[argv.index('--prueba') + 1].split(',')] if '--prueba' in argv else None
TIEMPOS = json.load(open(os.path.join(AQUI, '..', 'voz', 'tiempos.json')))
sc = bpy.context.scene
M = mats_elec()
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT') or o.name.startswith('Etiqueta'): bpy.data.objects.remove(o)

def sec(t): return int(round(t * FPS))
def palabra(id_linea, w):
    for l in TIEMPOS['lineas']:
        if l['id'] == id_linea:
            for p in l['palabras']:
                if p['w'].lower().strip('.,:;') .startswith(w): return p['s']
    raise KeyError(w)

def preparar_piezas(nombres):
    bpy.context.view_layer.update()
    E = {}; D = {}
    for n in nombres:
        b = bpy.data.objects[n]; x = bpy.data.objects.get(n + ' (explotada)')
        D[n] = (centro_mundo(x) - centro_mundo(b)) if x else Vector()
    for o in list(bpy.data.objects):
        if o.name.endswith('(explotada)'): bpy.data.objects.remove(o)
    for n in nombres:
        E[n] = envolver(bpy.data.objects[n], 'E·' + n); E[n]['base'] = list(E[n].location)
    bpy.context.view_layer.update()
    return E, D

def poner(E, D, n, f, fac, extra=Vector()):
    E[n].location = Vector(E[n]['base']) + D[n] * fac + extra; E[n].keyframe_insert('location', frame=f)

def xiao_detallada(E, n_xiao, n_lente, rot, modo='YXZ'):
    r = xiao('XIAO', M); r.parent = E[n_xiao]; r.rotation_mode = modo; r.rotation_euler = rot
    bpy.context.view_layer.update()
    obj = centro_mundo(bpy.data.objects[n_lente]); act = bpy.data.objects['XIAO·lente'].matrix_world.translation
    r.location = E[n_xiao].matrix_world.inverted().to_3x3() @ (obj - act)
    ocultar(bpy.data.objects[n_xiao]); ocultar(bpy.data.objects[n_lente])

A = {}
# =============================================================== CÁMARA DE OBRA
def toma_camara():
    T0 = 156.1
    def F(t): return sec(t - T0)
    N = F(176.0)
    P = ['camara-frente', 'camara-trasera', 'camara-tapa-lente', 'camara-clip-casco', 'Botón 12 mm', 'Cuerpo botón',
         'Imán Ø10×3 #1', 'Imán Ø10×3 #2', 'Lente cámara', 'LiPo 30×35×6', 'Tuerca 1/4"-20', 'XIAO ESP32-S3 Sense (pila 15 mm)']
    E, D = preparar_piezas(P)
    for n in ('Imán Ø10×3 #1', 'Imán Ø10×3 #2', 'Tuerca 1/4"-20', 'Cuerpo botón', 'LiPo 30×35×6'):
        bpy.data.objects[n].hide_render = False
    bpy.data.objects['Cuerpo botón'].data.materials.clear(); bpy.data.objects['Cuerpo botón'].data.materials.append(M['negro'])
    lipo_o = bpy.data.objects['LiPo 30×35×6']
    xiao_detallada(E, 'XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara', (0, math.radians(90), 0))
    ocultar(bpy.data.objects['camara-tapa-lente'])
    base = bpy.data.objects['camara-base-maqueta']
    # 0-5 s: despiece corto y vuelve
    for n in P:
        poner(E, D, n, 0, 0); poner(E, D, n, F(157.0), 0); poner(E, D, n, F(158.6), 1.0); poner(E, D, n, F(160.4), 1.0); poner(E, D, n, F(161.8), 0)
    for n in P:
        if E[n].animation_data: suavizar(E[n])
    # escenas de montaje: copias enlazadas de la cámara armada
    cuerpo = [bpy.data.objects[n] for n in ('camara-frente', 'camara-trasera', 'Botón 12 mm')]
    def copia(nombre, loc, rot=(0, 0, 0), con_clip=False):
        e = vacio(nombre, loc); e.rotation_euler = rot
        objs = cuerpo + ([bpy.data.objects['camara-clip-casco']] if con_clip else [])
        for o in objs:
            c = o.copy(); sc.collection.objects.link(c); c.parent = e
            c.matrix_parent_inverse.identity(); c.matrix_basis = o.matrix_world.copy()
        return e
    # 1) trípode (tuerca 1/4"-20 abajo)
    XT, XV, XC, XM = 300, 580, 880, 1180
    tri = vacio('Trípode', (XT, 0, 0))
    cilindro('Trípode·cabezal', 14, 12, (0, 0, 132), 'Z', M['gris'], parent=tri, bevel=1)
    cilindro('Trípode·tornillo', 3.1, 8, (0, 0, 141), 'Z', M['acero'], parent=tri)
    cilindro('Trípode·columna', 6, 90, (0, 0, 82), 'Z', M['negro'], parent=tri)
    for k in range(3):
        a_ = math.radians(120 * k + 90); pata = cilindro(f'Trípode·pata{k}', 3.2, 140, (math.cos(a_) * 28, math.sin(a_) * 28, 62), 'Z', M['negro'], parent=tri)
        pata.rotation_euler = (math.sin(a_) * 0.38, -math.cos(a_) * 0.38, 0)
    copia('Cám·trípode', (XT, 0, 138))
    # 2) viga de acero (imanes atrás)
    viga = vacio('Viga', (XV, 0, 0))
    caja('Viga·ala frente', (80, 8, 240), (0, 19, 120), M['acero'], 0.6, viga)
    caja('Viga·alma', (8, 44, 240), (0, 41, 120), M['acero'], 0.6, viga)
    caja('Viga·ala atrás', (80, 8, 240), (0, 63, 120), M['acero'], 0.6, viga)
    copia('Cám·viga', (XV, 0, 92))
    # 3) casco sobre un soporte (clip al ala)
    casco = vacio('Casco', (XC, 60, 70))
    import bmesh
    s_ = bpy.data.meshes.new('casco'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=82)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -2], context='VERTS'); bm.to_mesh(s_); bm.free()
    cb = bpy.data.objects.new('Casco·cúpula', s_); sc.collection.objects.link(cb); cb.parent = casco; cb.location = (0, 0, 40); cb.scale = (1, 1.15, 0.85)
    cb.data.materials.append(mat('Casco blanco', '#F4F1EA', 0.35))
    for p_ in cb.data.polygons: p_.use_smooth = True
    md = cb.modifiers.new('sol', 'SOLIDIFY'); md.thickness = 3
    ala = cilindro('Casco·ala', 101, 4, (0, -18, 40), 'Z', mat('Casco blanco', '#F4F1EA'), parent=casco, bevel=1.5)
    ala.scale = (0.88, 1.12, 1)
    cilindro('Casco·soporte', 34, 110, (XC, 60, 55), 'Z', M['gris'], bevel=2)
    y_ala = 60 - 18 - 101 * 1.12
    copia('Cám·casco', (XC, y_ala - 22, 110 - 48), con_clip=True)
    # 4) base maqueta a 35° (ya modelada)
    base.location = (XM - 110, 0, 0)
    copia('Cám·maqueta', (XM, -4, 108), (math.radians(-35), 0, 0))
    estudio(sc, tam=3000)
    luces(sc, centro=(0, 0, 40), escala=0.6, potencia=0.4)
    cam, mira = camara(lens=60, fstop=5.6)
    t_tue, t_dos, t_clip, t_base = palabra('c4b', 'tuerca'), palabra('c4b', 'dos'), palabra('c4b', 'clip'), palabra('c4b', 'base')
    def vista(x, z=110, d=(-120, -330, 150)): return (x + d[0], d[1], z + d[2])
    recorrido(cam, mira, [
        (0, (-120, -170, 90), (0, 0, 26), 55),
        (F(158.6), (-170, -110, 110), (0, 0, 26), 52),
        (F(161.4), (-110, -160, 80), (0, 0, 26), 55),
        (F(162.2), (-100, -170, 85), (0, 0, 26), 55),
        (F(t_tue - 0.4), vista(XT, 150, (-110, -300, 120)), (XT, 0, 150), 45),
        (F(t_dos - 0.5), vista(XT, 150, (-95, -305, 115)), (XT, 0, 150), 45),
        (F(t_dos + 0.25), vista(XV, 118, (-150, -280, 90)), (XV, 10, 118), 45),
        (F(t_clip - 0.6), vista(XV, 118, (-140, -285, 85)), (XV, 10, 118), 45),
        (F(t_clip + 0.1), vista(XC, 90, (-130, -300, 90)), (XC, -40, 90), 45),
        (F(t_base - 0.5), vista(XC, 90, (-120, -305, 85)), (XC, -40, 90), 45),
        (F(t_base + 0.25), vista(XM, 110, (-160, -320, 130)), (XM, 0, 110), 42),
        (N, (XM - 105, -370, 265), (XM, 0, 105), 38)])
    A['camara'] = vacio('A·cam', (0, -16, 26)); A['tuerca'] = vacio('A·tuerca', (XT, -4, 140))
    A['imanes'] = vacio('A·imanes', (XV, 14, 122)); A['casco'] = vacio('A·casco', (XC, y_ala, 110))
    A['maqueta'] = vacio('A·maqueta', (XM, 0, 112)); A['xiao'] = vacio('A·xiao', parent=bpy.data.objects['XIAO·placa'])
    A['lipo'] = vacio('A·lipo', parent=lipo_o)
    return N

# =============================================================== LENTES
def toma_lentes():
    T0 = 175.8
    def F(t): return sec(t - T0)
    N = F(191.0)
    P = ['lentes-capsula', 'lentes-tapa-clip-p5', 'Lente cámara', 'LiPo 30×20×6', 'XIAO ESP32-S3 Sense (pila 15 mm)', 'Patilla de lentes (referencia 5 mm)']
    E, D = preparar_piezas(P)
    bpy.data.objects['LiPo 30×20×6'].hide_render = False
    xiao_detallada(E, 'XIAO ESP32-S3 Sense (pila 15 mm)', 'Lente cámara', (0, 0, math.radians(-90)), 'XYZ')
    # la patilla no se mueve en el despiece
    D['Patilla de lentes (referencia 5 mm)'] = Vector()
    # lentes completos: segunda patilla y mica envolvente
    mic = bpy.data.objects['Mica lentes (referencia)']; ocultar(mic)
    lente_mat = mat('Policarbonato', '#EAF1F4', 0.05, alpha=0.28)
    frente = caja('Mica', (2.5, 150, 46), (-72, 75, -2), lente_mat, 1.0, seg=3)
    caja('Puente', (8, 30, 10), (-72, 75, 22), M['gris'], 2.0)
    pat = bpy.data.objects['Patilla de lentes (referencia 5 mm)']
    p2 = pat.copy(); sc.collection.objects.link(p2); p2.parent = None; p2.matrix_world = pat.matrix_world.copy(); p2.location.y += 145
    # p4 y p6 aparecen junto a la p5 en el despiece
    p4 = bpy.data.objects['lentes-tapa-clip-p4']; p6 = bpy.data.objects['lentes-tapa-clip-p6']
    for o, dx in ((p4, -72), (p6, 72)):
        o.hide_render = False; e = envolver(o, 'E·' + o.name); e['base'] = list(e.location)
        clave(e, 0, location=Vector(e['base']) + Vector((dx, 19.2, 0)), scale=(0, 0, 0))
        clave(e, F(182.2), scale=(0, 0, 0)); clave(e, F(183.2), scale=(1, 1, 1))
        clave(e, F(186.4), scale=(1, 1, 1)); clave(e, F(187.2), scale=(0, 0, 0)); suavizar(e)
        A['p' + o.name[-1]] = vacio('A·' + o.name, parent=e)
    for n in P:
        poner(E, D, n, 0, 0); poner(E, D, n, F(181.0), 0); poner(E, D, n, F(182.4), 1.0); poner(E, D, n, F(186.6), 1.0); poner(E, D, n, F(188.0), 0)
        if E[n].animation_data: suavizar(E[n])
    estudio(sc, tam=3000)
    for o in bpy.data.objects:
        if o.name == 'Ciclorama': o.location.z = -60
    luces(sc, centro=(0, 30, 0), escala=0.5, potencia=0.3)
    cam, mira = camara(lens=50, fstop=5.6)
    recorrido(cam, mira, [
        (0, (-330, -260, 150), (-20, 60, 0), 40),
        (F(178.8), (-170, -190, 80), (-20, 0, 0), 50),
        (F(181.2), (-80, -170, 60), (-10, -10, 0), 60),
        (F(184.8), (-40, -190, 70), (-5, 0, 0), 55),
        (F(188.2), (-140, -180, 70), (-20, 10, 0), 55),
        (N, (-360, -230, 140), (-20, 60, 0), 40)])
    A['capsula'] = vacio('A·cap', parent=E['lentes-capsula']); A['camara'] = vacio('A·camlente', parent=bpy.data.objects['XIAO·lente'])
    A['p5'] = vacio('A·p5', parent=E['lentes-tapa-clip-p5']); A['xiao'] = vacio('A·xiao', parent=bpy.data.objects['XIAO·placa'])
    return N

N = {'camara': toma_camara, 'lentes': toma_lentes}[TOMA]()
bpy.context.view_layer.update(); hornear_modificadores()
preparar_render(sc, N, SALIDA)
exportar_anclas(sc, A, SALIDA.rstrip('_/') + '-anclas.json')
if PRUEBA is not None:
    for _f in PRUEBA:
        sc.frame_set(_f); sc.render.filepath = SALIDA + f'prueba_{_f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
