# Bicho · piezas nuevas para hacer de «ojo extra» de BIMY en el Hack CChC (18-20 dic 2026)
# ORBI · Desarrollador XR (agente de IA de MBC) · 28-nov-2026 · lo revisa una persona antes de imprimir.
#
# Parte del generador vigente del equipo (v3.2, placas de 320 x 200 con rejilla M3 cada 10 mm):
#   platanus-hack-26/repos/platanus-hack-26-cl-team-39/diseno/blender/generar_bicho_v3.py (commit cb79dcd, rama dev)
# Se LEE con exec (igual que hacen generar_soportes_*.py del equipo); el repo del equipo no se toca.
# Modela el Bicho tal como quedó armado el 22-nov (2 placas, sin brazo; docs/robot/*.jpg) y le monta:
#   P70 Zócalo del mástil · P71 Columna del mástil · P72 Cuna de cámara con bisagra dentada (-20..+40 deg, pasos de 10)
#   P73 Porta-marcador ArUco 48 (80 mm + borde blanco) · P73N inserto negro (bicolor)
#   P74 Bandeja de la radio WOKY Hack v0 (desmontable, correa de velcro)
#   P75 Parachoques frontal flexible (TPU 95A) · P76 Bandeja de la Pi 3 · P77 Tapa antipolvo con ventilación
#
# Uso:
#   B=/Applications/Blender.app/Contents/MacOS/Blender
#   $B -b -P generar_bicho_piezas.py -- <tmp_v3> <carpeta_bicho_piezas> [--sin-render]
import os, sys, math, json, struct, zipfile

ARGS = sys.argv[sys.argv.index("--") + 1:]
TMP, DEST = ARGS[0], ARGS[1]
SIN_RENDER = "--sin-render" in ARGS
GEN_V3 = os.environ.get("GEN_V3", os.path.expanduser(
    "~/Developer/metabuild/platanus-hack-26/repos/platanus-hack-26-cl-team-39/diseno/blender/generar_bicho_v3.py"))
WOKY_BLEND = os.environ.get("WOKY_BLEND", os.path.expanduser("~/Developer/metabuild/bimy/hardware/woky/blend/woky-hack.blend"))
SOPORTES_STL = os.path.join(os.path.dirname(os.path.dirname(GEN_V3)), "imprimir", "soportes", "STL")

src = open(GEN_V3, encoding="utf-8").read()
exec(compile(src[:src.index("VERS = {}")], "generar_bicho_v3.py", "exec"))   # define L, W, T, ZB, ZT, utilidades y componentes
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree

for d in ("scripts", "blend", "imprimir", "renders", "medidas", "glb"):
    os.makedirs(os.path.join(DEST, d), exist_ok=True)

# ------------------------------------------------------------------ paleta (marca de Bicho: marca/MARCA.md, «Cristal claro»)
# Piezas impresas del robot: menta #8FDCC4 · parachoques: salmón #F4996F (MARCA.md: «los colores del robot»).
# Las placas del robot armado son PLA naranjo (fotos del 22-nov): se dejan naranjas para que se vea qué es nuevo.
MENTA   = mat("Bicho menta (pieza nueva)", "#8FDCC4", rough=0.45)
SALMON  = mat("Bicho salmon TPU (pieza nueva)", "#F4996F", rough=0.6)
GASA    = mat("Bicho gasa", "#FFD4BF", rough=0.6)
NARANJO = mat("PLA naranjo (placas armadas)", "#F39A2D", rough=0.5)
BLANCO  = mat("Marcador blanco mate", "#F6F5F1", rough=0.85)
NEGRO   = mat("Marcador negro mate", "#121214", rough=0.85)
TINTA   = mat("Tinta Bicho", "#1D1D1F", rough=0.5)
AZUL_LED = mat("Anillo escucha azul", "#2F80FF", emit=3)

DECK = ZT + T            # 93: cara de arriba de la placa superior
LOW = ZB + T             # 49: cara de arriba de la placa inferior

# ------------------------------------------------------------------ utilidades de modelado (mm)
def bake(o):
    o.data.transform(o.matrix_basis); o.matrix_basis = Matrix.Identity(4); return o
def box(n, x0, x1, y0, y1, z0, z1, m=MENTA):
    return bake(pbox(n, x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), m=m))
def cyl(n, r, cx, cy, z0, z1, axis="Z", seg=40, m=MENTA):
    h = z1 - z0; c = (z0 + z1) / 2
    loc = {"Z": (cx, cy, c), "Y": (cx, c, cy), "X": (c, cx, cy)}[axis]
    rot = {"Z": (0, 0, 0), "Y": (90, 0, 0), "X": (0, 90, 0)}[axis]
    return bake(pcyl(n, r, h, loc, rot, m=m, seg=seg))
def hexa(n, r, cx, cy, z0, z1, m=MENTA):
    return cyl(n, r, cx, cy, z0, z1, seg=6, m=m)
def cut(o, parts):
    for i, c in enumerate(parts):                       # micro-desfase para que EXACT no quede con caras coplanares
        d = 0.0033 * ((i % 7) + 1) * M; c.data.transform(Matrix.Translation(Vector((d, d, d))))
    return boolean(o, parts)
def union(o, parts):
    return boolean(o, parts, op="UNION")
def seg2d(n, p0, p1, w, z0, z1, m=MENTA):
    """Tira recta de ancho w entre dos puntos XY (con w/2 de sobra en cada punta para que las uniones se fundan)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; Lg = math.hypot(dx, dy) + w * 0.9
    a = math.degrees(math.atan2(dy, dx))
    return bake(pbox(n, Lg, w, z1 - z0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (z0 + z1) / 2), rot=(0, 0, a), m=m))
def set_mat(o, m):
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.material_index = 0
    return o
def obj_from_bm(name, bm, m=MENTA):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); COL.objects.link(o); me.materials.append(m); return o

def corona(n_dientes, r0, r1, base, alto, fase_impar):
    """Anillo dentado radial (dientes de Hirth simplificados), eje +Z local, en mm.
    Base plana en z = 0, valles en z = base, crestas en z = base + alto. 2n vértices por anillo."""
    bm = bmesh.new(); N = 2 * n_dientes
    def h(i): return base + (alto if (i % 2 == (1 if fase_impar else 0)) else 0.0)
    ti, to, bi, bo = [], [], [], []
    for i in range(N):
        a = 2 * math.pi * i / N; c, s = math.cos(a), math.sin(a)
        ti.append(bm.verts.new((r0 * c * M, r0 * s * M, h(i) * M))); to.append(bm.verts.new((r1 * c * M, r1 * s * M, h(i) * M)))
        bi.append(bm.verts.new((r0 * c * M, r0 * s * M, 0))); bo.append(bm.verts.new((r1 * c * M, r1 * s * M, 0)))
    for i in range(N):
        j = (i + 1) % N
        bm.faces.new((ti[i], to[i], to[j], ti[j]))       # arriba
        bm.faces.new((bi[j], bo[j], bo[i], bi[i]))       # abajo
        bm.faces.new((bo[i], bo[j], to[j], to[i]))       # pared exterior
        bm.faces.new((bi[j], bi[i], ti[i], ti[j]))       # pared interior
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def place_bm(bm, R, t):
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(t) * M) @ R, verts=bm.verts)
    return bm

def hull_xz(name, pts_xz, y0, y1, m=MENTA):
    bm = bmesh.new(); vs = []
    for (x, z) in pts_xz:
        for y in (y0, y1): vs.append(bm.verts.new((x * M, y * M, z * M)))
    r = bmesh.ops.convex_hull(bm, input=vs)
    dv = list({g for g in r["geom_interior"] + r["geom_unused"] if isinstance(g, bmesh.types.BMVert)})
    if dv: bmesh.ops.delete(bm, geom=dv, context='VERTS')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return obj_from_bm(name, bm, m)

# ------------------------------------------------------------------ parámetros de las piezas (mm, ejes del robot: +X adelante, +Z arriba)
# Mástil: centro de la columna y altura del lente (eje de la bisagra = altura del lente con inclinación 0)
MX, MY = 85.0, 15.0            # justo detrás del pasacables delantero de la placa (x 110-150, y +-7)
LENTE_Z = 310.0                # altura del lente sobre el suelo (ver DISENO §1: a 0,5 m ve la repisa B1 entera)
P = LENTE_Z
COL_X, COL_Y = 22.0, 18.0      # sección de la columna
SOCK_H, SOCK_W = 25.0, 3.0     # alto y pared del zócalo
JUEGO = 0.2
TILTS = [-20, -10, 0, 10, 20, 30, 40]
# Porta-marcador
MK_C = (6.0, 48.0); MK_LADO = 100.0; MK_NEGRO = 80.0; MK_T = 3.0; MK_PATA = 12.0; MK_INLAY = 0.6
MK_PATAS = [(-30, 10), (50, 10), (-30, 90), (50, 90)]
ARUCO_ID = 48                  # DICT_4X4_50; la bodega usa 40-47 y VIKA reservó 40-49 (DEMO-BODEGA §1.4)
ARUCO_48 = [[0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 1, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 1, 1, 1, 0, 0], [0, 0, 0, 0, 0, 0]]
# (1 = blanco; generado con cv2.aruco DICT_4X4_50.generateImageMarker(48, 6), OpenCV 4.x, 28-nov)
# Radio WOKY Hack v0 (woky/medidas/hack.json: 82 x 200 x 46; clip trasero 22 x 8,6 x 100 en z 54-154)
RAD_W, RAD_L, RAD_CLIP = 82.0, 200.0, 8.6
RT_X0, RT_X1, RT_YC = -57.0, 150.0, -55.0
RT_PARED, RT_PISO, RT_RIEL = 2.5, 3.0, 10.0
RAD_Z0 = DECK + RT_PISO + RT_RIEL          # 106: dónde apoya la espalda de la radio
RAD_FRENTE_X = RT_X1 - RT_PARED - 1.0      # 146,5: extremo del PTT
# Parachoques
BZ0, BZ1 = 30.0, 60.0
# Pi 3
PX, PY = 62.0, -37.0                       # centro de la placa de la Pi sobre la placa inferior

PIEZAS_INFO = {}
def info(pid, nombre, carpeta, material, rot_imp, soportes, notas, perfil):
    PIEZAS_INFO[pid] = dict(id=pid, nombre=nombre, carpeta=carpeta, material=material, rot_impresion=rot_imp,
                            soportes=soportes, notas=notas, perfil=perfil)

newcol("Piezas nuevas")

# ================================================================== 1 · MÁSTIL DE CÁMARA
fx0, fx1, fy0, fy1 = MX - 25, MX + 25, MY - 25, MY + 25
cx0, cx1, cy0, cy1 = MX - COL_X / 2, MX + COL_X / 2, MY - COL_Y / 2, MY + COL_Y / 2
sx0, sx1 = cx0 - JUEGO - SOCK_W, cx1 + JUEGO + SOCK_W
sy0, sy1 = cy0 - JUEGO - SOCK_W, cy1 + JUEGO + SOCK_W
Z_PERNO = DECK + 5 + 12

# --- P70 zócalo
base = box("P70 Zócalo del mástil", fx0, fx1, fy0, fy1, DECK, DECK + 5)
union(base, [box("_s", sx0, sx1, sy0, sy1, DECK + 2, DECK + 5 + SOCK_H)])
cut(base, [box("_i", cx0 - JUEGO, cx1 + JUEGO, cy0 - JUEGO, cy1 + JUEGO, DECK + 5, DECK + 40)] +
    [cyl("_h", 1.7, MX + sx * 15, MY + sy * 15, DECK - 1, DECK + 7, seg=24) for sx in (-1, 1) for sy in (-1, 1)] +
    [cyl("_p", 1.7, MX, Z_PERNO, sy0 - 5, sy1 + 5, axis="Y", seg=24)])
soften(base, 0.5)
info("P70", "Zócalo del mástil", "mastil-camara", "PETG (o PLA)", (0, 0, 0), "No (brida en la cama)",
     "4 M3x12 + tuercas a la rejilla (x = 70/100, y = 0/30). Perno transversal M3x30 + tuerca autoblocante sujeta la columna.",
     "PETG 0,2 mm · 4 paredes · 40 % giroide")

# --- P71 columna con horquilla dentada
colm = box("P71 Columna del mástil", cx0, cx1, cy0, cy1, DECK + 5, P)
union(colm, [cyl("_d", 13, MX, P, cy0, cy1, axis="Y", seg=64)])
cut(colm, [box("_slot", MX - 30, MX + 30, MY - 5.2, MY + 5, P - 14, P + 20)])
soften(colm, 0.4)                    # antes de los dientes: el bisel no debe rellenar los valles
# corona de la horquilla: en la cara interior del cachete -Y (y = MY-5), crestas hacia +Y
# juego entre dientes 0,4 mm (las caras de los dientes no son planas: 0,2 no alcanzaba, se verificó con BVH)
bmc = corona(36, 5.5, 12.0, 0.5, 0.8, fase_impar=False)       # valles en MY-5,1 (0,1 delante de la cara del cachete)
place_bm(bmc, Matrix.Rotation(math.radians(-90), 4, 'X'), (MX, MY - 5.6, P))
union(colm, [obj_from_bm("_cor", bmc)])
# canal frontal para el cable plano (17,5 x 1,8) con labios alternados que lo retienen
canal = box("_canal", cx1 - 1.8, cx1 + 2, MY - 8.75, MY + 8.75, DECK + 5 + SOCK_H - 2, P - 22)
labios = [box("_lab", cx1 - 0.9, cx1 + 3, (MY - 8.75 - 1) if k % 2 == 0 else (MY + 8.75 - 1.4), (MY - 8.75 + 1.4) if k % 2 == 0 else (MY + 8.75 + 1),
              z, z + 8) for k, z in enumerate((150, 195, 240, 270))]
cut(canal, labios)
cut(colm, [canal, cyl("_piv", 1.7, MX, P, cy0 - 5, cy1 + 5, axis="Y", seg=24),
           cyl("_per", 1.7, MX, Z_PERNO, cy0 - 5, cy1 + 5, axis="Y", seg=24)])
info("P71", "Columna del mástil", "mastil-camara", "PETG (o PLA)", (90, 0, 0), "No: ACOSTADA, cachete dentado sobre la cama",
     "Acostada: las capas siguen el largo y aguanta un vuelco (el mástil de pie se corta). Canal frontal para el cable plano.",
     "PETG 0,2 mm · 4 paredes · 30 % giroide · brim 4 mm")

# --- P72 cuna de la cámara (bisagra dentada)
X_PL = MX + 25.0                     # cara trasera de la placa frontal (110)
kn = hull_xz("P72 Cuna de cámara", [(MX + 13 * math.cos(a), P + 13 * math.sin(a)) for a in [2 * math.pi * i / 64 for i in range(64)]] +
             [(MX + 16, P - 6), (MX + 16, P + 6)], MY - 4.0, MY + 4.8)
parts = [
         box("_cruz", MX + 15.5, MX + 18, MY - 16, MY + 16, P - 6, P + 14),
         box("_rl", MX + 15.5, X_PL, MY - 16, MY - 13, P - 17, P + 17), box("_rr", MX + 15.5, X_PL, MY + 13, MY + 16, P - 17, P + 17),
         box("_pl", X_PL, X_PL + 2.5, MY - 16, MY + 16, P - 17, P + 17)]
OJAL = [(dy, dz) for dy in (-10.5, 10.5) for dz in (6.25, -6.25)]        # ojales de 1,8 x 4,8: cámara derecha (4,75/-7,75) o cabeza abajo
parts += [box("_bo", X_PL - 2.0, X_PL + 0.5, MY + dy - 2.1, MY + dy + 2.1, P + dz - 3.6, P + dz + 3.6) for (dy, dz) in OJAL]
union(kn, parts)
cut(kn, [box("_lente", X_PL - 3, X_PL + 4, MY - 4.7, MY + 4.7, P - 4.7, P + 4.7),
         cyl("_piv", 1.7, MX, P, MY - 10, MY + 10, axis="Y", seg=24)] +
    [box("_ho", X_PL - 3, X_PL + 4, MY + dy - 0.9, MY + dy + 0.9, P + dz - 2.4, P + dz + 2.4) for (dy, dz) in OJAL])
# sin bisel: el bisel sobre la malla de la bisagra rompía la unión con los dientes (EXACT)
bmk = corona(36, 5.5, 12.0, 0.25, 0.8, fase_impar=True)        # valles en MY-3,9 (0,1 dentro de la cara): sin caras coplanares
place_bm(bmk, Matrix.Rotation(math.radians(90), 4, 'X'), (MX, MY - 3.65, P))
union(kn, [obj_from_bm("_cor", bmk)])
cut(kn, [cyl("_piv", 1.7, MX, P, MY - 10, MY + 10, axis="Y", seg=24)])
info("P72", "Cuna de cámara con bisagra", "mastil-camara", "PETG (o PLA)", (0, 90, 0),
     "Sí, mínimos: árbol solo desde la cama bajo la punta del disco de la bisagra",
     "Placa frontal sobre la cama. Pi Camera v1.3 con 4 M2x6 autorroscantes; 8 ojales: derecha o cabeza abajo. Bisagra: M3x25 + tuerca mariposa; 36 dientes = pasos de 10 grados.",
     "PETG 0,16 mm · 4 paredes · 40 % giroide")
mast_cuna = kn

# ================================================================== 2 · PORTA-MARCADOR ARUCO 48
mx0, my0 = MK_C[0] - MK_LADO / 2, MK_C[1] - MK_LADO / 2
zt = DECK + MK_PATA + MK_T
mk = box("P73 Porta-marcador ArUco 48", mx0, mx0 + MK_LADO, my0, my0 + MK_LADO, DECK + MK_PATA, zt, m=BLANCO)
union(mk, [cyl("_pata", 5.5, x, y, DECK, DECK + MK_PATA + 0.5, seg=32, m=BLANCO) for (x, y) in MK_PATAS])
s = MK_NEGRO / 6
def celda_xy(r, c):            # fila 0 de la imagen = hacia adelante (+X); columna 0 = izquierda vista desde arriba (+Y)
    return (MK_C[0] + (2.5 - r) * s, MK_C[1] - (c - 2.5) * s)
# inserto negro: una sola malla por la grilla de celdas negras (no hay celdas negras que se toquen solo por una esquina)
for r in range(5):
    for c in range(5):
        q = [ARUCO_48[r][c], ARUCO_48[r][c + 1], ARUCO_48[r + 1][c], ARUCO_48[r + 1][c + 1]]
        assert not (q == [0, 1, 1, 0] or q == [1, 0, 0, 1]), "celdas negras unidas solo por la esquina"
bm = bmesh.new(); vmap = {}
def vk(i, j):
    if (i, j) not in vmap:
        x = MK_C[0] + (3 - i) * s; y = MK_C[1] - (j - 3) * s
        vmap[(i, j)] = bm.verts.new((x * M, y * M, (zt - MK_INLAY) * M))
    return vmap[(i, j)]
for r in range(6):
    for c in range(6):
        if ARUCO_48[r][c] == 0:
            bm.faces.new((vk(r, c), vk(r + 1, c), vk(r + 1, c + 1), vk(r, c + 1)))
ext = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces))
bmesh.ops.translate(bm, vec=(0, 0, MK_INLAY * M), verts=[g for g in ext["geom"] if isinstance(g, bmesh.types.BMVert)])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
mk_negro = obj_from_bm("P73N Inserto negro ArUco 48", bm, NEGRO)
pocket = mk_negro.copy(); pocket.data = mk_negro.data.copy(); COL.objects.link(pocket)
# el bolsillo se corta desde la cara de arriba (la que va a la cama): mismo contorno que el inserto, sale por arriba
bm2 = bmesh.new(); bm2.from_mesh(pocket.data)
for v in bm2.verts:
    if v.co.z > (zt - 0.3) * M: v.co.z = (zt + 1.0) * M
bm2.to_mesh(pocket.data); bm2.free()
nut_cuts = []
for (x, y) in MK_PATAS:
    nut_cuts += [cyl("_hb", 1.7, x, y, DECK - 1, DECK + MK_PATA - 1.5, seg=20),
                 hexa("_nut", 3.3, x, y, DECK + 4, DECK + 6.7),
                 box("_nslot", x - 2.9, x + 2.9, y, y + 8, DECK + 4, DECK + 6.7) if y < 50 else box("_nslot", x - 2.9, x + 2.9, y - 8, y, DECK + 4, DECK + 6.7)]
cut(mk, [pocket] + nut_cuts)
info("P73", "Porta-marcador ArUco 48 (blanco)", "porta-marcador", "PLA mate blanco", (180, 0, 0), "No (cara del marcador sobre la cama)",
     "Cara del marcador sobre la cama lisa (sale plana y mate). Bicolor con P73N, o lisa + sticker de vinilo mate de 100 x 100. 4 M3x12 desde abajo de la placa a tuercas atrapadas en las patas.",
     "PLA mate 0,2 mm · 3 paredes · 20 % giroide")
info("P73N", "Inserto negro ArUco 48", "porta-marcador", "PLA mate negro", (180, 0, 0), "No",
     "Solo para impresión bicolor (AMS): se imprime junto con P73 desde porta-marcador-bicolor.3mf. 0,6 mm = 3 capas de 0,2.",
     "PLA mate 0,2 mm")

# ================================================================== 3 · BANDEJA DE LA RADIO
yi0, yi1 = RT_YC - RAD_W / 2 - 0.5, RT_YC + RAD_W / 2 + 0.5
y0, y1 = yi0 - RT_PARED, yi1 + RT_PARED
z_fl = DECK + RT_PISO
rt = box("P74 Bandeja de la radio", RT_X0, RT_X1, y0, y1, DECK, z_fl)
CORREA_X = [RAD_FRENTE_X - 60, RAD_FRENTE_X - 135]      # entre el PTT y la pantalla; entre la pantalla y el NFC
rails = []
for (a, b) in ((RT_YC - 38, RT_YC - 13.5), (RT_YC + 13.5, RT_YC + 38)):
    xs = [RT_X0 + 5] + sum([[cx - 14, cx + 14] for cx in sorted(CORREA_X)], []) + [RT_X1 - 5]
    for k in range(0, len(xs), 2):
        rails.append(box("_riel", xs[k], xs[k + 1], a, b, z_fl - 0.5, RAD_Z0 - 0.2))
walls = [box("_wl", RT_X0, RT_X1, y0, yi0, z_fl - 0.5, RAD_Z0 + 16), box("_wr", RT_X0, RT_X1, yi1, y1, z_fl - 0.5, RAD_Z0 + 16),
         box("_we", RT_X0, RT_X0 + RT_PARED, y0, y1, z_fl - 0.5, RAD_Z0 + 12), box("_wf", RT_X1 - RT_PARED, RT_X1, y0, y1, z_fl - 0.5, RAD_Z0 + 12)]
union(rt, rails + walls)
cut(rt, [box("_corr", cx - 12.5, cx + 12.5, y0 - 3, y1 + 3, z_fl + 0.6, z_fl + 4.6) for cx in CORREA_X] +
    [cyl("_h", 1.7, x, y, DECK - 1, z_fl + 1, seg=20) for x in (130, -30) for y in (-50, -60)] +
    [box("_vent", -15, 115, RT_YC - 9, RT_YC + 9, DECK - 1, z_fl + 1)])           # aligera y deja pasar el clip
cut(rt, [box("_esq", RT_X1 - 18, RT_X1 + 1, y0 - 1, y0 + 6, RAD_Z0 + 4, RAD_Z0 + 20)])           # rebaje en la esquina (dedo para sacarla)
soften(rt, 0.5)
info("P74", "Bandeja de la radio WOKY Hack v0", "bandeja-radio", "PETG (o PLA)", (0, 0, 0), "No",
     "4 M3x10 + tuercas a la rejilla (x = 130/-30, y = -50/-60), bajo la radio. La radio va de espalda, pantalla y PTT arriba; la sujeta una correa de velcro de 20 mm por las ranuras. 207 x 88 mm: cama de 220 o más.",
     "PETG 0,2 mm · 3 paredes · 20 % giroide")

# ================================================================== 4a · PARACHOQUES FRONTAL FLEXIBLE
def x_band(y): return 182.0 - 10.0 * (y / 95.0) ** 2
segs = [seg2d("_back", (163.5, -82), (163.5, 82), 4.0, BZ0, BZ1, m=SALMON)]
ys = [-95 + 190 * i / 16 for i in range(17)]
for a, b in zip(ys[:-1], ys[1:]):
    segs.append(seg2d("_band", (x_band(a) - 1.2, a), (x_band(b) - 1.2, b), 2.4, BZ0, BZ1, m=SALMON))
for sgn in (-1, 1):
    segs.append(seg2d("_ret", (x_band(sgn * 95) - 1.2, sgn * 95), (166.5, sgn * 92), 2.4, BZ0, BZ1, m=SALMON))
    segs.append(seg2d("_ret2", (166.5, sgn * 92), (163.5, sgn * 82), 2.4, BZ0, BZ1, m=SALMON))
for y0_ in (-70, -46, -23, 0, 23, 46, 70):
    xi = x_band(y0_) - 2.2
    pts = [(165.0, y0_), (169.0, y0_ + 4.5), (173.0, y0_ - 4.5), (xi, y0_)]
    for a, b in zip(pts[:-1], pts[1:]):
        segs.append(seg2d("_res", a, b, 1.6, BZ0, BZ1, m=SALMON))
bump = segs.pop(0); bump.name = "P75 Parachoques flexible"
union(bump, segs)
ears = []
for sy in (-1, 1):
    ears += [box("_oreja", 133, 165, sy * 60 - 8, sy * 60 + 8, BZ0, BZ0 + 4, m=SALMON),
             cyl("_boss", 5.5, 140, sy * 60, BZ0 + 2, ZB - 0.2, seg=32, m=SALMON)]
union(bump, ears)
cut(bump, [cyl("_h", 1.7, 140, sy * 60, BZ0 - 1, ZB + 1, seg=20) for sy in (-1, 1)])
set_mat(bump, SALMON)
info("P75", "Parachoques frontal flexible", "parachoques-flexible", "TPU 95A (o PETG)", (0, 0, 0), "No",
     "Banda de 2,4 mm sobre 7 resortes en zigzag de 1,6 mm: cede ~6 mm y vuelve. Reemplaza al P05 en los mismos agujeros de la placa inferior (x = 140, y = +-60), por debajo: 2 M3x20 + tuercas.",
     "TPU 95A 0,24 mm · 3 paredes · 25 mm/s · sin retracción")

# ================================================================== 4b · BANDEJA Y TAPA DE LA PI 3
tx0, tx1, ty0, ty1 = PX - 54, PX + 54, PY - 38, PY + 38
z_tr = LOW + 3
PI_HOLES = [(PX + hx, PY + hy) for hx in (-39, 19) for hy in (-24.5, 24.5)]
TAPA_COLS = [(PX + sx * 48, PY + sy * 32) for sx in (-1, 1) for sy in (-1, 1)]
TRAY_GRID = [(30, -30), (90, -30), (30, -50), (90, -50)]
tray = box("P76 Bandeja de la Pi 3", tx0, tx1, ty0, ty1, LOW, z_tr)
union(tray, [cyl("_pp", 3.0, x, y, z_tr - 0.5, z_tr + 5, seg=24) for (x, y) in PI_HOLES] +
      [cyl("_pc", 3.5, x, y, z_tr - 0.5, z_tr + 5, seg=24) for (x, y) in TAPA_COLS])
cut(tray, [cyl("_hp", 1.35, x, y, LOW + 0.8, z_tr + 6, seg=16) for (x, y) in PI_HOLES] +
    [cyl("_hc", 1.4, x, y, LOW + 0.8, z_tr + 6, seg=16) for (x, y) in TAPA_COLS] +
    [cyl("_hg", 1.7, x, y, LOW - 1, z_tr + 1, seg=20) for (x, y) in TRAY_GRID] +
    [box("_al", PX - 30, PX + 8, PY - 18, PY + 18, LOW - 1, z_tr + 1)])
soften(tray, 0.4)
info("P76", "Bandeja de la Pi 3", "pi3-bandeja-y-tapa", "PLA", (0, 0, 0), "No",
     "Resuelve que los agujeros de la Pi (58 x 49) no calzan con la rejilla: 4 postes M2,5 (autorroscante M2,5x6) y 4 M3x10 a la rejilla (x = 30/90, y = -30/-50).",
     "PLA 0,2 mm · 3 paredes · 20 % giroide")

z_tp = z_tr + 28.0
lid = box("P77 Tapa antipolvo de la Pi 3", tx0, tx1, ty0, ty1, z_tr + 0.2, z_tp)
cut(lid, [box("_in", tx0 + 2, tx1 - 2, ty0 + 2, ty1 - 2, z_tr - 1, z_tp - 2)])
union(lid, [cyl("_col", 4.0, x, y, z_tr + 5.2, z_tp - 1, seg=24) for (x, y) in TAPA_COLS])
ops = [box("_usb", tx0 - 1, tx0 + 3, PY - 33, PY + 27, z_tr + 4, z_tr + 23),                     # extremo de los USB y Ethernet
       box("_hdmi", PX + 1, PX + 19, ty0 - 1, ty0 + 3, z_tr + 5, z_tr + 15),
       box("_musb", PX + 27, PX + 37, ty0 - 1, ty0 + 3, z_tr + 5, z_tr + 12),
       box("_aud", PX - 17, PX - 7, ty0 - 1, ty0 + 3, z_tr + 5, z_tr + 14),
       box("_gpio", PX - 24, PX + 32, PY + 17, PY + 27, z_tp - 3, z_tp + 1),                       # cinta del GPIO
       box("_csi", PX - 13.5, PX - 6.5, PY - 26, PY - 2, z_tp - 3, z_tp + 1)]                     # cinta de la cámara (CSI)
ops += [box("_vt", PX + 0 + 5 * k, PX + 2 + 5 * k, PY - 22, PY + 12, z_tp - 3, z_tp + 1) for k in range(8)]
ops += [box("_vx", tx1 - 3, tx1 + 1, PY - 25 + 8 * k, PY - 21 + 8 * k, z_tr + 6, z_tr + 22) for k in range(7)]
ops += [box("_vy", PX - 40 + 8 * k, PX - 36 + 8 * k, ty1 - 3, ty1 + 1, z_tr + 6, z_tr + 20) for k in range(6)]
ops += [cyl("_hcol", 1.7, x, y, z_tr, z_tp + 1, seg=20) for (x, y) in TAPA_COLS]
ops += [cyl("_cb", 3.2, x, y, z_tp - 2.5, z_tp + 1, seg=24) for (x, y) in TAPA_COLS]
cut(lid, ops)
soften(lid, 0.4)
info("P77", "Tapa antipolvo de la Pi 3", "pi3-bandeja-y-tapa", "PLA", (180, 0, 0), "No (techo sobre la cama)",
     "Techo con 8 ranuras sobre el SoC + rejillas en dos costados; pasos para USB/Ethernet, HDMI, micro-USB, audio, cinta GPIO y cinta CSI. 4 M3x30 desde arriba a los postes de la bandeja. Alto 28 mm: cabe entre placas (34 mm libres).",
     "PLA 0,2 mm · 3 paredes · 15 % giroide")

def reparar(o):
    """Limpieza posterior a los booleanos (igual que registrar() del generador del equipo): suelda, disuelve astillas, tapa bordes."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.004 * M)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.004 * M)
    bnd = [e for e in bm.edges if e.is_boundary]
    if bnd: bmesh.ops.holes_fill(bm, edges=bnd, sides=0)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data); bm.free(); o.data.update()
    return o
for o_ in (base, colm, kn, mk, mk_negro, rt, bump, tray, lid): reparar(o_)

NUEVAS = {"P70": base, "P71": colm, "P72": mast_cuna, "P73": mk, "P73N": mk_negro, "P74": rt, "P75": bump, "P76": tray, "P77": lid}
for pid, o in NUEVAS.items():
    o["tipo"] = "impreso"; o["pieza"] = pid; o["etiqueta"] = f"{pid} · {PIEZAS_INFO[pid]['nombre']}"
    if pid not in ("P73", "P73N", "P75"): set_mat(o, MENTA)

# ------------------------------------------------------------------ chequeo de malla en Blender (1.ª verificación)
def chequeo(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4 * M)
    nm = sum(1 for e in bm.edges if not e.is_manifold); bd = sum(1 for e in bm.edges if e.is_boundary)
    vol = abs(bm.calc_volume()) / M**3
    # componentes
    seen = set(); comps = 0
    for f in bm.faces:
        if f.index in seen: continue
        comps += 1; stack = [f]
        while stack:
            g = stack.pop()
            if g.index in seen: continue
            seen.add(g.index)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen: stack.append(h)
    bm.free()
    return dict(aristas_no_manifold=nm, bordes_abiertos=bd, componentes=comps, volumen_cm3=round(vol / 1000, 2))

# ------------------------------------------------------------------ exportar STL + 3MF en orientación de impresión
def tris_impresion(o, rot):
    me = o.data.copy(); me.transform(Euler([math.radians(a) for a in rot]).to_matrix().to_4x4())
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4 * M)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    V = [tuple(c / M for c in v.co) for v in bm.verts]
    T = [tuple(v.index for v in f.verts) for f in bm.faces]
    bm.free()
    return V, T

def centrar(V, ref=None):
    xs = [v[0] for v in (ref or V)]; ys = [v[1] for v in (ref or V)]; zs = [v[2] for v in (ref or V)]
    dx, dy, dz = -(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs)
    return [(v[0] + dx, v[1] + dy, v[2] + dz) for v in V], (dx, dy, dz)

def escribir_stl(ruta, V, T, nombre):
    with open(ruta, "wb") as f:
        f.write(("Bicho piezas · ORBI · " + nombre).encode("ascii", "replace")[:80].ljust(80, b" "))
        f.write(struct.pack("<I", len(T)))
        for a, b, c in T:
            p, q, r = Vector(V[a]), Vector(V[b]), Vector(V[c]); n = (q - p).cross(r - p)
            n = n.normalized() if n.length > 0 else n
            f.write(struct.pack("<12fH", *n, *p, *q, *r, 0))

def escribir_3mf(ruta, objetos, titulo, desc):
    """objetos = [(nombre, V, T, color_hex)]"""
    ct = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    Ls = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<model unit="millimeter" xml:lang="es-CL" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
          '<metadata name="Title">%s</metadata>' % titulo, '<metadata name="Designer">ORBI (agente de IA de Meta Build City) para Bicho · team-39</metadata>',
          '<metadata name="Description">%s</metadata>' % desc, '<resources>',
          '<basematerials id="100">' + ''.join('<base name="%s" displaycolor="%s"/>' % (n, c) for (n, _, _, c) in objetos) + '</basematerials>']
    for i, (n, V, T, c) in enumerate(objetos):
        Ls.append('<object id="%d" type="model" name="%s" pid="100" pindex="%d"><mesh><vertices>' % (i + 1, n, i))
        Ls += ['<vertex x="%.4f" y="%.4f" z="%.4f"/>' % v for v in V]
        Ls.append('</vertices><triangles>')
        Ls += ['<triangle v1="%d" v2="%d" v3="%d"/>' % t for t in T]
        Ls.append('</triangles></mesh></object>')
    Ls.append('</resources><build>' + ''.join('<item objectid="%d"/>' % (i + 1) for i in range(len(objetos))) + '</build></model>')
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct); z.writestr("_rels/.rels", rels); z.writestr("3D/3dmodel.model", "\n".join(Ls))

SLUG = {"P70": "P70-zocalo-mastil", "P71": "P71-columna-mastil", "P72": "P72-cuna-camara", "P73": "P73-porta-marcador-aruco48",
        "P73N": "P73N-inserto-negro-aruco48", "P74": "P74-bandeja-radio", "P75": "P75-parachoques-flexible", "P76": "P76-bandeja-pi3", "P77": "P77-tapa-pi3"}
MEDIDAS = {"piezas": []}
for pid, o in NUEVAS.items():
    I = PIEZAS_INFO[pid]; carpeta = os.path.join(DEST, "imprimir", I["carpeta"]); os.makedirs(carpeta, exist_ok=True)
    VV, TT = tris_impresion(o, I["rot_impresion"])
    if pid == "P73N":   # mismo desplazamiento que el blanco, para que calcen en el bicolor
        Vb, Tb = tris_impresion(NUEVAS["P73"], I["rot_impresion"]); _, off = centrar(Vb)
        VV = [(v[0] + off[0], v[1] + off[1], v[2] + off[2]) for v in VV]
    else:
        VV, off = centrar(VV)
    escribir_stl(os.path.join(carpeta, SLUG[pid] + ".stl"), VV, TT, SLUG[pid])
    col_hex = {"P73": "#F6F5F1FF", "P73N": "#121214FF", "P75": "#F4996FFF"}.get(pid, "#8FDCC4FF")
    escribir_3mf(os.path.join(carpeta, SLUG[pid] + ".3mf"), [(SLUG[pid], VV, TT, col_hex)], SLUG[pid], I["material"])
    xs = [v[0] for v in VV]; ys = [v[1] for v in VV]; zs = [v[2] for v in VV]
    ch = chequeo(o)
    rec = dict(I, archivo=SLUG[pid], triangulos=len(TT), caja_impresion_mm=[round(max(xs) - min(xs), 1), round(max(ys) - min(ys), 1), round(max(zs) - min(zs), 1)],
               **ch)
    dens = 1.21 if "TPU" in I["material"] else 1.27 if "PETG" in I["material"] else 1.24
    rec["gramos_estimados"] = round(ch["volumen_cm3"] * dens * 0.55, 1)       # [I] ~55 % del sólido con paredes + relleno
    MEDIDAS["piezas"].append(rec)
    NUEVAS[pid]["masa_g"] = rec["gramos_estimados"]
# bicolor del marcador: los dos cuerpos en un 3MF
Vw, Tw = tris_impresion(NUEVAS["P73"], (180, 0, 0)); Vw, off = centrar(Vw)
Vk, Tk = tris_impresion(NUEVAS["P73N"], (180, 0, 0)); Vk = [(v[0] + off[0], v[1] + off[1], v[2] + off[2]) for v in Vk]
escribir_3mf(os.path.join(DEST, "imprimir", "porta-marcador", "porta-marcador-bicolor.3mf"),
             [("P73 blanco", Vw, Tw, "#F6F5F1FF"), ("P73N negro", Vk, Tk, "#121214FF")], "Porta-marcador ArUco 48 bicolor",
             "PLA mate blanco + PLA mate negro (AMS)")

# ------------------------------------------------------------------ Bicho tal como quedó armado (2 placas, sin brazo) + piezas montadas
newcol("Bicho armado")
R = empty("R_bicho", (0, 0, 0), None, version="22-nov + piezas BIMY", titulo="Bicho con piezas para el Hack CChC")
for z, nivel in ((ZB, "inferior"), (ZT, "superior")):
    placa(R, ["armado"], z, nivel)
for o in list(COL.objects):
    if o.name.startswith("P20"): set_mat(o, NARANJO)
for (x, y) in COLS:
    Comp("Separador de latón 40 mm").cyl(2.75, 40, (0, 0, 20), BRASS, seg=6).done(R, (x, y, LOW), mass=3, etiqueta="Separador M3 de latón")
for sx in (-1, 1):
    for sy in (-1, 1):
        c_tt_motor().done(R, (sx * (WHEEL_X - 11), sy * MOTOR_Y, 32.5), (0, 0, 0 if sx > 0 else 180), mass=30.6, etiqueta="Motorreductor TT")
        Comp("Escuadra del motor").box((30, 3, 22), (0, 0, 0), ALU).done(R, (sx * (WHEEL_X - 24), sy * (MOTOR_Y - 13), ZB - 11), mass=6, etiqueta="Escuadra metálica del motor")
        w = empty(f"W_{sx}{sy}", (sx * WHEEL_X, sy * WHEEL_Y, 32.5), R, rueda=True)
        c_wheel().done(w, (0, 0, 0), (0, 0, 0 if sy > 0 else 180), mass=36, etiqueta="Rueda 65 mm")
for i, y in enumerate((-40, 40)):
    g = empty(f"G_bat{i}", (0, y, ZB - 6 - 21), R)
    c_holder4().done(g, (0, 0, 0), (0, 0, 0), mass=25, etiqueta="Portapilas 4x18650 (bajo la placa)")
    for j in range(4):
        c_cell(CELLG if j % 2 else CELLP).done(g, (0, -29.5 + j * 19.7, 11.2), (0, 0, 0), mass=48, etiqueta="Celda 18650")
for i, x in enumerate((100, -100)):
    c_adns().done(R, (x, 0, ZB - 9), (180, 0, 0), mass=8, etiqueta="ADNS-3080 · flujo óptico")
c_ups().done(R, (-70, 40, LOW), mass=141, etiqueta="UPS con 18650 (entre placas)")
c_pca9685().done(R, (-75, -20, LOW + 3), mass=9, etiqueta="PCA9685 0x40 · motores")
c_board("TB6612FNG", 20.3, 20.3, PCBR, chips=[(0, 0, 7, 5, 1.2, BLK2)]).done(R, (-115, -55, LOW + 3), mass=3, etiqueta="TB6612FNG")
c_board("TB6612FNG", 20.3, 20.3, PCBR, chips=[(0, 0, 7, 5, 1.2, BLK2)]).done(R, (-85, -55, LOW + 3), mass=3, etiqueta="TB6612FNG")
Comp("Interruptor").box((20, 13, 13), (0, 0, 6.5), BLK, bev=1).box((6, 4, 6), (0, 0, 15), PCBR).done(R, (-140, -70, LOW), mass=12, etiqueta="Interruptor físico (parada)")
c_pi3b(R, (0, 0)).done(R, (PX, PY, z_tr + 5), mass=45, etiqueta="Raspberry Pi 3B")

def importar_stl(ruta, nombre, m, loc, rotz=0):
    bpy.ops.wm.stl_import(filepath=ruta, global_scale=0.001)
    o = bpy.context.selected_objects[0]; o.name = nombre
    for c in o.users_collection: c.objects.unlink(o)
    COL.objects.link(o); set_mat(o, m)
    me = o.data; xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; zs = [v.co.z for v in me.vertices]
    me.transform(Matrix.Translation(Vector((-(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs)))))
    me.transform(Matrix.Rotation(math.radians(rotz), 4, 'Z'))
    o.location = Vector(loc) * M; smooth(me, 35); o.parent = R
    return o
NARANJO_SOP = NARANJO
p42 = importar_stl(os.path.join(SOPORTES_STL, "P42_soporte_respeaker.stl"), "P42 Soporte ReSpeaker (del equipo)", NARANJO_SOP, (-105, 45, DECK))
p43 = importar_stl(os.path.join(SOPORTES_STL, "P43_soporte_parlante.stl"), "P43 Soporte parlante (del equipo)", NARANJO_SOP, (-140, -45, DECK), rotz=-90)
rs = Comp("ReSpeaker XVF3800"); rs.cyl(49.5, 1.6, (0, 0, 0.8), PCBK, seg=96); rs.cyl(47, 6, (0, 0, 4.6), BLK2, seg=96, bev=1.5)
for k in range(12):
    a = 2 * math.pi * k / 12; rs.box((4, 4, 1), (40 * math.cos(a), 40 * math.sin(a), 7.8), AZUL_LED)
rs.done(R, (-105, 45, DECK + 10), mass=60, etiqueta="ReSpeaker XVF3800 · el oído y su anillo")
sp = Comp("Parlante 50 mm"); sp.box((44, 44, 8), (0, 0, 0), BLK, bev=1); sp.cyl(19, 3, (0, 0, 5), BLK2, seg=48); sp.cyl(7, 2, (0, 0, 7), LENS, seg=24)
sp.done(R, (-140 - 15.0 + 9.5, -45, DECK + 24), (0, -90, 0), mass=60, etiqueta="Parlante")

# piezas nuevas al árbol del robot
G = {}
def grupo_n(gid, et):
    G[gid] = empty("G_" + gid, (0, 0, 0), R, etiqueta=et, nueva=True); return G[gid]
for gid, et, ps in (("mastil", "Mástil de cámara (P70-P72)", ("P70", "P71")), ("marcador", "Porta-marcador ArUco 48", ("P73", "P73N")),
                    ("radio", "Bandeja + radio WOKY Hack v0", ("P74",)), ("parachoques", "Parachoques flexible", ("P75",)),
                    ("pi", "Bandeja y tapa de la Pi 3", ("P76", "P77"))):
    g = grupo_n(gid, et)
    for pid in ps:
        o = NUEVAS[pid]; o.parent = g; o.matrix_parent_inverse = Matrix.Identity(4)
# cuna + cámara: subgrupo que gira en la bisagra
J = empty("J_bisagra_camara", (MX, MY, P), G["mastil"], articulacion="bisagra", eje="Y", min_grados=-20, max_grados=40, paso_grados=10)
mast_cuna.data.transform(Matrix.Translation(Vector((-MX, -MY, -P)) * M)); mast_cuna.parent = J; mast_cuna.matrix_parent_inverse = Matrix.Identity(4)
camR = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_euler()
picam = c_picam().done(J, (X_PL - 2 - 1 - MX, 0, -3.5), [math.degrees(a) for a in camR], mass=3, etiqueta="Pi Camera Rev 1.3 · 640x480", sensor="camara", fov_h=53.5, fov_v=41.4)
picam.name = "S_cam_pi"
# tornillería visible de la bisagra
Comp("Perno bisagra M3x25 + mariposa").cyl(1.5, 25, (0, 0, 0), STEEL, axis='Y', seg=12).cyl(2.75, 2, (0, -12.5, 0), STEEL, axis='Y', seg=16).box((14, 3, 6), (0, 12.5, 0), STEEL, bev=1).done(J, (0, 0, 0), mass=4, etiqueta="Bisagra M3x25 + tuerca mariposa")
# cable plano (FFC) del CSI: de la cámara por el canal del mástil al pasacables
ffc = Comp("Cable plano CSI 50 cm")
ffc.box((0.3, 16, P - 22 - (DECK + 5 + SOCK_H)), (cx1 - 0.6, MY, (P - 22 + DECK + 5 + SOCK_H) / 2), FFC)
ffc.box((0.3, 16, SOCK_H + 5), (sx1 + 0.4, MY, DECK + (SOCK_H + 5) / 2), FFC)
ffc.box((sx1 + 0.4 - (cx1 - 0.6), 16, 0.3), (((cx1 - 0.6) + sx1 + 0.4) / 2, MY, DECK + SOCK_H + 5), FFC)
ffc.done(G["mastil"], mass=2, etiqueta="Cable plano CSI 15 pines · 50 cm (comprar)")

# radio WOKY Hack v0 (del .blend de woky, en mm) acostada de espalda en la bandeja
RADIO_OBJS = ["hack-frente", "hack-trasera", "hack-lente", "hack-clip", "Tapa PTT naranja", "Pantalla BOX-3 (render)", "Luz del anillo (render)"]
with bpy.data.libraries.load(WOKY_BLEND, link=False) as (dsrc, ddst):
    ddst.objects = [n for n in dsrc.objects if n in RADIO_OBJS]
radio_root = empty("G_radio_woky", (RAD_FRENTE_X, RT_YC, RAD_Z0 + 23.0), G["radio"], etiqueta="BIMY Radio · WOKY Hack v0 (desmontable)")
Rr = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0))).to_4x4() @ Matrix.Scale(0.001, 4)
for o in ddst.objects:
    if o is None: continue
    COL.objects.link(o); o.data = o.data.copy()
    o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4)
    o.data.transform(Rr); o.parent = radio_root; o.matrix_parent_inverse = Matrix.Identity(4)
    o.modifiers.clear(); o["etiqueta"] = "Radio WOKY · " + o.name
Comp("Correa velcro 20 mm").box((20, 92, 1.2), (0, 0, 0), TINTA).done(G["radio"], (CORREA_X[0], RT_YC, RAD_Z0 + 47), mass=3, etiqueta="Correa de velcro 20 mm")
Comp("Correa velcro 20 mm").box((20, 92, 1.2), (0, 0, 0), TINTA).done(G["radio"], (CORREA_X[1], RT_YC, RAD_Z0 + 47), mass=3, etiqueta="Correa de velcro 20 mm")

# ------------------------------------------------------------------ verificaciones de armado (choques)
def bvh(o):
    dg = bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
    me = o.evaluated_get(dg).to_mesh(); bm = bmesh.new(); bm.from_mesh(me); bm.transform(o.matrix_world)
    t = BVHTree.FromBMesh(bm); bm.free(); o.evaluated_get(dg).to_mesh_clear(); return t
def choca(a, b): return len(bvh(a).overlap(bvh(b))) > 0
bpy.context.view_layer.update()
CHOQUES = {}
colm_obj = NUEVAS["P71"]
for t in TILTS:
    J.rotation_euler = (0, math.radians(-t), 0); bpy.context.view_layer.update()
    CHOQUES[f"cuna vs columna a {t:+d} grados"] = choca(mast_cuna, colm_obj)
    CHOQUES[f"cámara vs columna a {t:+d} grados"] = choca(picam, colm_obj)
J.rotation_euler = (0, 0, 0); bpy.context.view_layer.update()
plates = [o for o in COL.objects if o.name.startswith("P20")]
pares = [("P70", "P74"), ("P70", "P73"), ("P73", "P74"), ("P74", "P42"), ("P73", "P42"), ("P74", "P43"), ("P76", "P77")]
objs = dict(NUEVAS, P42=p42, P43=p43)
for a, b in pares: CHOQUES[f"{a} vs {b}"] = choca(objs[a], objs[b])
for k in ("P75", "P77"):
    for pl in plates: CHOQUES[f"{k} vs {pl.name}"] = choca(objs[k], pl)
for k in ("P75",):
    for w in [o for o in COL.objects if o.name.startswith("Rueda")]:
        CHOQUES[f"P75 vs {w.name}"] = choca(objs[k], w)
radio_parts = [o for o in COL.objects if o.parent == radio_root]
CHOQUES["radio vs bandeja"] = any(choca(o, NUEVAS["P74"]) for o in radio_parts if o.name.startswith("hack-"))
CHOQUES["radio vs mástil (zócalo)"] = any(choca(o, NUEVAS["P70"]) for o in radio_parts if o.name.startswith("hack-"))

# campo de visión: qué ve la cámara a 0,5 m según la inclinación
FOVV = 41.4
campo = []
for t in TILTS:
    lo = LENTE_Z + 500 * math.tan(math.radians(t - FOVV / 2)); hi = LENTE_Z + 500 * math.tan(math.radians(t + FOVV / 2))
    campo.append(dict(inclinacion_grados=t, ve_desde_mm=round(lo), ve_hasta_mm=round(hi),
                      repisas=[n for n, zz in (("B1 (25 cm)", 250), ("B2 (50 cm)", 500), ("B3 (75 cm)", 750)) if lo <= zz + 30 and zz + 60 <= hi]))
MEDIDAS.update(
    fecha="2026-11-28", autor="ORBI · Desarrollador XR (agente de IA de MBC)", generador_base="generar_bicho_v3.py @ cb79dcd (dev)",
    cotas=dict(cara_superior_placa_alta_mm=DECK, cara_superior_placa_baja_mm=LOW, lente_sobre_suelo_mm=LENTE_Z,
               lente_x_mm=round(X_PL + 2.5 + 2.8, 1), columna_centro_xy_mm=[MX, MY], inclinaciones_grados=TILTS,
               marcador=dict(id=ARUCO_ID, diccionario="DICT_4X4_50", negro_mm=MK_NEGRO, total_con_borde_mm=MK_LADO, centro_xy_mm=list(MK_C),
                             cara_superior_mm=DECK + MK_PATA + MK_T, arriba_de_la_imagen="+X (frente de Bicho)"),
               radio=dict(espalda_sobre_mm=RAD_Z0, cara_frontal_mm=RAD_Z0 + 46.5, x_mm=[RAD_FRENTE_X - RAD_L, RAD_FRENTE_X], y_centro_mm=RT_YC),
               parachoques=dict(z_mm=[BZ0, BZ1], x_frente_mm=182, ancho_mm=190),
               pi=dict(centro_xy_mm=[PX, PY], tapa_alto_sobre_placa_mm=z_tp - LOW, libre_entre_placas_mm=ZT - RIB - LOW)),
    campo_vision_a_500mm=campo, choques=CHOQUES)
json.dump(MEDIDAS, open(os.path.join(DEST, "medidas", "bicho-piezas.json"), "w"), ensure_ascii=False, indent=1)
print("CHOQUES", json.dumps(CHOQUES, ensure_ascii=False))

# ------------------------------------------------------------------ GLB armado
def exportar_glb(ruta):
    for ob in bpy.context.view_layer.objects: ob.select_set(False)
    for ob in bpy.data.collections["Bicho armado"].all_objects: ob.select_set(True)
    for ob in bpy.data.collections["Piezas nuevas"].all_objects:
        if ob.parent is not None: ob.select_set(True)
    bpy.ops.export_scene.gltf(filepath=ruta, export_format='GLB', use_selection=True, export_extras=True, export_apply=True,
                              export_yup=True, export_draco_mesh_compression_enable=False)
    return round(os.path.getsize(ruta) / 1e6, 2)
# mover las piezas nuevas a la colección del robot para que el GLB sea un solo árbol
for ob in list(bpy.data.collections["Piezas nuevas"].objects):
    if ob.parent is not None or ob.name.startswith("G_"):
        bpy.data.collections["Piezas nuevas"].objects.unlink(ob); bpy.data.collections["Bicho armado"].objects.link(ob)
J.rotation_euler = (0, math.radians(-10), 0)            # se exporta mirando 10 grados hacia arriba
tam1 = exportar_glb(os.path.join(DEST, "glb", "bicho-con-piezas.glb"))

# ------------------------------------------------------------------ render
def fondo_cristal(w, h):
    import numpy as np
    def c(hx): hx = hx.lstrip('#'); return np.array([int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    yy, xx = np.mgrid[0:h, 0:w]; u = xx / w; v = yy / h
    t = np.clip((u * 0.42 + v * 0.9) / 1.32, 0, 1)[..., None]
    img = c('#FDF4EC') * (1 - t) + c('#EEF2FB') * t
    img = img * (1 - np.exp(-((t - 0.5) / 0.25) ** 2) * 0.5) + c('#F8F1F2') * np.exp(-((t - 0.5) / 0.25) ** 2) * 0.5
    for (cx, cy, rx, ry, col) in ((0.12, 0.18, 0.30, 0.28, '#FFC6A0'), (0.86, 0.14, 0.30, 0.26, '#FFE57A'),
                                  (0.84, 0.86, 0.36, 0.32, '#B4DBFF'), (0.14, 0.86, 0.32, 0.30, '#D8C8FF')):
        d = ((u - cx) / rx) ** 2 + ((v - cy) / ry) ** 2
        a = np.exp(-d * 1.4)[..., None] * 0.55
        img = img * (1 - a) + c(col) * a
    return img
def componer(ruta):
    import numpy as np
    im = bpy.data.images.load(ruta); w, h = im.size
    px = np.array(im.pixels[:]).reshape(h, w, 4); bg = fondo_cristal(w, h)[::-1]        # PNG en sRGB: se compone en sRGB
    a = px[..., 3:4]; out = px[..., :3] * a + bg * (1 - a)
    res = np.concatenate([out, np.ones((h, w, 1))], axis=2)
    im2 = bpy.data.images.new("comp", w, h, alpha=False); im2.pixels.foreach_set(res.astype(np.float32).ravel())
    im2.filepath_raw = ruta; im2.file_format = 'PNG'; im2.save(); bpy.data.images.remove(im); bpy.data.images.remove(im2)

sc.render.engine = 'CYCLES'; sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y = 1600, 1100
sc.cycles.samples = 96; sc.cycles.use_denoising = True
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices()
    for d_ in pr.devices: d_.use = True
    sc.cycles.device = 'GPU'
except Exception as e: print("sin GPU", e)
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (1, 0.96, 0.93, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
sun = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 3.4; sun.data.angle = math.radians(10); sun.rotation_euler = Euler((math.radians(42), math.radians(10), math.radians(-30)))
fill = bpy.data.objects.new("Relleno", bpy.data.lights.new("Relleno", "AREA")); sc.collection.objects.link(fill)
fill.data.energy = 60; fill.data.size = 1.0; fill.location = (-0.6, 0.8, 0.9); fill.rotation_euler = (Vector((0, 0, 0.15)) - fill.location).to_track_quat('-Z', 'Y').to_euler()
# piso de sombra (solo sombra)
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0)); piso = bpy.context.active_object; piso.name = "Piso sombra"
try: piso.is_shadow_catcher = True
except Exception: pass
mp = mat("Piso", "#F7EFE7", rough=0.9); piso.data.materials.append(mp)
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
def apuntar(t, az, el, dist, lens):
    cam.data.lens = lens; t = Vector(t)
    cam.location = t + Vector((math.cos(math.radians(el)) * math.cos(math.radians(az)), math.cos(math.radians(el)) * math.sin(math.radians(az)), math.sin(math.radians(el)))) * dist
    cam.rotation_euler = (t - cam.location).to_track_quat('-Z', 'Y').to_euler()
def render(ruta):
    sc.render.filepath = ruta; bpy.ops.render.render(write_still=True); componer(ruta)

if not SIN_RENDER:
    apuntar((0.01, 0.0, 0.16), 38, 24, 0.95, 55); render(os.path.join(DEST, "renders", "bicho-piezas-hero.png"))
    apuntar((0.0, -0.01, 0.15), -140, 26, 0.95, 55); render(os.path.join(DEST, "renders", "bicho-piezas-atras.png"))
    apuntar((0.03, 0.0, 0.17), -90, 3, 0.95, 55); render(os.path.join(DEST, "renders", "bicho-piezas-lado.png"))

# ------------------------------------------------------------------ vista explotada
EXP = {"P70": (0, 0, 25), "P71": (0, 0, 70), "P72": (60, 0, 130), "S_cam_pi": (95, 0, 130), "Perno bisagra M3x25 + mariposa": (60, -45, 130),
       "Cable plano CSI 50 cm": (0, 45, 70), "P73": (0, 0, 120), "P73N": (0, 0, 150), "P74": (0, -40, 60), "G_radio_woky": (0, -40, 200),
       "Correa velcro 20 mm": (0, -40, 200), "Correa velcro 20 mm.001": (0, -40, 200), "P75": (120, 0, 0), "P76": (0, 230, 0), "P77": (0, 230, 70)}
EXP = {(NUEVAS[k].name if k in NUEVAS else k): v for k, v in EXP.items()}       # las piezas se llaman «P70 Zócalo…», no «P70»
for n, d in EXP.items():
    o = bpy.data.objects.get(n)
    if o is None: continue
    if n in (NUEVAS["P72"].name, "S_cam_pi", "Perno bisagra M3x25 + mariposa"):
        J.location = J.location + Vector((0, 0, 0)); continue
    o.location = o.location + Vector(d) * M
J.location = Vector((MX + 60, MY, P + 130)) * M
pi_obj = bpy.data.objects.get("Raspberry Pi 3B"); pi_obj.location = pi_obj.location + Vector((0, 230, 35)) * M
tam2 = exportar_glb(os.path.join(DEST, "glb", "bicho-piezas-explotada.glb"))
if not SIN_RENDER:
    apuntar((0.04, -0.07, 0.24), 32, 22, 1.45, 50); render(os.path.join(DEST, "renders", "bicho-piezas-explotada.png"))
print("GLB_MB", tam1, tam2)
MEDIDAS["glb_mb"] = dict(armado=tam1, explotada=tam2)
json.dump(MEDIDAS, open(os.path.join(DEST, "medidas", "bicho-piezas.json"), "w"), ensure_ascii=False, indent=1)
# restaurar armado y guardar .blend
for n, d in EXP.items():
    o = bpy.data.objects.get(n)
    if o is None or n in (NUEVAS["P72"].name, "S_cam_pi", "Perno bisagra M3x25 + mariposa"): continue
    o.location = o.location - Vector(d) * M
J.location = Vector((MX, MY, P)) * M; pi_obj.location = pi_obj.location - Vector((0, 230, 35)) * M
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DEST, "blend", "bicho-con-piezas.blend"))
print("OK piezas", sorted(NUEVAS))
