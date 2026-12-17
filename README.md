# Alertín · repo del equipo (privado)

**Un solo repo para todo.** Se trabaja en `dev`; `main` queda para lo que se presenta. Rama por tema → PR a `dev`.
Aquí quedó unificado el repo de preparación `alertin-hack` (main + sus 9 ramas). Resumen interactivo: `artifact/index.html`.
Lo último: [`equipo/AL-16-DIC.md`](equipo/AL-16-DIC.md).

> Bases del hack: lo que corre en la demo se escribe en el evento (18-20 dic) con commits con hora; lo preparado se
> declara. Por eso el código del evento va en `hack/`, y todo lo demás es preparación declarada.

---

# Alertín · Hack 2026 CChC

**Equipo Alertín** (Rodrigo Requena · Vicente Rosales · Martín Aguilar) · Track **Agentes para la obra** · 18-20 dic 2026.

Alertín es **el agente de obra**. Le da un cerebro a la radio que la obra ya usa: un módulo va entre el walkie-talkie y su
micrófono de solapa. Aprietas **CONSULTA**, preguntas por voz y Alertín te responde por el parlante de esa radio, sin
transmitir a la cuadrilla. El detalle (plano, foto, tabla) llega por WhatsApp. Con **REPORTE** informas avance por voz, y
una persona lo aprueba. **Alertín propone; una persona decide.**

> Repo de trabajo del equipo. Es privado: no lo compartas fuera del equipo sin conversarlo.
> Todo lo que aquí dice «producto», «cliente» u «obra» es material de preparación o ficticio.

## Cómo funciona

1. **Login con Google.** Cada persona entra con su cuenta de Google.
2. **Autenticación por proyecto.** Se elige la obra; los permisos y los datos quedan aislados por obra.
3. **Conectores MCP de solo lectura.** La obra conecta las plataformas que ya usa (modelo BIM, calidad, programación,
   planos, documentos) con un conector MCP cada una. Alertín lee; no escribe en ellas.
4. **Subagentes por especialidad.** Alertín crea un subagente por especialidad (fierro, moldaje, hormigón, tabiquería…).
   Cada uno consulta en tiempo real esas plataformas vía MCP y responde con su fuente (plano, lámina, eje, ficha).
5. **Las personas nutren a los subagentes.** El maestro o el jefe de terreno explica una vez cómo se hace en esa obra, se
   graba, se transcribe y una persona lo revisa antes de que quede como conocimiento del subagente.
6. **Salidas.** Voz corta al parlante de la radio que preguntó y el detalle por WhatsApp (proveedor de WhatsApp a definir).

## Por dónde empezar (15 minutos)

> **Para el hack:** [`REFERENCIA-HACK.md`](REFERENCIA-HACK.md) + el prototipo navegable en `landing/app/` (`https://conectores.alertin.cl/app`). En el evento se abre un repo nuevo y se reconstruye con esto como referencia.

1. [`CONTEXTO-EQUIPO.md`](CONTEXTO-EQUIPO.md): qué decidimos en las reuniones del 5 y 6 de diciembre, qué falta decidir y quién hace qué.
2. [`PROPUESTA-ORQUESTACION.md`](PROPUESTA-ORQUESTACION.md): cómo se arma Alertín (orquestador + subagentes por especialidad + conectores MCP). **Vicente: esta es para ti, critícala.**
   - [`ORQUESTACION-LANGGRAPH.md`](ORQUESTACION-LANGGRAPH.md): el camino C desarrollado (LangGraph): elenco, flujos, permisos y tiempos.
3. [`sitio/`](sitio/): la landing simple y animada de Alertín para **alertin.cl** (una página estática, se publica tal cual).
4. [`landing/`](landing/): la landing con los **107 conectores** (79 fichas de Chile del Mapa ConTech + 28 plataformas fuera del mapa), la sección «Cómo se conecta» y un modal de demostración que no hace llamadas.
5. [`conocimiento/`](conocimiento/): investigación aportada para el hack (ver abajo).

## Qué hay en `conocimiento/`

Investigación y material que aportamos para el hack, preparado desde el 27-nov. Se declara el 15-dic como trabajo previo.

| Carpeta | Qué es |
|---|---|
| `PLAN.md` | Plan previo (27-28 nov), anterior al modelo vigente: el foco era la cámara bajo la grúa. Histórico |
| `arquitectura/` | Capas del agente, conectores MCP, plan de entrenamiento, vigía normativo, guiones de radio y WhatsApp |
| `research/` | 10 informes: estado del arte de agentes en construcción, mercado y competencia en Chile, normativa, **mapa ConTech y APIs** (`08`), dispositivos y presupuesto (`09`), identidad por radio y biometría (`10`) |
| `conocimiento/` | ~160 fichas (normativa chilena, DT, OGUC, buenas prácticas de obra), glosario y preguntas de evaluación |
| `corpus-legal/` | Textos fuente de la normativa (DS 594, DS 44, OGUC, Ley 21.442…) para citar con artículo |
| `evals/` | Conjuntos de preguntas para medir al agente antes de mostrarlo |
| `hardware/` | Radio «WOKY» paramétrica (Blender, STL/3MF), cámara + mini-grúa, piezas para Bicho |
| `hack-prep/` | IFC de prueba (buildingSMART, licencia abierta), IDS, BCF, protocolo de medición por visión |

Se excluyeron a propósito: borradores de correo, la postulación con datos personales y un IFC de licencia dudosa.

## Reglas del equipo

- **Lo construido es de los tres** (acordado el 5-dic). Antes del 18-dic firmamos un acuerdo corto de propiedad intelectual.
- **El código de la demo se escribe en el hack.** Lo que trajimos preparado (este repo y el hardware) se declara el 15-dic, como piden las bases.
- **Nada de secretos en el repo.** Las llaves van en `.env.local` (está en `.gitignore`) y se comparten por un canal privado.
- **Privacidad por diseño:** el módulo solo escucha cuando aprietas CONSULTA o REPORTE; no grabamos el canal; identidad con credencial NFC, sin biometría.
