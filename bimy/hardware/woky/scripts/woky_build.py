# WOKY · piezas comunes y flujo de cierre (verificar, exportar, explotar, guardar, medir, renderizar)
# ORBI · Desarrollador XR · 28-nov-2026
import bpy, os, json, math, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_lib import *

# ---------------------------------------------------------------- parámetros mecánicos comunes
MEC = dict(
    pared=2.2,            # pared 2,0-2,4 mm
    holgura=0.25,         # holgura de ajuste 0,2-0,3 mm
    inserto_d=3.8,        # agujero para inserto térmico M2.5 (ajustar al inserto comprado) [I]
    inserto_prof=5.5,
    paso_d=2.9,           # pasada del tornillo M2.5
    cabeza_d=5.4,         # avellanado/caja para cabeza cilíndrica M2.5 (DIN 912: 4,5 mm) + holgura
    cabeza_prof=2.8,
    jefe_d=7.0,
    cordon=1.5,           # cordón de silicona Ø1,5 mm como junta (IP54 meta)
    ranura_an=1.8, ranura_prof=2.0, lengua_an=1.2, lengua_alto=0.8,
)

def cuerpo_estandar(nom, o, y0, y1, ys, rf, ch, jefes, jefe_largo=10.0):
    """Carcasa frontal (copa) + tapa trasera con junta de cordón, jefes con insertos M2.5 y tornillos por detrás.
    Reborde, ranura y lengua van en el perfil procedural; los jefes quedan 0,4 mm bajo el plano de cierre
    (sin caras coplanares en los booleanos)."""
    w = MEC['pared']
    reb = w + 3.6
    jf = dict(reb=reb, reb_alto=4.0, ran0=w + 0.8, ran1=w + 0.8 + MEC['ranura_an'], ran_prof=MEC['ranura_prof'])
    jt = dict(reb=reb, reb_alto=1.6, len0=w + 1.1, len1=w + 1.1 + MEC['lengua_an'], len_alto=MEC['lengua_alto'])
    fr = copa_frontal(nom + '-frente', o, y0, ys, w, rf, junta=jf)
    ta = tapa_trasera(nom + '-trasera', o, ys, y1, w, ch, junta=jt)
    if jefes:
        sumar(fr, *[cil('_jefe%d' % i, x, z, MEC['jefe_d'] / 2, ys - jefe_largo, ys - 0.4, k=32) for i, (x, z) in enumerate(jefes)])
        restar(fr, *[cil('_ins%d' % i, x, z, MEC['inserto_d'] / 2, ys - MEC['inserto_prof'], ys + 1, k=24) for i, (x, z) in enumerate(jefes)])
        sumar(ta, *[cil('_col%d' % i, x, z, MEC['jefe_d'] / 2, ys - 0.3, y1 - w + 0.2, k=32) for i, (x, z) in enumerate(jefes)])
        cort = []
        for i, (x, z) in enumerate(jefes):
            cort.append(cil('_pas%d' % i, x, z, MEC['paso_d'] / 2, ys - 1, y1 + 1, k=24))
            cort.append(cil('_cab%d' % i, x, z, MEC['cabeza_d'] / 2, y1 - MEC['cabeza_prof'], y1 + 1, k=32))
        restar(ta, *cort)
    return fr, ta

def columnas_inserto_tapa(ta, pts, ys, y1, prof=4.6):
    """Columnas con inserto M2.5×4 en la tapa (para el clip). El inserto entra desde la cara trasera;
    queda 1 mm de piso ciego dentro de la carcasa (estanco)."""
    w = MEC['pared']
    sumar(ta, *[cil('_cc%d' % i, x, z, 3.5, y1 - prof - 1.0, y1 - w + 0.2, k=32) for i, (x, z) in enumerate(pts)])
    restar(ta, *[cil('_ci%d' % i, x, z, MEC['inserto_d'] / 2, y1 - prof, y1 + 1, k=24) for i, (x, z) in enumerate(pts)])

def clip_chaleco(nom, x_c, z_base0, z_bend, y_apoyo, ancho=22.0, tornillos=(), lengua_desde=None):
    """Clip de chaleco tipo pinza en U (PETG). Base contra la tapa, curva arriba, lengua hacia abajo.
    Se imprime de canto (el perfil en U apoyado en la cama) para que las capas sigan la flexión."""
    e1, gap, e2 = 2.8, 2.0, 2.8
    rc = gap / 2 + 0.05; R = gap / 2 + e1 - 0.05      # evita tangencias coplanares con base y lengua
    yb0 = y_apoyo; yb1 = yb0 + e1; yl0 = yb1 + gap; yl1 = yl0 + e2
    zl0 = lengua_desde if lengua_desde is not None else z_base0 + 16
    base = caja(nom, x_c - ancho / 2, x_c + ancho / 2, yb0, yb1 + 0.05, z_base0, z_bend + 0.05, r=4, k=12)
    leng = caja('_leng', x_c - ancho / 2, x_c + ancho / 2, yl0 - 0.05, yl1, zl0, z_bend + 0.05, r=4, k=12)
    # curva: sector en el plano YZ → se construye en XZ y se gira
    cur = sector('_curva', 0, 0, rc, R, 0, 180, -ancho / 2 + 0.05, ancho / 2 - 0.05, n=32)
    girar(cur, 'Z', 90)                  # X local → Y del modelo
    trasladar(cur, (x_c, yb1 + rc, z_bend))
    # labio de entrada en la punta de la lengua (redondeado, guía la tela)
    lab = cil_eje('_labio', (x_c - ancho / 2 + 0.05, yl1 - 0.6, zl0 + 0.3), (x_c + ancho / 2 - 0.05, yl1 - 0.6, zl0 + 0.3), 1.6, k=24)
    sumar(base, leng, cur, lab)
    if tornillos:
        cort = []
        for i, (x, z) in enumerate(tornillos):
            cort.append(cil('_cp%d' % i, x, z, MEC['paso_d'] / 2, yb0 - 1, yb1 + 1, k=24))
            cort.append(cil('_cv%d' % i, x, z, MEC['cabeza_d'] / 2, yb1 - 1.6, yb1 + 1, k=32))
        restar(base, *cort)
    return base

def camara_parlante(nom, cx, cz, r_in, y_front, y_back, pared=1.4, fondo=1.2):
    """Cámara acústica sellada detrás del parlante (PETG), copa procedural cerrada. Se pega al parlante
    con junta de espuma; el volumen interior queda anotado en medidas/."""
    oc = circ(cx, cz, r_in + pared)
    pe, pi = contorno(oc, 0, 24), contorno(oc, pared, 24)
    an = [(pi, y_back - fondo), (pi, y_front), (pe, y_front), (pe, y_back)]
    return malla_anillos(nom, an, (cx, y_back - fondo, cz), (cx, y_back, cz))

def lente(nom, cx, cz, r, r_pest, y_cara, w, pest=1.2, hueco_r=None):
    """Lente/cara translúcida que llena una abertura circular, con pestaña interior que la retiene."""
    L = cil(nom, cx, cz, r, y_cara, y_cara + w, k=128)
    sumar(L, cil('_pest', cx, cz, r_pest, y_cara + w - 0.05, y_cara + w + pest, k=128))
    if hueco_r:
        restar(L, cil('_hueco', cx, cz, hueco_r, y_cara - 1, y_cara + w + pest + 1, k=64))
    return L

# ---------------------------------------------------------------- cierre
class Variante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sc = escena_nueva()
        self.M = materiales_base()
        self.c_car = coleccion('Carcasa')
        self.c_ele = coleccion('Electrónica')
        self.c_exp = coleccion('Vista explotada')
        self.c_ren = coleccion('Render')
        self.piezas = []      # (obj, mat, rot_impresion, material_txt, capa)
        self.elec = []        # (obj, capa, etiqueta, visible_en_hero)
        self.medidas = []
        self.extra_hero = []

    def pieza(self, obj, mat, rot, material_txt, capa):
        mover_a(obj, self.c_car)
        if not obj.data.materials:
            asignar(obj, mat)
        else:                                         # reemplaza el slot provisorio por el material de la pieza
            for i, m in enumerate(obj.data.materials):
                if m is None or m.name.startswith('_base'):
                    obj.data.materials[i] = mat
        self.piezas.append((obj, mat, rot, material_txt, capa)); return obj

    def e(self, obj, mat, capa, etiqueta=True, hero=False):
        mover_a(obj, self.c_ele)
        if mat is not None: asignar(obj, mat)
        self.elec.append((obj, capa, etiqueta, hero)); return obj

    def verificar_y_exportar(self):
        carpeta = os.path.join(RAIZ, 'imprimir', self.nombre)
        res = []
        for obj, mat, rot, mtxt, capa in self.piezas:
            triangular_fijo(obj)
            r = chequear(obj)
            if not r['ok']:
                reparar(obj); r = chequear(obj); r['reparada'] = True
            r['impresion_mm'] = exportar(obj, carpeta, rot, mtxt)
            r['material'] = mtxt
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

    def colisiones(self, extra=()):
        """Choques entre electrónica y carcasa, y entre componentes (superficies que se cruzan)."""
        objs = [o for o, *_ in self.elec] + [p[0] for p in self.piezas]
        out = []
        for i in range(len(objs)):
            for j in range(i + 1, len(objs)):
                a, b = objs[i], objs[j]
                if (a.name, b.name) in extra or (b.name, a.name) in extra: continue
                if choca(a, b): out.append((a.name, b.name))
        self.choques = out
        print('[choques]', out)
        return out

    def explotar(self, paso):
        for obj, mat, rot, mtxt, capa in self.piezas:
            c = obj.copy(); c.name = obj.name + ' (explotada)'; self.c_exp.objects.link(c)
            c.location = Vector((0, capa * paso, 0))
        cam_dir = getattr(self, 'dir_explotada', (-1.0, -0.42, 0.40))
        q = (Vector((0, 0, 0)) - Vector(cam_dir)).to_track_quat('-Z', 'Y').to_euler()
        nlab = 0
        for obj, capa, etq, hero in self.elec:
            c = obj.copy(); c.name = obj.name + ' (explotada)'; self.c_exp.objects.link(c)
            c.location = Vector((0, capa * paso, 0))
            if etq:
                cu = bpy.data.curves.new('lbl', 'FONT'); cu.body = obj.name; cu.font = fuente(FUENTE_SEMI)
                cu.size = getattr(self, 'tam_etiqueta', 3.4); cu.align_x = 'LEFT'
                t = bpy.data.objects.new('Etiqueta · ' + obj.name, cu); self.c_exp.objects.link(t)
                bb = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
                mx = Vector([max(p[i] for p in bb) for i in range(3)])
                cen = sum(bb, Vector()) / 8
                t.location = Vector((mx.x + 1.5, cen.y + capa * paso, mx.z + 1.5 + (nlab % 3) * 4.5)); nlab += 1
                t.rotation_euler = q
                t.data.materials.append(self.M['negro'])

    def guardar(self):
        os.makedirs(os.path.join(RAIZ, 'blend'), exist_ok=True)
        for c in list(bpy.data.collections):
            if c.name == '_tmp' and not c.objects:
                bpy.data.collections.remove(c)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(RAIZ, 'blend', 'woky-%s.blend' % self.nombre), compress=True)

    def informe(self, extra=None):
        os.makedirs(os.path.join(RAIZ, 'medidas'), exist_ok=True)
        d = dict(variante=self.nombre, mallas=self.chequeos, distancias=self.medidas,
                 choques=getattr(self, 'choques', []), **(extra or {}))
        with open(os.path.join(RAIZ, 'medidas', self.nombre + '.json'), 'w') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)

    def renders(self, hero_dir=(-0.55, -1.0, 0.32), muestras=160):
        sc = self.sc
        preparar_render(sc, muestras=muestras)
        carc = [p[0] for p in self.piezas]
        cen, rad, mn, mx = encuadre(carc)
        # hero
        luces(self.c_ren, cen, rad * 1.2)
        piso = piso_sombra(self.c_ren, mn.z - 0.2)
        cam = camara(self.c_ren, cen, hero_dir, rad * 5.5, lente=70, nombre='Cámara hero')
        for o, capa, etq, hero in self.elec:
            o.hide_render = not hero
        for o in self.c_exp.objects: o.hide_render = True
        self.c_exp.hide_render = True
        render(sc, cam, os.path.join(RAIZ, 'renders', 'woky-%s-hero.png' % self.nombre))
        # explotada
        for o in self.c_car.objects: o.hide_render = True
        for o in self.c_ele.objects: o.hide_render = True
        for o in self.extra_hero: o.hide_render = True
        self.c_exp.hide_render = False
        for o in self.c_exp.objects: o.hide_render = False
        ex = list(self.c_exp.objects)
        cen2, rad2, mn2, mx2 = encuadre([o for o in ex if o.type == 'MESH'])
        piso.location.z = mn2.z - 0.2 - (mn.z - 0.2)
        cam2 = camara(self.c_ren, cen2, getattr(self, 'dir_explotada', (-1.0, -0.42, 0.40)), rad2 * 3.0, lente=50, nombre='Cámara explotada')
        sc.render.resolution_x, sc.render.resolution_y = 1900, 1150
        render(sc, cam2, os.path.join(RAIZ, 'renders', 'woky-%s-explotada.png' % self.nombre))
        # dejar el archivo en estado hero
        for o in self.c_car.objects: o.hide_render = False
        for o in self.extra_hero: o.hide_render = False
        for o, capa, etq, hero in self.elec: o.hide_render = not hero
        self.c_exp.hide_render = True
        sc.camera = cam

def args():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    return dict(sin_render='--sin-render' in a, muestras=int(next((x.split('=')[1] for x in a if x.startswith('--muestras=')), 160)))
