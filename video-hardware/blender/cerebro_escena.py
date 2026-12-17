# Alertín · video hardware · toma «el cerebro común»: XIAO ESP32-S3 Sense en macro
# Uso: Blender -b --factory-startup --python cerebro_escena.py -- <salida_png_prefijo> [--prueba N]
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_video import *
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SALIDA = argv[0] if argv else '/tmp/cerebro_'
PRUEBA = [int(v) for v in argv[argv.index('--prueba') + 1].split(',')] if '--prueba' in argv else None
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc = bpy.context.scene
sc.unit_settings.scale_length = 0.001
M = mats_elec()

def sec(t): return int(round(t * FPS))
T0 = 9.4
def F(t): return sec(t - T0)
N = F(22.5)

raiz = vacio('XIAO root', (0, 0, 22))
x = xiao('XIAO', M, raiz)
# separar la placa Sense de la principal para ver la pila (y volver)
sense = [o for o in bpy.data.objects if o.parent == x and any(k in o.name for k in ('Sense', 'micrófono', 'microSD', 'FPC', 'módulo cámara', 'barril', 'lente'))]
gs = vacio('Grupo Sense', parent=x)
for o in sense: o.parent = gs
clave(gs, 0, location=Vector((0, 0, 0)))
clave(gs, F(14.6), location=Vector((0, 0, 0)))
clave(gs, F(16.2), location=Vector((0, -9, 0)))
clave(gs, F(20.6), location=Vector((0, -9, 0)))
clave(gs, F(22.0), location=Vector((0, 0, 0)))
suavizar(gs)
clave(raiz, 0, rotation_euler=(0, 0, math.radians(-25)))
clave(raiz, N, rotation_euler=(0, 0, math.radians(25)))
suavizar(raiz)
# soporte mínimo: la placa apoyada en un taco acrílico
caja('Taco', (26, 12, 10), (0, 3, 5), mat('Acrílico', '#FFFFFF', 0.05, trans=0.9), 1.5)
estudio(sc, tam=900)
luces(sc, centro=(0, 0, 22), escala=0.14, potencia=0.022)
cam, mira = camara(lens=90, fstop=2.8)
mira.location = (0, -2, 24)
recorrido(cam, mira, [
    (0, (-40, -150, 60), (0, -2, 24), 85),
    (F(15.0), (-25, -120, 40), (0, -2, 24), 90),
    (F(17.0), (-90, -90, 50), (0, -4, 24), 90),
    (N, (-110, -60, 55), (0, -4, 24), 90)])
cam.data.dof.aperture_fstop = 4.0
A = {}
for nm, obj in (('camara', 'XIAO·lente'), ('microfono', 'XIAO·micrófono PDM'), ('esp32', 'XIAO·blindaje ESP32-S3'),
                ('usb', 'XIAO·USB-C'), ('antena', 'XIAO·U.FL'), ('placa', 'XIAO·placa')):
    a = vacio('A·' + nm, parent=bpy.data.objects[obj]); A[nm] = a
bpy.context.view_layer.update(); hornear_modificadores()
preparar_render(sc, N, SALIDA)
exportar_anclas(sc, A, SALIDA.rstrip('_/') + '-anclas.json')
if PRUEBA is not None:
    for _f in PRUEBA:
        sc.frame_set(_f); sc.render.filepath = SALIDA + f'prueba_{_f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
