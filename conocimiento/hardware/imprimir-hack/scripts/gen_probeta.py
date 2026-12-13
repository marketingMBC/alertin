# Alertín · probeta de encaje: una placa con todos los agujeros y bolsillos críticos de los 3 dispositivos,
# para validar tolerancias con las piezas compradas antes de imprimir las carcasas (≈ 30 min).
# Regenerar:  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P gen_probeta.py [-- --sin-render]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alertin_kit import *

A = args()
S = leer_specs(os.path.join(BASE, 'probeta', 'specs.json'))
SW = leer_specs(os.path.join(BASE, 'walkie', 'specs.json'))
SC = leer_specs(os.path.join(BASE, 'camara', 'specs.json'))
SL = leer_specs(os.path.join(BASE, 'lentes', 'specs.json'))
D = Dispositivo('probeta', S); M = D.M
pw, ph, pt = S['placa']
# placa en XY (se imprime plana), Z arriba
pl = prisma_z('probeta-encaje', 0, 0, pw, ph, 4.0, 0, pt)
X = SW['xiao']; xw, xh = X['placa']; hol = SW['mec']['holgura']
# 1) bolsillo del XIAO Sense (paredes de 6 mm) con ventana de cámara y ranura USB-C
bx, by = -38.0, 0.0
sumar(pl, prisma_z('_marco', bx, by, xh + 2 * hol + 4.0, xw + 2 * hol + 4.0, 1.5, pt - 0.2, pt + 6.0))
restar(pl, prisma_z('_bolsillo', bx, by, xh + 2 * hol, xw + 2 * hol, 0.6, pt - 0.6, pt + 7.0),
       cil_z('_ventana', bx, by, SW['camara']['ventana_d'] / 2, -1, pt, k=48),
       caja('_usb', bx + xh / 2 - 1, bx + xh / 2 + 4.0, by - 5.2, by + 5.2, pt + 1.0, pt + 7.0, r=1.0))
# 2) botones: CONSULTA 22,3 · CAPTURA 16,2 · cámara 12,2
for i, (d, x) in enumerate(((SW['consulta']['boton_agujero_d'], -6.0), (SW['captura']['boton_agujero_d'], 15.0), (SC['boton']['agujero_d'], 32.0))):
    restar(pl, cil_z('_bot%d' % i, x, 9.0, d / 2, -1, pt + 1, k=96))
# 3) tuerca 1/4"-20 + pasada, imán Ø10 (bolsillo), insertos M3 y piloto M2
TR = SC['tripode']; IM = SC['imanes']; F3 = fij(SC['mec']); F2 = fij(SL['mec'])
sumar(pl, prisma_z('_boss14', -6.0, -12.0, 16.0, 16.0, 3.0, pt - 0.2, pt + 4.0))
restar(pl, hex_z('_hex', -6.0, -12.0, TR['tuerca_af'] + 0.3, pt + 4.0 - TR['tuerca_alto'] - 0.2, pt + 5.0),
       cil_z('_rosca', -6.0, -12.0, TR['paso_d'] / 2, -1, pt + 1, k=32))
sumar(pl, cil_z('_boss_iman', 14.0, -12.0, IM['d'] / 2 + 2.0, pt - 0.2, pt + 3.0, k=48))
restar(pl, cil_z('_iman2', 14.0, -12.0, IM['d'] / 2 + IM['holgura'], pt + 3.0 - IM['alto'] - 0.2, pt + 4.0, k=48))
for i, (x, d, h) in enumerate(((30.0, F3['agujero_d'], F3['prof']), (40.0, F3['agujero_d'], F3['prof']), (50.0, F2['agujero_d'], F2['prof']))):
    sumar(pl, cil_z('_jefe%d' % i, x, -12.0, d / 2 + 2.0, pt - 0.2, pt + h + 0.6, k=32))
    restar(pl, cil_z('_ag%d' % i, x, -12.0, d / 2, pt + 0.6, pt + h + 1.0, k=24))
D.pieza(pl, M['carcasa'], (0, 0, 0), 'PETG blanco · plana sobre la cama', relleno=0.25, material='PETG',
        nota='Imprimir primero: XIAO, 3 botones, tuerca 1/4", imán, insertos M3, piloto M2')
D.verificar_y_exportar(); D.medidas = []; D.choques = []
D.informe(dict(prueba=['XIAO Sense entra con presión suave y la cámara queda centrada en la ventana',
                       'USB-C del XIAO enchufa sin tocar el marco', 'botón 22 / 16 / 12 entra y su tuerca aprieta',
                       'tuerca 1/4" entra a presión y un tornillo de trípode rosca derecho', 'imán Ø10×3 entra a presión',
                       'inserto M3 entra a calor recto (soldador 220-230 °C)', 'tornillo M2 autorroscante agarra sin partir el jefe']))
D.guardar()
if not A['sin_render']:
    sc = D.sc; preparar_render(sc, w=1600, h=900, muestras=A['muestras'])
    cen, rad, mn, mx = encuadre([pl]); luces(D.c_ren, cen, rad * 1.2); piso_sombra(D.c_ren, mn.z - 0.2)
    cam = camara(D.c_ren, cen, (-0.3, -1.0, 1.1), rad * 3.6, lente=60)
    os.makedirs(os.path.join(D.dir, 'render'), exist_ok=True)
    render(sc, cam, os.path.join(D.dir, 'render', 'probeta-hero.png')); D.guardar()
print('[ok] probeta')
