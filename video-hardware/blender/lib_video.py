# Alertín · video hardware · librería común de Blender (1 unidad = 1 mm, Z arriba, la cara a la vista mira a -Y)
# Equipo Alertín · Hack CChC 2026 · 13-dic-2026
import bpy, bmesh, math, json, os
from mathutils import Vector, Matrix, Euler
from bpy_extras.object_utils import world_to_camera_view

AQUI = os.path.dirname(os.path.abspath(__file__))
FPS = 30
PAL = dict(fondo='#FBF8F3', tinta='#141210', ambar='#FFB551', linea='#EBE6DE')

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)

_MATS = {}
def mat(nombre, hexcol, rough=0.5, metal=0.0, emis=0.0, emis_hex=None, coat=0.0, alpha=1.0, trans=0.0):
    if nombre in _MATS: return _MATS[nombre]
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(hexcol)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat
    if trans: b.inputs['Transmission Weight'].default_value = trans
    if emis:
        b.inputs['Emission Color'].default_value = srgb(emis_hex or hexcol)
        b.inputs['Emission Strength'].default_value = emis
    if alpha < 1.0:
        b.inputs['Alpha'].default_value = alpha
        m.surface_render_method = 'BLENDED'
    _MATS[nombre] = m
    return m

# ------------------------------------------------------------------ geometría básica
def _link(o, col=None):
    (col or bpy.context.scene.collection).objects.link(o); return o

def caja(nombre, dims, loc=(0, 0, 0), m=None, bevel=0.0, parent=None, seg=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * dims[0], v.co.y * dims[1], v.co.z * dims[2]))
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    o = _link(bpy.data.objects.new(nombre, me)); o.location = loc
    if bevel > 0:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = seg; md.limit_method = 'ANGLE'
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    for p in o.data.polygons: p.use_smooth = bevel > 0
    return o

def cilindro(nombre, r, h, loc=(0, 0, 0), eje='Y', m=None, r2=None, seg=48, parent=None, bevel=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=(r if r2 is None else r2), depth=h)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    o = _link(bpy.data.objects.new(nombre, me)); o.location = loc
    if eje == 'Y': o.rotation_euler = (math.radians(90), 0, 0)
    elif eje == 'X': o.rotation_euler = (0, math.radians(90), 0)
    if m: o.data.materials.append(m)
    if bevel > 0:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
    for p in o.data.polygons: p.use_smooth = True
    md = o.modifiers.new('ws', 'WEIGHTED_NORMAL') if bevel > 0 else None
    if parent: o.parent = parent
    return o

def anillo(nombre, r_ext, r_int, h, loc=(0, 0, 0), eje='Y', m=None, seg=64, parent=None):
    o = cilindro(nombre, r_ext, h, loc, eje, m, seg=seg, parent=parent)
    hueco = cilindro(nombre + '_h', r_int, h * 3, loc, eje, None, seg=seg, parent=parent)
    md = o.modifiers.new('hueco', 'BOOLEAN'); md.object = hueco; md.operation = 'DIFFERENCE'
    hueco.hide_render = True; hueco.hide_viewport = True
    return o

def vacio(nombre, loc=(0, 0, 0), parent=None):
    e = _link(bpy.data.objects.new(nombre, None)); e.location = loc; e.empty_display_size = 5
    if parent: e.parent = parent
    return e

def curva(nombre, pts, r=1.6, m=None, res=24, handles='AUTO'):
    cu = bpy.data.curves.new(nombre, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6
    cu.resolution_u = res; cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p; bp.handle_left_type = handles; bp.handle_right_type = handles
    o = _link(bpy.data.objects.new(nombre, cu))
    if m: o.data.materials.append(m)
    return o

# ------------------------------------------------------------------ utilidades de objetos
def centro_mundo(o):
    cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return sum(cs, Vector()) / 8

def envolver(o, nombre=None):
    """Crea un vacío en el centro de o y lo hace padre de o sin moverlo. Devuelve el vacío."""
    c = centro_mundo(o)
    e = vacio(nombre or ('E·' + o.name), c)
    mw = o.matrix_world.copy(); o.parent = e; o.matrix_parent_inverse = Matrix.Translation(-c)
    o.matrix_basis = mw
    return e

def ocultar(o):
    o.hide_render = True; o.hide_viewport = True

# ------------------------------------------------------------------ escena y render
def preparar_render(sc, frames, salida, pct=75):
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.eevee.taa_render_samples = 8
    sc.eevee.use_raytracing = True
    sc.eevee.ray_tracing_options.resolution_scale = '2'
    sc.eevee.use_shadows = True
    sc.eevee.shadow_ray_count = 1; sc.eevee.shadow_step_count = 6
    sc.render.resolution_x = 1920; sc.render.resolution_y = 1080; sc.render.resolution_percentage = pct
    sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = frames - 1
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.view_settings.exposure = 0.45
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'
    sc.render.image_settings.compression = 15
    sc.render.filepath = salida; sc.render.use_overwrite = False; sc.render.use_placeholder = True
    sc.render.use_motion_blur = False

def estudio(sc, tam=6000, luz=1.0, fondo_hex=None):
    """Ciclorama blanco cálido + mundo suave. Borra el piso de sombra de Cycles."""
    for o in list(bpy.data.objects):
        if o.name.startswith('Piso sombra'): bpy.data.objects.remove(o)
    w = sc.world or bpy.data.worlds.new('Mundo'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes.get('Background'); bg.inputs[0].default_value = srgb('#F3EEE6'); bg.inputs[1].default_value = 0.8 * luz
    # ciclorama: piso + curva + pared
    bm = bmesh.new(); prof = []
    R = tam * 0.12
    for i in range(0, 13):
        a = math.radians(90 * i / 12); prof.append((tam * 0.35 + R * math.sin(a), -R * math.cos(a) + R))
    pts = [(-tam, 0)] + prof + [(tam * 0.35 + R, tam)]
    vs0 = [bm.verts.new((-tam, y, z)) for (y, z) in pts]
    vs1 = [bm.verts.new((tam, y, z)) for (y, z) in pts]
    for i in range(len(pts) - 1): bm.faces.new((vs0[i], vs0[i + 1], vs1[i + 1], vs1[i]))
    me = bpy.data.meshes.new('Ciclorama'); bm.to_mesh(me); bm.free()
    o = _link(bpy.data.objects.new('Ciclorama', me))
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(mat('Fondo blanco cálido', fondo_hex or PAL['fondo'], 0.85, emis=0.45))
    return o

def luces(sc, centro=(0, 0, 60), escala=1.0, potencia=1.0):
    for o in list(bpy.data.objects):
        if o.type == 'LIGHT': bpy.data.objects.remove(o)
    def area(nombre, loc, energia, size, hexcol='#FFFFFF'):
        ld = bpy.data.lights.new(nombre, 'AREA'); ld.energy = energia * potencia; ld.size = size * escala
        ld.color = srgb(hexcol)[:3]; ld.shape = 'DISK'
        o = _link(bpy.data.objects.new(nombre, ld)); o.location = Vector(centro) + Vector(loc) * escala
        t = o.constraints.new('TRACK_TO'); t.target = vacio(nombre + '·mira', centro); t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
        return o
    k = area('Clave', (-260, -300, 340), 9.0e5, 320, '#FFF6EA')
    f = area('Relleno', (330, -200, 120), 2.5e5, 420, '#F4F1FF')
    r = area('Contorno', (120, 360, 300), 6.0e5, 220, '#FFE2BC')
    return k, f, r

def camara(nombre='Cam video', lens=50, fstop=4.0):
    cd = bpy.data.cameras.new(nombre); cd.lens = lens; cd.sensor_width = 36; cd.clip_start = 2; cd.clip_end = 20000
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    c = _link(bpy.data.objects.new(nombre, cd))
    mira = vacio(nombre + '·mira')
    t = c.constraints.new('TRACK_TO'); t.target = mira; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
    cd.dof.focus_object = mira
    bpy.context.scene.camera = c
    return c, mira

def clave(o, frame, **props):
    """props: location=(x,y,z), rotation_euler, scale, lens, value…  Interpolación suave (sine in-out)."""
    for k, v in props.items():
        if k == 'lens':
            o.data.lens = v; o.data.keyframe_insert('lens', frame=frame)
        elif k == 'fstop':
            o.data.dof.aperture_fstop = v; o.data.dof.keyframe_insert('aperture_fstop', frame=frame)
        else:
            setattr(o, k, v); o.keyframe_insert(k, frame=frame)

def suavizar(o, interp='SINE', easing='EASE_IN_OUT'):
    for ad in (o.animation_data, getattr(o.data, 'animation_data', None) if hasattr(o, 'data') and o.data else None):
        if not ad or not ad.action: continue
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = interp; kp.easing = easing

def recorrido(cam, mira, claves):
    """claves: [(frame, pos_cam, pos_mira, lens)]"""
    for f, pc, pm, ln in claves:
        clave(cam, f, location=Vector(pc)); clave(mira, f, location=Vector(pm)); clave(cam, f, lens=ln)
    suavizar(cam); suavizar(mira)
    if cam.data.animation_data:
        for fc in cam.data.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'SINE'; kp.easing = 'EASE_IN_OUT'

def exportar_anclas(sc, anclas, ruta, paso=1):
    """anclas: {nombre: objeto}. Guarda {fps, w, h, frames: {nombre: [[x,y,visible],…]}} en píxeles 1920x1080."""
    cam = sc.camera; out = {n: [] for n in anclas}
    for f in range(sc.frame_start, sc.frame_end + 1, paso):
        sc.frame_set(f)
        for n, o in anclas.items():
            p = world_to_camera_view(sc, cam, o.matrix_world.translation)
            out[n].append([round(p.x * 1920, 1), round((1 - p.y) * 1080, 1), 1 if p.z > 0 else 0])
    json.dump({'fps': FPS, 'paso': paso, 'w': 1920, 'h': 1080, 'anclas': out}, open(ruta, 'w'))

# ------------------------------------------------------------------ materiales de electrónica
def mats_elec():
    return dict(
        pcb_negro=mat('PCB negro mate', '#16181A', 0.45),
        pcb_rojo=mat('PCB rojo', '#B3242B', 0.4),
        pcb_morado=mat('PCB morado', '#4B2A7A', 0.4),
        oro=mat('Oro de pads', '#D9A441', 0.25, metal=1.0),
        cobre=mat('Cobre antena', '#C8833B', 0.3, metal=1.0),
        plata=mat('Blindaje plateado', '#C9CDD2', 0.22, metal=1.0),
        acero=mat('Acero', '#9AA0A6', 0.35, metal=1.0),
        negro=mat('Plástico negro', '#141210', 0.5),
        gris=mat('Plástico gris oscuro', '#2A2826', 0.55),
        blanco_c=mat('Plástico blanco conector', '#EEEAE2', 0.5),
        azul=mat('Plástico azul', '#2F5FB3', 0.45),
        fpc=mat('Flex ámbar', '#C9822A', 0.35),
        vidrio=mat('Vidrio lente', '#0A1020', 0.04, coat=1.0),
        cono=mat('Cono parlante', '#2B2A29', 0.75),
        pouch=mat('Bolsa LiPo', '#B8BCC2', 0.3, metal=0.6),
        kapton=mat('Cinta kapton', '#E3A33B', 0.35),
        cable_rojo=mat('Cable rojo', '#C0322B', 0.45),
        cable_negro=mat('Cable negro', '#1A1A1A', 0.45),
        led_off=mat('LED blanco', '#F2F0EA', 0.3),
        ambar_emis=mat('LED ámbar', '#FFB551', 0.3, emis=6.0, emis_hex='#FFB551'),
        tinta=mat('Tinta', '#141210', 0.5),
    )

def xiao(nombre, M, parent=None, lente_frente=True):
    """XIAO ESP32-S3 Sense en coordenadas locales: placa en el plano XZ (21 × 17,8), cámara hacia -Y."""
    raiz = vacio(nombre, parent=parent)
    caja(nombre + '·placa', (17.8, 1.0, 21.0), (0, 5.2, 0), M['pcb_negro'], 0.2, raiz)
    caja(nombre + '·blindaje ESP32-S3', (12.5, 2.2, 13.5), (0, 6.9, -1.5), M['plata'], 0.35, raiz)
    caja(nombre + '·USB-C', (8.9, 3.2, 7.4), (0, 7.4, 8.4), M['acero'], 0.9, raiz)
    for i in range(7):
        z = -7.62 + i * 2.54
        for x in (-8.4, 8.4):
            caja(nombre + f'·pad{i}{x}', (1.4, 1.1, 1.5), (x, 5.2, z - 1.5), M['oro'], 0.0, raiz)
    caja(nombre + '·conector B2B', (12, 3.0, 4), (0, 3.2, -3), M['negro'], 0.3, raiz)
    caja(nombre + '·placa Sense', (17.8, 1.0, 21.0), (0, 1.2, 0), M['pcb_negro'], 0.2, raiz)
    caja(nombre + '·micrófono PDM', (3.5, 1.1, 2.6), (5.8, 0.4, -6.8), M['plata'], 0.2, raiz)
    caja(nombre + '·ranura microSD', (11.5, 1.6, 6), (0, 2.6, -6.5), M['acero'], 0.3, raiz)
    caja(nombre + '·FPC cámara', (9.0, 0.3, 8.0), (0, 0.4, 3.0), M['fpc'], 0.0, raiz)
    caja(nombre + '·módulo cámara', (8.5, 3.2, 8.5), (0, -1.9, 3.5), M['negro'], 0.4, raiz)
    cilindro(nombre + '·barril', 3.4, 3.4, (0, -4.8, 3.5), 'Y', M['negro'], parent=raiz, bevel=0.3)
    cilindro(nombre + '·lente', 2.2, 0.6, (0, -6.5, 3.5), 'Y', M['vidrio'], parent=raiz)
    cilindro(nombre + '·U.FL', 1.1, 1.0, (-5.5, 7.6, 7.0), 'Y', M['oro'], parent=raiz)
    return raiz

def pn532(nombre, M, parent=None, w=42.7, h=40.4):
    raiz = vacio(nombre, parent=parent)
    caja(nombre + '·placa', (w, 1.6, h), (0, 0, 0), M['pcb_rojo'], 0.3, raiz)
    # antena: espiras de cobre rectangulares en la mitad derecha
    for i in range(4):
        a = 22 - i * 3.2; b = h - 6 - i * 3.2
        for (dx, dz, sx, sz) in ((0, b / 2, a, 0.7), (0, -b / 2, a, 0.7), (a / 2, 0, 0.7, b), (-a / 2, 0, 0.7, b)):
            caja(nombre + f'·espira{i}', (sx, 0.12, sz), (7 + dx, -0.86, dz), M['cobre'], 0.0, raiz)
    caja(nombre + '·chip PN532', (6.5, 1.0, 6.5), (-12, -1.2, 6), M['negro'], 0.2, raiz)
    caja(nombre + '·cristal', (5, 1.4, 2.2), (-12, -1.2, -3), M['plata'], 0.5, raiz)
    caja(nombre + '·selector I2C', (5, 2.0, 7), (-14, -1.4, -12), M['azul'], 0.2, raiz)
    caja(nombre + '·tira pines', (2.6, 2.6, 10.4), (-19.5, 2.1, 0), M['negro'], 0.1, raiz)
    for i in range(4):
        cilindro(nombre + f'·pin{i}', 0.35, 4, (-19.5, 2.6, -3.8 + i * 2.54), 'Y', M['oro'], seg=8, parent=raiz)
    return raiz

def max98357(nombre, M, parent=None):
    raiz = vacio(nombre, parent=parent)
    caja(nombre + '·placa', (18.0, 1.2, 11.0), (0, 0, 0), M['pcb_morado'], 0.25, raiz)
    caja(nombre + '·chip', (3.0, 0.8, 3.0), (-1, -0.9, 1), M['negro'], 0.1, raiz)
    caja(nombre + '·bornera', (5.6, 5.0, 7.5), (6.5, -3.0, 0), M['azul'], 0.3, raiz)
    for i in range(7):
        cilindro(nombre + f'·pin{i}', 0.32, 5, (-7.6 + i * 2.54 * 0.6, -2.8, -4.2), 'Y', M['oro'], seg=8, parent=raiz)
    return raiz

def parlante(nombre, M, parent=None, d=36.0, fondo=5.8):
    raiz = vacio(nombre, parent=parent)
    anillo(nombre + '·marco', d / 2, d / 2 - 2.2, 1.2, (0, -fondo / 2 + 0.6, 0), 'Y', M['acero'], parent=raiz)
    cilindro(nombre + '·cono', d / 2 - 2.0, fondo * 0.55, (0, -fondo * 0.12, 0), 'Y', M['cono'], r2=d / 2 * 0.35, parent=raiz)
    cilindro(nombre + '·tapa polvo', d * 0.12, 1.2, (0, -fondo * 0.25, 0), 'Y', M['negro'], parent=raiz, bevel=0.4)
    cilindro(nombre + '·imán', d * 0.3, fondo * 0.5, (0, fondo * 0.25, 0), 'Y', M['acero'], parent=raiz, bevel=0.4)
    return raiz

def lipo(nombre, M, dims, parent=None):
    raiz = vacio(nombre, parent=parent)
    x, y, z = dims
    caja(nombre + '·bolsa', (x, y, z), (0, 0, 0), M['pouch'], min(y, 3) * 0.45, raiz, seg=4)
    caja(nombre + '·kapton', (x * 0.98, y * 1.02, 6), (0, 0, z / 2 - 4), M['kapton'], 0.3, raiz)
    caja(nombre + '·conector JST', (6, 3, 4.5), (x / 2 + 9, 0, z / 2 - 3), M['blanco_c'], 0.3, raiz)
    for i, (mm, dz) in enumerate(((M['cable_rojo'], 0.9), (M['cable_negro'], -0.9))):
        curva(nombre + f'·cable{i}', [(x / 2 - 2, 0, z / 2 - 3 + dz), (x / 2 + 3, 0, z / 2 + 1 + dz), (x / 2 + 6.5, 0, z / 2 - 3 + dz)], 0.45, mm).parent = raiz
    return raiz

def anillo_led(nombre, M, parent=None, leds=16, d_ext=44.5, d_int=31.8):
    raiz = vacio(nombre, parent=parent)
    anillo(nombre + '·placa', d_ext / 2, d_int / 2, 1.6, (0, 0, 0), 'Y', M['pcb_negro'], parent=raiz)
    r = (d_ext + d_int) / 4; ls = []
    for i in range(leds):
        a = 2 * math.pi * i / leds
        o = caja(nombre + f'·led{i}', (5, 1.6, 5), (r * math.cos(a), -1.5, r * math.sin(a)), M['led_off'], 0.2, raiz)
        o.rotation_euler = (0, -a, 0)
        ls.append(o)
    return raiz, ls

def hornear_modificadores():
    """Aplica todos los modificadores de mallas (bevel, boolean, solidify…) para no recalcularlos en cada cuadro."""
    dg = bpy.context.evaluated_depsgraph_get()
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or not o.modifiers: continue
        if any(m.type == 'SIMPLE_DEFORM' for m in o.modifiers) and o.animation_data: continue
        ev = o.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=True, depsgraph=dg)
        o.modifiers.clear(); o.data = me
    for o in list(bpy.data.objects):
        if o.name.endswith('_h'): bpy.data.objects.remove(o)
