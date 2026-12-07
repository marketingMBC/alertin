# Alertín · Hack 2026 CChC

**Equipo BIMY** (Rodrigo Requena · Vicente Rosales · Martín Aguilar) · Track **Agentes para la obra** · 18-20 dic 2026.

Alertín le da un cerebro a la radio que la obra ya usa. Un módulo va entre el walkie-talkie y su micrófono de solapa.
Aprietas **CONSULTA**, preguntas por voz y Alertín te responde por el parlante de esa radio, sin transmitir a la
cuadrilla. El detalle (plano, foto, tabla) llega por WhatsApp. Con **REPORTE** informas avance por voz, y una persona
lo aprueba. Alertín propone; una persona decide.

> Repo de trabajo del equipo. Es privado: no lo compartas fuera del equipo sin conversarlo.
> Todo lo que aquí dice «producto», «cliente» o «obra» es material de preparación o ficticio.

## Por dónde empezar (15 minutos)

1. [`CONTEXTO-EQUIPO.md`](CONTEXTO-EQUIPO.md): qué decidimos en las reuniones del 5 y 6 de diciembre, qué falta decidir y quién hace qué.
2. [`PROPUESTA-ORQUESTACION.md`](PROPUESTA-ORQUESTACION.md): cómo se arma el agente (Alertín + agentes por especialidad + BIMY). **Vicente: esta es para ti, critícala.**
3. [`docs/plataformas/`](docs/plataformas/): gráfica de lo que ya existe y podemos usar (Metabuild Agents: WhatsApp vía Twilio; Metabuild BIM: modelo y avance de obra).
4. [`landing/`](landing/): landing de Alertín con los conectores del Mapa ConTech (demo).
5. [`bimy/`](bimy/): todo lo preparado antes de hoy (ver abajo).

## Qué hay en `bimy/` (preparación desde el 27-nov)

| Carpeta | Qué es |
|---|---|
| `PLAN.md` | Plan consolidado del hack (versión anterior a Alertín: el foco era la cámara bajo la grúa) |
| `arquitectura/` | Arquitectura del agente por capas, conectores MCP, plan de entrenamiento, vigía normativo, estilo «Instinct» |
| `research/` | 10 informes: estado del arte de agentes en construcción, mercado y competencia en Chile, normativa, **mapa ConTech y APIs** (`08`), dispositivos y presupuesto (`09`), identidad por radio y biometría (`10`) |
| `conocimiento/` | Base de conocimiento del agente: ~160 fichas (normativa chilena, DT, OGUC, buenas prácticas de obra), glosario y preguntas de evaluación |
| `corpus-legal/` | Textos fuente de la normativa (DS 594, DS 44, OGUC, Ley 21.442…) para citar con artículo |
| `evals/` | Conjuntos de preguntas para medir al agente antes de mostrarlo |
| `hardware/` | Radio «WOKY» paramétrica (Blender, STL/3MF), cámara + mini-grúa, piezas para Bicho, explicativo del radio inteligente |
| `hack-prep/` | IFC de prueba (buildingSMART, licencia abierta), IDS, BCF, protocolo de medición por visión |
| `ui-kit/`, `wireframes/`, `landing/` | Pantallas y landings de BIMY (base visual para Alertín) |

Se excluyeron a propósito: borradores de correo, la postulación con datos personales y un IFC de licencia dudosa.

## Reglas del equipo

- **Lo construido es de los tres** (acordado el 5-dic). Antes del 18-dic firmamos un acuerdo corto de propiedad intelectual.
- **El código de la demo se escribe en el hack.** Lo que trajimos preparado (este repo, el hardware, las plataformas de Metabuild) se declara el 15-dic, como piden las bases.
- **Nada de secretos en el repo.** Las llaves van en `.env.local` (está en `.gitignore`) y se comparten por un canal privado.
- **Privacidad por diseño:** el módulo solo escucha cuando aprietas CONSULTA o REPORTE; no grabamos el canal; identidad con credencial NFC, sin biometría.
