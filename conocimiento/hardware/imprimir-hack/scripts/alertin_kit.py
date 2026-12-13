# Alertín · piezas comunes y flujo de cierre de un dispositivo imprimible
# (lee specs.json, arma piezas, verifica malla, exporta STL/3MF, mide holguras, choques, guarda .blend y renderiza)
# Equipo Alertín · Hack CChC 2026 · 12-dic-2026
#
# Convención: 1 unidad de Blender = 1 mm. Z arriba. La cara a la vista de cada dispositivo mira a -Y.
import bpy, os, json, math, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alertin_lib import *
from alertin_lib import _obj_de, _tris_impresion

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # .../imprimir-hack

# ---------------------------------------------------------------- paleta Alertín (landing: blanco cálido, tinta, ámbar)
PAL = dict(blanco='#F6F3EE', linea='#EBE6DE', tinta='#141210', ambar='#FFB551', suave='#FBE8CF', gris='#6B655D')

def materiales_alertin():
    M = materiales_base()
    M['carcasa'] = material('Carcasa blanco cálido (PETG/PLA)', PAL['blanco'], 0.5)
    M['tapa'] = material('Tapa gris línea (PETG/PLA)', PAL['linea'], 0.55)
    M['tinta'] = material('Tinta (PETG negro)', PAL['tinta'], 0.55)
    M['ambar'] = material('Ámbar Alertín', PAL['ambar'], 0.45)
    M['difusor'] = material('PETG translúcido natural', '#FFF8EE', 0.5, trans=0.35, sss=0.85)
    M['led'] = material('LED ámbar encendido', PAL['ambar'], 0.4, emis=40.0, emis_col=PAL['ambar'])
    M['iman'] = material('Imán de neodimio', '#B9BDC3', 0.25, metal=1.0)
    M['lente_cam'] = material('Lente de cámara', '#0E1114', 0.08, coat=1.0)
    M['lentes'] = material('Lentes de seguridad (policarbonato)', '#DDE6EA', 0.05, trans=0.9)
    M['montura'] = material('Montura lentes', '#2B2B2D', 0.5)
    M['madera'] = material('Base maqueta', '#D8C3A0', 0.8)
    M['hormigon'] = material('Hormigón maqueta', '#B7B4AE', 0.8)
    return M

def leer_specs(ruta):
    with open(ruta) as f:
        return json.load(f)

def fij(mec):
    """Diámetros de fijación según el modo: inserto a calor o tornillo autorroscante."""
    m = mec['fijacion']
    if m['modo'] == 'inserto':
        return dict(agujero_d=m['inserto_agujero_d'], prof=m['inserto_prof'], paso_d=m['paso_d'], cabeza_d=m['cabeza_d'], cabeza_prof=m['cabeza_prof'])
    return dict(agujero_d=m['autorroscante_piloto_d'], prof=m['autorroscante_prof'], paso_d=m['paso_d'], cabeza_d=m['cabeza_d'], cabeza_prof=m['cabeza_prof'])

# ---------------------------------------------------------------- cuerpo: copa frontal + tapa trasera con lengua y ranura
def cuerpo(nom, o, y0, y1, ys, rf, ch, jefes, mec, jefe_d=None, jefe_largo=10.0):
    """Copa frontal (cara a la vista en y0, abierta en ys) y tapa trasera (cara en y1) que calzan con lengua y ranura.
    Los jefes llevan inserto M3 (o piloto autorroscante) en la copa; el tornillo entra por la tapa."""
    w = mec['pared']; F = fij(mec)
    jd = jefe_d or max(F['agujero_d'] + 3.2, 7.0)
    hol = mec['holgura']
    reb = w + 3.0
    jf = dict(reb=reb, reb_alto=3.0, ran0=w + 0.6, ran1=w + 0.6 + 1.2 + 2 * hol, ran_prof=1.6)
    jt = dict(reb=reb, reb_alto=1.4, len0=w + 0.6 + hol, len1=w + 0.6 + hol + 1.2, len_alto=1.2)
    fr = copa_frontal(nom + '-frente', o, y0, ys, w, rf, junta=jf)
    ta = tapa_trasera(nom + '-trasera', o, ys, y1, w, ch, junta=jt)
    if jefes:
        sumar(fr, *[cil('_jefe%d' % i, x, z, jd / 2, ys - jefe_largo, ys - 0.4, k=32) for i, (x, z) in enumerate(jefes)])
        restar(fr, *[cil('_ins%d' % i, x, z, F['agujero_d'] / 2, ys - F['prof'], ys + 1, k=24) for i, (x, z) in enumerate(jefes)])
        sumar(ta, *[cil('_col%d' % i, x, z, jd / 2, ys - 0.3, y1 - w + 0.2, k=32) for i, (x, z) in enumerate(jefes)])
        cort = []
        for i, (x, z) in enumerate(jefes):
            cort.append(cil('_pas%d' % i, x, z, F['paso_d'] / 2, ys - 1, y1 + 1, k=24))
            cort.append(cil('_cab%d' % i, x, z, F['cabeza_d'] / 2, y1 - F['cabeza_prof'], y1 + 1, k=32))
        restar(ta, *cort)
    return fr, ta

def columnas_inserto(ta, pts, y1, mec, prof=None):
    """Columnas ciegas con inserto que entra desde la cara trasera (para el clip). Quedan 1 mm de piso ciego."""
    F = fij(mec); w = mec['pared']; prof = prof or F['prof']
    sumar(ta, *[cil('_cc%d' % i, x, z, F['agujero_d'] / 2 + 1.8, y1 - prof - 1.0, y1 - w + 0.2, k=32) for i, (x, z) in enumerate(pts)])
    restar(ta, *[cil('_ci%d' % i, x, z, F['agujero_d'] / 2, y1 - prof, y1 + 1, k=24) for i, (x, z) in enumerate(pts)])

def lente_anular(nom, cx, cz, r, r_pest, y_cara, w, pest=1.2, hueco_r=None):
    """Difusor translúcido que llena una abertura circular, con pestaña interior que lo retiene."""
    L = cil(nom, cx, cz, r, y_cara, y_cara + w, k=128)
    sumar(L, cil('_pest', cx, cz, r_pest, y_cara + w - 0.05, y_cara + w + pest, k=128))
    if hueco_r:
        restar(L, cil('_hueco', cx, cz, hueco_r, y_cara - 1, y_cara + w + pest + 1, k=64))
    return L

def clip_u(nom, x_c, z_base0, z_bend, y_apoyo, ancho, abertura, e1=3.2, e2=3.0, tornillos=(), lengua_desde=None, mec=None):
    """Pinza en U (cinturón, ala de casco, patilla). Base contra la pieza, curva arriba, lengua hacia abajo
    con labio de entrada. Se imprime de canto (perfil en U sobre la cama) para que las capas sigan la flexión."""
    gap = abertura
    rc = gap / 2 + 0.05; R = gap / 2 + e1 - 0.05
    yb0 = y_apoyo; yb1 = yb0 + e1; yl0 = yb1 + gap; yl1 = yl0 + e2
    zl0 = lengua_desde if lengua_desde is not None else z_base0 + 16
    base = caja(nom, x_c - ancho / 2, x_c + ancho / 2, yb0, yb1 + 0.05, z_base0, z_bend + 0.05, r=4, k=12)
    leng = caja('_leng', x_c - ancho / 2, x_c + ancho / 2, yl0 - 0.05, yl1, zl0, z_bend + 0.05, r=4, k=12)
    cur = sector('_curva', 0, 0, rc, R, 0, 180, -ancho / 2 + 0.05, ancho / 2 - 0.05, n=32)
    girar(cur, 'Z', 90)
    trasladar(cur, (x_c, yb1 + rc, z_bend))
    lab = cil_eje('_labio', (x_c - ancho / 2 + 0.05, yl0 - 0.2, zl0 + 1.6), (x_c + ancho / 2 - 0.05, yl0 - 0.2, zl0 + 1.6), 1.4, k=24)
    sumar(base, leng, cur, lab)
    if tornillos and mec:
        F = fij(mec); cort = []
        for i, (x, z) in enumerate(tornillos):
            cort.append(cil('_cp%d' % i, x, z, F['paso_d'] / 2, yb0 - 1, yb1 + 1, k=24))
            cort.append(cil('_cv%d' % i, x, z, F['cabeza_d'] / 2, yb1 - 1.8, yb1 + 1, k=32))
        restar(base, *cort)
    return base

def hex_y(nombre, cx, cz, af, ya, yb, punta_arriba=True):
    """Prisma hexagonal (tuerca) en el plano XZ, extruido en Y. af = entre caras."""
    r = af / math.sqrt(3)
    rot = 90 if punta_arriba else 0
    pts = [(cx + r * math.cos(math.radians(rot + 60 * i)), cz + r * math.sin(math.radians(rot + 60 * i))) for i in range(6)]
    verts = [(x, ya, z) for x, z in pts] + [(x, yb, z) for x, z in pts]
    faces = [tuple(range(5, -1, -1)), tuple(range(6, 12))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)]
    return _obj_de(nombre, verts, faces)

def hex_z(nombre, cx, cy, af, za, zb, punta_x=True):
    """Prisma hexagonal en el plano XY, extruido en Z."""
    r = af / math.sqrt(3); rot = 0 if punta_x else 30
    pts = [(cx + r * math.cos(math.radians(rot + 60 * i)), cy + r * math.sin(math.radians(rot + 60 * i))) for i in range(6)]
    verts = [(x, y, za) for x, y in pts] + [(x, y, zb) for x, y in pts]
    faces = [tuple(range(5, -1, -1)), tuple(range(6, 12))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)]
    return _obj_de(nombre, verts, faces)

def caja_xyz(nombre, x0, x1, y0, y1, z0, z1, r=0.4):
    return caja(nombre, x0, x1, y0, y1, z0, z1, r=r)

def cil_z(nombre, cx, cy, r, z0, z1, k=32):
    return cil_eje(nombre, (cx, cy, z0), (cx, cy, z1), r, k=k)

def cil_x(nombre, cy, cz, r, x0, x1, k=32):
    return cil_eje(nombre, (x0, cy, cz), (x1, cy, cz), r, k=k)

# ---------------------------------------------------------------- dispositivo
class Dispositivo:
    def __init__(self, nombre, specs):
        self.nombre = nombre
        self.S = specs
        self.dir = os.path.join(BASE, nombre)
        self.sc = escena_nueva()
        self.M = materiales_alertin()
        self.c_car = coleccion('Piezas impresas')
        self.c_ele = coleccion('Electrónica y compras')
        self.c_exp = coleccion('Vista explotada')
        self.c_ren = coleccion('Render')
        self.piezas = []      # dict(obj, mat, rot, material, capa, cantidad, repuestos, relleno, nota)
        self.elec = []        # (obj, capa, etiqueta, hero)
        self.medidas = []
        self.extra_hero = []
        self.ocultas_hero = []

    def pieza(self, obj, mat, rot, material_txt, capa=0.0, cantidad=1, repuestos=0, relleno=0.20, nota='', material='PETG'):
        mover_a(obj, self.c_car)
        if not obj.data.materials:
            asignar(obj, mat)
        else:
            for i, m in enumerate(obj.data.materials):
                if m is None or m.name.startswith('_base'):
                    obj.data.materials[i] = mat
        self.piezas.append(dict(obj=obj, mat=mat, rot=rot, txt=material_txt, capa=capa, cantidad=cantidad,
                                repuestos=repuestos, relleno=relleno, nota=nota, material=material))
        return obj

    def e(self, obj, mat, capa=0.0, etiqueta=True, hero=False):
        mover_a(obj, self.c_ele)
        if mat is not None: asignar(obj, mat)
        self.elec.append((obj, capa, etiqueta, hero)); return obj

    def verificar_y_exportar(self):
        dstl = os.path.join(self.dir, 'stl'); d3 = os.path.join(self.dir, '3mf')
        os.makedirs(dstl, exist_ok=True); os.makedirs(d3, exist_ok=True)
        cama = self.S.get('impresora', {}).get('cama_mm', [220, 220, 250])
        res = []
        for p in self.piezas:
            obj = p['obj']
            triangular_fijo(obj)
            r = chequear(obj)
            if not r['ok']:
                reparar(obj); r = chequear(obj); r['reparada'] = True
            V, T, N = _tris_impresion(obj, p['rot'])
            escribir_stl(os.path.join(dstl, obj.name + '.stl'), V, T, N, obj.name)
            escribir_3mf(os.path.join(d3, obj.name + '.3mf'), V, T, obj.name, p['txt'])
            xs = [v[0] for v in V]; ys = [v[1] for v in V]; zs = [v[2] for v in V]
            dims = [round(max(xs) - min(xs), 1), round(max(ys) - min(ys), 1), round(max(zs) - min(zs), 1)]
            r.update(impresion_mm=dims, cabe_en_cama=dims[0] <= cama[0] - 10 and dims[1] <= cama[1] - 10 and dims[2] <= cama[2],
                     material=p['material'], orientacion=p['txt'], cantidad=p['cantidad'], repuestos=p['repuestos'],
                     relleno=p['relleno'], nota=p['nota'])
            res.append(r)
            print('[malla]', json.dumps(r, ensure_ascii=False))
        self.chequeos = res
        return res

    def medir(self, pares):
        objs = {o.name: o for o in bpy.data.objects}
        for etiqueta, a, b, meta in pares:
            d = distancia(objs[a], objs[b])
            self.medidas.append(dict(par=etiqueta, a=a, b=b, distancia_mm=d, meta=meta))
            print('[medida] %s: %.1f mm (meta %s)' % (etiqueta, d, meta))

    def colisiones(self, permitidos=()):
        objs = [o for o, *_ in self.elec] + [p['obj'] for p in self.piezas]
        out = []
        for i in range(len(objs)):
            for j in range(i + 1, len(objs)):
                a, b = objs[i], objs[j]
                if (a.name, b.name) in permitidos or (b.name, a.name) in permitidos: continue
                if choca(a, b): out.append((a.name, b.name))
        self.choques = out
        print('[choques]', out)
        return out

    def explotar(self, paso, eje=(0, 1, 0)):
        ej = Vector(eje)
        for p in self.piezas:
            obj = p['obj']
            if obj.name in self.ocultas_hero and obj.hide_viewport: continue
            c = obj.copy(); c.name = obj.name + ' (explotada)'; self.c_exp.objects.link(c)
            c.location = ej * (p['capa'] * paso)
        cam_dir = getattr(self, 'dir_explotada', (-1.0, -0.42, 0.40))
        q = (Vector((0, 0, 0)) - Vector(cam_dir)).to_track_quat('-Z', 'Y').to_euler()
        nlab = 0
        for obj, capa, etq, hero in self.elec:
            c = obj.copy(); c.name = obj.name + ' (explotada)'; self.c_exp.objects.link(c)
            c.location = ej * (capa * paso)
            if etq:
                cu = bpy.data.curves.new('lbl', 'FONT'); cu.body = obj.name; cu.font = fuente(FUENTE_SEMI)
                cu.size = getattr(self, 'tam_etiqueta', 3.4); cu.align_x = 'LEFT'
                t = bpy.data.objects.new('Etiqueta · ' + obj.name, cu); self.c_exp.objects.link(t)
                bb = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
                mx = Vector([max(p_[i] for p_ in bb) for i in range(3)])
                cen = sum(bb, Vector()) / 8
                t.location = Vector((mx.x + 1.5, cen.y, mx.z + 1.0 + (nlab % 3) * 3.6)) + ej * (capa * paso); nlab += 1
                t.rotation_euler = q
                t.data.materials.append(self.M['tinta'])

    def guardar(self):
        for c in list(bpy.data.collections):
            if c.name == '_tmp':
                for o in list(c.objects): bpy.data.objects.remove(o)
                bpy.data.collections.remove(c)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(self.dir, '%s.blend' % self.nombre), compress=True)

    def informe(self, extra=None):
        d = dict(dispositivo=self.nombre, mallas=self.chequeos, distancias=self.medidas,
                 choques=getattr(self, 'choques', []), **(extra or {}))
        with open(os.path.join(self.dir, 'medidas.json'), 'w') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)

    def renders(self, hero_dir=(-0.55, -1.0, 0.32), muestras=96, dist_hero=5.2, dist_exp=3.0):
        sc = self.sc
        preparar_render(sc, w=1600, h=1100, muestras=muestras)
        dren = os.path.join(self.dir, 'render'); os.makedirs(dren, exist_ok=True)
        carc = [p['obj'] for p in self.piezas if p['obj'].name not in self.ocultas_hero] + self.extra_hero
        cen, rad, mn, mx = encuadre(carc)
        luces(self.c_ren, cen, rad * 1.2)
        piso = piso_sombra(self.c_ren, mn.z - 0.2)
        cam = camara(self.c_ren, cen, hero_dir, rad * dist_hero, lente=70, nombre='Cámara hero')
        for p in self.piezas: p['obj'].hide_render = p['obj'].name in self.ocultas_hero
        for o, capa, etq, hero in self.elec: o.hide_render = not hero
        for o in self.c_exp.objects: o.hide_render = True
        self.c_exp.hide_render = True
        render(sc, cam, os.path.join(dren, '%s-hero.png' % self.nombre))
        # explotada
        for o in self.c_car.objects: o.hide_render = True
        for o in self.c_ele.objects: o.hide_render = True
        for o in self.extra_hero: o.hide_render = True
        self.c_exp.hide_render = False
        for o in self.c_exp.objects: o.hide_render = False
        ex = [o for o in self.c_exp.objects if o.type == 'MESH']
        cen2, rad2, mn2, mx2 = encuadre(ex)
        piso.location.z = mn2.z - mn.z
        cam2 = camara(self.c_ren, cen2, getattr(self, 'dir_explotada', (-1.0, -0.42, 0.40)), rad2 * dist_exp, lente=50, nombre='Cámara explotada')
        sc.render.resolution_x, sc.render.resolution_y = 1900, 1150
        render(sc, cam2, os.path.join(dren, '%s-explotada.png' % self.nombre))
        for o in self.c_car.objects: o.hide_render = False
        for o in self.extra_hero: o.hide_render = False
        for o, capa, etq, hero in self.elec: o.hide_render = not hero
        self.c_exp.hide_render = True
        piso.location.z = 0
        sc.camera = cam

    def render_extra(self, archivo, visibles, direccion, dist=4.0, lente=50, w=1900, h=1150, muestras=64):
        """Render adicional con solo los objetos `visibles` (nombres), en el estado hero."""
        sc = self.sc
        objs = [o for o in bpy.data.objects if o.type == 'MESH' and o.users_collection and o.users_collection[0].name in ('Piezas impresas', 'Electrónica y compras', 'Render')]
        for o in objs:
            if o.name.startswith('Piso'): continue
            o.hide_render = o.name not in visibles
        self.c_exp.hide_render = True
        vis = [o for o in objs if o.name in visibles]
        cen, rad, mn, mx = encuadre(vis)
        piso = bpy.data.objects.get('Piso sombra')
        if piso: piso.location.z = mn.z - 0.2 - piso.matrix_world.translation.z + piso.location.z if False else piso.location.z
        cam = camara(self.c_ren, cen, direccion, rad * dist, lente=lente, nombre='Cámara ' + archivo)
        sc.render.resolution_x, sc.render.resolution_y = w, h; sc.cycles.samples = muestras
        render(sc, cam, os.path.join(self.dir, 'render', archivo))

def args():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    return dict(sin_render='--sin-render' in a, muestras=int(next((x.split('=')[1] for x in a if x.startswith('--muestras=')), 96)))
