# Loop de conocimiento de Alertín — protocolo

Objetivo: que Alertín (el agente de obra) sepa construcción «puro y duro»: normativa chilena, oficio y jerga de obra, industria chilena (CChC, CDT, MINVU, Planbim), desarrollo inmobiliario y literatura científica. Arrancó el 27-nov-2026 11:04 por pedido de Rodrigo (4 h autónomas, luego sigue a pedido).

## Ciclo (cada vuelta)
1. Tomar de `BACKLOG.md` los siguientes 4 temas `[ ]` con mayor prioridad (P0 > P1 > P2), marcarlos `[~]`.
2. Lanzar 4 investigadores en paralelo, uno por tema, con la plantilla de abajo.
3. Cada 3.ª vuelta, en vez de un tema, lanzar 1 verificador (especialista openBIM o revisión de código) que revisa 5 fichas al azar contra la fuente y deja `verificacion/AAAA-MM-DD-HHMM.md` con correcciones aplicadas.
4. Al volver: marcar `[x]`, sumar al backlog los temas nuevos que propuso cada ficha (sin duplicar), regenerar `INDICE.md` (script `indice.py`), anotar la vuelta en `BITACORA.md`.
5. Repetir.

## Archivos por tema (cada agente escribe SOLO sus archivos, nunca los compartidos)
- `fichas/<area>/<slug>.md` — la ficha (plantilla abajo).
- `preguntas-eval/<slug>.jsonl` — 5 a 10 preguntas con respuesta de referencia y fuente: `{"q","a","fuente","dificultad":"basica|media|experta","critica":bool}`.
- `glosario/<slug>.md` — términos de jerga/tecnicismos: `- **término**: definición (contexto chileno). Fuente.`

## Plantilla de ficha
```
# <Título>
Área: <normativa|industria-chile|oficio|ciencia|proyectos|inmobiliario> · Fecha: AAAA-MM-DD · Confianza: alta|media|baja
## En una frase
## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
## Detalle técnico (cifras, artículos, procedimientos, con [V] fuente+fecha o [I])
## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
## Errores comunes y trampas
## Fuentes (URL, fecha de consulta)
## Temas nuevos que abrió esta ficha (para el backlog)
```

## Reglas
- Fuentes primarias primero: LeyChile/BCN, Diario Oficial, MINVU, DT, SUSESO, CChC, CDT, Planbim, INE, Banco Central; literatura vía Semantic Scholar, OpenAlex, Crossref, arXiv, SciELO (Web of Science requiere suscripción: no hay acceso).
- Normas NCh del INN: solo metadatos, alcance y ficha propia; **no copiar texto** (derechos del INN).
- Cifras de proveedores marcadas «(vendedor)». Nada de cifras como verdad sin fuente.
- Español de Chile, con la jerga de obra real. Leyes citadas con número y artículo.
- No tocar código de la demo del hack (se construye en el evento).

## Si se agota la búsqueda web (visto 27-nov ~12:10)
- ⛔ NO usar contraloria.cl/apibusca ni el Diario Oficial por script: su robots.txt lo prohíbe (verificado 27-nov, arquitectura/VIGIA-NORMATIVO.md). Leer dictámenes solo a mano o con autorización. Respetar robots.txt y usar un User-Agent honesto.
- ⛔ NO usar la API export.arxiv.org por script: su robots.txt prohíbe todo (verificado 28-nov). Leer papers de arXiv por la página abs/pdf a mano o vía Semantic Scholar/OpenAlex.
- ⛔ NO acceder a cdt.cl ni cms.cdt.cl (biblioteca CDT) por script ni con agentes: su robots.txt bloquea ClaudeBot, anthropic-ai y Claude-Web en todo el sitio y declara ai-train=no (verificado 28-nov). Cambiar de User-Agent para entrar NO está permitido. Documentos CDT: solo si Rodrigo los descarga a mano; citar con metadatos y redacción propia.
- ⛔ NO usar ecommerce.inn.cl/search? por script ni con agentes: su robots.txt lo prohíbe (verificado 28-nov). Las fichas de producto del INN solo a mano.
Usar en este orden: `mcp__exa__web_search_exa` / `mcp__exa__web_fetch_exa`, WebFetch directo a URLs primarias conocidas (bcn.cl/leychile, minvu.cl, dt.gob.cl, suseso.cl, cchc.cl, cdt.cl, construye2025.cl), curl a APIs abiertas (api.crossref.org, api.openalex.org con espera ante 429).
