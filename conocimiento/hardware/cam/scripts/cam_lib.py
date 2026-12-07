# Alertín Cam · biblioteca del kit de cámara (Blender 4.2 LTS, bpy)
# Diseño asistido por IA · 28-nov-2026
#
# Se apoya en woky_lib.py / woky_build.py (copiados sin cambios de lógica desde ../woky/scripts):
# misma geometría procedural por anillos, mismos booleanos EXACT, mismo chequeo de malla y exportación STL/3MF.
# Lo nuevo acá: prismas de polígono libre, celosía de rombos imprimible sin soportes, carcasa paramétrica de
# cámara (C920 o Raspberry Pi Camera), visera con ventana óptica limpia, chequeo de viñeteo por rayos,
# exportación GLB en metros (Y arriba) y renders.
#
# Convenciones: 1 unidad = 1 mm, Z arriba. En la cámara, el lente mira a -Y (igual que WOKY).
import bpy, bmesh, math, os, json, sys
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_lib import *
from woky_lib import _obj_de
from woky_build import MEC, cuerpo_estandar, lente

RAIZ_CAM = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # .../hardware/cam

# ---------------------------------------------------------------- tuercas e insertos (cotas de compra)
M3_INSERTO_D, M3_INSERTO_PROF, M3_PASO = 4.2, 5.8, 3.4     # inserto térmico M3 × 5,7 (Ø ext. ≈ 4,6-5,0) [I]
M2_AUTORROSCANTE = 1.7                                       # tornillo M2 autorroscante en plástico [I]
TUERCA_14_AF, TUERCA_14_E = 11.11, 5.56                      # tuerca 1/4"-20 UNC: 7/16" entre caras, 7/32" de alto [I, medida estándar; verificar con la comprada]
PASO_14 = 6.6                                                # pasada del tornillo 1/4" (6,35 mm) + holgura

def materiales_cam():
    M = materiales_base()
    M['aluminio'] = material('Aluminio anodizado (tubo 20×20)', '#C4C8CE', 0.32, metal=1.0)
    M['losa'] = material('Hormigón (maqueta)', '#B7B4AE', 0.8)
    M['moldaje'] = material('Moldaje (maqueta)', '#C9965B', 0.7)
    M['fierro'] = material('Fierro (maqueta)', '#8A4B2A', 0.5, metal=0.4)
    M['mdf'] = material('MDF base maqueta', '#D8C3A0', 0.8)
    M['vidrio'] = material('Lente de vidrio', '#101418', 0.08, coat=1.0)
    M['c920'] = material('Logitech C920 (cuerpo)', '#1B1B1D', 0.35, coat=0.6)
    return M

# ---------------------------------------------------------------- prismas de polígono libre
def poli_prisma(nombre, pts, z0, z1, M=None):
    """Polígono simple (convexo o cóncavo, sentido cualquiera) en XY extruido de z0 a z1.
    M: matriz 4x4 opcional que se aplica a la malla (para orientar cortadores)."""
    n = len(pts)
    verts = [(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts]
    faces = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    ob = _obj_de(nombre, verts, faces)
    # triangulación de tapas por oreja (soporta cóncavos) y normales coherentes
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], quad_method='FIXED', ngon_method='EAR_CLIP')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free()
    if M is not None:
        ob.data.transform(M)
    ob.data.update()
    return ob

def recortar_poli(pts, eje, lim, mayor=True):
    """Sutherland-Hodgman contra un semiplano: coordenada `eje` (0 ó 1) >= lim (mayor) o <= lim."""
    def dentro(p): return p[eje] >= lim if mayor else p[eje] <= lim
    def corte(a, b):
        t = (lim - a[eje]) / (b[eje] - a[eje])
        return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    out = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        if dentro(b):
            if not dentro(a): out.append(corte(a, b))
            out.append(b)
        elif dentro(a):
            out.append(corte(a, b))
    return out

def rombos_pared(v0, v1, z0, z1, barra=3.5, margen_abajo=2.0):
    """Ventanas de una celosía en X (rombos a 45°) para una pared de ancho [v0, v1] y alto [z0, z1].
    Imprimible de pie sin soportes: ningún borde superior es horizontal (las ventanas que tocarían el techo
    se omiten, las de abajo se recortan contra el piso = suelo, y las de los costados contra el cordón = borde vertical).
    Devuelve una lista de polígonos (v, z)."""
    h = (v1 - v0) / 2.0
    vc = (v0 + v1) / 2.0
    Q = h + barra / math.sqrt(2)
    zb = z0 + h + margen_abajo
    out = []
    j = -1
    while True:
        zc = zb + j * Q
        if zc - h > z1: break
        cols = [vc] if j % 2 == 0 else [vc - Q, vc + Q]
        for c in cols:
            if zc + h > z1: continue                    # techo plano: no
            p = [(c + h, zc), (c, zc + h), (c - h, zc), (c, zc - h)]
            p = recortar_poli(p, 0, v0, True); p = recortar_poli(p, 0, v1, False) if p else p
            p = recortar_poli(p, 1, z0, True) if p else p
            if p and len(p) >= 3:
                xs = [q[0] for q in p]; zs = [q[1] for q in p]
                if max(xs) - min(xs) > 3 and max(zs) - min(zs) > 3:
                    out.append(p)
        j += 1
    return out

def cortadores_pared(nombre, polis, origen, eje_v, eje_z, normal, n0, n1):
    """Prismas que atraviesan una pared: polígonos en (v, z) de la pared, extruidos a lo largo de `normal` de n0 a n1."""
    U, V, N = Vector(eje_v).normalized(), Vector(eje_z).normalized(), Vector(normal).normalized()
    M = Matrix(((U.x, V.x, N.x, origen[0]), (U.y, V.y, N.y, origen[1]), (U.z, V.z, N.z, origen[2]), (0, 0, 0, 1)))
    return [poli_prisma('%s_%d' % (nombre, i), p, n0, n1, M) for i, p in enumerate(polis)]

def canal_cable(nombre, cx, cy, ang, z0, z1, r_ext=4.2, r_int=2.4, boca=3.2):
    """Canaleta en C extruida en Z (cable USB Ø ≈ 4 mm [I] entra a presión por la boca). Devuelve (sólido, cortador)."""
    sol = cil_z(nombre, cx, cy, r_ext, z0, z1, k=40)
    a = math.radians(ang); d = Vector((math.cos(a), math.sin(a))); p = Vector((-d.y, d.x))
    c = Vector((cx, cy))
    q = [c + p * boca / 2, c + p * boca / 2 + d * (r_ext + 2), c - p * boca / 2 + d * (r_ext + 2), c - p * boca / 2]
    cut = unir_objetos([cil_z('_ci', cx, cy, r_int, z0 - 1, z1 + 1, k=32),
                        poli_prisma('_boca', [tuple(v) for v in q], z0 - 1, z1 + 1)], nombre + '_cut')
    return sol, cut

def cil_z(nombre, cx, cy, r, z0, z1, k=32):
    pts = [(cx + r * math.cos(2 * math.pi * i / k), cy + r * math.sin(2 * math.pi * i / k)) for i in range(k)]
    return poli_prisma(nombre, pts, z0, z1)

def hex_z(nombre, cx, cy, af, z0, z1, rot=0.0):
    r = af / math.sqrt(3)
    pts = [(cx + r * math.cos(math.radians(rot + 60 * i)), cy + r * math.sin(math.radians(rot + 60 * i))) for i in range(6)]
    return poli_prisma(nombre, pts, z0, z1)

def caja_z(nombre, x0, x1, y0, y1, z0, z1):
    return poli_prisma(nombre, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1)

def matriz_ejes(X, Y, Z, T=(0, 0, 0)):
    """Matriz cuyo eje local X va a X (mundo), etc."""
    return Matrix(((X[0], Y[0], Z[0], T[0]), (X[1], Y[1], Z[1], T[1]), (X[2], Y[2], Z[2], T[2]), (0, 0, 0, 1)))

# ---------------------------------------------------------------- visera con ventana óptica limpia
def visera(nom, cx, cz, ap_base, ap_fin, y_cara, y_fin, y_fl0, y_fl1, pared, r_fl, k=24):
    """Parasol hueco (sin nada delante del lente). ap_* = (semiancho X, semialto Z, radio).
    La apertura es constante desde la cámara hasta la cara de la carcasa (y_cara) y se abre según el campo
    visual hasta y_fin. Pestaña circular r_fl entre y_fl0 e y_fl1 (queda presa detrás del anillo)."""
    def O_(hx, hz, R): return O(cx, cz, 2 * hx, 2 * hz, min(R, hx - 0.05, hz - 0.05))
    ib, ie = O_(*ap_base), O_(*ap_fin)
    fl = O(cx, cz, 2 * r_fl, 2 * r_fl, r_fl - 0.05)
    an = [(contorno(ie, -pared, k), y_fin),
          (contorno(ib, -pared, k), y_cara),
          (contorno(ib, -pared, k), y_fl0),
          (contorno(fl, 0, k), y_fl0),
          (contorno(fl, 0, k), y_fl1),
          (contorno(ib, 0, k), y_fl1),
          (contorno(ib, 0, k), y_cara),
          (contorno(ie, 0, k), y_fin)]
    return malla_anillos(nom, an, cerrado=True)

# ---------------------------------------------------------------- carcasa de cámara paramétrica
def carcasa_camara(P, M):
    """Construye la carcasa (frente, trasera, anillo, visera) y los placeholders del equipo comprado.
    Devuelve dict(piezas=[(obj, mat, rot, txt, capa)], equipo=[(obj, capa)], info=...)."""
    N = P['nombre']; w = MEC['pared']
    o = P['contorno']; y0, ys, y1 = P['y0'], P['ys'], P['y1']
    lx, lz = P['lente_xz']
    fr, ta = cuerpo_estandar(N, o, y0, y1, ys, P['rf'], P['ch'], P['jefes'], jefe_largo=P.get('jefe_largo', 10.0))
    # anillo translúcido: agujero en la cara
    restar(fr, cil('_anillo', lx, lz, P['anillo_r'] + 0.15, y0 - 1, y0 + w + 0.6, k=128))
    for t in P.get('textos', []):
        restar(fr, texto_malla('_txt', t['txt'], t['alto'], t['x'], t['z'], y0 - 1, y0 + 0.6, espaciado=t.get('espaciado', 1.0)))
        pintar_caras(fr, M['negro'], (lambda tt: (lambda c: y0 + 0.05 < c.y < y0 + 0.65 and abs(c.x - tt['x']) < tt['ancho'] / 2 and abs(c.z - tt['z']) < tt['alto'] / 2 + 1))(t))
    # topes que ubican el equipo, cortes de cable y extras de cada variante
    if P.get('topes_frente'): sumar(fr, *P['topes_frente']())
    if P.get('extra_frente_sumar'): sumar(fr, *P['extra_frente_sumar']())
    if P.get('cortes_frente'): restar(fr, *P['cortes_frente']())
    # tuerca 1/4"-20 cautiva en la trasera (cuelga del carro de la grúa o de cualquier trípode)
    tx, tz = P['tuerca_xz']; rj = P['jefe_tuerca_r']
    yi = y1 - w                                   # cara interior de la tapa
    sumar(ta, cil('_jefe14', tx, tz, rj, yi - P['jefe_tuerca_alto'], yi + 0.2, k=48))
    a = yi - P['jefe_tuerca_alto'] - 1.0                 # boca del bolsillo (lado cámara)
    b = yi - P['jefe_tuerca_alto'] + TUERCA_14_E + 0.25   # fondo del bolsillo: quedan ≈ 3,2 mm de piso hasta la cara exterior
    hx = hex_z('_hex', 0, 0, TUERCA_14_AF + 0.3, -b, -a, rot=30)
    hx.data.transform(matriz_ejes((1, 0, 0), (0, 0, 1), (0, -1, 0), (tx, 0, tz)))
    restar(ta, hx, cil('_paso14', tx, tz, PASO_14 / 2, yi - P['jefe_tuerca_alto'] - 1, y1 + 1, k=48))
    if P.get('postes_trasera'): sumar(ta, *P['postes_trasera']())
    if P.get('cortes_trasera'): restar(ta, *P['cortes_trasera']())
    an = lente(N + '-anillo', lx, lz, P['anillo_r'], P['anillo_pest'], y0, w, pest=1.2, hueco_r=P['anillo_hueco'])
    vi = visera(N + '-visera', lx, lz, P['ap_base'], P['ap_fin'], y0 - 0.2, P['y_visera'], y0 + w + 1.2, y0 + w + 2.4,
                1.6, P['visera_fl'])
    piezas = [(fr, M['naranja_pastel'], (-90, 0, 0), 'ASA o PETG naranja pastel mate · cara con ALERTÍN hacia arriba', -3),
              (ta, M['arena'], (-90, 0, 0), 'ASA o PETG arena · cara trasera sobre la cama', 2.6),
              (an, M['translucido'], (-90, 0, 0), 'PETG translúcido natural · cara vista hacia arriba', -4.4),
              (vi, M['negro'], (-90, 0, 0), 'PETG negro mate · pestaña sobre la cama (el interior negro corta reflejos)', -6.2)]
    return dict(piezas=piezas)

def rayos_vineteo(pupila, eje, arriba, hfov, vfov, objs, n=24):
    """Lanza rayos desde la pupila por el borde y el interior del campo visual (rectángulo hfov × vfov) y cuenta
    cuántos chocan con `objs`. eje = dirección del lente; arriba = eje vertical de la imagen."""
    E = Vector(eje).normalized(); U = Vector(arriba).normalized(); R = E.cross(U).normalized()
    arboles = []
    for o in objs:
        bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        arboles.append((o.name, BVHTree.FromBMesh(bm))); bm.free()
    th, tv = math.tan(math.radians(hfov / 2)), math.tan(math.radians(vfov / 2))
    dirs = []
    for i in range(n + 1):
        s = -1 + 2 * i / n
        for (a, b) in ((s, -1), (s, 1), (-1, s), (1, s), (s, 0), (0, s)):
            dirs.append((E + R * a * th + U * b * tv).normalized())
    bloq = {}
    for d in dirs:
        for nom, t in arboles:
            hit = t.ray_cast(Vector(pupila) + d * 0.01, d, 500.0)
            if hit[0] is not None:
                bloq[nom] = bloq.get(nom, 0) + 1
    return dict(rayos=len(dirs), bloqueados=sum(bloq.values()), por_pieza=bloq)

# ---------------------------------------------------------------- kit: verificar, exportar, medir, guardar
class Kit:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sc = escena_nueva()
        self.M = materiales_cam()
        self.c_imp = coleccion('Piezas impresas')
        self.c_eq = coleccion('Equipo comprado')
        self.c_ren = coleccion('Render')
        self.piezas = []; self.equipo = []; self.chequeos = []; self.medidas = []; self.extra = {}

    def pieza(self, obj, mat, rot, txt, carpeta, copias=1, capa=0.0):
        mover_a(obj, self.c_imp)
        if not obj.data.materials: asignar(obj, mat)
        else:
            for i, m in enumerate(obj.data.materials):
                if m is None or m.name.startswith('_base'): obj.data.materials[i] = mat
        self.piezas.append(dict(obj=obj, mat=mat, rot=rot, txt=txt, carpeta=carpeta, copias=copias, capa=capa))
        return obj

    def eq(self, obj, mat, capa=0.0):
        mover_a(obj, self.c_eq)
        if mat is not None: asignar(obj, mat)
        self.equipo.append(dict(obj=obj, capa=capa)); return obj

    def verificar_y_exportar(self):
        for p in self.piezas:
            obj = p['obj']
            triangular_fijo(obj)
            r = chequear(obj)
            if not r['ok']:
                reparar(obj); r = chequear(obj); r['reparada'] = True
            r['impresion_mm'] = exportar(obj, os.path.join(RAIZ_CAM, 'imprimir', p['carpeta']), p['rot'], p['txt'])
            r['material'] = p['txt']; r['copias'] = p['copias']; r['carpeta'] = p['carpeta']
            self.chequeos.append(r)
            print('[malla]', json.dumps(r, ensure_ascii=False))

    def medir(self, pares):
        objs = {o.name: o for o in bpy.data.objects}
        for etq, a, b, meta in pares:
            d = distancia(objs[a], objs[b])
            self.medidas.append(dict(par=etq, a=a, b=b, distancia_mm=d, meta=meta))
            print('[medida] %s: %.2f mm (meta %s)' % (etq, d, meta))

    def colisiones(self, permitidos=()):
        objs = [p['obj'] for p in self.piezas] + [e['obj'] for e in self.equipo]
        out = []
        for i in range(len(objs)):
            for j in range(i + 1, len(objs)):
                a, b = objs[i], objs[j]
                if (a.name, b.name) in permitidos or (b.name, a.name) in permitidos: continue
                if choca(a, b): out.append((a.name, b.name))
        self.extra['choques'] = out
        print('[choques]', out)
        return out

    def guardar(self, nombre_blend=None):
        for c in list(bpy.data.collections):
            if c.name == '_tmp' and not c.objects: bpy.data.collections.remove(c)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(RAIZ_CAM, 'blend', (nombre_blend or self.nombre) + '.blend'), compress=True)

    def informe(self, extra=None):
        d = dict(conjunto=self.nombre, mallas=self.chequeos, distancias=self.medidas, **self.extra, **(extra or {}))
        with open(os.path.join(RAIZ_CAM, 'medidas', self.nombre + '.json'), 'w') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)

    # ------------------------------------------------------------ GLB en metros, Y arriba
    def exportar_glb(self, objs, ruta, desplaz=None):
        """Copia las mallas en metros (aplicando la transformación) y exporta un GLB con materiales PBR."""
        col = coleccion('_glb')
        S = Matrix.Scale(0.001, 4)
        copias = []
        for o in objs:
            if o.type != 'MESH': continue
            me = o.data.copy()
            T = o.matrix_world
            if desplaz and o.name in desplaz: T = Matrix.Translation(Vector(desplaz[o.name])) @ T
            me.transform(S @ T)
            c = bpy.data.objects.new(o.name, me); col.objects.link(c); copias.append(c)
        bpy.ops.object.select_all(action='DESELECT')
        for c in copias: c.select_set(True)
        bpy.context.view_layer.objects.active = copias[0]
        bpy.ops.export_scene.gltf(filepath=ruta, export_format='GLB', use_selection=True, export_yup=True,
                                  export_apply=True, export_materials='EXPORT', export_cameras=False, export_lights=False)
        for c in copias:
            d = c.data; bpy.data.objects.remove(c); bpy.data.meshes.remove(d)
        bpy.data.collections.remove(col)
        print('[glb] %s %.2f MB' % (ruta, os.path.getsize(ruta) / 1e6))
        return os.path.getsize(ruta)

    # ------------------------------------------------------------ render
    def render(self, visibles, ruta, direccion, lente=60, w=1600, h=1100, muestras=48, dist_f=5.0, piso=True):
        sc = self.sc
        preparar_render(sc, w, h, muestras)
        for o in bpy.data.objects:
            if o.type in ('MESH', 'FONT'): o.hide_render = o not in visibles
        for o in list(self.c_ren.objects): bpy.data.objects.remove(o)
        bpy.context.view_layer.update()
        cen, rad, mn, mx = encuadre([o for o in visibles if o.type == 'MESH'])
        luces(self.c_ren, cen, rad * 1.2)
        if piso: piso_sombra(self.c_ren, mn.z - 0.2, tam=rad * 12)
        cam = camara(self.c_ren, cen, direccion, rad * dist_f, lente=lente, nombre='Cámara')
        render(sc, cam, ruta)
        print('[render]', ruta)
