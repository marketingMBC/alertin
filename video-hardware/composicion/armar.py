#!/usr/bin/env python3
"""Arma composicion/index.html (HyperFrames) desde voz/tiempos.json, las anclas de Blender y la lista de tomas.
Alertín · video hardware · Hack CChC 2026 · 13-dic-2026. No editar index.html a mano: editar este archivo."""
import json, pathlib, html, math, os

AQUI = pathlib.Path(__file__).parent
RAIZ = AQUI.parent
T = json.load(open(RAIZ / 'voz' / 'tiempos.json'))
TOTAL = T['total'] + 0.1
FPS = 30
LIN = {l['id']: l for l in T['lineas']}

def W(lid, pref, desde=0.0):
    """Inicio (s) de la primera palabra de la línea lid que empieza con pref, a partir de 'desde'."""
    for p in LIN[lid]['palabras']:
        if p['s'] >= desde and p['w'].lower().strip('.,:;¿?¡!').startswith(pref.lower()):
            return p['s']
    raise KeyError((lid, pref))

def L0(lid): return LIN[lid]['inicio']
def L1(lid): return LIN[lid]['fin']

# --------------------------------------------------------------------------------------------- tomas de video
TOMAS = [  # id, inicio, duración (deben calzar con los T0 de los scripts de Blender)
    ('gancho', 0.0, 9.8), ('cerebro', 9.4, 13.1), ('despiece', 39.3, 83.55), ('armado', 142.2, 14.2),
    ('camara', 156.1, 19.9), ('lentes', 175.8, 15.2), ('impresion', 190.8, 31.3), ('cierre', 221.9, 10.4)]
T0 = {t[0]: t[1] for t in TOMAS}

def anclas(toma):
    p = AQUI / 'assets' / 'video' / f'{toma}-anclas.json'
    return json.load(open(p))['anclas'] if p.exists() else {}

ANC = {t[0]: anclas(t[0]) for t in TOMAS}

# --------------------------------------------------------------------------------------------- piezas del HTML
html_clips = []   # strings
js = []           # líneas de JS del timeline
uid = [0]
def nid(p='e'):
    uid[0] += 1; return f'{p}{uid[0]}'

def esc(s): return html.escape(s, quote=True)

# videos con fundido de entrada
for i, (tid, ini, dur) in enumerate(TOMAS):
    vid = f'v-{tid}'
    html_clips.append(f'<video id="{vid}" class="clip vid" data-start="{ini}" data-duration="{dur}" data-track-index="{1 + i % 2}" '
                      f'src="assets/video/{tid}.mp4" muted playsinline></video>')
    if i > 0:
        js.append(f'tl.fromTo("#{vid}", {{opacity: 0}}, {{opacity: 1, duration: 0.45, ease: "sine.inOut"}}, {ini});')
    # cámara viva: respiración lenta de escala sobre todo el cuadro (MOTION §13)
    per = 3.2; k = max(1, int(dur // per))
    js.append(f'tl.fromTo("#{vid}", {{scale: 1.0}}, {{scale: 1.045, duration: {dur / k:.3f}, ease: "sine.inOut", repeat: {k - 1}, yoyo: true}}, {ini});')

# etiqueta que sigue un ancla del video
def etiqueta(toma, ancla, t_in, t_out, titulo, sub='', dx=120, dy=-90, lado='der'):
    pts = ANC[toma].get(ancla)
    if not pts: return
    e = nid('lb')
    w_card = 520; h_card = 120
    t0_ = T0[toma]
    fa = max(0, int(round((t_in - t0_) * FPS))); fb = min(len(pts) - 1, int(round((t_out - t0_) * FPS)))
    xs = [pts[k][0] for k in range(fa, fb + 1)] or [960]; ys = [pts[k][1] for k in range(fa, fb + 1)] or [540]
    cx, cy = dx, dy
    if lado == 'izq': cx = dx - w_card
    cx = max(cx, 40 - min(xs)); cx = min(cx, 1880 - w_card - max(xs))
    cy = max(cy, 120 - min(ys)); cy = min(cy, 1030 - h_card - max(ys))
    dx = cx + (w_card if cx < 0 else 0); dy = cy
    sub_html = f'<div class="lsub">{esc(sub)}</div>' if sub else ''
    # línea del punto al borde de la tarjeta
    lx, ly = (dx, dy + 34)
    html_clips.append(
        f'<div id="{e}" class="clip trk" data-start="{t_in:.3f}" data-duration="{t_out - t_in:.3f}" data-track-index="5">'
        f'<div class="trk-in" id="{e}-in">'
        f'<svg class="lead" width="1" height="1" overflow="visible"><line x1="0" y1="0" x2="{lx}" y2="{ly}" /></svg>'
        f'<div class="dot"></div>'
        f'<div class="card" style="left:{cx}px; top:{cy}px; width:{w_card}px">'
        f'<div class="ltit">{esc(titulo)}</div>{sub_html}</div></div></div>')
    t0 = T0[toma]
    f0 = max(0, int(round((t_in - t0) * FPS))); f1 = min(len(pts) - 1, int(round((t_out - t0) * FPS)))
    keys = [(round(t0 + f / FPS, 3), pts[f][0], pts[f][1]) for f in range(f0, f1 + 1)]
    js.append(f'trk("#{e}", {json.dumps([[k[0], k[1], k[2]] for k in keys])});')
    js.append(f'tl.fromTo("#{e}-in .dot", {{scale: 0}}, {{scale: 1, duration: 0.35, ease: "back.out(1.2)"}}, {t_in + 0.05:.3f});')
    js.append(f'tl.fromTo("#{e}-in .lead line", {{attr: {{x2: 0, y2: 0}}}}, {{attr: {{x2: {lx}, y2: {ly}}}, duration: 0.4, ease: "power2.inOut"}}, {t_in + 0.12:.3f});')
    js.append(f'tl.fromTo("#{e}-in .card", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}}, {t_in + 0.3:.3f});')
    js.append(f'tl.to("#{e}-in", {{opacity: 0, duration: 0.3, ease: "power2.in"}}, {t_out - 0.32:.3f});')

# tarjeta fija (posición en pantalla)
def tarjeta(t_in, t_out, x, y, titulo, sub='', ancho=560, clase='card fija'):
    e = nid('tj')
    sub_html = f'<div class="lsub">{sub}</div>' if sub else ''
    html_clips.append(f'<div id="{e}" class="clip pos" data-start="{t_in:.3f}" data-duration="{t_out - t_in:.3f}" data-track-index="6">'
                      f'<div class="{clase}" id="{e}-c" style="left:{x}px; top:{y}px; width:{ancho}px"><div class="ltit">{titulo}</div>{sub_html}</div></div>')
    js.append(f'tl.fromTo("#{e}-c", {{opacity: 0, y: 18}}, {{opacity: 1, y: 0, duration: 0.55, ease: "expo.out"}}, {t_in + 0.05:.3f});')
    js.append(f'tl.to("#{e}-c", {{opacity: 0, duration: 0.3, ease: "power2.in"}}, {t_out - 0.32:.3f});')
    return e

def capitulo(n, nombre, t_in, t_out):
    e = nid('cap')
    html_clips.append(f'<div id="{e}" class="clip pos" data-start="{t_in:.3f}" data-duration="{t_out - t_in:.3f}" data-track-index="7">'
                      f'<div class="kicker" id="{e}-k"><span class="ring"></span><span class="num">{n:02d}</span><span class="knom">{esc(nombre)}</span></div></div>')
    js.append(f'tl.fromTo("#{e}-k", {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.6, ease: "expo.out"}}, {t_in + 0.1:.3f});')
    js.append(f'tl.to("#{e}-k", {{opacity: 0, duration: 0.3, ease: "power2.in"}}, {t_out - 0.32:.3f});')

# --------------------------------------------------------------------------------------------- 1 · gancho
g = nid('g')
html_clips.append(f'''<div id="{g}" class="clip pos" data-start="0" data-duration="9.9" data-track-index="6">
  <div class="hero" id="{g}-h">
    <div class="marca"><span class="ring big"></span><span>Alertín</span></div>
    <div class="htit">La radio de obra que</div>
    <div class="hverbos"><span id="{g}-v1">pregunta,</span><span id="{g}-v2">ve</span><span id="{g}-v3">y reporta.</span></div>
  </div></div>''')
js.append(f'tl.fromTo("#{g}-h .marca", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.7, ease: "expo.out"}}, 0.3);')
js.append(f'tl.fromTo("#{g}-h .htit", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.7, ease: "expo.out"}}, 0.6);')
for k, w in ((1, 'preguntar'), (2, 'ver'), (3, 'reportar')):
    js.append(f'tl.fromTo("#{g}-v{k}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}}, {W("c1a", w) - 0.1:.3f});')
js.append(f'tl.to("#{g}-h", {{opacity: 0, duration: 0.4, ease: "power2.in"}}, 9.3);')

# --------------------------------------------------------------------------------------------- 2 · cerebro
capitulo(1, 'El cerebro común', L0('c2a') - 0.2, 22.2)
etiqueta('cerebro', 'placa', W('c2a', 'XIAO') - 0.2, W('c2a', 'Del') + 0.3, 'Seeed XIAO ESP32-S3 Sense', '21 × 17,8 mm · la misma en los tres', 140, -150)
etiqueta('cerebro', 'camara', W('c2a', 'cámara') - 0.1, 22.1, 'Cámara OV3660', '3 MP · 2048 × 1536', -140, -170, 'izq')
etiqueta('cerebro', 'microfono', W('c2a', 'micrófono') - 0.1, 22.1, 'Micrófono PDM', 'capta la pregunta', 120, 60)
etiqueta('cerebro', 'antena', W('c2a', 'wifi') - 0.1, 22.1, 'WiFi 2,4 GHz', 'antena externa', -150, -60, 'izq')
etiqueta('cerebro', 'esp32', W('c2a', 'memoria') - 0.1, 22.1, 'PSRAM 8 MB', 'guarda la pregunta si se corta la red', 160, 120)

# --------------------------------------------------------------------------------------------- 2b · flujo de una consulta (HTML 3D)
F_IN, F_OUT = 21.95, 39.7
f = nid('fl')
nodos = [('btn', 'Botón', 'CONSULTA o CAPTURA', W('c2b', 'Aprietas')), ('rec', 'Voz o foto', 'clip entero, en PSRAM', W('c2b', 'graba')),
         ('wifi', 'WiFi', 'WebSocket con TLS', W('c2b', 'wifi')), ('srv', 'Servidor', 'transcripción', W('c2b', 'servidor')),
         ('ia', 'Alertín', 'entiende y decide', W('c2b', 'Alertín'))]
salidas = [('voz', 'En voz', 'por el parlante', W('c2b', 'parlante') - 0.4), ('wa', 'El detalle', 'a tu WhatsApp', W('c2b', 'WhatsApp') - 0.3),
           ('bim', 'Avance propuesto', 'en el modelo BIM · una persona aprueba', W('c2b', 'BIM') - 0.4)]
iconos = {
    'btn': '<circle cx="32" cy="32" r="20" fill="#FFB551"/><circle cx="32" cy="32" r="27" fill="none" stroke="#141210" stroke-width="3"/>',
    'rec': '<rect x="24" y="12" width="16" height="28" rx="8" fill="#141210"/><path d="M16 32a16 16 0 0 0 32 0" fill="none" stroke="#141210" stroke-width="3"/><line x1="32" y1="48" x2="32" y2="54" stroke="#141210" stroke-width="3"/>',
    'wifi': '<path d="M10 26a32 32 0 0 1 44 0M17 34a22 22 0 0 1 30 0M24 42a12 12 0 0 1 16 0" fill="none" stroke="#141210" stroke-width="4" stroke-linecap="round"/><circle cx="32" cy="50" r="4" fill="#FFB551"/>',
    'srv': '<rect x="14" y="12" width="36" height="16" rx="4" fill="none" stroke="#141210" stroke-width="3"/><rect x="14" y="34" width="36" height="16" rx="4" fill="none" stroke="#141210" stroke-width="3"/><circle cx="22" cy="20" r="3" fill="#FFB551"/><circle cx="22" cy="42" r="3" fill="#FFB551"/>',
    'ia': '<circle cx="32" cy="32" r="22" fill="none" stroke="#FFB551" stroke-width="6"/><circle cx="32" cy="32" r="10" fill="#141210"/>',
    'voz': '<path d="M14 26h10l12-10v32L24 38H14z" fill="#141210"/><path d="M42 22a14 14 0 0 1 0 20M47 16a22 22 0 0 1 0 32" fill="none" stroke="#FFB551" stroke-width="3.5" stroke-linecap="round"/>',
    'wa': '<path d="M32 10a21 21 0 0 0-18 32l-3 11 11-3a21 21 0 1 0 10-40z" fill="none" stroke="#141210" stroke-width="3.5"/><path d="M24 28h16M24 36h10" stroke="#FFB551" stroke-width="3.5" stroke-linecap="round"/>',
    'bim': '<path d="M32 8l20 11v24L32 54 12 43V19z" fill="none" stroke="#141210" stroke-width="3.5"/><path d="M12 19l20 11 20-11M32 30v24" fill="none" stroke="#141210" stroke-width="2.5"/><circle cx="44" cy="20" r="6" fill="#FFB551"/>'}
cards = []
for i, (k, t1, t2, tt) in enumerate(nodos):
    x = 90 + i * 356
    cards.append(f'<div class="nodo" id="{f}-{k}" style="left:{x}px; top:330px"><svg viewBox="0 0 64 64" class="ico">{iconos[k]}</svg>'
                 f'<div class="ntit">{t1}</div><div class="nsub">{t2}</div></div>')
for i, (k, t1, t2, tt) in enumerate(salidas):
    y = 600 + i * 0
    x = 90 + i * 600
    cards.append(f'<div class="nodo sal" id="{f}-{k}" style="left:{x}px; top:660px"><svg viewBox="0 0 64 64" class="ico">{iconos[k]}</svg>'
                 f'<div class="ntit">{t1}</div><div class="nsub">{t2}</div></div>')
# líneas: horizontal entre nodos y bajada a las salidas desde Alertín
lineas = []
for i in range(4):
    x1 = 90 + i * 356 + 316; x2 = 90 + (i + 1) * 356
    lineas.append((f'{f}-l{i}', f'M{x1} 430 L{x2} 430', nodos[i + 1][3] - 0.35))
for i, (k, *_r, tt) in enumerate(salidas):
    xs = 90 + 4 * 356 + 158; xt = 90 + i * 600 + 158
    lineas.append((f'{f}-s{i}', f'M{xs} 530 L{xs} 596 L{xt} 596 L{xt} 660', tt - 0.3))
svg_l = ''.join(f'<path id="{i}" d="{d}" class="flin" pathLength="1"/>' for i, d, t in lineas)
html_clips.append(f'''<div id="{f}" class="clip pos" data-start="{F_IN}" data-duration="{F_OUT - F_IN:.3f}" data-track-index="3">
  <div class="escena-html" id="{f}-bg"><div class="grilla"></div><div class="amb"></div></div>
  <div class="plano" id="{f}-pl">
    <div class="ftit" id="{f}-t">Así viaja una consulta</div>
    <svg class="flsvg" width="1920" height="1080">{svg_l}</svg>
    {''.join(cards)}
    <div class="pulso" id="{f}-p"></div>
  </div></div>''')
js.append(f'tl.fromTo("#{f}-bg", {{opacity: 0}}, {{opacity: 1, duration: 0.45, ease: "sine.inOut"}}, {F_IN});')
js.append(f'tl.fromTo("#{f}-bg .grilla", {{x: 0, y: 0}}, {{x: -96, y: -48, duration: {F_OUT - F_IN:.2f}, ease: "none"}}, {F_IN});')
js.append(f'tl.fromTo("#{f}-bg .amb", {{x: -120}}, {{x: 160, duration: {F_OUT - F_IN:.2f}, ease: "sine.inOut"}}, {F_IN});')
js.append(f'tl.fromTo("#{f}-pl", {{rotationX: 24, y: 40, scale: 0.94}}, {{rotationX: 10, y: 0, scale: 1.0, duration: {F_OUT - F_IN:.2f}, ease: "sine.inOut"}}, {F_IN});')
js.append(f'tl.fromTo("#{f}-t", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}}, {F_IN + 0.3});')
for k, *_r, tt in nodos + salidas:
    js.append(f'tl.fromTo("#{f}-{k}", {{opacity: 0, y: 26, scale: 0.92}}, {{opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.2)"}}, {tt - 0.15:.3f});')
for i, d, t in lineas:
    js.append(f'tl.fromTo("#{i}", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.5, ease: "power2.inOut"}}, {t:.3f});')
# pulso que recorre la cadena
px = [(90 + i * 356 + 158, 430, nodos[i][3]) for i in range(5)]
js.append(f'tl.set("#{f}-p", {{x: {px[0][0]}, y: {px[0][1]}, opacity: 1}}, {px[0][2]:.3f});')
for (x, y, t) in px[1:]:
    js.append(f'tl.to("#{f}-p", {{x: {x}, y: {y}, duration: 0.6, ease: "power2.inOut"}}, {t - 0.5:.3f});')
js.append(f'tl.to("#{f}-p", {{opacity: 0, duration: 0.3}}, {salidas[0][3]:.3f});')
js.append(f'tl.to("#{f}-pl", {{opacity: 0, duration: 0.4, ease: "power2.in"}}, {F_OUT - 0.45:.3f});')

# --------------------------------------------------------------------------------------------- 3 · walkie (despiece)
capitulo(2, 'Walkie con cámara', L0('c3a') - 0.2, L1('c3j') + 0.3)
etiqueta('despiece', 'frente', L0('c3a') + 0.2, L1('c3a'), 'Módulo walkie', '72 × 160 × 40 mm · al cinturón', 170, -160)
etiqueta('despiece', 'xiao', L0('c3b') + 0.3, L1('c3b') + 0.1, 'XIAO ESP32-S3 Sense', 'Escucha, ve y se conecta', 160, -170)
etiqueta('despiece', 'lente', L0('c3c') + 0.4, L1('c3c') + 0.1, 'Cámara OV3660 al frente', 'Visor de acrílico reemplazable', 170, -160)
tarjeta(W('c3c', 'Sin') - 0.1, L1('c3c') + 0.1, 1240, 760, 'Si falta', 'el avance queda solo en palabras; con ella, queda una foto.', 560, 'card falta')
etiqueta('despiece', 'consulta', L0('c3d') + 0.4, L1('c3d') + 0.1, 'CONSULTA · botón 22 mm', 'Graba solo mientras lo aprietas', 170, -150)
tarjeta(W('c3d', 'Sin') - 0.1, L1('c3d') + 0.1, 1240, 760, 'Si falta', 'no sabría cuándo escuchar; escuchar siempre no es aceptable.', 560, 'card falta')
etiqueta('despiece', 'captura', L0('c3e') + 0.4, L1('c3e') + 0.1, 'CAPTURA · botón 16 mm arriba', 'Collar de 3 nervios: se siente con guante', -150, -60, 'izq')
tarjeta(W('c3e', 'Sin') - 0.1, L1('c3e') + 0.1, 1240, 760, 'Si falta', 'una pregunta larga podría disparar una foto.', 560, 'card falta')
etiqueta('despiece', 'amp', L0('c3f') + 0.3, L1('c3f') + 0.1, 'Amplificador MAX98357A', 'Audio digital I2S → parlante', 170, -170)
etiqueta('despiece', 'parlante', L0('c3f') + 0.8, L1('c3f') + 0.1, 'Parlante Ø36 mm', 'Que se oiga con 85 dB de obra', -150, 60, 'izq')
etiqueta('despiece', 'nfc', L0('c3g') + 0.3, L1('c3g') + 0.1, 'Lector NFC PN532 · I2C', 'Tu tarjeta abre el turno y fija tu rol', 170, -170)
tarjeta(W('c3g', 'Sin') - 0.1, L1('c3g') + 0.1, 1240, 760, 'Si falta', 'capataz y administrador recibirían las mismas respuestas.', 560, 'card falta')
etiqueta('despiece', 'anillo', L0('c3h') + 0.3, L1('c3h') + 0.1, 'Anillo de luz · 16 LED WS2812', 'Escuchando · pensando · en cola', 170, -150)
etiqueta('despiece', 'powerbank', W('c3i', 'power') - 0.2, L1('c3i') + 0.1, 'Power bank USB-C', 'Recomendado · 5 V para el amplificador', -160, -170, 'izq')
etiqueta('despiece', 'lipo', W('c3i', 'alternativa') - 0.2, L1('c3i') + 0.1, 'o LiPo 103450 interna', 'Variante: la carcasa ya trae su espacio', 160, 60)
etiqueta('despiece', 'radio', L0('c3j') + 1.4, L1('c3j') + 0.2, 'Radio FRS de siempre', '', 120, -120)
etiqueta('despiece', 'solapa', L0('c3j') + 2.2, L1('c3j') + 0.2, 'Micrófono de solapa', 'Kenwood 2 pines', 90, -200)
etiqueta('despiece', 'paso', W('c3j', 'Micrófono') - 0.1, L1('c3j') + 0.2, 'Paso directo, empalmado', 'micrófono · botón de hablar · parlante', -120, 90, 'izq')
tarjeta(W('c3j', 'módulo', L0('c3j') + 6) - 0.1, L1('c3j') + 0.2, 1180, 790, 'El módulo no toca esas líneas',
        'Si se apaga, la radio funciona igual. Por cableado, nunca transmite por el canal.', 640, 'card clave')

# --------------------------------------------------------------------------------------------- 3b · esquemático (HTML)
S_IN, S_OUT = 122.75, 142.55
s = nid('sq')
PY = [350 + i * 72 for i in range(7)]
izq = ['D0', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6']; der = ['5V', 'GND', '3V3', 'D10', 'D9', 'D8', 'D7']
pins = ''.join(f'<div class="pin izq" style="top:{y - 286 - 14}px">{n}</div>' for n, y in zip(izq, PY)) + \
       ''.join(f'<div class="pin der" style="top:{y - 286 - 14}px">{n}</div>' for n, y in zip(der, PY))
comp = lambda cid, x, y, w, h, tit, sub, filas='': f'<div class="comp" id="{s}-{cid}" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px"><div class="ctit">{tit}</div><div class="csub">{sub}</div>{filas}</div>'
pn_f = '<div class="cpins">SDA · SCL · VCC · GND</div>'
mx_f = '<div class="cpins">BCLK · LRC · DIN · VIN · GND</div>'
comps = ''.join([
    comp('c1', 330, PY[0] - 30, 300, 60, 'CONSULTA', 'botón 22 mm'),
    comp('c2', 330, PY[1] - 30, 300, 60, 'CAPTURA', 'botón 16 mm'),
    comp('c3', 330, PY[2] - 30, 300, 60, 'Anillo LED', 'WS2812 · dato'),
    comp('c4', 330, PY[4] - 44, 300, 116, 'Lector NFC PN532', 'modo I2C', pn_f),
    comp('c5', 1290, PY[5] - 50, 330, 150, 'MAX98357A', 'amplificador I2S', mx_f)])
X_L, X_R = 840, 1080
wires = [  # id, d, palabra de entrada
    ('w0', f'M630 {PY[0]} L{X_L} {PY[0]}', W('c3k', 'CONSULTA')),
    ('w1', f'M630 {PY[1]} L{X_L} {PY[1]}', W('c3k', 'CAPTURA')),
    ('g0', f'M480 {PY[0] - 30} L480 262 L1150 262 L1150 {PY[1]} L{X_R} {PY[1]}', W('c3k', 'tierra')),
    ('g1', f'M560 {PY[1] - 30} L560 262', W('c3k', 'tierra') + 0.15),
    ('w2', f'M630 {PY[2]} L{X_L} {PY[2]}', W('c3k', 'anillo')),
    ('w4', f'M630 {PY[4]} L{X_L} {PY[4]}', W('c3k', 'cuatro')),
    ('w5', f'M630 {PY[5]} L{X_L} {PY[5]}', W('c3k', 'cinco')),
    ('v3', f'M{X_R} {PY[2]} L1190 {PY[2]} L1190 900 L250 900 L250 {PY[4] + 40} L330 {PY[4] + 40}', W('c3k', 'tres')),
    ('w8', f'M{X_R} {PY[5]} L1290 {PY[5]}', W('c3k', 'ocho')),
    ('w7', f'M{X_R} {PY[6]} L1250 {PY[6]} L1250 {PY[5] + 30} L1290 {PY[5] + 30}', W('c3k', 'siete')),
    ('w6', f'M{X_L} {PY[6]} L800 {PY[6]} L800 860 L1270 860 L1270 {PY[5] - 20} L1290 {PY[5] - 20}', W('c3k', 'seis')),
    ('v5', f'M{X_R} {PY[0]} L1455 {PY[0]} L1455 {PY[5] - 50}', W('c3k', 'cinco', W('c3k', 'ocho'))),
]
svg_w = ''.join(f'<path id="{s}-{i}" d="{d}" class="wire{" gnd" if i.startswith("g") else " pwr" if i.startswith("v") else ""}" pathLength="1"/>' for i, d, t in wires)
html_clips.append(f'''<div id="{s}" class="clip pos" data-start="{S_IN}" data-duration="{S_OUT - S_IN:.3f}" data-track-index="3">
  <div class="escena-html" id="{s}-bg"><div class="grilla"></div><div class="amb"></div></div>
  <div class="plano" id="{s}-pl">
    <div class="ftit" id="{s}-t">Esquema de conexión · walkie, variante A</div>
    <svg class="flsvg" width="1920" height="1080">{svg_w}</svg>
    <div class="xiao-board" id="{s}-x" style="left:{X_L}px; top:286px; width:{X_R - X_L}px; height:600px">
      <div class="usb"></div><div class="xb-tit"><span>XIAO</span><span>ESP32-S3</span><span>Sense</span></div>{pins}</div>
    {comps}
    <div class="parl" id="{s}-pa" style="left:1660px; top:{PY[5] - 34}px"><svg viewBox="0 0 64 64" width="96" height="96">{iconos['voz']}</svg><div class="csub">parlante 8 Ω</div></div>
    <div class="nota" id="{s}-n">Radio: micrófono, PTT y parlante de la solapa van directo a la radio. El módulo no tiene conexión con esas líneas.</div>
  </div></div>''')
js.append(f'tl.fromTo("#{s}-bg", {{opacity: 0}}, {{opacity: 1, duration: 0.45, ease: "sine.inOut"}}, {S_IN});')
js.append(f'tl.fromTo("#{s}-bg .grilla", {{x: 0, y: 0}}, {{x: -96, y: -48, duration: {S_OUT - S_IN:.2f}, ease: "none"}}, {S_IN});')
js.append(f'tl.fromTo("#{s}-bg .amb", {{x: 140}}, {{x: -140, duration: {S_OUT - S_IN:.2f}, ease: "sine.inOut"}}, {S_IN});')
js.append(f'tl.fromTo("#{s}-pl", {{rotationX: 18, scale: 0.95, y: 30}}, {{rotationX: 6, scale: 1.0, y: 0, duration: {S_OUT - S_IN:.2f}, ease: "sine.inOut"}}, {S_IN});')
js.append(f'tl.fromTo("#{s}-t", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}}, {S_IN + 0.3});')
js.append(f'tl.fromTo("#{s}-x", {{opacity: 0, scale: 0.9}}, {{opacity: 1, scale: 1, duration: 0.7, ease: "back.out(1.2)"}}, {S_IN + 0.5});')
for cid, t in (('c1', W('c3k', 'CONSULTA')), ('c2', W('c3k', 'CAPTURA')), ('c3', W('c3k', 'anillo')), ('c4', W('c3k', 'NFC')), ('c5', W('c3k', 'amplificador')), ('pa', W('c3k', 'amplificador') + 0.3)):
    js.append(f'tl.fromTo("#{s}-{cid}", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}}, {t - 0.35:.3f});')
for i, d, t in wires:
    js.append(f'tl.fromTo("#{s}-{i}", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.6, ease: "power2.inOut"}}, {t - 0.1:.3f});')
js.append(f'tl.fromTo("#{s}-n", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}}, {L1("c3k") - 3.5:.3f});')
js.append(f'tl.to("#{s}-pl", {{opacity: 0, duration: 0.4, ease: "power2.in"}}, {S_OUT - 0.45:.3f});')
capitulo(3, 'Esquema de conexión', S_IN + 0.2, S_OUT - 0.1)

# --------------------------------------------------------------------------------------------- 4 · armado
capitulo(4, 'Armado, en orden', L0('c3l') - 0.2, L1('c3l') + 0.3)
pasos = [('Botones y anillo en el frente', W('c3l', 'botones')), ('XIAO con la cámara en su ventana', W('c3l', 'XIAO')),
         ('Lector NFC detrás de la pared', W('c3l', 'lector')), ('Parlante y amplificador', W('c3l', 'parlante')),
         ('Energía', W('c3l', 'energía')), ('Cable de paso, amarrado', W('c3l', 'cable')), ('4 tornillos M3 y el clip', W('c3l', 'Cuatro'))]
a = nid('ar')
items = ''.join(f'<div class="paso" id="{a}-{i}"><span class="pnum">{i + 1}</span>{esc(t)}</div>' for i, (t, _) in enumerate(pasos))
html_clips.append(f'<div id="{a}" class="clip pos" data-start="{L0("c3l") - 0.1:.3f}" data-duration="{L1("c3l") - L0("c3l") + 0.6:.3f}" data-track-index="6"><div class="pasos" id="{a}-l">{items}</div></div>')
for i, (t, tt) in enumerate(pasos):
    js.append(f'tl.fromTo("#{a}-{i}", {{opacity: 0, x: -20}}, {{opacity: 1, x: 0, duration: 0.45, ease: "expo.out"}}, {tt - 0.2:.3f});')
    js.append(f'tl.to("#{a}-{i}", {{backgroundColor: "rgba(255,181,81,0.28)", duration: 0.3}}, {tt - 0.1:.3f});')
    js.append(f'tl.to("#{a}-{i}", {{backgroundColor: "rgba(255,255,255,0.86)", duration: 0.4}}, {(pasos[i + 1][1] if i + 1 < len(pasos) else L1("c3l")) - 0.1:.3f});')
js.append(f'tl.to("#{a}-l", {{opacity: 0, duration: 0.3}}, {L1("c3l") + 0.15:.3f});')

# --------------------------------------------------------------------------------------------- 5 · cámara de obra
capitulo(5, 'Cámara de obra', L0('c4a') - 0.2, L1('c4b') + 0.3)
etiqueta('camara', 'camara', L0('c4a') + 0.2, W('c4b', 'Se') - 0.2, 'Misma XIAO, otra caja', '42 × 52 × 30 mm · botón 12 mm', 150, -170)
etiqueta('camara', 'tuerca', W('c4b', 'tuerca') - 0.1, W('c4b', 'dos') - 0.1, 'Tuerca 1/4"-20 cautiva', 'Trípode, monopié o pinza', 150, -40)
etiqueta('camara', 'imanes', W('c4b', 'dos') - 0.1, W('c4b', 'un', W('c4b', 'viga')) - 0.1, '2 imanes Ø10 × 3 mm', 'Andamio o viga', 160, -140)
etiqueta('camara', 'casco', W('c4b', 'un', W('c4b', 'viga')) - 0.1, W('c4b', 'o', W('c4b', 'casco')) - 0.1, 'Clip al ala del casco', 'Con repisa para que no se deslice', 160, -170)
etiqueta('camara', 'maqueta', W('c4b', 'o', W('c4b', 'casco')) - 0.1, L1('c4b') + 0.2, 'Base a 35°', 'Sobre la maqueta del hack', 160, -170)
tarjeta(W('c4b', 'Saca') - 0.1, L1('c4b') + 0.2, 1240, 780, 'Foto cada pocos minutos', 'queda en el modelo, junto al avance del walkie.', 560)

# --------------------------------------------------------------------------------------------- 6 · lentes
capitulo(6, 'Lentes', L0('c5a') - 0.2, L1('c5a') + 0.3)
etiqueta('lentes', 'capsula', L0('c5a') + 0.6, W('c5a', 'tapa') - 0.1, 'Cápsula sobre la patilla', '56 × 26 × 20 mm', 150, -170)
etiqueta('lentes', 'camara', W('c5a', 'cámara') - 0.1, W('c5a', 'tapa') + 1.0, 'Cámara junto a la bisagra', 'Mira lo mismo que tú', -150, -150, 'izq')
for k, lado, dx in (('p4', 'izq', -110), ('p5', 'der', 110), ('p6', 'der', 110)):
    etiqueta('lentes', k, W('c5a', 'tres') + (0.0 if k == 'p4' else 0.25 if k == 'p5' else 0.5), W('c5a', 'Cerca') - 0.2, f'Tapa clip · {k[1]} mm', '', dx, -120 if k != 'p5' else 80, lado)
tarjeta(W('c5a', 'Cerca') - 0.1, L1('c5a') + 0.2, 1240, 760, '≈ 28 g · manos libres', 'el maestro enseña mientras trabaja.', 560)

# --------------------------------------------------------------------------------------------- 7 · impresión
capitulo(7, 'Impresión y pruebas', L0('c6a') - 0.2, L1('c6b') + 0.3)
tarjeta(L0('c6a') + 0.3, L1('c6a') + 0.1, 1260, 170, 'Primero: probeta de encaje',
        '1,3 h en una impresora común · ≈ 35 min en una rápida', 560)
chk = nid('ck')
lista = ['Placa XIAO', 'Botones 22 / 16 / 12 mm', 'Tuerca 1/4"-20', 'Imán Ø10 × 3', 'Insertos M3']
items = ''.join(f'<div class="chk" id="{chk}-{i}"><span class="tick"></span>{esc(t)}</div>' for i, t in enumerate(lista))
html_clips.append(f'<div id="{chk}" class="clip pos" data-start="{W("c6a", "Con") - 0.2:.3f}" data-duration="{L1("c6a") - W("c6a", "Con") + 0.3:.3f}" data-track-index="6"><div class="chks" id="{chk}-l">{items}</div></div>')
for i, pal in enumerate(('placa', 'botones', 'tuerca', 'imán', 'insertos')):
    js.append(f'tl.fromTo("#{chk}-{i}", {{opacity: 0, x: 20}}, {{opacity: 1, x: 0, duration: 0.4, ease: "expo.out"}}, {W("c6a", pal) - 0.15:.3f});')
js.append(f'tl.to("#{chk}-l", {{opacity: 0, duration: 0.3}}, {L1("c6a") - 0.2:.3f});')
tarjeta(L0('c6b') + 0.2, (W('c6b', 'kit') - 0.3) - 0.1, 1260, 170, 'Después: frente del walkie', 'La pieza más larga · 4,5 h · cara a la vista sobre la cama', 560)
tarjeta((W('c6b', 'kit') - 0.3) - 0.1, W('c6b', 'antes') - 0.1, 1260, 170, '15 piezas · ≈ 20 h', 'Sin repuestos y sin soportes · en una impresora rápida, menos de la mitad', 560)
pr = nid('pr')
html_clips.append(f'''<div id="{pr}" class="clip pos" data-start="{W('c6b', 'antes') - 0.2:.3f}" data-duration="{L1('c6b') - W('c6b', 'antes') + 0.6:.3f}" data-track-index="6">
  <div class="pruebas" id="{pr}-c"><div class="ptit">Antes de la demo</div>
  <div class="prueba" id="{pr}-1"><span class="tick"></span><div><b>Módulo apagado</b> → la radio funciona igual</div></div>
  <div class="prueba" id="{pr}-2"><span class="tick"></span><div><b>CONSULTA × 20</b> → 0 transmisiones en una segunda radio</div></div></div></div>''')
js.append(f'tl.fromTo("#{pr}-c", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.55, ease: "expo.out"}}, {W("c6b", "antes"):.3f});')
js.append(f'tl.fromTo("#{pr}-1", {{opacity: 0, x: 20}}, {{opacity: 1, x: 0, duration: 0.45, ease: "expo.out"}}, {W("c6b", "apagado") - 0.3:.3f});')
js.append(f'tl.fromTo("#{pr}-2", {{opacity: 0, x: 20}}, {{opacity: 1, x: 0, duration: 0.45, ease: "expo.out"}}, {W("c6b", "veinte", W("c6b", "antes")) - 0.2:.3f});')
js.append(f'tl.to("#{pr}-c", {{opacity: 0, duration: 0.35}}, {L1("c6b") + 0.2:.3f});')

# --------------------------------------------------------------------------------------------- 8 · cierre y firma
c = nid('ci')
html_clips.append(f'''<div id="{c}" class="clip pos" data-start="{L0('c7a') - 0.1:.3f}" data-duration="{TOTAL - L0('c7a') + 0.1:.3f}" data-track-index="6">
  <div class="cierre" id="{c}-t"><div id="{c}-1">Una placa.</div><div id="{c}-2">Tres formas de llevarla.</div>
  <div class="regla" id="{c}-3">La radio sigue siendo la radio.</div></div>
  <div class="firma" id="{c}-f"><div class="velo" id="{c}-v"></div><div class="fin"><div class="anillo-luz" id="{c}-r"></div>
  <div class="ftxt" id="{c}-x"><div class="fnom">Alertín</div><div class="fsub">Hack CChC 2026</div></div></div></div></div>''')
js.append(f'tl.fromTo("#{c}-1", {{opacity: 0, y: 24}}, {{opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}}, {L0("c7a"):.3f});')
js.append(f'tl.fromTo("#{c}-2", {{opacity: 0, y: 24}}, {{opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}}, {W("c7a", "Tres") - 0.1:.3f});')
js.append(f'tl.fromTo("#{c}-3", {{opacity: 0, y: 24}}, {{opacity: 1, y: 0, duration: 0.6, ease: "expo.out"}}, {W("c7a", "la", W("c7a", "negocia")) - 0.1:.3f});')
FIRMA = L1('c7a') + 0.25
js.append(f'tl.to("#{c}-t", {{opacity: 0, duration: 0.4, ease: "power2.in"}}, {FIRMA - 0.1:.3f});')
js.append(f'tl.fromTo("#{c}-v", {{opacity: 0}}, {{opacity: 1, duration: 0.6, ease: "sine.inOut"}}, {FIRMA:.3f});')
js.append(f'tl.fromTo("#{c}-r", {{scale: 0.6, opacity: 0, rotation: -40}}, {{scale: 1, opacity: 1, rotation: 0, duration: 0.9, ease: "expo.out"}}, {FIRMA + 0.3:.3f});')
js.append(f'tl.fromTo("#{c}-x", {{opacity: 0, x: -20}}, {{opacity: 1, x: 0, duration: 0.7, ease: "expo.out"}}, {FIRMA + 0.6:.3f});')
js.append(f'tl.to("#{c}-r", {{rotation: 120, duration: {TOTAL - FIRMA - 0.3:.2f}, ease: "sine.inOut"}}, {FIRMA + 1.2:.3f});')
js.append(f'tl.fromTo("#{c}-f .fin", {{scale: 1.0}}, {{scale: 1.05, duration: {TOTAL - FIRMA:.2f}, ease: "sine.inOut"}}, {FIRMA:.3f});')

# --------------------------------------------------------------------------------------------- subtítulos (variable)
frases = []
for l in T['lineas']:
    cur = []
    for p in l['palabras']:
        cur.append(p)
        txt = ' '.join(x['w'] for x in cur)
        if len(txt) > 44 or p['w'][-1] in '.:;?' or (p['w'][-1] == ',' and len(txt) > 26):
            frases.append(cur); cur = []
    if cur: frases.append(cur)
subs = []
for i, fr in enumerate(frases):
    t1 = fr[0]['s']; t2 = (frases[i + 1][0]['s'] if i + 1 < len(frases) else fr[-1]['e'] + 0.6)
    t2 = min(t2, fr[-1]['e'] + 0.9)
    subs.append((round(t1, 3), round(max(t2, t1 + 0.6), 3), ' '.join(x['w'] for x in fr)))
sub_html = ''.join(f'<div class="clip sub" id="sb{i}" data-start="{a1}" data-duration="{a2 - a1:.3f}" data-track-index="9"><span>{esc(t)}</span></div>' for i, (a1, a2, t) in enumerate(subs))
srt = []
def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s_ = x % 60
    return f'{h:02d}:{m:02d}:{int(s_):02d},{int(round((s_ - int(s_)) * 1000)):03d}'
for i, (a1, a2, t) in enumerate(subs):
    srt.append(f'{i + 1}\n{ts(a1)} --> {ts(a2)}\n{t}\n')
(RAIZ / 'subtitulos.srt').write_text('\n'.join(srt), encoding='utf-8')

# --------------------------------------------------------------------------------------------- documento
CSS = open(AQUI / 'estilo.css').read()
doc = f'''<!doctype html>
<html lang="es" data-composition-variables='[{{"id":"subtitulos","type":"boolean","label":"Subtítulos quemados","default":false}}]'>
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<!-- Alertín · cómo está hecho el hardware · Hack CChC 2026 · armado por armar.py (no editar a mano) -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family: 'Montserrat'; font-style: normal; font-weight: 100 900; font-display: block; src: url('assets/fonts/montserrat-latin-wght-normal.woff2') format('woff2-variations'); }}
@font-face {{ font-family: 'Montserrat'; font-style: normal; font-weight: 100 900; font-display: block; src: url('assets/fonts/montserrat-latin-ext-wght-normal.woff2') format('woff2-variations'); unicode-range: U+0100-02BA, U+1E00-1EFF, U+2C60-2C7F, U+A720-A7FF; }}
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="alertin-hardware" data-start="0" data-width="1920" data-height="1080" data-duration="{TOTAL:.3f}">
  <div id="fondo"></div>
  {chr(10).join(html_clips)}
  <div id="subs">{sub_html}</div>
  <div id="grano"></div>
  <audio id="banda" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="0" data-volume="1" src="assets/audio/banda.wav"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
function trk(sel, keys) {{
  // keys: [[t, x, y], …] a 30 fps: posición del ancla proyectada desde Blender
  for (const [t, x, y] of keys) tl.set(sel, {{ x: x, y: y }}, t);
}}
{chr(10).join(js)}
const vars = (window.__hyperframes && window.__hyperframes.getVariables) ? window.__hyperframes.getVariables() : {{}};
document.getElementById('subs').style.display = vars.subtitulos ? 'block' : 'none';
window.__timelines["alertin-hardware"] = tl;
</script>
</body>
</html>
'''
(AQUI / 'index.html').write_text(doc, encoding='utf-8')
print('ok', len(html_clips), 'clips ·', len(js), 'líneas js ·', len(subs), 'subtítulos · total', TOTAL)
