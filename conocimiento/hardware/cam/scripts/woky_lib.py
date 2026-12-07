# WOKY · biblioteca paramétrica (Blender 4.2 LTS, bpy)
# Diseño asistido por IA · 28-nov-2026
#
# Convenciones del modelo
#   1 unidad de Blender = 1 mm. Z hacia arriba. La cara frontal mira a -Y.
#   Todas las piezas se construyen con mallas procedurales (anillos + tapas en abanico),
#   que salen cerradas y manifold por construcción; los detalles se cortan con booleanos
#   EXACT. Cada pieza imprimible se verifica (bmesh) y se exporta a STL y 3MF en mm.

import bpy, bmesh, math, os, json, struct, zipfile, sys
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)                      # .../woky
FUENTE_BOLD = os.path.join(AQUI, 'fuentes', 'Montserrat-Bold.ttf')
FUENTE_SEMI = os.path.join(AQUI, 'fuentes', 'Montserrat-SemiBold.ttf')
IMG_MARCA = os.path.join(AQUI, 'fuentes', 'alertin-512.png')

K = 32          # muestras por esquina en las carcasas
K_ELEC = 8      # muestras por esquina en la electrónica (placeholders)

# ---------------------------------------------------------------- colores de marca
COL = {
    'arena':         '#FFD99E',
    'naranja_pastel':'#FFC6A0',
    'naranja':       '#FE9A48',
    'ambar':         '#FFB551',
    'translucido':   '#FFF6EC',
    'negro':         '#1D1D1F',
    'pcb':           '#1F2A24',
    'metal':         '#B9BDC3',
    'cobre':         '#C77A2A',
    'ferrita':       '#2B2B2D',
    'bateria':       '#C9CCD1',
    'parlante':      '#3A3A3E',
    'kapton':        '#E3A33B',
    'box3':          '#2E2F33',
    'blanco':        '#F5F2EE',
}

def hex2lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)

# ---------------------------------------------------------------- escena
def escena_nueva():
    global _TMP
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _TMP = None; MATS.clear(); _FONTS.clear()
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 0.001
    sc.unit_settings.length_unit = 'MILLIMETERS'
    return sc

def coleccion(nombre, padre=None):
    c = bpy.data.collections.get(nombre) or bpy.data.collections.new(nombre)
    p = padre or bpy.context.scene.collection
    if c.name not in [x.name for x in p.children]:
        p.children.link(c)
    return c

_TMP = None
def tmp_col():
    global _TMP
    try:
        ok = _TMP is not None and _TMP.name in bpy.data.collections
    except ReferenceError:
        ok = False
    if not ok:
        _TMP = coleccion('_tmp')
    return _TMP

def mover_a(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)

# ---------------------------------------------------------------- materiales
MATS = {}
def material(nombre, color, rough=0.45, metal=0.0, trans=0.0, emis=0.0, emis_col=None, coat=0.0, alpha=1.0, sss=0.0):
    if nombre in MATS:
        return MATS[nombre]
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hex2lin(color)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Transmission Weight'].default_value = trans
    if trans > 0:
        b.inputs['IOR'].default_value = 1.57
    if coat:
        b.inputs['Coat Weight'].default_value = coat
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Scale'].default_value = 2.5      # mm (1 BU = 1 mm)
    if emis > 0:
        b.inputs['Emission Color'].default_value = hex2lin(emis_col or color)
        b.inputs['Emission Strength'].default_value = emis
    m.diffuse_color = hex2lin(color)
    MATS[nombre] = m
    return m

def materiales_base():
    return {
        'arena':        material('Arena (ASA)', COL['arena'], 0.55),
        'naranja_pastel': material('Naranja pastel (ASA)', COL['naranja_pastel'], 0.55),
        'naranja':      material('Naranja PTT (ASA)', COL['naranja'], 0.5),
        'translucido':  material('Translúcido esmerilado (PETG)', COL['translucido'], 0.55, trans=0.35, sss=0.85),
        'negro':        material('Negro (PETG/TPU)', COL['negro'], 0.6),
        'pcb':          material('PCB', COL['pcb'], 0.55),
        'metal':        material('Blindaje metálico', COL['metal'], 0.3, metal=1.0),
        'cobre':        material('Cobre bobina', COL['cobre'], 0.35, metal=1.0),
        'ferrita':      material('Ferrita', COL['ferrita'], 0.7),
        'bateria':      material('Batería LiPo', COL['bateria'], 0.35, metal=0.7),
        'parlante':     material('Parlante', COL['parlante'], 0.6),
        'kapton':       material('Antena FPC (kapton)', COL['kapton'], 0.4),
        'box3':         material('ESP32-S3-BOX-3', COL['box3'], 0.45),
        'led':          material('LED ámbar encendido', COL['ambar'], 0.4, emis=60.0, emis_col=COL['ambar']),
        'blanco':       material('Blanco', COL['blanco'], 0.5),
    }

def asignar(obj, mat):
    obj.data.materials.clear(); obj.data.materials.append(mat)

# ---------------------------------------------------------------- contornos 2D (plano XZ)
def O(cx, cz, W, H, R):
    return dict(cx=cx, cz=cz, W=W, H=H, R=R)

def circ(cx, cz, r):
    return O(cx, cz, 2 * r, 2 * r, r)

def contorno(o, inset=0.0, k=K):
    """Rectángulo redondeado (incluye círculo y estadio) desplazado hacia adentro `inset` mm.
    El muestreo es el mismo para cualquier inset: los anillos se conectan vértice a vértice."""
    cx, cz, W, H, R = o['cx'], o['cz'], o['W'], o['H'], o['R']
    w = W / 2 - inset; h = H / 2 - inset; r = R - inset
    if r <= 0.02:
        raise ValueError('inset %.2f >= radio %.2f' % (inset, R))
    pts = []
    for ox, oz, a0 in ((w - r, h - r, 0), (-(w - r), h - r, 90), (-(w - r), -(h - r), 180), (w - r, -(h - r), 270)):
        for i in range(k + 1):
            a = math.radians(a0 + 90.0 * i / k)
            pts.append((cx + ox + r * math.cos(a), cz + oz + r * math.sin(a)))
    out = []
    for p in pts:
        if not out or abs(p[0] - out[-1][0]) > 1e-6 or abs(p[1] - out[-1][1]) > 1e-6:
            out.append(p)
    if abs(out[0][0] - out[-1][0]) < 1e-6 and abs(out[0][1] - out[-1][1]) < 1e-6:
        out.pop()
    return out

# ---------------------------------------------------------------- mallas por anillos
def _obj_de(nombre, verts, faces, col=None):
    me = bpy.data.meshes.new(nombre)
    me.from_pydata(verts, [], faces)
    me.validate(clean_customdata=False)
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nombre, me)
    (col or tmp_col()).objects.link(ob)
    return ob

def malla_anillos(nombre, anillos, tapa_ini=None, tapa_fin=None, cerrado=False, col=None):
    """anillos: lista de (pts2d, y). tapa_*: (x, y, z) del centro del abanico o None.
    cerrado=True conecta el último anillo con el primero (toroide)."""
    verts, faces = [], []
    n = len(anillos[0][0])
    for pts, y in anillos:
        assert len(pts) == n
        for (x, z) in pts:
            verts.append((x, y, z))
    na = len(anillos)
    tramos = na if cerrado else na - 1
    for a in range(tramos):
        b = (a + 1) % na
        for j in range(n):
            j2 = (j + 1) % n
            faces.append((a * n + j, a * n + j2, b * n + j2, b * n + j))
    if tapa_ini is not None:
        c = len(verts); verts.append(tapa_ini)
        for j in range(n):
            faces.append((c, (j + 1) % n, j))
    if tapa_fin is not None:
        c = len(verts); verts.append(tapa_fin)
        base = (na - 1) * n
        for j in range(n):
            faces.append((c, base + j, base + (j + 1) % n))
    return _obj_de(nombre, verts, faces, col)

def prisma(nombre, o, ya, yb, inset=0.0, k=K, col=None):
    p = contorno(o, inset, k)
    return malla_anillos(nombre, [(p, ya), (p, yb)], (o['cx'], ya, o['cz']), (o['cx'], yb, o['cz']), col=col)

def anillo(nombre, o, a, b, ya, yb, k=K, col=None):
    """Sólido anular entre los contornos desplazados `a` (exterior) y `b` (interior), a<b."""
    pa, pb = contorno(o, a, k), contorno(o, b, k)
    return malla_anillos(nombre, [(pa, ya), (pa, yb), (pb, yb), (pb, ya)], cerrado=True, col=col)

def copa_frontal(nombre, o, y0, ys, w, rf, nf=10, k=K, junta=None):
    """Carcasa frontal: cara plana en y0 con canto redondeado rf, pared w, abierta en ys.
    junta = dict(reb, reb_alto, ran0, ran1, ran_prof): reborde interior con ranura para el cordón,
    integrado en el perfil (sin booleanos, sin caras coplanares)."""
    ri = max(rf - w, 0.6)
    an = []
    for i in range(nf + 1):
        t = math.radians(90.0 * i / nf)
        an.append((contorno(o, rf * (1 - math.sin(t)), k), y0 + rf * (1 - math.cos(t))))
    an.append((contorno(o, 0, k), ys))
    if junta:
        j = junta
        an += [(contorno(o, j['ran0'], k), ys), (contorno(o, j['ran0'], k), ys - j['ran_prof']),
               (contorno(o, j['ran1'], k), ys - j['ran_prof']), (contorno(o, j['ran1'], k), ys),
               (contorno(o, j['reb'], k), ys), (contorno(o, j['reb'], k), ys - j['reb_alto']),
               (contorno(o, w, k), ys - j['reb_alto'] - (j['reb'] - w))]          # chaflán 45° bajo el reborde
    else:
        an.append((contorno(o, w, k), ys))
    for i in range(nf, -1, -1):
        t = math.radians(90.0 * i / nf)
        an.append((contorno(o, w + ri * (1 - math.sin(t)), k), y0 + w + ri * (1 - math.cos(t))))
    return malla_anillos(nombre, an, (o['cx'], y0, o['cz']), (o['cx'], y0 + w, o['cz']))

def tapa_trasera(nombre, o, ys, y1, w, ch, k=K, junta=None):
    """Tapa trasera: cara plana en y1 con chaflán 45° de `ch` mm (imprime boca abajo sin soportes).
    junta = dict(reb, reb_alto, len0, len1, len_alto): reborde interior y lengua que entra en la ranura."""
    an = [(contorno(o, ch, k), y1), (contorno(o, 0, k), y1 - ch), (contorno(o, 0, k), ys)]
    if junta:
        j = junta
        an += [(contorno(o, j['len0'], k), ys), (contorno(o, j['len0'], k), ys - j['len_alto']),
               (contorno(o, j['len1'], k), ys - j['len_alto']), (contorno(o, j['len1'], k), ys),
               (contorno(o, j['reb'], k), ys)]
        yc = ys + j['reb_alto'] + (j['reb'] - w)
        if yc < y1 - w - 0.3:
            an += [(contorno(o, j['reb'], k), ys + j['reb_alto']), (contorno(o, w, k), yc), (contorno(o, w, k), y1 - w)]
        else:                                   # tapa delgada: el reborde llega hasta el fondo
            an += [(contorno(o, j['reb'], k), y1 - w)]
    else:
        an += [(contorno(o, w, k), ys), (contorno(o, w, k), y1 - w)]
    return malla_anillos(nombre, an, (o['cx'], y1, o['cz']), (o['cx'], y1 - w, o['cz']))

def losa(nombre, o, y0, y1, rf, rb, nf=8, k=K):
    """Sólido cerrado con canto redondeado adelante (rf) y atrás (rb)."""
    an = []
    for i in range(nf + 1):
        t = math.radians(90.0 * i / nf)
        an.append((contorno(o, rf * (1 - math.sin(t)), k), y0 + rf * (1 - math.cos(t))))
    for i in range(nf, -1, -1):
        t = math.radians(90.0 * i / nf)
        an.append((contorno(o, rb * (1 - math.sin(t)), k), y1 - rb * (1 - math.cos(t))))
    # quitar anillos repetidos en el tramo recto
    lim = [an[0]]
    for p, y in an[1:]:
        if abs(y - lim[-1][1]) > 1e-6 or p != lim[-1][0]:
            lim.append((p, y))
    return malla_anillos(nombre, lim, (o['cx'], y0, o['cz']), (o['cx'], y1, o['cz']))

def sector(nombre, cx, cz, r0, r1, a0, a1, ya, yb, n=48, col=None):
    """Sector anular en el plano XZ (ángulos en grados, 0 = +X), espesor en Y."""
    verts, faces = [], []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        c, s = math.cos(a), math.sin(a)
        for r in (r0, r1):
            for y in (ya, yb):
                verts.append((cx + r * c, y, cz + r * s))
    # índice: i*4 + (r?2:0) + (y?1:0)
    V = lambda i, ro, yo: i * 4 + ro * 2 + yo
    for i in range(n):
        j = i + 1
        faces.append((V(i, 0, 0), V(j, 0, 0), V(j, 1, 0), V(i, 1, 0)))   # cara ya
        faces.append((V(i, 0, 1), V(i, 1, 1), V(j, 1, 1), V(j, 0, 1)))   # cara yb
        faces.append((V(i, 1, 0), V(j, 1, 0), V(j, 1, 1), V(i, 1, 1)))   # arco exterior
        faces.append((V(i, 0, 0), V(i, 0, 1), V(j, 0, 1), V(j, 0, 0)))   # arco interior
    faces.append((V(0, 0, 0), V(0, 1, 0), V(0, 1, 1), V(0, 0, 1)))
    faces.append((V(n, 0, 0), V(n, 0, 1), V(n, 1, 1), V(n, 1, 0)))
    return _obj_de(nombre, verts, faces, col)

def caja(nombre, x0, x1, y0, y1, z0, z1, r=0.4, k=K_ELEC, col=None):
    r = min(r, (x1 - x0) / 2 - 0.01, (z1 - z0) / 2 - 0.01)
    return prisma(nombre, O((x0 + x1) / 2, (z0 + z1) / 2, x1 - x0, z1 - z0, max(r, 0.05)), y0, y1, k=k, col=col)

def cil(nombre, cx, cz, r, ya, yb, k=K_ELEC * 2, col=None):
    return prisma(nombre, circ(cx, cz, r), ya, yb, k=max(4, k // 4), col=col)

def girar(obj, eje, grados, pivote=(0, 0, 0)):
    """Rota la malla en el espacio del mundo (aplica la transformación a los vértices)."""
    M = Matrix.Translation(Vector(pivote)) @ Matrix.Rotation(math.radians(grados), 4, eje) @ Matrix.Translation(-Vector(pivote))
    obj.data.transform(M); obj.data.update()
    return obj

def trasladar(obj, v):
    obj.data.transform(Matrix.Translation(Vector(v))); obj.data.update(); return obj

def cil_eje(nombre, p0, p1, r, k=16):
    """Cilindro entre dos puntos cualesquiera (para agujeros radiales, USB, etc.)."""
    p0, p1 = Vector(p0), Vector(p1)
    L = (p1 - p0).length
    ob = prisma(nombre, circ(0, 0, r), 0, L, k=max(4, k // 4))
    d = (p1 - p0).normalized()
    q = Vector((0, 1, 0)).rotation_difference(d)
    M = Matrix.Translation(p0) @ q.to_matrix().to_4x4()
    ob.data.transform(M); ob.data.update()
    return ob

# ---------------------------------------------------------------- texto e íconos
_FONTS = {}
def fuente(ruta):
    if ruta not in _FONTS:
        _FONTS[ruta] = bpy.data.fonts.load(ruta)
    return _FONTS[ruta]

def texto_malla(nombre, cuerpo, alto, x, z, ya, yb, ruta=FUENTE_BOLD, espaciado=1.0):
    """Texto en el plano XZ, legible desde el frente (-Y), extruido de ya a yb."""
    cu = bpy.data.curves.new(nombre + '_cu', 'FONT')
    cu.body = cuerpo; cu.font = fuente(ruta); cu.size = alto / 0.72   # Montserrat: alto de mayúscula ≈ 0,72 em
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = espaciado
    cu.extrude = (yb - ya) / 2; cu.resolution_u = 5
    tmp = bpy.data.objects.new(nombre + '_tmp', cu); tmp_col().objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp); bpy.data.curves.remove(cu)
    # local: X derecha, Y arriba, Z extrusión → mundo: X, Z, -Y
    me.transform(Matrix.Rotation(math.radians(90), 4, 'X'))
    me.transform(Matrix.Translation((x, (ya + yb) / 2, z)))
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nombre, me); tmp_col().objects.link(ob)
    return ob

def icono_nfc(nombre, cx, cz, ya, yb, esc=1.0):
    """Ícono NFC: punto + tres ondas hacia +X. Sirve para relieve o bajo relieve."""
    partes = [cil(nombre + '_p', cx - 3.2 * esc, cz, 1.0 * esc, ya, yb, k=24)]
    for i, (r0, r1) in enumerate(((2.6, 3.7), (4.9, 6.0), (7.2, 8.3))):
        partes.append(sector('%s_o%d' % (nombre, i), cx - 3.2 * esc, cz, r0 * esc, r1 * esc, -48, 48, ya, yb, n=24))
    return unir_objetos(partes, nombre)

def grilla_agujeros(nombre, cx, cz, rmax, paso, d, ya, yb, k=12):
    """Agujeros en grilla hexagonal dentro de un círculo de radio rmax."""
    partes = []
    filas = int(rmax / (paso * 0.866)) + 1
    for i in range(-filas, filas + 1):
        z = i * paso * 0.866
        off = (paso / 2) if (i % 2) else 0
        m = int(rmax / paso) + 1
        for j in range(-m, m + 1):
            x = j * paso + off
            if x * x + z * z <= (rmax - d / 2) ** 2:
                partes.append(cil('%s_%d_%d' % (nombre, i, j), cx + x, cz + z, d / 2, ya, yb, k=k))
    return partes

# ---------------------------------------------------------------- booleanos
def unir_objetos(objs, nombre):
    """Junta mallas (sin booleano) en un solo objeto."""
    bpy.context.view_layer.update()
    bm = bmesh.new()
    for o in objs:
        me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    for o in objs:
        d = o.data; bpy.data.objects.remove(o)
        if d.users == 0: bpy.data.meshes.remove(d)
    ob = bpy.data.objects.new(nombre, me); tmp_col().objects.link(ob)
    return ob

def booleano(obj, operandos, op='DIFFERENCE', auto=False):
    if not isinstance(operandos, (list, tuple)):
        operandos = [operandos]
    if not operandos:
        return obj
    cut = unir_objetos(list(operandos), '_operando')
    m = obj.modifiers.new('B', 'BOOLEAN'); m.operation = op; m.object = cut
    m.solver = 'EXACT'; m.use_self = auto or len(operandos) > 1; m.use_hole_tolerant = False
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
    obj.modifiers.clear()
    old = obj.data; obj.data = me
    if old.users == 0: bpy.data.meshes.remove(old)
    d = cut.data; bpy.data.objects.remove(cut); bpy.data.meshes.remove(d)
    soldar(obj)
    return obj

def soldar(obj, dist=2e-4):
    bm = bmesh.new(); bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=dist)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5)
    bm.to_mesh(obj.data); bm.free(); obj.data.update()

def restar(obj, *ops): return booleano(obj, [o for o in ops if o is not None], 'DIFFERENCE')
def sumar(obj, *ops):  return booleano(obj, [o for o in ops if o is not None], 'UNION', auto=True)
def intersectar(obj, op): return booleano(obj, [op], 'INTERSECT')

def pintar_caras(obj, mat, cond):
    """Asigna `mat` a las caras cuyo centro cumple cond(Vector)."""
    if len(obj.data.materials) == 0:                 # deja el slot 0 para el material base de la pieza
        obj.data.materials.append(bpy.data.materials.get('_base') or bpy.data.materials.new('_base'))
    if mat.name not in [m.name for m in obj.data.materials if m]:
        obj.data.materials.append(mat)
    idx = [m.name for m in obj.data.materials].index(mat.name)
    for p in obj.data.polygons:
        if cond(p.center):
            p.material_index = idx

# ---------------------------------------------------------------- verificación de malla
def triangular_fijo(obj):
    """Triangula la pieza una sola vez (oreja: soporta n-gonos cóncavos y pellizcados) para que el chequeo
    y la exportación usen exactamente los mismos triángulos."""
    bm = bmesh.new(); bm.from_mesh(obj.data)
    bmesh.ops.triangulate(bm, faces=bm.faces, quad_method='FIXED', ngon_method='EAR_CLIP')
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(obj.data); bm.free(); obj.data.update()

def chequear(obj):
    bm = bmesh.new(); bm.from_mesh(obj.data)
    bm.transform(obj.matrix_world)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    bd = sum(1 for e in bm.edges if e.is_boundary)
    inc = sum(1 for e in bm.edges if e.is_manifold and not e.is_contiguous)
    nv = sum(1 for v in bm.verts if not v.is_manifold)
    deg = sum(1 for f in bm.faces if f.calc_area() < 1e-9)
    vol = bm.calc_volume(signed=True)
    # componentes conectadas
    vis = set(); comp = 0
    for f0 in bm.faces:
        if f0.index in vis: continue
        comp += 1; pila = [f0]; vis.add(f0.index)
        while pila:
            f = pila.pop()
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in vis:
                        vis.add(g.index); pila.append(g)
    bb = [v.co for v in bm.verts]
    dims = [max(c[i] for c in bb) - min(c[i] for c in bb) for i in range(3)]
    r = dict(pieza=obj.name, triangulos=len(bm.faces), aristas_no_manifold=nm, bordes_abiertos=bd,
             normales_inconsistentes=inc, vertices_no_manifold=nv, caras_degeneradas=deg,
             volumen_mm3=round(vol, 1), componentes=comp, dims_mm=[round(x, 2) for x in dims])
    r['ok'] = (nm == 0 and bd == 0 and inc == 0 and vol > 0)
    bm.free()
    return r

def reparar(obj):
    bm = bmesh.new(); bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data); bm.free(); obj.data.update()

# ---------------------------------------------------------------- exportación
def _tris_impresion(obj, rot):
    """Triángulos en mm, orientados para imprimir (rot = Euler en grados), apoyados en z=0 y centrados."""
    bm = bmesh.new(); bm.from_mesh(obj.data); bm.transform(obj.matrix_world)
    R = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bm.transform(R)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.verts.ensure_lookup_table()
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; zs = [v.co.z for v in bm.verts]
    off = Vector((-(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs)))
    V = [tuple(v.co + off) for v in bm.verts]
    T = [tuple(v.index for v in f.verts) for f in bm.faces]
    N = [tuple(f.normal) for f in bm.faces]
    bm.free()
    return V, T, N

def escribir_stl(ruta, V, T, N, nombre):
    with open(ruta, 'wb') as f:
        cab = ('ALERTIN CAM %s mm' % nombre).encode('ascii', 'replace')[:80]
        f.write(cab.ljust(80, b' ')); f.write(struct.pack('<I', len(T)))
        for t, n in zip(T, N):
            f.write(struct.pack('<3f', *n))
            for i in t: f.write(struct.pack('<3f', *V[i]))
            f.write(b'\0\0')

def escribir_3mf(ruta, V, T, nombre, material_txt):
    ct = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    L = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<model unit="millimeter" xml:lang="es-CL" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
         '<metadata name="Title">%s</metadata>' % nombre,
         '<metadata name="Designer">Equipo Alertín · Hack CChC 2026 · Alertín Cam</metadata>',
         '<metadata name="Description">%s</metadata>' % material_txt,
         '<resources><object id="1" type="model" name="%s"><mesh><vertices>' % nombre]
    L += ['<vertex x="%.4f" y="%.4f" z="%.4f"/>' % v for v in V]
    L.append('</vertices><triangles>')
    L += ['<triangle v1="%d" v2="%d" v3="%d"/>' % t for t in T]
    L.append('</triangles></mesh></object></resources><build><item objectid="1"/></build></model>')
    with zipfile.ZipFile(ruta, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', ct); z.writestr('_rels/.rels', rels)
        z.writestr('3D/3dmodel.model', '\n'.join(L))

def exportar(obj, carpeta, rot, material_txt):
    os.makedirs(carpeta, exist_ok=True)
    V, T, N = _tris_impresion(obj, rot)
    escribir_stl(os.path.join(carpeta, obj.name + '.stl'), V, T, N, obj.name)
    escribir_3mf(os.path.join(carpeta, obj.name + '.3mf'), V, T, obj.name, material_txt)
    xs = [v[0] for v in V]; ys = [v[1] for v in V]; zs = [v[2] for v in V]
    return [round(max(xs) - min(xs), 1), round(max(ys) - min(ys), 1), round(max(zs) - min(zs), 1)]

# ---------------------------------------------------------------- medición
def _bvh(obj, sub=0):
    bm = bmesh.new(); bm.from_mesh(obj.data); bm.transform(obj.matrix_world)
    if sub:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=sub, use_grid_fill=True)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    V = [v.co.copy() for v in bm.verts]; P = [[v.index for v in f.verts] for f in bm.faces]
    pts = V + [f.calc_center_median() for f in bm.faces]
    bm.free()
    return BVHTree.FromPolygons(V, P), pts

def distancia(a, b):
    """Distancia mínima superficie a superficie (muestreada) entre dos objetos, en mm."""
    ta, pa = _bvh(a, 2); tb, pb = _bvh(b, 2)
    d = 1e9
    for p in pa:
        r = tb.find_nearest(p)
        if r[0] is not None: d = min(d, r[3])
    for p in pb:
        r = ta.find_nearest(p)
        if r[0] is not None: d = min(d, r[3])
    return round(d, 1)

def choca(a, b):
    ta, _ = _bvh(a); tb, _ = _bvh(b)
    return len(ta.overlap(tb)) > 0

# ---------------------------------------------------------------- render
def fondo_degradado(w, h):
    """Fondo difuso naranja pastel (como la página explicativa), en espacio de pantalla sRGB."""
    import numpy as np
    def c(hx): hx = hx.lstrip('#'); return np.array([int(hx[i:i+2], 16) / 255 for i in (0, 2, 4)])
    yy, xx = np.mgrid[0:h, 0:w]; u = xx / w; v = yy / h
    img = np.ones((h, w, 3)) * c('#FFF4E8')
    for (cx, cy, rx, ry, col) in ((0.14, 0.22, 0.42, 0.40, '#FFD99E'), (0.88, 0.16, 0.38, 0.34, '#FFC6A0'),
                                  (0.80, 0.86, 0.46, 0.42, '#FFB551'), (0.16, 0.88, 0.40, 0.36, '#FFE1C9')):
        d = ((u - cx) / rx) ** 2 + ((v - cy) / ry) ** 2
        a = np.exp(-d * 1.6)[..., None] * 0.85
        img = img * (1 - a) + c(col) * a
    return img

def componer_sobre_fondo(ruta_png):
    import numpy as np
    im = bpy.data.images.load(ruta_png)
    w, h = im.size
    px = np.array(im.pixels[:]).reshape(h, w, 4)          # fila 0 = abajo
    bg = fondo_degradado(w, h)[::-1]
    a = px[..., 3:4]
    out = px[..., :3] * a + bg * (1 - a)
    res = np.concatenate([out, np.ones((h, w, 1))], axis=2)
    im2 = bpy.data.images.new('compuesto', w, h, alpha=False)
    im2.pixels.foreach_set(res.astype(np.float32).ravel())
    im2.filepath_raw = ruta_png; im2.file_format = 'PNG'; im2.save()
    bpy.data.images.remove(im); bpy.data.images.remove(im2)

def preparar_render(sc, w=1600, h=1100, muestras=160):
    sc.render.engine = 'CYCLES'
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences
        pr.compute_device_type = 'METAL'; pr.get_devices()
        for d in pr.devices: d.use = True
        sc.cycles.device = 'GPU'
    except Exception:
        sc.cycles.device = 'CPU'
    sc.cycles.samples = muestras; sc.cycles.use_denoising = True
    sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    w_ = bpy.data.worlds.new('Mundo'); sc.world = w_; w_.use_nodes = True
    bgn = w_.node_tree.nodes['Background']; bgn.inputs[0].default_value = hex2lin('#FFF1E4'); bgn.inputs[1].default_value = 0.55

def luces(col, centro, escala):
    c = Vector(centro)
    def area(nombre, pos, energia, tam, color='#FFFFFF'):
        L = bpy.data.lights.new(nombre, 'AREA'); L.energy = energia; L.size = tam; L.color = hex2lin(color)[:3]
        o = bpy.data.objects.new(nombre, L); col.objects.link(o)
        o.location = c + Vector(pos) * escala
        d = (c - o.location).normalized(); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        return o
    area('Luz clave', (-1.6, -2.2, 2.0), 9.0e5 * (escala / 100) ** 2, 1.6 * escala, '#FFF4EA')
    area('Luz relleno', (2.4, -1.4, 0.6), 3.2e5 * (escala / 100) ** 2, 2.2 * escala, '#FFE6D2')
    area('Luz contorno', (0.8, 2.4, 1.8), 4.5e5 * (escala / 100) ** 2, 1.2 * escala, '#FFFFFF')

def camara(col, objetivo, direccion, dist, lente=70, nombre='Cámara'):
    cd = bpy.data.cameras.new(nombre); cd.lens = lente; cd.clip_start = 1; cd.clip_end = 20000
    o = bpy.data.objects.new(nombre, cd); col.objects.link(o)
    d = Vector(direccion).normalized()
    o.location = Vector(objetivo) + d * dist
    o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    return o

def piso_sombra(col, z, tam=4000):
    o = prisma('Piso sombra', O(0, 0, tam, tam, 10), -0.5, 0.5, k=2)
    girar(o, 'X', 90); trasladar(o, (0, 0, z))
    mover_a(o, col); o.is_shadow_catcher = True
    return o

def encuadre(objs):
    pts = []
    for o in objs:
        pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
    return (mn + mx) / 2, (mx - mn).length / 2, mn, mx

def render(sc, cam, ruta, ocultar_col=(), mostrar_col=()):
    sc.camera = cam
    for c in bpy.data.collections:
        if c.name in ocultar_col: c.hide_render = True
        if c.name in mostrar_col: c.hide_render = False
    sc.render.filepath = ruta
    bpy.ops.render.render(write_still=True)
    componer_sobre_fondo(ruta)

def prisma_x(nombre, cy, cz, Wy, Hz, R, xa, xb, k=K):
    """Prisma de contorno redondeado en el plano YZ, extruido de x=xa a x=xb."""
    ob = prisma(nombre, O(cy, cz, Wy, Hz, R), -xb, -xa, k=k)
    return girar(ob, 'Z', 90)

def prisma_z(nombre, cx, cy, Wx, Hy, R, za, zb, k=K):
    """Prisma de contorno redondeado en el plano XY, extruido de z=za a z=zb."""
    ob = prisma(nombre, O(cx, cy, Wx, Hy, R), -zb, -za, k=k)
    return girar(ob, 'X', -90)

def plano_imagen(nombre, cx, cz, w, h, y, ruta, fuerza=3.0):
    """Plano con UV e imagen emisiva (pantalla de la BOX-3 en el render)."""
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([(cx - w/2, y, cz - h/2), (cx + w/2, y, cz - h/2), (cx + w/2, y, cz + h/2), (cx - w/2, y, cz + h/2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(); 
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    ob = bpy.data.objects.new(nombre, me); tmp_col().objects.link(ob)
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); tx = nt.nodes.new('ShaderNodeTexImage')
    tx.image = bpy.data.images.load(ruta); em.inputs['Strength'].default_value = fuerza
    nt.links.new(tx.outputs['Color'], em.inputs['Color']); nt.links.new(em.outputs[0], out.inputs[0])
    me.materials.append(m)
    return ob
