#!/usr/bin/env python3
"""BIMY UI kit · generador de las pantallas de referencia (HTML estático) y de la v2 de wireframes.

Una sola fuente: tokens, componentes y contenido viven aquí y en ../assets/bimy.css.
Salidas:
  ui-kit/tokens.json · ui-kit/assets/tokens.css · ui-kit/pantallas/*.html · ui-kit/index.html
  ui-kit/componentes.html · bimy/wireframes/v2/index.html
Uso: python3 ui-kit/src/build.py
Todos los datos son ficticios (obra, personas, montos, GUID). No es código de producto.
"""
import json, os, html

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIMY = os.path.dirname(KIT)
V2 = os.path.join(BIMY, "wireframes", "v2")
FECHA = "28-nov-2026"

# ------------------------------------------------------------------ tokens
TOKENS = {
  "meta": {"marca": "Metabuild BIM", "fuente": "design-systems/bim/tokens.json (manual BIM 23-sep-2026; Montserrat 100 % por decisión de Rodrigo 4-oct-2026)", "fecha": FECHA, "tema": "oscuro (único en el hack; el claro queda pendiente de Sol)"},
  "color": {
    "bg": "#000000", "surface": "#191C1E", "surface-2": "#232729", "surface-3": "#2E3236",
    "line": "rgba(255,255,255,0.10)", "line-strong": "rgba(255,255,255,0.18)",
    "fg": "#FFFFFF", "fg-muted": "rgba(255,255,255,0.72)", "fg-faint": "rgba(255,255,255,0.56)",
    "ambar": "#FFB551", "naranja": "#FE9A48", "arena": "#FFD99E", "naranja-fuerte": "#FF7A34",
    "ok": "#7CFCCB", "conflicto": "#FF5A4E",
    "estado-pendiente": "#232729", "estado-moldaje": "#FFD99E", "estado-fierro": "#FFB551", "estado-hormigon": "#FE9A48"
  },
  "contraste_medido": {
    "#FFFFFF sobre #000000": "21,0:1", "#FFB551 sobre #000000": "11,98:1", "#000000 sobre #FE9A48": "9,93:1",
    "#FFB551 sobre #191C1E": "9,77:1", "#FFFFFF sobre #FE9A48": "2,11:1 NO PASA: sobre naranja el texto va negro"
  },
  "font": {"family": "\"Montserrat\", system-ui, sans-serif", "numeros": "tabular-nums", "monoespaciado": "prohibido (también en GUID y códigos)"},
  "text": {"xs": "12px", "sm": "14px", "md": "15px", "lg": "18px", "xl": "22px", "2xl": "28px", "3xl": "52px"},
  "weight": {"regular": 500, "semibold": 600, "bold": 700, "wordmark": 800},
  "space": {"1": "4px", "2": "8px", "3": "12px", "4": "16px", "5": "20px", "6": "24px", "8": "32px", "10": "40px", "12": "48px", "16": "64px"},
  "radius": {"sm": "8px", "md": "10px", "lg": "14px", "xl": "20px", "pill": "999px"},
  "shadow": {"dialog": "0 24px 64px rgba(0,0,0,0.6)", "focus": "0 0 0 2px #FFB551"},
  "motion": {"default": "150ms ease"},
  "layout": {"sidebar": "248px", "breakpoint-tablet": "1100px", "breakpoint-movil": "760px", "toque-minimo": "44px"}
}

def write_tokens():
    with open(os.path.join(KIT, "tokens.json"), "w") as f:
        json.dump(TOKENS, f, ensure_ascii=False, indent=2)
    lines = ["/* BIMY UI kit · tokens (generado por src/build.py desde tokens.json). Marca Metabuild BIM. */", ":root{"]
    for k, v in TOKENS["color"].items(): lines.append(f"  --bimy-{k}:{v};")
    lines.append(f"  --bimy-font:{TOKENS['font']['family']};")
    for k, v in TOKENS["text"].items(): lines.append(f"  --bimy-text-{k}:{v};")
    for k, v in TOKENS["space"].items(): lines.append(f"  --bimy-space-{k}:{v};")
    for k, v in TOKENS["radius"].items(): lines.append(f"  --bimy-radius-{k}:{v};")
    lines.append(f"  --bimy-shadow-dialog:{TOKENS['shadow']['dialog']};")
    lines.append(f"  --bimy-motion:{TOKENS['motion']['default']};")
    lines.append("}")
    css = "\n".join(lines) + "\n"
    with open(os.path.join(KIT, "assets", "tokens.css"), "w") as f: f.write(css)
    with open(os.path.join(KIT, "tokens.css"), "w") as f: f.write(css)
    return css

# ------------------------------------------------------------------ datos ficticios
OBRA = "Edificio Las Acacias"
OBRA_SUB = "Obra de ejemplo · 12 pisos"
JT = ("AS", "Andrés Soto", "Jefe de terreno")
ADM = ("PD", "Paula Díaz", "Administradora de obra")
OT = ("TV", "Tomás Vera", "Oficina técnica")
PREV = ("CR", "Carla Reyes", "Prevención")
GUID_B = "2N1qr7Kp5Ae8vXm$0HbT3c"

EJES = [("A", "hormigon"), ("B", "fierro"), ("C", "duda"), ("D", "moldaje"), ("E", "pendiente")]
ST_LABEL = {"pendiente": "Sin moldaje", "moldaje": "Moldaje", "fierro": "Fierro", "hormigon": "Hormigón", "duda": "En duda"}

# ------------------------------------------------------------------ SVG
ICONS = {
 "radio": '<rect x="7" y="7" width="10" height="15" rx="2"/><path d="M9 7V2M10 11h4M10 14h4M10 17h4"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
 "cam": '<rect x="3" y="7" width="13" height="10" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
 "robot": '<rect x="5" y="8" width="14" height="8" rx="2"/><circle cx="8" cy="19" r="1.6"/><circle cx="16" cy="19" r="1.6"/><path d="M12 8V4"/><circle cx="12" cy="3" r="1"/><path d="M9 12h.01M15 12h.01"/>',
 "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 "sensor": '<path d="M2 12h4l2-6 4 12 2-6h8"/>',
 "crane": '<path d="M5 21V4M5 5h15M5 5l4 4M18 5v6"/><path d="M16 13h4v3h-4z"/><path d="M3 21h5"/>',
 "box": '<path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "call": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "chev": '<path d="M9 5l7 7-7 7"/>',
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M14 6l4 4"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "obra": '<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6"/>',
 "check": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8 12l3 3 5-6"/>',
 "gear": '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
 "down": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
 "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
 "pause": '<path d="M9 5v14M15 5v14"/>',
}
def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

DEFS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<pattern id="p-fierro" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#191C1E"/><line x1="0" y1="0" x2="0" y2="7" stroke="#FFB551" stroke-width="2"/></pattern>
<pattern id="p-moldaje" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#2a2620"/><path d="M0 0H14M0 0V14" stroke="#FFD99E" stroke-opacity=".45"/></pattern>
<filter id="f-blur"><feGaussianBlur stdDeviation="5"/></filter>
<g id="ph-grua"><rect width="160" height="120" fill="#0b0c0d"/>
 <rect x="14" y="22" width="26" height="80" fill="#FE9A48" opacity=".85"/><rect x="40" y="22" width="26" height="80" fill="url(#p-fierro)"/><rect x="66" y="22" width="26" height="80" fill="url(#p-moldaje)"/><rect x="92" y="22" width="26" height="80" fill="url(#p-moldaje)"/><rect x="118" y="22" width="26" height="80" fill="#232729"/>
 <rect x="14" y="22" width="130" height="80" fill="none" stroke="#3a3e42"/><circle cx="150" cy="12" r="4" fill="none" stroke="#FFB551"/></g>
<g id="ph-bicho"><rect width="160" height="120" fill="#0b0c0d"/><path d="M0 120L60 54h40l60 66z" fill="#1d1f21"/>
 <g stroke="#FFB551" stroke-width="1.3" opacity=".9"><path d="M10 120L64 54M40 120L72 54M80 120V54M120 120L88 54M150 120L96 54"/><path d="M22 106h116M34 92h92M45 80h70M53 70h54M58 62h44"/></g></g>
<g id="ph-tel"><rect width="160" height="120" fill="#0b0c0d"/><g transform="rotate(-8 80 60)" stroke="#FFB551" stroke-width="2" opacity=".85"><path d="M10 20h150M10 45h150M10 70h150M10 95h150M30 0v130M60 0v130M90 0v130M120 0v130"/></g>
 <g fill="#FFD99E"><circle cx="31" cy="44" r="2.5"/><circle cx="61" cy="41" r="2.5"/><circle cx="92" cy="66" r="2.5"/><circle cx="121" cy="63" r="2.5"/></g></g>
<g id="ph-zona"><rect width="160" height="120" fill="#0b0c0d"/><rect x="10" y="10" width="140" height="100" fill="url(#p-moldaje)" opacity=".6"/>
 <circle cx="96" cy="58" r="34" fill="rgba(255,122,52,.10)" stroke="#FF7A34" stroke-dasharray="4 3"/><rect x="92" y="50" width="8" height="10" fill="#FFB551"/><path d="M96 10v40" stroke="#FFB551"/>
 <ellipse cx="104" cy="70" rx="9" ry="12" fill="#8a8f94" filter="url(#f-blur)"/></g>
<g id="ph-plano"><rect width="160" height="120" fill="#f4efe6"/><g stroke="#222" fill="none" stroke-width="1.2"><rect x="50" y="20" width="60" height="80"/><path d="M50 32h60M50 88h60"/></g>
 <g fill="#222"><circle cx="58" cy="92" r="3"/><circle cx="72" cy="92" r="3"/><circle cx="88" cy="92" r="3"/><circle cx="102" cy="92" r="3"/><circle cx="58" cy="28" r="2.4"/><circle cx="102" cy="28" r="2.4"/></g>
 <text x="80" y="114" font-size="8" text-anchor="middle" font-family="Montserrat" fill="#222" font-weight="700">V-B8 · EJEMPLO</text></g>
<g id="bodega"><rect width="320" height="200" fill="#0b0c0d"/><rect x="20" y="14" width="280" height="176" fill="#16181a" stroke="#2a2d30"/>
 <rect x="20" y="70" width="280" height="4" fill="#3a3e42"/><rect x="20" y="126" width="280" height="4" fill="#3a3e42"/><rect x="20" y="182" width="280" height="4" fill="#3a3e42"/>
 <text x="40" y="66" fill="#8a8f94" font-size="7" font-family="Montserrat" font-weight="600">B1 · CEMENTO</text><text x="40" y="122" fill="#8a8f94" font-size="7" font-family="Montserrat" font-weight="600">B2 · ADITIVO</text><text x="40" y="178" fill="#8a8f94" font-size="7" font-family="Montserrat" font-weight="600">B3 · CERÁMICA</text>
 <g fill="#5a5f64"><rect x="110" y="48" width="28" height="20" rx="4"/><rect x="144" y="48" width="28" height="20" rx="4"/><rect x="178" y="48" width="28" height="20" rx="4"/><rect x="212" y="48" width="28" height="20" rx="4"/></g>
 <g fill="none" stroke="#FFB551" stroke-width="1.5"><rect x="108" y="46" width="32" height="24"/><rect x="142" y="46" width="32" height="24"/><rect x="176" y="46" width="32" height="24"/><rect x="210" y="46" width="32" height="24"/></g>
 <rect x="246" y="46" width="32" height="24" fill="none" stroke="#FF7A34" stroke-width="1.5" stroke-dasharray="4 3"/>
 <g fill="#4d5156"><rect x="110" y="100" width="20" height="26" rx="3"/><rect x="136" y="100" width="20" height="26" rx="3"/><rect x="162" y="100" width="20" height="26" rx="3"/><rect x="188" y="100" width="20" height="26" rx="3"/><rect x="214" y="100" width="20" height="26" rx="3"/><rect x="240" y="100" width="20" height="26" rx="3"/></g>
 <g fill="#686d72"><rect x="110" y="160" width="30" height="22"/><rect x="146" y="160" width="30" height="22"/><rect x="182" y="160" width="30" height="22"/><rect x="218" y="160" width="30" height="22"/><rect x="254" y="160" width="30" height="22"/></g>
 <rect x="246" y="30" width="54" height="13" rx="3" fill="#FF7A34"/><text x="273" y="39.5" fill="#000" font-size="7.5" font-family="Montserrat" font-weight="700" text-anchor="middle">4 de 5</text></g>
</defs></svg>"""

def ph(sym, label="", tag="", wide=False, blur=False, vb="0 0 160 120"):
    cls = "ph ph-wide" if wide else "ph"
    return (f'<div class="{cls}"><svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice"><use href="#{sym}"/></svg>'
            + ('<span class="blur-edge"></span>' if blur else '')
            + (f'<span class="lbl">{label}</span>' if label else '') + (f'<span class="tag">{tag}</span>' if tag else '') + '</div>')

def losa_svg(highlight=None):
    fills = {"hormigon": '#FE9A48" opacity=".9', "fierro": "url(#p-fierro)", "moldaje": "url(#p-moldaje)", "pendiente": "#232729", "duda": "url(#p-moldaje)"}
    out = ['<svg viewBox="0 0 520 262" role="img" aria-label="Planta de la losa piso 8 por eje: A hormigón, B fierro, C en duda, D moldaje, E sin moldaje">']
    for i, (eje, st) in enumerate(EJES):
        x = 10 + i * 100
        out.append(f'<rect x="{x}" y="52" width="100" height="180" fill="{fills[st]}"/>')
        if st == "duda":
            out.append(f'<rect x="{x+3}" y="55" width="94" height="174" fill="none" stroke="#FF7A34" stroke-width="2" stroke-dasharray="6 4"/>')
            out.append(f'<circle cx="{x+50}" cy="142" r="15" fill="#000" stroke="#FF7A34" stroke-width="1.5"/><text x="{x+50}" y="148" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="16" fill="#FF7A34">?</text>')
        if highlight == eje:
            out.append(f'<rect x="{x+1.5}" y="53.5" width="97" height="177" fill="none" stroke="#FFFFFF" stroke-width="3"/>')
    for j, y in enumerate([52, 112, 172, 232]):
        out.append(f'<line x1="6" y1="{y}" x2="514" y2="{y}" stroke="#555a5f" stroke-dasharray="2 4"/>')
        out.append(f'<text x="0" y="{y+4}" font-family="Montserrat" font-size="11" font-weight="600" fill="#8a8f94">{j+1}</text>')
    for i, (eje, st) in enumerate(EJES):
        cx = 60 + i * 100
        out.append(f'<line x1="{cx}" y1="38" x2="{cx}" y2="240" stroke="#8a8f94" stroke-dasharray="6 3 1 3"/>')
        stroke = "#FFB551" if highlight == eje else "#8a8f94"
        out.append(f'<circle cx="{cx}" cy="20" r="15" fill="#000" stroke="{stroke}" stroke-width="1.5"/><text x="{cx}" y="25" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="13" fill="#fff">{eje}</text>')
    out.append('<text x="514" y="256" text-anchor="end" font-family="Montserrat" font-size="10" font-weight="600" fill="#8a8f94">Planta piso 8 · ejes de ejemplo</text></svg>')
    return "".join(out)

def legend():
    return '<div class="legend">' + "".join(f'<span class="st st-{k}">{v}</span>' for k, v in [("pendiente","Sin moldaje"),("moldaje","Moldaje"),("fierro","Fierro"),("hormigon","Hormigón"),("duda","En duda")]) + '</div>'

def wave(n=14):
    import math
    hs = [4 + int(9 * abs(math.sin(i * 1.7))) for i in range(n)]
    return '<span class="wave">' + "".join(f'<i style="height:{h}px"></i>' for h in hs) + '</span>'

# ------------------------------------------------------------------ helpers
F = '<span class="ficticio">Datos ficticios</span>'
def chip(text, kind="ok"): return f'<span class="chip chip-{kind}"><i></i>{text}</span>'
def card(title, body, right="", cls=""):
    return f'<section class="card {cls}"><div class="card-head"><h2 class="h3">{title}</h2>{right}</div>{body}</section>'

NAV = [
 ("obra", "Obra en vivo", "03-obra-en-vivo.html", None),
 ("conv", "Conversaciones", "05-conversaciones.html", None),
 ("aprob", "Aprobaciones", "09-aprobaciones.html", "2"),
 ("alertas", "Alertas", "11-alertas.html", "3"),
 ("disp", "Dispositivos", "07-dispositivos.html", None),
 ("radio", "Estación de radio", "06-estacion-radio.html", None),
 ("integ", "Integraciones", "08-integraciones.html", None),
 ("bitacora", "Bitácora", "10-bitacora.html", None),
 ("config", "Configuración", "12-configuracion.html", None),
]

class Ctx:
    def __init__(self, asset, hrefs=None):
        self.asset = asset; self.hrefs = hrefs or {}
    def href(self, key, default):
        return self.hrefs.get(key, default)

def shell(ctx, active, title, body, crumb="", paused=False, offline=False):
    nav = "".join(
        f'<a href="{ctx.href(k, f)}" class="{"on" if k == active else ""}"{" aria-current=page" if k == active else ""}>{n}{f"<span class=badge>{b}</span>" if b else ""}</a>'
        for k, n, f, b in NAV)
    pressed = "true" if paused else "false"
    ptxt = "Reanudar BIMY" if paused else "Pausar BIMY"
    status = "BIMY en pausa · solo observa" if paused else "BIMY activo"
    return f'''<div class="app{' is-paused' if paused else ''}">
<aside class="side">
  <img class="logo" src="{ctx.asset}bim-horizontal-negativo.svg" alt="Metabuild BIM">
  <a class="obra-sw" href="{ctx.href('rol','02-obra-y-rol.html')}"><b>{OBRA}</b><small>{OBRA_SUB} · cambiar</small></a>
  <nav class="nav" aria-label="Secciones">{nav}</nav>
  <div class="bottom">
    <div class="sup"><div class="av">{JT[0]}</div><div class="who">{JT[1]}<small>{JT[2]} · dueño de BIMY aquí</small></div></div>
    <button class="pause" aria-pressed="{pressed}" data-pause>{ptxt}</button>
  </div>
</aside>
<div class="main">
  <div class="top"><div>{f'<span class="crumb">{crumb}</span>' if crumb else ''}<h1 class="h2">{title}</h1></div><span class="status-bimy" data-status>{status}</span></div>
  {'<div class="banner banner-offline">Sin conexión. Lo que ves es de las 10:58. BIMY no puede responder por radio ni WhatsApp hasta que vuelva internet en la estación base.</div>' if offline else ''}
  <div class="banner banner-pause">BIMY en pausa: solo observa. No propone, no avisa y no actúa hasta que el jefe de terreno lo reanude. Queda en la bitácora.</div>
  <div class="content">{body}</div>
</div></div>'''

# ------------------------------------------------------------------ pantallas
def s_entrada(ctx):
    return f'''<div class="auth"><div class="auth-card">
  <img src="{ctx.asset}bim-horizontal-negativo.svg" alt="Metabuild BIM" style="height:30px;width:auto">
  <img class="fig" src="{ctx.asset}bimy.png" alt="BIMY, personaje de Metabuild BIM">
  <div><h1 class="h1">Hola, soy BIMY.</h1><p class="muted" style="margin-top:6px">Vivo en tu obra: en la radio y en WhatsApp. Esta pantalla es para ver la obra, decidir qué puedo hacer y aprobar lo que propongo.</p></div>
  <a class="btn-google" href="{ctx.href('rol','02-obra-y-rol.html')}" style="text-decoration:none"><span class="g">G</span>Continuar con Google</a>
  <p class="note">Gmail o Google Workspace. Usamos tu nombre y tu correo; nada más. Sin contraseñas. Quien trabaja en terreno no entra aquí: habla con BIMY por radio o WhatsApp.</p>
</div></div>'''

def s_rol(ctx):
    obras = [("Edificio Las Acacias", "Obra de ejemplo · 12 pisos · te invitó Tomás Vera", True), ("Bodega Industrial Norte", "Obra de ejemplo · nave de acero", False)]
    roles = [("Jefe de terreno", "Dueño de BIMY en la obra. Aprueba, corrige y pausa.", True), ("Administrador/a de obra", "Aprueba estados de pago y compras.", False),
             ("Oficina técnica", "Configura modelo, programa, dispositivos e integraciones.", False), ("Prevención", "Confirma o descarta alertas de zona.", False),
             ("Mandante · ITO", "Solo lectura y revisión del estado de pago con evidencia.", False)]
    ob = "".join(f'<button class="radio-opt{" sel" if s else ""}" role="radio" aria-checked="{str(s).lower()}"><span class="rd"></span><div><b>{n}</b><span>{d}</span></div></button>' for n, d, s in obras)
    ro = "".join(f'<button class="radio-opt{" sel" if s else ""}" role="radio" aria-checked="{str(s).lower()}"><span class="rd"></span><div><b>{n}</b><span>{d}</span></div></button>' for n, d, s in roles)
    return f'''<div class="auth"><div class="auth-steps">
  <section class="card stack"><span class="k accent">Paso 2 de 3</span><h1 class="h2">¿Cuál es tu obra?</h1><p class="muted sm">Te invitaron a estas obras.</p>
    <div class="stack" style="gap:10px" role="radiogroup" data-radios>{ob}</div>{F}</section>
  <section class="card stack"><span class="k accent">Paso 3 de 3</span><h1 class="h2">¿Cuál es tu rol?</h1><p class="muted sm">Lo confirma la oficina técnica. Define lo que ves y lo que puedes aprobar.</p>
    <div class="stack" style="gap:10px" role="radiogroup" data-radios>{ro}</div>
    <p class="note">Jefe de obra y capataces (también de subcontratos) usan radio y WhatsApp desde terreno; no necesitan entrar aquí.</p>
    <a class="btn btn-primary btn-full" href="{ctx.href('obra','03-obra-en-vivo.html')}">Entrar a la obra</a></section>
</div></div>'''

def conciliacion(ctx):
    rows = [("A","Hormigón","Hormigón","—","hormigon","Hormigón · 2 de 2"),("B","Fierro","Fierro","Fierro","fierro","Fierro · 3 de 3"),
            ("C","Moldaje","—","Fierro","duda","En duda · preguntó «¿piso y eje?»"),("D","Moldaje","Moldaje","—","moldaje","Moldaje · 2 de 2"),("E","Sin moldaje","—","—","pendiente","Sin moldaje · 1 de 1")]
    tr = "".join(f'<tr><td><a href="{ctx.href("elem","04-elemento.html")}" style="text-decoration:none;font-weight:700">Eje {e}</a></td><td>{g}</td><td>{b}</td><td>{t}</td><td><span class="st st-{s}">{r}</span><small class="mob-only xs faint" style="margin-top:4px">Grúa: {g} · Bicho: {b} · Teléfono: {t}</small></td></tr>' for e, g, b, t, s, r in rows)
    return f'<div class="tbl-wrap"><table class="tbl concil"><thead><tr><th>Eje</th><th>Cámara grúa</th><th>Bicho</th><th>Teléfono</th><th>BIMY registra</th></tr></thead><tbody>{tr}</tbody></table></div>'

def ojos():
    items = [("cam","Cámara grúa","Bajo la pluma · foto cada 15 min · última 11:30 · ve ejes A–E", chip("En línea","ok")),
             ("robot","Bicho","Robot de inspección · recorrido 10:05 · ejes A, B y D", chip("En línea","ok")),
             ("phone","Teléfonos","Fotos por WhatsApp · 4 hoy · última 10:48 (eje C)", chip("Activo","ok")),
             ("radio","Estación de radio","Canal 7 FRS · 6 consultas hoy", chip("En línea","ok"))]
    return '<div class="list">' + "".join(f'<div class="eye"><span class="ic">{icon(i)}</span><div><b>{n}</b><span>{d}</span></div>{c}</div>' for i, n, d, c in items) + '</div>'

def s_obra(ctx):
    stats = f'''<section class="card"><div class="stats">
  <div><div class="k">Avance físico de la obra</div><div class="num" style="margin-top:6px">46<small>%</small></div><div class="sm muted" style="margin-top:6px">Programado a hoy: 49 % · medido contra el modelo</div></div>
  <div class="stat"><div class="k">Losa piso 8 hormigonada</div><div class="v">1 <span class="faint" style="font-size:15px">de 5 ejes</span></div></div>
  <div class="stat"><div class="k">Alertas abiertas</div><div class="v">3</div></div>
  <div class="stat"><div class="k">Esperan aprobación</div><div class="v accent">2</div></div></div></section>'''
    losa = card("Losa piso 8 · por eje", f'<div class="losa">{losa_svg()}</div>{legend()}<hr class="sep" style="margin:20px 0 16px">{conciliacion(ctx)}<p class="note" style="margin-top:12px">BIMY registra por elemento del modelo (IfcSlab) solo cuando dos fuentes coinciden o una persona confirma. Si no coinciden, pregunta.</p>',
                right=f'<span class="row">{chip("Actualizado 11:30","ok")}{F}</span>')
    al = card("Alertas abiertas", f'''<div class="list">
  <div><span class="st st-duda">Fuentes no coinciden · eje C</span><p class="sm muted" style="margin-top:4px">Grúa ve moldaje, teléfono ve fierro. Preguntó «¿piso y eje?» al grupo de terreno.</p></div>
  <div><b class="sm">Zona bajo carga suspendida ocupada</b><p class="sm muted">Eje D-E, piso 8 · 10:52 · prevención confirma o descarta.</p></div>
  <div><b class="sm">Cemento bajo reposición en bodega</b><p class="sm muted">4 de 5 sacos en B1 · compra en borrador.</p></div></div>''', right=f'<a class="btn btn-ghost" href="{ctx.href("alertas","11-alertas.html")}">Ver todas</a>')
    radio = card("Última consulta por radio", f'''<div class="sm"><span class="faint">10:42 · canal 7 · voz sin identificar</span>
  <p style="margin-top:6px">{wave()}«BIMY, detalle viga eje B piso 8.»</p><p style="margin-top:6px"><b class="accent">BIMY</b> «Viga V-B8. Mando la lámina E-08 al grupo de WhatsApp de terreno.»</p></div>''',
                 right=f'<a class="btn btn-ghost" href="{ctx.href("conv","05-conversaciones.html")}">Conversaciones</a>')
    bod = card("Bodega", f'<div class="row" style="justify-content:space-between"><div><b>Cemento B1: 4 de 5</b><p class="sm muted">Alcanza para 1 día. Compra en borrador.</p></div><a class="btn btn-secondary btn-sm" href="{ctx.href("aprob","09-aprobaciones.html")}">Revisar</a></div>', right='<span class="xs faint">Cámara bodega · secundaria</span>')
    body = stats + f'<div class="cols"><div class="stack">{losa}</div><div class="stack">{card("Los tres ojos", ojos(), right="<span class=xs faint>Fuentes de hoy</span>")}{al}{radio}{bod}</div></div>'
    return shell(ctx, "obra", "Obra en vivo", body, crumb=f"{OBRA} · jueves 26 nov · 11:38")

def s_elemento(ctx):
    ev = [("ph-grua","Cámara grúa · 11:30","Malla de fierro en toda la franja del eje B.","Alta"),
          ("ph-bicho","Bicho · 10:05","Fierro visible a nivel de losa, tramo B-2 a B-3.","Media"),
          ("ph-tel","Teléfono · 10:48","Capataz de fierro (subcontrato): «eje B listo para recibir».","Alta")]
    evh = "".join(f'<div class="card" style="padding:16px">{ph(s, l)}<p class="sm" style="margin-top:12px">{t}</p><p class="xs faint" style="margin-top:4px">Confianza {c}</p></div>' for s, l, t, c in ev)
    hist = [("11:31","BIMY","Registró «fierro» (3 de 3 fuentes)","3 fotos"),("10:48","Capataz fierro · WhatsApp","Mandó foto del eje B","1 foto"),
            ("24-nov 16:10","BIMY","Registró «moldaje» (grúa + Bicho)","2 fotos"),("20-nov 08:00","Tomás Vera · Oficina técnica","Cargó el IFC de ejemplo v3","IFC")]
    hh = "".join(f'<div class="audit"><span class="when">{a}</span><span class="who"><b>{b}</b></span><span class="what">{c}</span><span class="ev"><a href="#">{d}</a></span></div>' for a, b, c, d in hist)
    body = f'''<section class="card"><div class="between"><div><h2 class="h2">Losa piso 8 · eje B</h2><p class="sm muted" style="margin-top:4px">Franja entre ejes 1 y 4 · partida «Losa piso 8, hormigón armado»</p></div><span class="row">{chip("Fierro","ok")}{F}</span></div>
  <dl class="kv" style="margin-top:20px"><dt>Elemento</dt><dd>IfcSlab · LS-08-B</dd><dt>GUID</dt><dd>{GUID_B}</dd><dt>Modelo</dt><dd>IFC propio de ejemplo · versión 3</dd><dt>Hormigonado programado</dt><dd>Jueves 28 nov</dd></dl></section>
<div class="stepper"><div class="step done"><span class="st st-moldaje">Moldaje</span><b>Listo</b><small>24 nov · grúa + Bicho</small></div><div class="step done"><span class="st st-fierro">Fierro</span><b>Listo</b><small>26 nov · 3 de 3 fuentes</small></div><div class="step next"><span class="st st-pendiente">Hormigón</span><b>Pendiente</b><small>Programado 28 nov</small></div></div>
<div class="cols"><div class="stack">{card("Evidencia de los tres ojos", f'<div class="grid3">{evh}</div><div class="callout-ok" style="margin-top:16px"><b>3 de 3 fuentes coinciden: fierro.</b> Registrado a las 11:31 en Metabuild BIM.</div>')}
  {card("Historial", f'<div>{hh}</div>')}</div>
  <div class="stack">{card("Acciones", '<div class="stack" style="gap:10px"><button class="btn btn-secondary btn-full">Corregir estado</button><button class="btn btn-secondary btn-full">Ver en el modelo</button><button class="btn btn-secondary btn-full">Pedir foto a terreno</button></div><p class="note" style="margin-top:14px">Corregir también se puede por WhatsApp: «no, el eje B sigue en moldaje». Queda en la bitácora con quién lo corrigió.</p>')}
  <div class="callout-neutral"><b>BIMY no recibe armaduras.</b> Diámetros, espaciamientos y recubrimientos los verifica la ITO o calidad con el plano. BIMY solo registra el estado visible.</div></div></div>'''
    return shell(ctx, "obra", "Detalle de elemento", body, crumb="Obra en vivo › Losa piso 8 › Eje B")

def conv_log():
    def line(who, txt, bimy=False, conf=""):
        return f'<p class="line{" bimy" if bimy else ""}"><span class="who">{who}</span>{txt}{f"<span class=conf>confianza {conf}</span>" if conf else ""}</p>'
    items = [
     ("radio", "Radio · canal 7 · 10:42 · voz sin identificar", [line("Voz", wave()+"«BIMY, detalle viga eje B piso 8.»", conf="0,82"), line("BIMY", "«Entendí: detalle de la viga del eje B, piso 8. ¿Correcto?»", True), line("Voz", "«Correcto.»", conf="0,95"), line("BIMY", "«Viga V-B8. Mando la lámina E-08 al grupo de WhatsApp de terreno.»", True)]),
     ("whatsapp", "WhatsApp · grupo «Las Acacias · terreno» · 10:43", [line("BIMY", "Envió la lámina E-08 (PDF) pedida por radio a las 10:42.", True)]),
     ("whatsapp", "WhatsApp · capataz de fierro (subcontrato) · 10:48", [line("Capataz", "[foto] «listo»"), line("BIMY", "«Gracias. ¿Piso y eje?»", True), line("Capataz", "«8, C»"), line("BIMY", "«La cámara de la grúa ve moldaje en el eje C y tu foto muestra fierro. Lo dejo en duda hasta la foto de la grúa de las 11:45.»", True)]),
     ("radio", "Radio · canal 7 · 11:05 · voz sin identificar", [line("Voz", wave()+"«BIMY, ¿llegó el hormigón?»", conf="0,77"), line("BIMY", "«No tengo la guía de despacho conectada. Según el programa, el próximo hormigonado es el jueves 28, eje B.»", True)]),
     ("radio", "Radio · canal 7 · 11:20 · voz sin identificar", [line("Voz", wave()+"«BIMY … [ruido] … eje …»", conf="0,41"), line("BIMY", "«No te entendí. Repite corto: qué necesitas y en qué eje.»", True)]),
     ("whatsapp", f"WhatsApp · {JT[1]} ({JT[2].lower()}) · 11:36", [line("BIMY", "«Faltan sacos de cemento en B1: hay 4, deberían ser 5. Alcanza para 1 día. Dejé la compra en borrador. ¿La apruebas?»", True), line("Andrés", "«sí»"), line("BIMY", "«Aprobada a las 11:42. Quedó en la bitácora con la foto.»", True)]),
    ]
    return "".join(f'<div class="log" data-cats="{c}"><span class="ch">{icon("radio" if c=="radio" else "chat")}</span><div><div class="meta">{m}</div>{"".join(ls)}</div></div>' for c, m, ls in items)

def phone(ctx):
    return f'''<div class="phone" aria-label="Chat simulado de WhatsApp con BIMY"><div class="scr">
<div class="wa-bar"><img src="{ctx.asset}bimy-512.png" alt=""><div><b>Las Acacias · terreno</b><span>BIMY y 14 personas · simulación</span></div></div>
<div class="wa-body">
 <span class="day">Hoy · simulación</span>
 <span class="sys">10:42 · consulta por radio, canal 7</span>
 <div class="msg msg-bimy"><div class="doc"><span class="pdf">PDF</span><div><b>E-08 · Vigas piso 8</b><small>Detalle V-B8 · ejemplo · 1 página</small></div></div>Lámina pedida por radio: viga del eje B, piso 8.<span class="t">10:43</span></div>
 <div class="msg msg-user"><div class="photo"><svg viewBox="0 0 160 120" preserveAspectRatio="xMidYMid slice"><use href="#ph-tel"/></svg></div>listo<span class="t">10:48</span></div>
 <div class="msg msg-bimy">Gracias. ¿Piso y eje?<span class="t">10:48</span><div class="quick"><span>Piso 8</span><span>Otro</span></div></div>
 <div class="msg msg-user">8, C<span class="t">10:49</span></div>
 <div class="msg msg-bimy">La cámara de la grúa ve moldaje en el eje C y tu foto muestra fierro. Lo dejo en duda hasta la foto de la grúa de las 11:45.<span class="t">10:49</span></div>
</div><div class="wa-input"><div>Escribe a BIMY</div><i></i></div></div></div>'''

def s_conv(ctx):
    filt = '<div class="filters" data-filter="#convlist" role="group" aria-label="Canal"><button class="on" data-v="all" aria-pressed="true">Todas</button><button data-v="radio">Radio</button><button data-v="whatsapp">WhatsApp</button></div>'
    body = f'''<div class="between"><p class="muted sm" style="max-width:640px">Registro único de lo que BIMY oyó y dijo por radio y WhatsApp. La radio es un canal abierto: BIMY no sabe quién habla y no dice datos sensibles.</p>{F}</div>
<div class="cols"><section class="card"><div class="card-head"><h2 class="h3">Hoy</h2>{filt}</div><div id="convlist">{conv_log()}</div></section><div>{phone(ctx)}</div></div>'''
    return shell(ctx, "conv", "Conversaciones", body, crumb=OBRA)

def radio_last3():
    rows = [("10:42","«Detalle viga eje B piso 8»","0,82","Lámina E-08 por WhatsApp"),("11:05","«¿Llegó el hormigón?»","0,77","Respondió con el programa"),("11:20","«… eje …»","0,41","Pidió repetir")]
    return '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Hora</th><th>Entendió</th><th class="r">Confianza</th><th>Resultado</th></tr></thead><tbody>' + "".join(f'<tr><td>{a}</td><td>{b}</td><td class="r">{c}</td><td>{d}</td></tr>' for a, b, c, d in rows) + '</tbody></table></div>'

def s_radio(ctx):
    status = f'''<section class="card"><div class="between"><div><div class="k">Canal de BIMY</div><div class="num" style="margin-top:6px">7 <small>FRS</small></div></div><span class="row">{chip("En línea · escuchando","ok")}{F}</span></div>
  <dl class="kv" style="margin-top:20px"><dt>Frecuencia</dt><dd>462,7125 MHz</dd><dt>Potencia</dt><dd>≤ 0,5 W · radio FRS de uso libre con QR del importador</dd><dt>Modo</dt><dd>VOX (PTT por GPIO disponible)</dd><dt>Ubicación</dt><dd>Oficina de faena</dd>
  <dt>Equipo</dt><dd>Radio + cable K1 + tarjeta de sonido USB + computador con internet</dd><dt>Internet</dt><dd>Conectado · 38 ms</dd><dt>Cobertura</dt><dd>Piso 8 buena · subterráneo -2 débil (repetidor pendiente)</dd></dl>
  <div class="row" style="margin-top:20px"><button class="btn btn-secondary">Probar audio</button><button class="btn btn-secondary">Silenciar BIMY en la radio</button></div></section>'''
    cola = card("Cola", '''<div class="list"><div class="between"><div><b class="sm">Transcribiendo</b><p class="xs faint">11:41 · 3 s de audio</p></div><span class="chip chip-wait"><i></i>En curso</span></div>
  <div class="between"><div><b class="sm">«Avance eje D, moldaje listo»</b><p class="xs faint">11:39 · BIMY repitió y espera «correcto» antes de registrar</p></div><span class="chip"><i></i>Esperando confirmación</span></div></div>''')
    trans = card("Transcripciones de hoy", radio_last3() + '<p class="note" style="margin-top:12px">Bajo 0,6 de confianza BIMY no responde con datos: pide repetir. Nunca adivina.</p>', right='<span class="xs faint">6 consultas</span>')
    reglas = card("Reglas del canal", '''<div class="list sm">
  <div><b>Nunca transmite en el canal de la grúa.</b> El canal operador-señalero (12) está bloqueado en la estación.</div>
  <div><b>Canal abierto.</b> BIMY no dice montos, datos de personas ni nada que no deba oír cualquiera con una radio.</div>
  <div><b>Frases cortas y confirmación.</b> Antes de registrar algo, BIMY repite lo que entendió y espera «correcto».</div>
  <div><b>Planos por WhatsApp.</b> Por radio solo responde; el documento va al grupo de terreno.</div></div>''')
    body = f'<div class="cols"><div class="stack">{status}{trans}</div><div class="stack">{cola}{reglas}</div></div>'
    return shell(ctx, "radio", "Estación base de radio", body, crumb=OBRA)

def dev(title, sub, state, when, lee, manda, level, extra="", ro=False, full=False, ic="cam"):
    return f'''<article class="dev{' full' if full else ''}"><div class="dev-top"><div class="row" style="gap:14px;align-items:flex-start"><span class="eye"><span class="ic">{icon(ic)}</span></span><h3 class="h3">{title}<small>{sub}</small></h3></div>{state}</div>
<div class="card-inset"><div class="k">Cuándo actúa</div><p style="margin-top:4px;font-weight:500">{when}</p><a class="btn-ghost" style="padding:0;display:inline-block;margin-top:6px;font-size:12px;font-weight:700;text-decoration:none;color:var(--bimy-ambar)" href="#">Editar regla</a></div>
<div class="io"><div><div class="k">Lee</div>{lee}</div><div><div class="k">Puede mandar</div>{manda}</div></div>
{extra}<div class="seg" data-seg data-level="{level}"{' data-readonly' if ro else ''}></div><p class="seg-explain"></p></article>'''

def s_disp(ctx):
    radio_extra = f'<div class="card-inset"><div class="k" style="margin-bottom:8px">Últimas consultas transcritas</div>{radio_last3()}</div>'
    cards = [
     dev("Estación base de radio", "Canal 7 FRS · 462,7125 MHz · oficina de faena", chip("En línea · VOX","ok"), "Responde cuando alguien le habla en el canal 7. Antes de registrar, repite lo que entendió y espera «correcto». Los planos los manda por WhatsApp.", "Audio del canal 7 (se transcribe)", "Respuesta hablada en el canal 7; documento al grupo de WhatsApp", 2, radio_extra + '<p class="lockline">Nunca transmite en el canal de la grúa (12). Canal abierto: sin datos sensibles.</p>', full=True, ic="radio"),
     dev("Cámara grúa", "Bajo la pluma · mira la losa en curso", chip("En línea","ok"), "Saca una foto cada 15 minutos. Marca moldaje, fierro u hormigón por eje y propone el borrador de estado de pago.", "Estado por eje de la losa", "Registro de avance (si coincide otra fuente); borrador de EP", 3, ic="crane"),
     dev("Bicho", "Robot de inspección · piso 8", chip("En línea","ok"), "Recorre solo cuando el jefe de terreno lo aprueba. Velocidad limitada, 2 segundos por orden, lista cerrada de destinos.", "Vista a nivel de losa", "Moverse a un eje (lista cerrada)", 3, '<p class="lockline">Parada física: interruptor en el robot. Mover un robot siempre requiere supervisor.</p>', ic="robot"),
     dev("Teléfonos", "WhatsApp · 14 personas con consentimiento", chip("Activo","ok"), "Cuando alguien manda una foto, pregunta piso y eje si falta, y la usa como tercer ojo.", "Fotos y mensajes del grupo de terreno", "Mensajes y documentos al grupo", 2, ic="phone"),
     dev("Cámara bodega", "Fija · bodega planta baja", chip("En línea","ok"), "Cuenta material por ubicación. Si no alcanza para 2 días, avisa y deja la compra en borrador.", "Sacos, bidones y cajas por ubicación", "Borrador de solicitud de compra", 3, ic="box"),
     dev("Sensor sísmico", "Acelerómetro · losa piso 1", chip("En línea","ok"), "Escucha siempre. Si hay un sismo fuerte, avisa al jefe de terreno y a prevención y pide revisar antes de seguir.", "Aceleración y eventos", "Solo avisos", 1, ic="sensor"),
     dev("Grúa torre", "Telemetría ISO 15143-3 · solo lectura", chip("Solo lectura","ok"), "Lee horas, cargas y viento cada 5 minutos. Si el viento pasa el límite del fabricante, avisa al operador y a prevención. Nunca le da órdenes a la grúa.", "Telemetría", "Nada", 1, '<p class="lockline">Dispositivo de solo lectura: «Sugiere» y «Actúa con tu aprobación» no están disponibles.</p>', ro=True, full=True, ic="crane"),
    ]
    key = '<section class="card"><div class="levels"><div><b class="sm">Observa</b><p class="xs muted">Mira y registra. No avisa.</p></div><div><b class="sm">Sugiere</b><p class="xs muted">Avisa y propone. No hace nada.</p></div><div><b class="sm">Actúa con tu aprobación</b><p class="xs muted">Prepara y espera el «sí».</p></div><div><b class="sm">Nunca</b><p class="xs muted">Apagado.</p></div></div></section>'
    body = f'<div class="between"><p class="muted sm" style="max-width:680px">Lo que BIMY toca en la obra y hasta dónde llega. Casi todo parte en «Observa»; se sube de a un dispositivo, con evidencia. Lo configura la oficina técnica y lo aprueba el jefe de terreno.</p>{F}</div><div class="devs">{"".join(cards)}</div>{key}'
    return shell(ctx, "disp", "Dispositivos", body, crumb=OBRA)

# conectores: (nombre, cats, categoría visible, estado, lee, escribe, nota, top10, auth)
CONNS = [
 ("Metabuild BIM","avance bim","Avance y BIM","native","Modelo IFC, partidas y avance por elemento","Avance por elemento y hallazgos","Registro por elemento se construye en el hack (hoy 0 filas).",None,""),
 ("Calidad Cloud","calidad avance","Calidad y recepción","api","Partidas, fichas y revisiones de calidad, unidades, hormigón","Nada (API de solo lectura)","Swagger público · clave x-api-key",1,"key"),
 ("iConstruye","bodega erp","Bodega y compras","api","Recepción, pedidos de materiales, OC, DTE","Nada por defecto","13 APIs · OAuth2 · credencial por cliente",2,"oauth"),
 ("Autodesk APS · Forma","bim","BIM y CDE","api","Issues, ubicaciones, documentos","Issues, si lo habilitas","Requiere el hub del cliente; Model Derivative tiene costo",3,"oauth"),
 ("IFC + BCF","bim","Estándar abierto","file","Modelo IFC","Hallazgos en BCF para cualquier CDE","Un conector sirve a Catenda, Trimble, Aconex y Dalux",4,""),
 ("Talana","asistencia","Asistencia y RR.HH.","api","Turnos y reloj control, solo totales por cuadrilla","Nada","Webhooks · token por empresa",5,"key"),
 ("GeoVictoria","asistencia","Asistencia y RR.HH.","api","Marcas por cuadrilla, agregadas","Nada","API GV3 en PDF de 2021: confirmar versión vigente",6,"key"),
 ("Buk","asistencia","Asistencia y RR.HH.","deal","Marcaciones y turnos, agregados","Nada","Doc solo en un espejo de terceros: confirmar con Buk",7,""),
 ("Procore","avance calidad","Gestión de obra","api","Observaciones, daily logs, RFIs, inspecciones","Observaciones, si lo habilitas","Sandbox de desarrollador por confirmar; poco usado en Chile",8,"oauth"),
 ("Luuk","prevencion","Prevención","api","EPP, checklist de maquinaria, incidencias","Nada","API REST + webhooks",9,"key"),
 ("Dalux","bim","BIM y CDE","deal","Observaciones y planos (Build API)","Nada","Solo con licencia empresa; la clave la entrega su equipo",10,""),
 ("iBuilder","avance presupuesto","Gestión de obra (por confirmar)","map","Por confirmar","Por confirmar","No está en el Mapa ConTech ni en el research 08: hay que mapearlo",None,""),
 ("eSkuad","calidad avance","Formularios de terreno","api","Formularios móviles","Nada","Enlace a la doc pública verificado; endpoints sin leer",None,"key"),
 ("Trimble Connect","bim","BIM y CDE","api","Modelos e issues (BCF)","Issues, si lo habilitas","SDK JS y .NET",None,"oauth"),
 ("Catenda","bim","BIM y CDE","api","Modelos y documentos","Temas BCF","BCF API",None,"oauth"),
 ("Bentley iTwin","bim avance","BIM y CDE","api","iModels y programación","Issues, si lo habilitas","Más usado en infraestructura",None,"oauth"),
 ("Fieldwire","avance calidad","Gestión de obra","api","Tareas y planos","Tareas, si lo habilitas","API v3.1 OpenAPI",None,"key"),
 ("Oracle Aconex","bim","BIM y CDE","api","Documentos y modelos (BCF API)","Nada","Doc leída por extracto; sandbox «Training & Practice»",None,"oauth"),
 ("Oracle Primavera P6","avance","Programa","api","Programa y actividades","Nada","REST + openapi.json",None,"key"),
 ("MS Project · Excel","avance presupuesto","Programa y presupuesto","file","Programa (.mpp, XML) y presupuesto (.xlsx)","Nada","Lo usan casi todas las obras",None,""),
 ("SAP","erp presupuesto","Presupuesto y ERP","api","Costos y órdenes de compra","Nada","Credencial y alcance por cliente",None,"oauth"),
 ("Nubox","erp","Presupuesto y ERP","api","Facturas y contabilidad pyme","Nada","Portal de desarrolladores público",None,"key"),
 ("Softland","erp","Presupuesto y ERP","deal","Contabilidad","Nada","Página de APIs sin referencia técnica abierta",None,""),
 ("Defontana","erp","Presupuesto y ERP","deal","Contabilidad pyme","Nada","Sin docs públicas",None,""),
 ("Followit","presupuesto avance","Estado de pago","deal","Avance y estados de pago","Nada","Sin API pública",None,""),
 ("Tazki","prevencion","Prevención","file","Hallazgos y planificación SST (Excel)","Nada","Sin API pública",None,""),
 ("OnStageObra","calidad avance","Calidad y avance","file","Planos, IFC y Revit","Nada","Sin API pública",None,""),
 ("Foco en Obra","avance prevencion","Gestión de obra","deal","Last Planner, avance, prevención","Nada","Declara integraciones; sin docs",None,""),
 ("Nearway","avance calidad","Inspección y avance","deal","Inspecciones y avance","Nada","Declara integraciones «IN y OUT»; sin docs",None,""),
 ("Kizeo Forms","calidad prevencion","Formularios de terreno","deal","Formularios configurables","Nada","API conocida; doc no verificada",None,""),
 ("ObraLink","avance iot","Avance por cámara","deal","Avance por cámara en grúa","Nada","Sin API pública · ¿alianza o competencia? (decide Rodrigo)",None,""),
 ("Huella Estructural","iot","IoT · sismo","deal","Salud estructural en tiempo real","Nada","Sin docs",None,""),
 ("Evercam","iot","IoT · cámaras","deal","Cámaras de obra","Nada","API por solicitud",None,""),
 ("Sensores de madurez del hormigón","iot calidad","IoT · hormigón","map","Temperatura y madurez","Nada","Docs no verificadas (404)",None,""),
]
EST = {"native": ("Metabuild BIM (nativo)", "native"), "api": ("API pública verificada · lista para conectar", "api"),
       "file": ("Por exportación (Excel/IFC/BCF)", "file"), "deal": ("Por acuerdo con el proveedor", "deal"), "map": ("Por mapear", "map")}
CATS = [("all","Todas"),("avance","Avance"),("calidad","Calidad"),("prevencion","Prevención"),("bodega","Bodega y compras"),("asistencia","Asistencia y RR.HH."),("presupuesto","Presupuesto"),("erp","ERP"),("bim","BIM y CDE"),("iot","IoT")]

def conn_card(c):
    n, cats, cat, st, lee, esc, nota, top, auth = c
    lab, kind = EST[st]
    btn = {"native": '<button class="btn btn-secondary btn-sm">Abrir</button>',
           "api": f'<button class="btn btn-primary btn-sm" data-connect="{html.escape(n)}" data-auth="{auth}">Conectar</button>',
           "file": '<button class="btn btn-secondary btn-sm">Subir archivo</button>',
           "deal": '<button class="btn btn-secondary btn-sm">Pedir acceso</button>',
           "map": '<button class="btn btn-secondary btn-sm">Mapear</button>'}[st]
    return f'''<article class="conn" data-cats="{cats}"><div class="between" style="align-items:flex-start"><div><div class="wm">{n}</div><div class="cat">{cat}</div></div>{f'<span class="top10">Top {top}</span>' if top else ''}</div>
<span class="chip chip-{kind}" style="align-self:flex-start"><i></i>{lab}</span>
<dl class="rw"><dt>Lee</dt><dd>{lee}</dd><dt>Escribe</dt><dd>{esc}</dd></dl><p class="src">{nota}</p>
<div class="foot"><span class="xs faint">{"Solo lectura por defecto" if st in ("api","native") else ("Una persona envía el pedido" if st=="deal" else "")}</span>{btn}</div></article>'''

def dlg_conectar(static=False):
    inner = '''<div class="stack" style="gap:18px"><div><span class="k">Conectar</span><h2 class="h2" data-name>Calidad Cloud</h2></div>
<div class="field" data-key><label for="k1">Clave de API</label><input id="k1" class="input" type="password" placeholder="Pega la clave que te dio el proveedor" autocomplete="off"><span class="note">La guarda cifrada la oficina técnica. Nadie más la ve.</span></div>
<div data-oauth hidden><button class="btn btn-secondary btn-full">Iniciar sesión en el proveedor (OAuth)</button><p class="note" style="margin-top:6px">Te lleva a la página del proveedor y vuelve aquí.</p></div>
<div class="field"><label>Permisos</label><div class="stack" style="gap:8px" data-radios role="radiogroup">
 <button class="radio-opt sel" role="radio" aria-checked="true"><span class="rd"></span><div><b>Solo lectura (recomendado)</b><span>BIMY lee; no cambia nada en el otro sistema.</span></div></button>
 <button class="radio-opt" role="radio" aria-checked="false"><span class="rd"></span><div><b>Lectura y escritura</b><span>Cada escritura espera el «sí» del jefe de terreno.</span></div></button></div></div>
<p class="note">BIMY nunca trae datos de personas uno a uno: de asistencia, solo totales por cuadrilla.</p>
<div class="callout-ok" data-result hidden><b>Conexión probada · solo lectura.</b> Veo 3 proyectos (ejemplo ficticio). Todavía no se sincroniza nada: elige el proyecto.</div>
<div class="dlg-actions"><button class="btn btn-primary" data-test>Probar conexión</button><button class="btn btn-secondary" data-close>Cancelar</button></div></div>'''
    if static:
        return f'<div class="dlg-static">{inner.replace(" data-name", "").replace(" data-test","").replace(" data-close","").replace(" data-result hidden"," ")}</div>'
    return f'<dialog class="dlg" id="dlg-conectar" aria-label="Conectar integración">{inner}</dialog>'

def s_integ(ctx):
    filt = '<div class="filters" data-filter="#conns" data-count="#nconn" role="group" aria-label="Categoría">' + "".join(f'<button class="{"on" if v=="all" else ""}" data-v="{v}">{l}</button>' for v, l in CATS) + '</div>'
    sync = f'''<section class="card"><div class="card-head"><h2 class="h3">Estado de sincronización en esta obra</h2><span class="ficticio">Estados de ejemplo para desarrollo</span></div>
<div><div class="sync"><div><b>Metabuild BIM</b><small>Nativo · IFC de ejemplo v3 · 1.248 elementos</small></div>{chip("Sincronizado hace 2 min","ok")}</div>
<div class="sync"><div><b>Calidad Cloud</b><small>Solo lectura · falta la clave de una constructora</small></div><span class="chip chip-wait"><i></i>Esperando clave</span></div>
<div class="sync"><div><b>Procore (sandbox)</b><small>Solo lectura · la clave venció 09:12 · no se borró nada</small></div><span class="row">{chip("Error de credencial","error")}<button class="btn btn-secondary btn-sm">Reintentar</button></span></div></div></section>'''
    stats = '''<section class="card"><div class="stats" style="grid-template-columns:repeat(3,1fr)">
 <div><div class="k">Mapa ConTech (CChC)</div><div class="v" style="font-size:28px;font-weight:700">79</div><p class="xs faint">soluciones chilenas</p></div>
 <div class="stat"><div class="k">APIs públicas verificadas</div><div class="v">17</div><p class="xs faint">locales e internacionales</p></div>
 <div class="stat"><div class="k">Del mapa con API pública</div><div class="v">4</div><p class="xs faint">el resto: exportación o acuerdo</p></div></div>
 <p class="note" style="margin-top:14px">Fuente: research 08, leído el 27-nov-2026. Solo decimos «API pública verificada» cuando leímos la documentación. Ningún conector de esta lista está construido todavía: «lista para conectar» quiere decir que la API existe y está documentada.</p></section>'''
    legend_states = '<div class="row">' + "".join(f'<span class="chip chip-{k}"><i></i>{l}</span>' for l, k in EST.values()) + '</div>'
    cards = "".join(conn_card(c) for c in CONNS)
    body = f'''<p class="muted sm" style="max-width:720px">BIMY trabaja mejor sobre Metabuild BIM y se conecta al software que la obra ya usa. Las conecta la oficina técnica; por defecto, solo lectura.</p>
{stats}{sync}
<section class="stack"><div class="between"><h2 class="h3">Catálogo · <span id="nconn">{len(CONNS)}</span> conectores</h2>{legend_states}</div>{filt}<div class="conns" id="conns">{cards}</div></section>{dlg_conectar()}'''
    return shell(ctx, "integ", "Integraciones", body, crumb=OBRA)

def s_aprob(ctx):
    ep = f'''<article class="card stack" data-apr><div class="between" style="align-items:center"><span class="k">Estado de pago N° 3 · borrador</span><span class="chip chip-wait" data-pill><i></i>Espera tu OK</span></div>
<h2 class="h2">Avance medido del 16 al 30 de noviembre</h2>
<p class="sm muted">BIMY midió con los tres ojos contra el modelo. Solo cuenta lo que coincide en dos fuentes o confirmó una persona. Después de tu OK pasa al mandante o ITO.</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Partida</th><th>Medido</th><th class="r">Avance</th></tr></thead><tbody>
<tr><td>Losa piso 8 · moldaje</td><td>5 de 5 ejes</td><td class="r">100 %</td></tr>
<tr><td>Losa piso 8 · enfierradura</td><td>2 de 5 ejes · eje C en duda, no se cobra</td><td class="r">40 %</td></tr>
<tr><td>Losa piso 8 · hormigón</td><td>1 de 5 ejes</td><td class="r">20 %</td></tr></tbody>
<tfoot><tr><td>Monto del período</td><td></td><td class="r">UF 1.240</td></tr></tfoot></table></div>
<div><div class="k" style="margin-bottom:8px">Evidencia</div><div class="ev3">{ph("ph-grua","Grúa · 30 nov")}{ph("ph-bicho","Bicho · 29 nov")}{ph("ph-tel","Teléfono · 26 nov")}</div></div>
<p class="xs faint">14 fotos · 3 partidas · IFC de ejemplo v3 · medido 30-nov 18:00 · <span class="ficticio">Montos y avance ficticios</span></p>
<div class="field" data-fix hidden><label for="fx">¿Qué corrijo?</label><textarea id="fx" class="input" rows="2">No, el eje B todavía no se cobra: falta la recepción de la ITO.</textarea><span class="note">También se puede decir por WhatsApp. BIMY recalcula y te lo vuelve a mostrar.</span></div>
<div class="row"><button class="btn btn-primary" data-ok style="flex:1">Aprobar</button><button class="btn btn-secondary" data-corr style="flex:1">Corregir</button></div></article>'''
    compra = f'''<article class="card stack" data-apr><div class="between" style="align-items:center"><span class="k">Solicitud de compra · borrador</span><span class="chip chip-wait" data-pill><i></i>Espera tu OK</span></div>
<h2 class="h3">Cemento: 20 sacos de 25 kg</h2><p class="sm muted">En B1 hay 4 y deberían ser 5. Alcanza para 1 día; la entrega toma 2.</p>
{ph("bodega","Foto anotada · 11:36", wide=True, vb="0 0 320 200")}
<p class="xs faint">Proveedor de ejemplo · BIMY no emite la orden: la emite compras en su sistema.</p>
<div class="field" data-fix hidden><label for="fx2">¿Qué corrijo?</label><textarea id="fx2" class="input" rows="2">No, el saco que falta está en B2.</textarea></div>
<div class="row"><button class="btn btn-primary" data-ok style="flex:1">Aprobar</button><button class="btn btn-secondary" data-corr style="flex:1">Corregir</button></div></article>'''
    hechas = card("Aprobadas", f'<div class="list sm"><div class="between"><span>EP N° 2 · 1 al 15 nov</span><span class="faint">{JT[1]} 15-nov · ITO 18-nov</span></div><div class="between"><span>Compra de aditivo</span><span class="faint">{ADM[1]} 21-nov</span></div></div>')
    body = f'<p class="muted sm" style="max-width:720px">BIMY propone; el jefe de terreno decide. Si nadie contesta, no pasa nada. Lo mismo llega por WhatsApp y se aprueba con un «sí».</p><div class="cols"><div class="stack">{ep}</div><div class="stack">{compra}{hechas}</div></div>'
    return shell(ctx, "aprob", "Aprobaciones", body, crumb=OBRA)

def s_bitacora(ctx):
    rows = [("11:42","persona",f"{JT[1]}",JT[2],"Aprobó la compra de cemento (20 sacos)","Foto B1 11:36"),
            ("11:36","bimy","BIMY","Agente","Propuso compra de cemento: B1 4 de 5, alcanza 1 día","Foto anotada"),
            ("11:31","bimy","BIMY","Agente","Registró eje B piso 8 en «fierro» (3 de 3 fuentes)","3 fotos"),
            ("11:30","disp","Cámara grúa","Dispositivo","Foto programada, ejes A–E","Foto"),
            ("10:49","bimy","BIMY","Agente","Dejó en duda el eje C: grúa ve moldaje, teléfono ve fierro","2 fotos"),
            ("10:48","persona","Capataz de fierro","WhatsApp · subcontrato","Mandó foto del eje C","Foto"),
            ("10:43","bimy","BIMY","Agente","Envió la lámina E-08 al grupo de terreno (pedida por radio, canal 7)","Audio + transcripción"),
            ("09:15","persona",OT[1],OT[2],"Subió la cámara grúa de «Sugiere» a «Actúa con tu aprobación»","Regla antes y después"),
            ("08:00","persona",JT[1],JT[2],"Reanudó BIMY (en pausa desde ayer 18:30)","—")]
    rr = "".join(f'<div class="audit{" is-human" if c=="persona" else ""}" data-cats="{c}"><span class="when">{a}</span><span class="who"><b>{w}</b><small>{r}</small></span><span class="what">{q}</span><span class="ev"><a href="#">{e}</a></span></div>' for a, c, w, r, q, e in rows)
    filt = '<div class="filters" data-filter="#audit" role="group" aria-label="Quién"><button class="on" data-v="all">Todo</button><button data-v="bimy">BIMY</button><button data-v="persona">Personas</button><button data-v="disp">Dispositivos</button></div>'
    body = f'''<div class="between">{filt}<span class="row">{F}<button class="btn btn-secondary btn-sm">Exportar CSV</button></span></div>
<section class="card"><div class="audit audit-head"><span>Cuándo</span><span>Quién</span><span>Qué</span><span>Evidencia</span></div><div id="audit">{rr}</div></section>
<p class="note">La bitácora no se edita ni se borra. Cada fila dice quién, qué, cuándo y con qué evidencia. Las correcciones entran como filas nuevas.</p>'''
    return shell(ctx, "bitacora", "Bitácora", body, crumb=f"{OBRA} · hoy")

def s_alertas(ctx):
    def al(title, cond, meta, body, actions, kind="warn", img="", closed=False):
        return f'''<article class="card stack" data-cats="{"cerrada" if closed else "abierta"}"{' style="opacity:.6"' if closed else ''}><div class="between" style="align-items:center"><span class="k">{cond}</span>{chip(meta, kind)}</div>
<div class="{"grid2" if img else ""}" style="align-items:start">{img}<div class="stack" style="gap:10px"><h2 class="h3">{title}</h2><p class="sm muted">{body}</p><div class="row">{actions}</div></div></div></article>'''
    a1 = al("Zona bajo carga suspendida ocupada", "Riesgo · condición de zona", "Por confirmar", "Eje D-E, piso 8 · 10:52 · cámara grúa. Hay algo dentro del radio de giro con carga en el gancho. Si prevención confirma, BIMY avisa por radio «zona bajo carga ocupada, eje D» y llama al jefe de terreno.",
            '<button class="btn btn-primary btn-sm">Confirmar condición</button><button class="btn btn-secondary btn-sm">Descartar</button>', img=ph("ph-zona","Imagen con bordes difuminados", blur=True))
    a2 = al("Fuentes no coinciden en el eje C", "Avance", "Abierta", "Grúa ve moldaje; teléfono ve fierro. BIMY preguntó «¿piso y eje?» y espera la foto de la grúa de las 11:45.", f'<a class="btn btn-secondary btn-sm" href="{ctx.href("elem","04-elemento.html")}">Ver eje</a><button class="btn btn-secondary btn-sm">Confirmar fierro</button>')
    a3 = al("Cemento bajo reposición", "Bodega", "Espera aprobación", "B1: 4 de 5 sacos. Alcanza para 1 día; la entrega toma 2.", f'<a class="btn btn-secondary btn-sm" href="{ctx.href("aprob","09-aprobaciones.html")}">Ver compra</a>')
    a4 = al("Viento sobre el límite de la grúa", "Riesgo · condición de zona", "Cerrada 09:40", "Telemetría de la grúa, 09:10. El operador detuvo la maniobra; prevención cerró la alerta.", "", kind="off", closed=True)
    filt = '<div class="filters" data-filter="#alertlist" role="group"><button class="on" data-v="all">Todas</button><button data-v="abierta">Abiertas</button><button data-v="cerrada">Cerradas</button></div>'
    body = f'''<div class="callout-neutral"><b>Las alertas de riesgo describen una condición de una zona, nunca a una persona.</b> BIMY no identifica ni cuenta personas, no usa audio ni biometría y no sanciona. Prevención confirma o descarta.</div>
<div class="between">{filt}{F}</div><div class="stack" id="alertlist">{a1}{a2}{a3}{a4}</div>'''
    return shell(ctx, "alertas", "Alertas", body, crumb=OBRA)

def s_config(ctx):
    def chk(ok, t, d):
        mark = '<span class="chip chip-ok"><i></i>Listo</span>' if ok else '<span class="chip chip-warn"><i></i>Revisar</span>'
        return f'<div class="between" style="align-items:center"><div><b class="sm">{t}</b><p class="xs faint">{d}</p></div>{mark}</div>'
    checklist = card("Qué necesita BIMY para funcionar", '<div class="list">' + chk(True,"Modelo","IFC de ejemplo v3 · 1.248 elementos · subido 20-nov") + chk(True,"Programa","MS Project importado 20-nov · 214 actividades") +
                     chk(False,"Dispositivos","6 de 7 probados · Bicho sin prueba de hoy") + chk(True,"Personas","Jefe de terreno asignado · 14 personas por WhatsApp con consentimiento registrado") + chk(True,"Radio","Canal 7 FRS · estación base en línea") + '</div><div class="callout" style="margin-top:16px"><b>Sin jefe de terreno asignado, BIMY solo observa.</b> No propone ni actúa.</div>', right=F)
    roles = [(JT, "Aprueba, corrige y pausa"), (ADM, "Aprueba estados de pago y compras"), (OT, "Configura modelo, dispositivos, reglas e integraciones"), (PREV, "Confirma o descarta alertas de zona"), (("IT","ITO de ejemplo","Mandante · ITO"), "Solo lectura y revisión del EP")]
    rr = "".join(f'<div class="between" style="align-items:center"><div class="sup"><div class="av">{p[0]}</div><div class="who">{p[1]}<small>{p[2]}</small></div></div><span class="sm muted">{d}</span></div>' for p, d in roles)
    people = card("Personas y roles", f'<div class="list">{rr}<div class="between"><div><b class="sm">Terreno · 14 personas</b><p class="xs faint">Jefe de obra, capataces y subcontratos. Solo radio y WhatsApp.</p></div><span class="sm muted">Sin acceso a la web</span></div></div><button class="btn btn-secondary" style="margin-top:16px">Invitar persona</button>')
    fixed = card("Reglas fijas (no se editan)", '<div class="list sm"><div>Las cámaras miden zonas, no personas. Bordes difuminados; sin audio ni biometría.</div><div>Nada se usa para sancionar. Cámaras en el reglamento interno y señalizadas, fuera de baños, comedores y vestidores.</div><div>Productividad solo por cuadrilla, nunca por persona.</div><div>BIMY no cubica ni verifica armaduras desde una imagen.</div><div>Toda acción con efecto espera el «sí» de una persona y queda en la bitácora.</div></div>')
    body = f'<div class="cols"><div class="stack">{checklist}{people}</div><div class="stack">{fixed}</div></div>'
    return shell(ctx, "config", "Configuración de la obra", body, crumb=f"{OBRA} · la edita la oficina técnica")

def s_mandante(ctx):
    body = f'''<section class="card"><div class="stats"><div><div class="k">Avance físico</div><div class="num" style="margin-top:6px">46<small>%</small></div><p class="sm muted" style="margin-top:6px">Programado a hoy: 49 %</p></div>
<div class="stat"><div class="k">EP en revisión</div><div class="v accent">1</div></div><div class="stat"><div class="k">Evidencias del período</div><div class="v">14</div></div><div class="stat"><div class="k">Última medición</div><div class="v" style="font-size:20px">30-nov 18:00</div></div></div></section>
<div class="cols"><article class="card stack" data-apr><div class="between" style="align-items:center"><span class="k">Estado de pago N° 3</span><span class="chip chip-wait" data-pill><i></i>Espera tu revisión</span></div>
<h2 class="h2">16 al 30 de noviembre · UF 1.240</h2><p class="sm muted">Aprobado por {JT[1]} ({JT[2].lower()}) el 30-nov a las 19:10. Cada línea trae su evidencia.</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Partida</th><th class="r">Avance</th><th>Evidencia</th></tr></thead><tbody><tr><td>Losa piso 8 · moldaje</td><td class="r">100 %</td><td><a class="accent" href="#">5 fotos</a></td></tr><tr><td>Losa piso 8 · enfierradura</td><td class="r">40 %</td><td><a class="accent" href="#">6 fotos</a></td></tr><tr><td>Losa piso 8 · hormigón</td><td class="r">20 %</td><td><a class="accent" href="#">3 fotos</a></td></tr></tbody></table></div>
<div class="field" data-fix hidden><label for="ob">Observación</label><textarea id="ob" class="input" rows="2">Adjuntar protocolo de recepción del eje B.</textarea></div>
<div class="row"><button class="btn btn-primary" data-ok style="flex:1">Aprobar EP</button><button class="btn btn-secondary" data-corr style="flex:1">Observar</button></div></article>
<div class="stack">{card("Losa piso 8", f'<div class="losa">{losa_svg()}</div>{legend()}')}</div></div>'''
    return f'''<div class="app"><aside class="side"><img class="logo" src="{ctx.asset}bim-horizontal-negativo.svg" alt="Metabuild BIM"><div class="obra-sw"><b>{OBRA}</b><small>{OBRA_SUB}</small></div>
<nav class="nav"><a class="on" href="#">Avance</a><a href="#">Estados de pago<span class="badge">1</span></a><a href="#">Evidencias</a></nav>
<div class="bottom"><div class="sup"><div class="av">IT</div><div class="who">ITO de ejemplo<small>Mandante · ITO</small></div></div></div></aside>
<div class="main"><div class="top"><div><span class="crumb">{OBRA}</span><h1 class="h2">Vista de mandante · ITO</h1></div>{F}</div>
<div class="banner banner-readonly">Solo lectura. Ves el avance con su evidencia y revisas el estado de pago. No puedes pausar a BIMY ni cambiar dispositivos.</div><div class="content">{body}</div></div></div>'''

def s_pausa(ctx):
    confirm = f'''<div class="dlg-static"><div class="stack" style="gap:16px"><span class="k">Confirmar</span><h2 class="h2">¿Pausar BIMY en {OBRA}?</h2>
<div class="list sm"><div>Deja de proponer, avisar y actuar en todos los dispositivos. Solo observa.</div><div>En la radio responde «BIMY en pausa» y no da datos.</div><div>Las aprobaciones pendientes quedan congeladas; nada se ejecuta.</div><div>Bicho se detiene. La parada física del robot sigue disponible.</div></div>
<div class="field"><label for="mot">Motivo (opcional)</label><input id="mot" class="input" placeholder="Ej.: hormigonado, quiero revisar las reglas"></div>
<div class="dlg-actions"><button class="btn btn-primary">Pausar ahora</button><button class="btn btn-secondary">Cancelar</button></div></div></div>'''
    after = card("Así queda", f'''<div class="list sm"><div><b>Web:</b> franja arena en todas las pantallas y botón «Reanudar BIMY».</div><div><b>Radio, canal 7:</b> «BIMY en pausa. Solo observo.»</div><div><b>WhatsApp, grupo de terreno:</b> «Estoy en pausa: solo observo. Me reanuda el jefe de terreno.»</div><div><b>Dispositivos:</b> todos en «Observa» mientras dure la pausa; al reanudar vuelven a su nivel.</div><div><b>Quién reanuda:</b> jefe de terreno o administrador/a de obra. Queda en la bitácora.</div></div>''')
    body = f'<div class="grid2" style="align-items:start"><section class="stack"><span class="k">1 · Al apretar «Pausar BIMY»</span>{confirm}</section><section class="stack"><span class="k">2 · Después (esta pantalla ya está en pausa)</span>{after}</section></div>'
    return shell(ctx, "obra", "Pausa de BIMY", body, crumb=OBRA, paused=True)

def s_estados(ctx):
    sk = '<div class="stack" style="gap:10px"><div class="sk" style="height:18px;width:40%"></div><div class="sk" style="height:150px"></div><div class="sk" style="height:12px;width:80%"></div><div class="sk" style="height:12px;width:60%"></div></div>'
    cells = [
     ("Vacío · obra en vivo", f'<div class="stack" style="gap:12px;align-items:flex-start"><h3 class="h3">Aún no hay avance registrado</h3><p class="sm muted">BIMY necesita al menos un ojo. Conecta la cámara de la grúa o manda una foto al WhatsApp de BIMY con piso y eje.</p><a class="btn btn-primary" href="{ctx.href("disp","07-dispositivos.html")}">Conectar un dispositivo</a></div>'),
     ("Vacío · aprobaciones", '<div class="stack" style="gap:8px"><h3 class="h3">Nada espera tu aprobación</h3><p class="sm muted">Cuando BIMY proponga algo te llega aquí y por WhatsApp.</p></div>'),
     ("Cargando · losa por eje", sk),
     ("Cargando · botón", '<div class="row"><button class="btn btn-primary is-loading">Probar conexión</button><button class="btn btn-secondary is-loading">Reintentar</button></div><p class="note" style="margin-top:10px">Nunca más de 10 s sin respuesta: después pasa a error.</p>'),
     ("Error · integración", f'<div class="stack" style="gap:10px;align-items:flex-start">{chip("Clave vencida","error")}<p class="sm">No pude leer Calidad Cloud desde las 09:12. No se borró nada. Pide una clave nueva a la oficina técnica.</p><button class="btn btn-secondary btn-sm">Reintentar</button></div>'),
     ("Error · estación de radio", f'<div class="stack" style="gap:10px;align-items:flex-start">{chip("Sin audio","error")}<p class="sm">La radio del canal 7 no tiene a BIMY. Revisa el cable K1 y el computador de la oficina de faena.</p><button class="btn btn-secondary btn-sm">Probar audio</button></div>'),
     ("Error · no entendió (chat)", '<div class="wa-body" style="background:#101214;border-radius:12px"><div class="msg msg-user">bimy el d 8 q onda<span class="t">11:20</span></div><div class="msg msg-bimy">No te entendí. Escríbeme corto: qué necesitas y en qué piso y eje.<span class="t">11:20</span><div class="quick"><span>Avance</span><span>Plano</span><span>Bodega</span></div></div></div>'),
     ("Sin conexión", '<div class="banner banner-offline" style="border-radius:10px">Sin conexión. Lo que ves es de las 10:58.</div><p class="sm muted" style="margin-top:10px">BIMY no puede responder por radio ni WhatsApp. Las cámaras guardan fotos y se suben al volver internet. Las aprobaciones se deshabilitan.</p><button class="btn btn-primary is-disabled" disabled style="margin-top:10px">Aprobar</button>'),
     ("Sin jefe de terreno", '<div class="callout"><b>BIMY solo observa.</b> Esta obra no tiene jefe de terreno asignado. La oficina técnica lo asigna en Configuración.</div>'),
     ("Entrada · sin obras", '<div class="stack" style="gap:8px"><h3 class="h3">No encontramos obras para tu correo</h3><p class="sm muted">Pídele a la oficina técnica que te invite con este correo.</p><button class="btn btn-secondary">Usar otra cuenta de Google</button></div>'),
    ]
    body = '<div class="grid2">' + "".join(f'<section class="card"><div class="k" style="margin-bottom:14px">{t}</div>{b}</section>' for t, b in cells) + '</div>'
    return shell(ctx, "obra", "Estados: vacío, cargando, error y sin conexión", body, crumb="Referencia para desarrollo", offline=True)

def s_componentes(ctx):
    sec = lambda t, b, d="": f'<section class="card"><div class="card-head"><h2 class="h3">{t}</h2><span class="xs faint">{d}</span></div>{b}</section>'
    parts = [
     sec("Botón", '<div class="row"><button class="btn btn-primary">Primario</button><button class="btn btn-secondary">Secundario</button><button class="btn btn-ghost">Enlace</button><button class="btn btn-danger">Peligro</button><button class="btn btn-primary btn-sm">Pequeño</button><button class="btn btn-primary" disabled>Deshabilitado</button><button class="btn btn-primary is-loading">Cargando</button></div><p class="note" style="margin-top:12px">Texto negro sobre naranja (9,93:1). Nunca blanco sobre naranja (2,11:1). Alto mínimo 44 px.</p>', ".btn · .btn-primary · .btn-secondary · .btn-ghost · .btn-danger · .btn-sm · :disabled · .is-loading"),
     sec("Chip de estado", '<div class="row">' + chip("En línea","ok") + chip("Revisar","warn") + chip("Error","error") + '<span class="chip chip-wait"><i></i>Espera tu OK</span>' + chip("Apagado","off") + '</div><div class="row" style="margin-top:12px">' + "".join(f'<span class="chip chip-{k}"><i></i>{l}</span>' for l, k in EST.values()) + '</div>', ".chip-ok · -warn · -error · -wait · -off · conectores: -native · -api · -file · -deal · -map"),
     sec("Estado de elemento", legend(), ".st-pendiente · -moldaje · -fierro · -hormigon · -duda"),
     sec("Tarjeta", f'<div class="grid2"><div class="card" style="background:var(--bimy-surface-2)">Normal</div><div class="card is-selected" style="background:var(--bimy-surface-2)">Seleccionada</div><div class="card-inset">Inset</div><div class="callout"><b>Callout alerta.</b> Texto.</div><div class="callout-ok"><b>Callout ok.</b> Texto.</div><div class="callout-neutral">Callout neutro.</div></div>', ".card · .is-selected · .card-inset · .callout · .callout-ok · .callout-neutral"),
     sec("Tarjeta de elemento", f'<div class="stack" style="gap:8px"><a class="el" href="{ctx.href("elem","04-elemento.html")}"><span class="eje">B</span><div><b>Losa piso 8 · eje B</b><small>IfcSlab · {GUID_B}</small></div><span class="st st-fierro">Fierro</span></a><a class="el is-conflict" href="#"><span class="eje">C</span><div><b>Losa piso 8 · eje C</b><small>Grúa: moldaje · teléfono: fierro</small></div><span class="st st-duda">En duda</span></a></div>', ".el · .is-conflict"),
     sec("Burbuja de chat", f'<div class="wa-body" style="background:#101214;border-radius:12px"><div class="msg msg-user">Mensaje de una persona<span class="t">10:48</span></div><div class="msg msg-bimy">Mensaje de BIMY<span class="t">10:48</span><div class="quick"><span>Sí</span><span>Corregir</span></div></div><div class="msg msg-bimy"><div class="doc"><span class="pdf">PDF</span><div><b>E-08 · Vigas piso 8</b><small>Documento</small></div></div>Con documento<span class="t">10:43</span></div><div class="msg msg-bimy is-pending">Enviando…<span class="t">reloj</span></div><div class="msg msg-bimy is-error">No se pudo enviar. Reintento en 30 s.<span class="t">!</span></div><span class="sys">Mensaje de sistema</span></div>', ".msg-user · .msg-bimy · .is-pending · .is-error · .doc · .photo · .quick · .sys"),
     sec("Registro de conversación", '<div class="log" style="border:0;padding:0"><span class="ch">' + icon("radio") + '</span><div><div class="meta">Radio · canal 7 · 10:42 · voz sin identificar</div><p class="line"><span class="who">Voz</span>' + wave() + '«BIMY, detalle viga eje B piso 8.»<span class="conf">confianza 0,82</span></p><p class="line bimy"><span class="who">BIMY</span>«Entendí: detalle de la viga del eje B, piso 8. ¿Correcto?»</p></div></div>', ".log · .line · .bimy · .conf · .wave"),
     sec("Fila de bitácora", f'<div class="audit is-human" style="border:0"><span class="when">11:42</span><span class="who"><b>{JT[1]}</b><small>{JT[2]}</small></span><span class="what">Aprobó la compra de cemento</span><span class="ev"><a href="#">Foto B1</a></span></div><div class="audit"><span class="when">11:31</span><span class="who"><b>BIMY</b><small>Agente</small></span><span class="what">Registró eje B en «fierro»</span><span class="ev"><a href="#">3 fotos</a></span></div>', ".audit · .is-human"),
     sec("Selector de autonomía", '<div class="seg" data-seg data-level="3"></div><p class="seg-explain"></p><div style="height:14px"></div><div class="seg" data-seg data-level="1" data-readonly></div><p class="seg-explain"></p>', "[data-seg] · data-level 1-4 · data-readonly"),
     sec("Tarjeta de conector", '<div class="conns" style="background:var(--bimy-bg);padding:12px;border-radius:12px">' + conn_card(CONNS[0]) + conn_card(CONNS[1]) + conn_card(CONNS[4]) + conn_card(CONNS[7]) + conn_card(CONNS[-1]) + '</div>', ".conn · 5 estados honestos"),
     sec("Campo y diálogo Conectar", '<div class="grid2" style="align-items:start"><div class="stack"><div class="field"><label>Normal</label><input class="input" placeholder="Pega la clave"></div><div class="field"><label>Error</label><input class="input is-error" value="abc"><span class="note" style="color:var(--bimy-conflicto)">La clave no tiene el formato esperado.</span></div></div>' + dlg_conectar(static=True) + '</div>', ".field · .input · .is-error · dialog.dlg"),
     sec("Cargando (skeleton)", '<div class="sk" style="height:60px"></div>', ".sk · respeta prefers-reduced-motion"),
    ]
    return shell(ctx, "obra", "Componentes", '<div class="stack">' + "".join(parts) + '</div>', crumb="Sistema de diseño · referencia")

# ------------------------------------------------------------------ 16 · Ajustes de BIMY (estilo Instinct)
# conectores de ajustes: (monograma, nombre, qué lee BIMY, estado honesto, línea de estado, botón, conectado)
#   estado → botón: api = «Conectar» · file = «Subir archivo» · deal/map = «Pedir acceso» · conectado = «Desconectar»
AJ_CONNS = [
 ("MB", "Metabuild BIM", "Modelo IFC, partidas y avance por elemento de esta obra. Aquí BIMY registra lo que ve.", "native", "Conectado · nativo · sincronizado hace 2 min", "Desconectar", True),
 ("CC", "Calidad Cloud", "Partidas, fichas y revisiones de calidad, unidades y hormigón.", "api", "API pública verificada · clave de la constructora · solo lectura", "Conectar", False),
 ("iC", "iConstruye", "Recepción de materiales, pedidos y órdenes de compra.", "api", "API pública verificada · OAuth2 · solo lectura por defecto", "Conectar", False),
 ("AD", "Autodesk · Revit, AutoCAD, Navisworks", "Modelos, planos e issues publicados en la nube de Autodesk (Docs / Construction Cloud).", "api", "API pública verificada · requiere el hub de la constructora · el archivo tiene que estar en la nube", "Conectar", False),
 ("PC", "Procore", "Observaciones, daily logs, RFIs e inspecciones.", "api", "API pública verificada · sandbox por confirmar · poco usado en Chile", "Conectar", False),
 ("DX", "Dalux", "Observaciones y planos de la obra.", "deal", "Por acuerdo con el proveedor · licencia empresa · la clave la entrega su equipo", "Pedir acceso", False),
 ("FO", "Foco en Obra", "Last Planner, avance y prevención.", "deal", "Por acuerdo con el proveedor · declara integraciones, sin documentación pública", "Pedir acceso", False),
 ("iB", "iBuilder", "Por confirmar: todavía no sabemos qué expone.", "map", "Por mapear · no está en el Mapa ConTech ni en el research 08", "Pedir acceso", False),
 ("AC", "ArchiCAD", "El modelo, exportado a IFC desde ArchiCAD.", "file", "Por archivo IFC · sin conexión directa", "Subir archivo", False),
 ("RV", "Revit y Navisworks de escritorio", "El modelo exportado a IFC. NWC y NWD son formatos cerrados: lector por confirmar.", "file", "Por archivo IFC · NWC por confirmar · sin conexión directa", "Subir archivo", False),
 ("TA", "Talana", "Turnos y reloj control, solo totales por cuadrilla.", "api", "API pública verificada · token por empresa · solo lectura", "Conectar", False),
 ("GV", "GeoVictoria", "Marcas de asistencia agregadas por cuadrilla.", "api", "API pública (GV3, doc de 2021) · confirmar versión vigente · solo lectura", "Conectar", False),
 ("BK", "Buk", "Marcaciones y turnos agregados por cuadrilla.", "deal", "Por acuerdo con el proveedor · documentación no oficial", "Pedir acceso", False),
]

def aj_icon(name, cls="aj-ic"):
    return f'<span class="{cls}">{icon(name)}</span>'

def tg(on, label, locked=False):
    return (f'<button class="tg" role="switch" aria-checked="{str(on).lower()}" aria-label="{html.escape(label)}"'
            + (' disabled aria-disabled="true"' if locked else '') + '><i></i></button>')

def s_ajustes(ctx, claro=False):
    def row(ic, t, d, act="", extra=""):
        return f'<div class="aj-row">{ic}<div class="aj-tx"><b>{t}</b><span>{d}</span>{extra}</div>{act}</div>'
    arrow = f'<span class="aj-arrow">{icon("chev")}</span>'
    contacto = "".join(f'<a class="aj-row aj-link" href="{h}">{aj_icon(i)}<div class="aj-tx"><b>{t}</b><span>{d}</span></div>{arrow}</a>' for i, t, d, h in [
        ("radio", "Radio", "Canal 7 FRS · estación base «Oficina de faena» · «BIMY, …» y hablas", ctx.href("radio", "06-estacion-radio.html")),
        ("chat", "WhatsApp", "+56 9 1234 5678 · ficticio · fotos, planos y aprobaciones con un «sí»", ctx.href("conv", "05-conversaciones.html")),
        ("mail", "Correo", "obra.lasacacias@bimy.ejemplo · ficticio · reportes y documentos", "#"),
        ("call", "Llamada de voz", "Mismo número de WhatsApp · BIMY contesta con las reglas de la radio", "#")])
    cuenta = "".join(f'<div class="aj-row aj-kv"><div class="aj-tx"><span>{k}</span><b>{v}</b><span>{n}</span></div>{a}</div>' for k, v, n, a in [
        ("Nombre", JT[1], "andres.soto@constructora.ejemplo · viene de tu cuenta de Google", ""),
        ("Rol", "Jefe de terreno", "Dueño de BIMY en esta obra · lo confirma la oficina técnica", ""),
        ("Obra", OBRA, OBRA_SUB, f'<a class="btn btn-secondary btn-sm" href="{ctx.href("rol", "02-obra-y-rol.html")}">Cambiar</a>')])
    perm = f'<span class="aj-perm"><span>{icon("eye")}Lee</span><span>{icon("pen")}Escribe con tu aprobación</span></span>'
    def conn_row(c):
        mono, n, lee, st, line, btn, on = c
        tile = (f'<span class="mono mono-mb"><img src="{ctx.asset}bim-isotipo-color.svg" alt=""></span>' if mono == "MB"
                else f'<span class="mono" aria-hidden="true">{mono}</span>')
        cls = "btn btn-primary btn-sm" if btn == "Conectar" else "btn btn-secondary btn-sm"
        extra = f'<em class="aj-st aj-st-{st}">{line}</em>' + (perm if on else "")
        return f'<div class="aj-row aj-conn">{tile}<div class="aj-tx"><b>{n}</b><span>BIMY lee: {lee}</span>{extra}</div><button class="{cls}">{btn}</button></div>'
    conectados = "".join(conn_row(c) for c in AJ_CONNS if c[6])
    disponibles = "".join(conn_row(c) for c in AJ_CONNS if not c[6])
    datos = (row("", "Usar los datos de esta obra para mejorar BIMY", "Apagado por defecto. Si lo enciendes, solo fotos y textos ya difuminados, sin nombres. Lo puedes apagar cuando quieras.", tg(False, "Usar los datos de esta obra para mejorar BIMY"))
             + row("", "Difuminar rostros y patentes", f'Siempre encendido. Se aplica antes de guardar cualquier imagen; nadie lo puede apagar.', tg(True, "Difuminar rostros y patentes (bloqueado)", locked=True), f'<em class="aj-lock">{icon("lock")}Bloqueado por regla fija</em>')
             + row("", "Retención de imágenes", "Pasado el plazo se borran. Las fotos que respaldan un estado de pago aprobado quedan con ese estado de pago.",
                   extra='<div class="aj-pills" role="radiogroup" aria-label="Retención de imágenes" data-pills><button role="radio" aria-checked="false">30 días</button><button role="radio" aria-checked="true" class="on">90 días</button><button role="radio" aria-checked="false">180 días</button></div>'))
    datos = datos.replace('<div class="aj-row"><div class="aj-tx">', '<div class="aj-row aj-row-noic"><div class="aj-tx">')
    gestion = (f'<div class="aj-row aj-act">{aj_icon("pause")}<div class="aj-tx"><b>Pausar BIMY</b><span>Deja de proponer, avisar y actuar en todos los dispositivos. Solo observa. Te reanuda el jefe de terreno o administración.</span></div><button class="btn btn-secondary btn-sm aj-pause" aria-pressed="false" data-pause>Pausar BIMY</button></div>'
               + f'<div class="aj-row aj-act">{aj_icon("down")}<div class="aj-tx"><b>Exportar bitácora</b><span>Todo lo que BIMY y las personas hicieron en esta obra, con evidencia. CSV.</span></div><a class="btn btn-secondary btn-sm" href="{ctx.href("bitacora", "10-bitacora.html")}">Exportar</a></div>'
               + f'<div class="aj-row aj-act">{aj_icon("trash", "aj-ic aj-ic-danger")}<div class="aj-tx"><b>Borrar datos externos</b><span>Borra lo que BIMY trajo desde los conectores. No borra nada en el otro sistema ni la bitácora (no se edita ni se borra). Pide confirmación.</span></div><button class="btn btn-danger btn-sm">Borrar</button></div>')
    secs = [("contacto", "Contactar a BIMY", contacto), ("cuenta", "Tu cuenta", cuenta),
            ("conectores", "Conectores", f'<p class="aj-note">Lo que BIMY puede leer de los sistemas de la obra. Todo parte en solo lectura; escribir siempre espera tu «sí». Solo Metabuild BIM está conectado en esta obra: el resto dice exactamente cómo se conectaría.</p><h3 class="aj-sub">En esta obra</h3><div class="aj-list">{conectados}</div><h3 class="aj-sub">Disponibles</h3><div class="aj-list">{disponibles}</div>'),
            ("datos", "Control de datos", datos), ("gestion", "Gestión", gestion)]
    body_secs = "".join(f'<section class="aj-sec" id="aj-{i}"><h2 class="aj-h">{t}</h2>{"" if i == "conectores" else "<div class=aj-list>"}{b}{"" if i == "conectores" else "</div>"}</section>' for i, t, b in secs)
    idx = "".join(f'<a href="#aj-{i}">{t}</a>' for i, t, _ in secs)
    tabs = [("obra", "Obra", ctx.href("obra", "03-obra-en-vivo.html"), ""), ("chat", "Conversaciones", ctx.href("conv", "05-conversaciones.html"), ""),
            ("check", "Aprobaciones", ctx.href("aprob", "09-aprobaciones.html"), "2"), ("gear", "Ajustes", "#", "")]
    tabbar = '<nav class="tabbar" aria-label="Secciones">' + "".join(
        f'<a href="{h}" class="{"on" if l == "Ajustes" else ""}"{" aria-current=page" if l == "Ajustes" else ""}>{icon(i)}<span>{l}</span>{f"<b class=badge>{b}</b>" if b else ""}</a>' for i, l, h, b in tabs) + '</nav>'
    logo = "bim-horizontal-positivo.svg" if claro else "bim-horizontal-negativo.svg"
    tema = ('Variante clara · propuesta para que Sol elija. Tokens del tema claro inferidos de la paleta BIM, no están en el manual.' if claro
            else 'Tema oscuro, como el resto del kit.')
    return f'''<div class="aj{' theme-claro' if claro else ''}">
<header class="aj-top"><img class="aj-logo" src="{ctx.asset}{logo}" alt="Metabuild BIM"><span class="row"><span class="status-bimy" data-status>BIMY activo</span><button class="pause" aria-pressed="false" data-pause>Pausar BIMY</button></span></header>
<div class="banner banner-pause">BIMY en pausa: solo observa. No propone, no avisa y no actúa hasta que el jefe de terreno lo reanude. Queda en la bitácora.</div>
<div class="aj-wrap"><aside class="aj-side"><h1 class="aj-title">Ajustes</h1><p class="aj-lead">{OBRA} · {JT[1]}, {JT[2].lower()}</p><nav class="aj-idx" aria-label="Secciones de ajustes">{idx}</nav><p class="aj-note">{tema}</p>{F}</aside>
<main class="aj-main">{body_secs}</main></div>{tabbar}</div>'''

SCREENS = [
 ("01-entrada", "Entrada con Google", s_entrada, "Crítica"),
 ("02-obra-y-rol", "Elegir obra y rol", s_rol, "Crítica"),
 ("03-obra-en-vivo", "Obra en vivo · losa por eje y tres ojos", s_obra, "Crítica"),
 ("04-elemento", "Detalle de elemento", s_elemento, "Crítica"),
 ("05-conversaciones", "Conversaciones · radio + WhatsApp", s_conv, "Crítica"),
 ("06-estacion-radio", "Estación base de radio", s_radio, "Crítica si se hace el momento radio"),
 ("07-dispositivos", "Dispositivos y autonomía", s_disp, "Importante"),
 ("08-integraciones", "Integraciones", s_integ, "Importante (lámina y un conector real)"),
 ("09-aprobaciones", "Aprobaciones · EP y compra", s_aprob, "Crítica"),
 ("10-bitacora", "Bitácora", s_bitacora, "Importante"),
 ("11-alertas", "Alertas de zona", s_alertas, "Condicionada (momento de riesgo)"),
 ("12-configuracion", "Configuración de la obra", s_config, "Opcional"),
 ("13-mandante-ito", "Vista mandante · ITO", s_mandante, "Opcional"),
 ("14-pausa", "Pausa de BIMY", s_pausa, "Crítica"),
 ("15-estados", "Estados vacío, cargando, error, sin conexión", s_estados, "Importante"),
 ("16-ajustes", "Ajustes de BIMY · oscuro", s_ajustes, "Opcional (estilo Instinct)"),
 ("16-ajustes-claro", "Ajustes de BIMY · variante clara para Sol", lambda ctx: s_ajustes(ctx, claro=True), "Opcional · elige Sol"),
]

def page(title, body, ctx, css_links, js_src, inline_css=None, inline_js=None, kitbar=True, num="", alt=""):
    head_css = f"<style>{inline_css}</style>" if inline_css else "".join(f'<link rel="stylesheet" href="{h}">' for h in css_links)
    js = f"<script>{inline_js}</script>" if inline_js else f'<script src="{js_src}"></script>'
    bar = f'<div class="kitbar"><span>BIMY UI kit · {num} {title} · datos ficticios · v{FECHA}</span><span class="row">{alt}<a href="../index.html">← Índice</a></span></div>' if kitbar else ""
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>BIMY · {title}</title>{head_css}</head><body>{DEFS}{bar}{body}{js}</body></html>'''

def build_kit():
    ctx = Ctx("../assets/", {"rol": "02-obra-y-rol.html", "elem": "04-elemento.html"})
    css = ["../assets/tokens.css", "../assets/bimy.css"]
    for fid, title, fn, prio in SCREENS:
        with open(os.path.join(KIT, "pantallas", fid + ".html"), "w") as f:
            alt = {"16-ajustes": '<a href="16-ajustes-claro.html">Ver variante clara</a>', "16-ajustes-claro": '<a href="16-ajustes.html">Ver tema oscuro</a>'}.get(fid, "")
            f.write(page(title, fn(ctx), ctx, css, "../assets/bimy.js", num=fid[:2], alt=alt))
    with open(os.path.join(KIT, "componentes.html"), "w") as f:
        c2 = Ctx("assets/", {k: "pantallas/" + v for k, v in [("rol","02-obra-y-rol.html"),("elem","04-elemento.html"),("disp","07-dispositivos.html")]})
        f.write(page("Componentes", s_componentes(c2), c2, ["assets/tokens.css", "assets/bimy.css"], "assets/bimy.js", kitbar=False))
    # índice
    cards = "".join(f'''<a class="card" style="padding:16px;text-decoration:none;display:flex;flex-direction:column;gap:12px" href="pantallas/{fid}.html">
<img src="capturas/{fid}-1440.png" alt="Captura de {title}" style="border-radius:10px;aspect-ratio:16/10;object-fit:cover;object-position:top;background:#0b0c0d">
<div><span class="k accent">{fid[:2]}</span><div class="b">{title}</div><div class="xs faint">Hack: {prio}</div></div>
<div class="row xs"><span class="accent b">Abrir</span><span class="faint">· capturas 1440 y 390 en capturas/</span></div></a>''' for fid, title, _, prio in SCREENS)
    idx = f'''<div style="max-width:1240px;margin:0 auto;padding:56px 24px 80px" class="stack">
<img src="assets/bim-horizontal-negativo.svg" alt="Metabuild BIM" style="height:30px;width:auto;align-self:flex-start">
<div><h1 class="h1" style="font-size:40px">BIMY · UI kit para el hack</h1><p class="muted" style="max-width:760px;margin-top:10px">Pantallas de referencia para construir sin rediseñar. Es diseño, no código de producto: HTML estático + especificaciones. Datos ficticios. Se declara el 15-dic como estado inicial. Producido por MEBY · Diseñador (IA), {FECHA}; sin revisión de Sol ni aprobación de Rodrigo.</p></div>
<div class="row"><a class="btn btn-primary" href="HANDOFF.md">HANDOFF.md</a><a class="btn btn-secondary" href="flujos/FLUJOS-WHATSAPP-Y-RADIO.md">Flujos de WhatsApp y radio</a><a class="btn btn-secondary" href="componentes.html">Componentes</a><a class="btn btn-secondary" href="tokens.json">tokens.json</a><a class="btn btn-secondary" href="tokens.css">tokens.css</a></div>
<div class="grid3">{cards}</div></div>'''
    with open(os.path.join(KIT, "index.html"), "w") as f:
        f.write(page("Índice", idx, ctx, ["assets/tokens.css", "assets/bimy.css"], "assets/bimy.js", kitbar=False))

def build_v2(tokens_css):
    css = tokens_css + open(os.path.join(KIT, "assets", "bimy.css")).read().replace("url(montserrat", "url(../assets/montserrat")
    css += """
.doc{max-width:1280px;margin:0 auto;padding:0 32px}
.doc-head{padding:64px 0 36px;border-bottom:1px solid var(--bimy-line)}
.doc-head h1{font-size:44px;font-weight:700;letter-spacing:-.02em;line-height:1.1;margin:40px 0 14px;max-width:880px}
.doc-head h1 em{font-style:normal;color:var(--bimy-ambar)}
.doc-index{display:flex;gap:8px;flex-wrap:wrap;margin-top:28px}
.doc-index a{font-size:13px;font-weight:600;padding:8px 14px;border-radius:999px;background:var(--bimy-surface);text-decoration:none}
.doc-index a span{color:var(--bimy-ambar);margin-right:6px}
.v-sec{padding:88px 0 0}
.v-head{display:grid;grid-template-columns:72px 1fr;gap:6px 24px;margin-bottom:28px}
.v-head .n{font-weight:700;color:var(--bimy-ambar);padding-top:8px}
.v-head p{grid-column:2;color:var(--bimy-fg-muted);max-width:780px}
.frame{border:1px solid var(--bimy-line-strong);border-radius:20px;overflow:hidden}
.frame .app{min-height:0}
.frame .side{position:static;height:auto}
.frame .auth{min-height:0}
.doc-head .chip{white-space:normal}
.new{display:inline-block;font-size:11px;font-weight:700;color:#000;background:var(--bimy-ambar);border-radius:6px;padding:2px 7px;margin-left:10px;vertical-align:middle}
.doc-foot{margin-top:110px;padding:36px 0 64px;border-top:1px solid var(--bimy-line);display:grid;grid-template-columns:repeat(3,1fr);gap:28px;font-size:13px;color:var(--bimy-fg-faint)}
.doc-foot b{display:block;color:var(--bimy-fg);margin-bottom:6px}
@media (max-width:760px){.doc{padding:0 12px}.doc-head h1{font-size:28px}.v-head{grid-template-columns:1fr}.v-head p{grid-column:1}.frame{border-radius:14px}.doc-foot{grid-template-columns:1fr}.v-sec{padding:60px 0 0}}
"""
    js = open(os.path.join(KIT, "assets", "bimy.js")).read()
    hrefs = {"obra": "#v-obra", "conv": "#v-conv", "disp": "#v-disp", "integ": "#v-integ", "aprob": "#v-aprob", "rol": "#v-entrada", "elem": "../../ui-kit/pantallas/04-elemento.html"}
    for k, _, f, _ in NAV:
        hrefs.setdefault(k, "../../ui-kit/pantallas/" + f)
    ctx = Ctx("../assets/", hrefs)
    secs = [
     ("v-entrada", "01", "Entrada", "«Continuar con Google», obra y rol. El dueño de BIMY en la obra es el <b>jefe de terreno</b>; la configura la oficina técnica.", f'<div class="grid2" style="align-items:stretch">{s_entrada(ctx)}{s_rol(ctx)}</div>'.replace('class="auth-steps"', 'class="auth-steps" style="grid-template-columns:1fr"'), False),
     ("v-obra", "02", "Obra en vivo · un avance, tres ojos", "La losa del piso 8 por eje (moldaje, fierro, hormigón) y las tres fuentes: cámara de grúa, Bicho y teléfono. BIMY concilia y pregunta cuando no coinciden. La bodega queda como tarjeta secundaria.", s_obra(ctx), False),
     ("v-conv", "03", "Conversaciones · radio y WhatsApp", "La radio es el canal principal: «BIMY, detalle viga eje B piso 8» → respuesta por radio y la lámina por WhatsApp.", s_conv(ctx), True),
     ("v-disp", "04", "Dispositivos · con la estación base de radio", "Canal FRS, estado y últimas consultas transcritas. Cada dispositivo con «cuándo actúa» y su nivel de autonomía.", s_disp(ctx), False),
     ("v-integ", "05", "Integraciones", "Catálogo honesto basado en el Mapa ConTech (CChC) y el research 08. Filtros por categoría; «Conectar» pide clave y parte en solo lectura (pruébalo).", s_integ(ctx), True),
     ("v-aprob", "06", "Aprobaciones", "Borrador de estado de pago con evidencia de los tres ojos y compra de cemento. Aprueba el jefe de terreno.", s_aprob(ctx), False),
    ]
    body = f'''<div class="doc"><header class="doc-head"><div class="between"><img src="../assets/bim-horizontal-negativo.svg" alt="Metabuild BIM" style="height:32px;width:auto"><span class="chip"><i style="background:var(--bimy-ambar)"></i>Wireframes v2 · {FECHA} · borrador para Sol · datos ficticios</span></div>
<h1>BIMY vive en tu obra.<br><em>El jefe de terreno manda.</em></h1>
<p class="muted" style="font-size:18px;max-width:760px">Cambios desde la v1: jefe de terreno como dueño, demo «un avance, tres ojos», radio como canal principal y dos vistas nuevas: Conversaciones e Integraciones. Todas las pantallas del kit están en <a class="accent" href="../../ui-kit/index.html">ui-kit/</a>.</p>
<nav class="doc-index">''' + "".join(f'<a href="#{i}"><span>{n}</span>{t}</a>' for i, n, t, _, _, _ in secs) + '</nav></header>' + "".join(
        f'<section class="v-sec" id="{i}"><div class="v-head"><div class="n">{n}</div><h2 class="h1">{t}{"<span class=new>Nueva</span>" if new else ""}</h2><p>{d}</p></div><div class="frame">{b}</div></section>' for i, n, t, d, b, new in secs) + f'''
<footer class="doc-foot"><div><b>Fuentes</b>bimy/PLAN.md (27-nov noche) · arquitectura/BIMY-COMO-INSTINCT.md · research/08-mapa-contech-integraciones.md · tokens Metabuild BIM.</div><div><b>Datos</b>Obra, personas, montos, GUID y conteos son ficticios. Sin logos de marcas: nombres en tipografía. Fotos dibujadas, no capturas.</div><div><b>Estado</b>MEBY · Diseñador (IA). Sin revisión de Sol ni OK de Rodrigo. No publicar.</div></footer></div>'''
    os.makedirs(V2, exist_ok=True)
    with open(os.path.join(V2, "index.html"), "w") as f:
        f.write(page("Wireframes v2", body, ctx, [], "", inline_css=css, inline_js=js, kitbar=False))

if __name__ == "__main__":
    t = write_tokens()
    build_kit()
    build_v2(t)
    print("ok:", len(SCREENS), "pantallas")
