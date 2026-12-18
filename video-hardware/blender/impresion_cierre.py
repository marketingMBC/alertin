# Alertín · video hardware · tomas de impresión (probeta → frente del walkie → cama completa) y cierre (los tres juntos)
# Uso: Blender -b --factory-startup --python impresion_cierre.py -- impresion|cierre <salida> [--prueba N]
import bpy, sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_video import *
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
TOMA = argv[0]; SALIDA = argv[1]
PRUEBA = [int(v) for v in argv[argv.index('--prueba') + 1].split(',')] if '--prueba' in argv else None
FUENTES = os.environ['FUENTES_HW']   # .../imprimir-hack
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc = bpy.context.scene; sc.unit_settings.scale_length = 0.001
M = mats_elec()
def sec(t): return int(round(t * FPS))
A = {}

def importar_stl(ruta, nombre, m):
    antes = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=ruta)
    o = [x for x in bpy.data.objects if x not in antes][0]; o.name = nombre
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = False
    return o

def material_impresion(nombre, hexcol, f0, f1, zmax, rough=0.5):
    """Material que se 'imprime': visible bajo un umbral Z que sube de 0 a zmax entre f0 y f1, con la capa caliente en ámbar."""
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N['Principled BSDF']; b.inputs['Base Color'].default_value = srgb(hexcol); b.inputs['Roughness'].default_value = rough
    out = N['Material Output']
    geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], sep.inputs[0])
    val = N.new('ShaderNodeValue'); val.name = 'umbral'
    val.outputs[0].default_value = 0.0; val.outputs[0].keyframe_insert('default_value', frame=f0)
    val.outputs[0].default_value = zmax + 0.5; val.outputs[0].keyframe_insert('default_value', frame=f1)
    for fc in m.node_tree.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; L.new(sep.outputs['Z'], lt.inputs[0]); L.new(val.outputs[0], lt.inputs[1])
    # banda caliente: z entre umbral-0.6 y umbral
    sub = N.new('ShaderNodeMath'); sub.operation = 'SUBTRACT'; L.new(val.outputs[0], sub.inputs[0]); sub.inputs[1].default_value = 0.6
    gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; L.new(sep.outputs['Z'], gt.inputs[0]); L.new(sub.outputs[0], gt.inputs[1])
    banda = N.new('ShaderNodeMath'); banda.operation = 'MULTIPLY'; L.new(gt.outputs[0], banda.inputs[0])
    # se apaga cuando terminó de imprimir
    fin = N.new('ShaderNodeMath'); fin.operation = 'LESS_THAN'; L.new(val.outputs[0], fin.inputs[0]); fin.inputs[1].default_value = zmax
    L.new(fin.outputs[0], banda.inputs[1])
    em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = srgb('#FFB551'); em.inputs[1].default_value = 4.0
    mix_e = N.new('ShaderNodeMixShader'); L.new(banda.outputs[0], mix_e.inputs[0]); L.new(b.outputs[0], mix_e.inputs[1]); L.new(em.outputs[0], mix_e.inputs[2])
    tr = N.new('ShaderNodeBsdfTransparent'); mix = N.new('ShaderNodeMixShader')
    L.new(lt.outputs[0], mix.inputs[0]); L.new(tr.outputs[0], mix.inputs[1]); L.new(mix_e.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], out.inputs['Surface'])
    m.surface_render_method = 'DITHERED'
    return m

def cama(nombre, loc):
    e = vacio(nombre, loc)
    caja(nombre + '·placa PEI', (235, 235, 2.4), (0, 0, -1.2), mat('PEI texturizada', '#2B2722', 0.8, metal=0.3), 3, e)
    caja(nombre + '·marco', (260, 260, 6), (0, 0, -5.5), mat('Aluminio', '#B9BCC0', 0.35, metal=1.0), 4, e)
    return e

def cabezal(nombre):
    e = vacio(nombre)
    caja(nombre + '·bloque', (20, 16, 12), (0, 0, 16), mat('Aluminio', '#B9BCC0', 0.35, metal=1.0), 1.2, e)
    cilindro(nombre + '·boquilla', 3.5, 6, (0, 0, 6.5), 'Z', mat('Latón', '#C9A04A', 0.3, metal=1.0), r2=0.6, parent=e)
    caja(nombre + '·ventilador', (44, 40, 44), (0, -6, 44), mat('Carcasa cabezal', '#1E1C1A', 0.5), 4, e)
    cilindro(nombre + '·rejilla', 15, 1.5, (0, -26.6, 44), 'Y', M['negro'], parent=e)
    return e

def imprimir_pieza(cab, obj, f0, f1, zmax, pasada=6):
    """Mueve el cabezal en zigzag sobre la caja XY de obj, subiendo con el umbral."""
    cs = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    x0, x1 = min(c.x for c in cs), max(c.x for c in cs); y0, y1 = min(c.y for c in cs), max(c.y for c in cs)
    k = 0
    for f in range(f0, f1 + 1, pasada):
        z = zmax * (f - f0) / max(1, f1 - f0)
        x = x0 if k % 2 == 0 else x1; y = y0 + (y1 - y0) * ((k * 0.37) % 1.0)
        cab.location = (x, y, z + 0.3); cab.keyframe_insert('location', frame=f); k += 1
    for fc in cab.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

# =============================================================== IMPRESIÓN
def toma_impresion():
    T0 = 190.8
    def F(t): return sec(t - T0)
    N = F(222.1)
    blanco = '#F6F3EE'
    c1 = cama('Cama 1', (0, 0, 0))
    prob = importar_stl(f'{FUENTES}/probeta/stl/probeta-encaje.stl', 'probeta', material_impresion('Imp probeta', blanco, F(191.4), F(198.4), 9.6))
    cs = [Vector(c) for c in prob.bound_box]; cx = sum((c for c in cs), Vector()) / 8
    prob.location = (-cx.x, -cx.y, 0)
    cab = cabezal('Cabezal')
    imprimir_pieza(cab, prob, F(191.4), F(198.4), 9.6)
    clave(cab, F(198.4) + 1, location=Vector((0, 160, 80)))
    # frente del walkie (segunda cama, más tarde)
    c2 = cama('Cama 2', (400, 0, 0))
    fr = importar_stl(f'{FUENTES}/walkie/stl/walkie-frente.stl', 'walkie-frente', material_impresion('Imp frente', blanco, F(206.6), F(212.4), 28.5))
    cs = [Vector(c) for c in fr.bound_box]; cx = sum((c for c in cs), Vector()) / 8
    fr.location = (400 - cx.x, -cx.y, 0)
    cab2 = cabezal('Cabezal 2'); cab2.location = (400, 160, 90); cab2.keyframe_insert('location', frame=0)
    cab2.keyframe_insert('location', frame=F(206.4))
    imprimir_pieza(cab2, fr, F(206.6), F(212.4), 28.5)
    clave(cab2, F(212.4) + 1, location=Vector((400, 170, 90)))
    # cama completa: las demás piezas aparecen ordenadas (tercera cama)
    c3 = cama('Cama 3', (800, 0, 0))
    piezas = json.load(open(f'{FUENTES}/piezas.json'))
    disp = {'walkie': '#F6F3EE', 'camara': '#F6F3EE', 'lentes': '#F6F3EE', 'probeta': '#F6F3EE'}
    neg = mat('PETG negro', '#1B1916', 0.5); bla = mat('PETG blanco', '#F6F3EE', 0.5); gri = mat('PETG gris', '#E2DCD2', 0.55)
    tra = mat('PETG translúcido', '#FFF4E4', 0.3, trans=0.6)
    x, y, fila_h = 800 - 108, -108, 0; t = 212.8; k = 0
    for p in piezas:
        if p['pieza'] in ('probeta-encaje', 'walkie-frente'): continue
        mm = neg if 'negro' in p['orientacion'] else tra if 'translúcido' in p['orientacion'] else gri if 'gris' in p['orientacion'] else bla
        o = importar_stl(f"{FUENTES}/{p['dispositivo']}/stl/{p['pieza']}.stl", p['pieza'], mm)
        bx = [Vector(c) for c in o.bound_box]; w = max(c.x for c in bx) - min(c.x for c in bx); d = max(c.y for c in bx) - min(c.y for c in bx)
        if x + w > 800 + 110: x = 800 - 108; y += fila_h + 8; fila_h = 0
        mnx = min(c.x for c in bx); mny = min(c.y for c in bx)
        e = vacio('E·' + p['pieza'], (x - mnx + w / 2, y - mny + d / 2, 0))
        o.parent = e; o.location = (-w / 2, -d / 2, 0)
        x += w + 8; fila_h = max(fila_h, d)
        clave(e, 0, scale=(0, 0, 0)); clave(e, F(t + k * 0.18), scale=(0, 0, 0)); clave(e, F(t + k * 0.18) + 10, scale=(1, 1, 1)); suavizar(e); k += 1
    estudio(sc, tam=4000)
    for o in bpy.data.objects:
        if o.name == 'Ciclorama': o.location.z = -9
    luces(sc, centro=(0, 0, 0), escala=0.8, potencia=0.6)
    cam, mira = camara(lens=50, fstop=4.0)
    recorrido(cam, mira, [
        (0, (-150, -230, 160), (0, 0, 4), 50),
        (F(196.0), (-90, -170, 110), (0, 0, 4), 60),
        (F(199.0), (-40, -120, 90), (0, 0, 4), 70),
        (F(205.6), (40, -130, 85), (0, 0, 4), 70),
        (F(206.6), (250, -260, 200), (400, 0, 10), 45),
        (F(212.2), (330, -230, 170), (400, 0, 12), 50),
        (F(213.4), (700, -420, 430), (800, 10, 0), 36),
        (N, (790, -400, 420), (800, 10, 0), 36)])
    A['probeta'] = vacio('A·probeta', (0, 0, 10)); A['frente'] = vacio('A·frente', (400, 0, 30)); A['cama'] = vacio('A·cama', (800, 0, 20))
    return N

# =============================================================== CIERRE (los tres dispositivos juntos)
def anexar(blend, nombres):
    with bpy.data.libraries.load(blend, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if n in nombres]
    out = []
    for o in dst.objects:
        if o is None: continue
        sc.collection.objects.link(o); o.parent = None; out.append(o)
    return out

def grupo(nombre, objs, loc, rot_z=0.0):
    e = vacio(nombre, loc); e.rotation_euler = (0, 0, rot_z)
    for o in objs:
        mw = o.matrix_world.copy(); o.parent = e; o.matrix_parent_inverse.identity(); o.matrix_basis = mw
    return e

def toma_cierre():
    T0 = 221.9
    def F(t): return sec(t - T0)
    N = F(232.3)
    w = anexar(f'{FUENTES}/walkie/walkie.blend', ['walkie-frente', 'walkie-trasera', 'walkie-clip', 'walkie-difusor', 'Tapa CONSULTA',
               'CONSULTA 22 mm (bisel)', 'CAPTURA 16 mm (bisel)', 'Tapa CAPTURA', 'Luz del anillo (render)'])
    c = anexar(f'{FUENTES}/camara/camara.blend', ['camara-frente', 'camara-trasera', 'Botón 12 mm', 'camara-clip-casco'])
    l = anexar(f'{FUENTES}/lentes/lentes.blend', ['lentes-capsula', 'lentes-tapa-clip-p5', 'Patilla de lentes (referencia 5 mm)'])
    gw = grupo('Walkie', w, (0, 0, 0))
    gc = grupo('Cámara', c, (-120, -10, 0), math.radians(18))
    gl = grupo('Lentes', l, (125, -20, 22), math.radians(-22))
    lente_mat = mat('Policarbonato', '#EAF1F4', 0.05, alpha=0.28)
    fr = caja('Mica', (2.5, 150, 46), (-72, 75, -2), lente_mat, 1.0, seg=3); fr.parent = gl
    pat = [o for o in l if o.name.startswith('Patilla')][0]
    p2 = pat.copy(); sc.collection.objects.link(p2); p2.parent = gl; p2.location = pat.location + Vector((0, 145, 0))
    gl.scale = (0.9, 0.9, 0.9)
    gm = bpy.data.materials.get('LED ámbar encendido')
    if gm:
        bb = gm.node_tree.nodes['Principled BSDF']; bb.inputs['Emission Color'].default_value = srgb('#FFB551')
        for f, v in ((0, 2), (F(224.5), 10), (F(226.5), 3), (F(228.5), 10), (N, 6)):
            bb.inputs['Emission Strength'].default_value = v; bb.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    estudio(sc, tam=5000)
    luces(sc, centro=(0, 0, 60), escala=1.0, potencia=1.0)
    cam, mira = camara(lens=45, fstop=5.6)
    recorrido(cam, mira, [
        (0, (-200, -470, 240), (0, 0, 60), 38),
        (F(228.2), (-60, -520, 190), (0, 0, 70), 40),
        (N, (-30, -540, 175), (0, 0, 72), 40)])
    A['walkie'] = vacio('A·w', (0, 0, 120)); A['camara'] = vacio('A·c', (-120, -10, 60)); A['lentes'] = vacio('A·l', (125, -20, 50))
    return N

N = {'impresion': toma_impresion, 'cierre': toma_cierre}[TOMA]()
bpy.context.view_layer.update(); hornear_modificadores()
preparar_render(sc, N, SALIDA)
exportar_anclas(sc, A, SALIDA.rstrip('_/') + '-anclas.json')
if PRUEBA is not None:
    for _f in PRUEBA:
        sc.frame_set(_f); sc.render.filepath = SALIDA + f'prueba_{_f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
