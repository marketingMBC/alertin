# WOKY · render comparativo de las 3 variantes de producto (Pebble, Classic, Clip), misma escala.
# Requiere haber corrido antes variante_pebble/classic/clip.py (lee blend/woky-*.blend).
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b -P comparativa.py [-- --muestras=160]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from woky_build import *

A = args()
sc = escena_nueva()
col = coleccion('Comparativa'); ren = coleccion('Render')
# (variante, desplazamiento x, desplazamiento z para apoyar en z=0)
DISP = [('pebble', -98.0, 54.0), ('classic', 0.0, 0.0), ('clip', 82.0, 0.0)]
EXTRA = ('Luz del anillo (render)', 'LEDs del anillo', 'LED de estado')
todos = []
for nom, dx, dz in DISP:
    ruta = os.path.join(RAIZ, 'blend', 'woky-%s.blend' % nom)
    with bpy.data.libraries.load(ruta, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if (n.startswith(nom + '-') and '(explotada)' not in n and 'placa-iman' not in n) or n in EXTRA]
    for ob in dst.objects:
        if ob is None: continue
        col.objects.link(ob); ob.location = (dx, 0, dz); ob.name = nom + ' · ' + ob.name
        todos.append(ob)
preparar_render(sc, w=2000, h=1150, muestras=A['muestras'])
cen, rad, mn, mx = encuadre([o for o in todos if o.type == 'MESH'])
luces(ren, cen, rad * 1.1)
piso_sombra(ren, mn.z - 0.2)
cam = camara(ren, cen, (-0.30, -1.0, 0.14), rad * 4.4, lente=50, nombre='Cámara comparativa')
render(sc, cam, os.path.join(RAIZ, 'renders', 'woky-comparativa.png'))
print('[ok] comparativa')
