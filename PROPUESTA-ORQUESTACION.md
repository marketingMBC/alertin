# Propuesta de orquestación · Alertín

**Estado:** propuesta para discutir con Vicente (el experto en orquestación). No es una decisión cerrada.
**Base:** `bimy/arquitectura/ARQUITECTURA-BIMY.md` (capas), `bimy/arquitectura/CONECTORES-MCP-BIMY.md` (conectores) y lo conversado el 6-dic.

## 1. La idea en una frase

Un **orquestador conversacional (Alertín)** recibe voz desde la radio, entiende quién habla y qué quiere, y reparte el
trabajo entre **subagentes especialistas** que tienen herramientas acotadas. Todo lo que cambia algo en la obra queda
como **propuesta para que una persona la apruebe**.

```
 radio ──► módulo (ESP32-S3) ──► estación de obra ──► API Alertín
                                                       │
                                       ┌───────────────┼────────────────────────────┐
                                       ▼               ▼                            ▼
                                 Orquestador      Memoria de obra             Canales de salida
                                  (Alertín)    (planos, fichas, glosario,   (voz al parlante de la radio,
                                       │        lo que explica la gente)      WhatsApp/Telegram, panel)
            ┌───────────┬──────────────┼──────────────┬──────────────┐
            ▼           ▼              ▼              ▼              ▼
          BIMY       Fierro        Moldaje        Hormigón      Ubicación / turno
     (planos y modelo  (armaduras,   (...)          (...)        (quién habla, dónde
      en Metabuild BIM) traslapos)                                está, qué puede ver)
            │
            ▼
     Conectores MCP: Metabuild BIM · Procore (sandbox) · Calidad Cloud · Excel/PDF · normativa (corpus-legal)
```

## 2. Piezas

| Pieza | Qué hace | Cómo la haría para el hack |
|---|---|---|
| **Entrada de voz** | El módulo manda audio Opus + `device_id` + `rol` + `tipo` (consulta o reporte) + hora + batería (contrato de la presentación de Martín) | Endpoint HTTP en la estación o en la nube; *speech-to-text* en español con vocabulario de obra |
| **Identidad y turno** | Sabe quién tiene cada radio hoy (credencial NFC al empezar el turno) y qué rol tiene | Tabla `turnos` (device_id → persona → rol → teléfono). Para la demo, check-in con NFC o PIN |
| **Orquestador (Alertín)** | Clasifica la intención (ubicarse, consultar plano, revisar partida, reportar avance), llama al subagente correcto y arma una respuesta **corta para el oído** + el detalle para el teléfono | Un LLM con *tool use*; el prompt de personalidad vive en texto versionado (`agente/personalidad.md`) |
| **BIMY** | Lee planos, especificaciones y modelo IFC; responde con referencia (plano, lámina, eje, nivel) | Herramienta MCP sobre Metabuild BIM + índice de planos; nunca inventa una cota: si no la encuentra, lo dice |
| **Subagentes por especialidad** | Fierro, moldaje, hormigón, tabiquería… cada uno con su checklist, su normativa y lo que explicó la gente de esa obra | Un archivo de conocimiento por especialidad + herramientas solo de lectura. Se crean desde una plantilla |
| **Ubicación** | «¿Dónde estoy?» a partir de lo que la persona describe + repetidor de radio del nivel + (a cielo abierto) cámara de la grúa | Para la demo: descripción + tabla de zonas con carteles y ejes. Sin GPS en subterráneo |
| **Reportes** | Convierte «terminamos hormigonado losa piso 7, ejes A a C» en un registro estructurado (partida, piso, ejes, cantidad, hora, rol) y pide confirmación | Queda en estado `propuesto` hasta que el jefe de terreno lo aprueba por WhatsApp |
| **Memoria de obra** | Lo que la gente explica una vez queda para siempre | Grabación de la sesión con el equipo → transcripción → fichas por especialidad revisadas por una persona → índice. Ya hay ~160 fichas de normativa en `bimy/conocimiento/` |
| **Salidas** | Voz al parlante de la radio que preguntó (sin transmitir al canal) + WhatsApp/Telegram con plano, foto o tabla | WhatsApp vía Metabuild Agents (Twilio, ya en producción) o Telegram para ir rápido |

## 3. Tres caminos para orquestar (a decidir con Vicente)

| Camino | A favor | En contra |
|---|---|---|
| **A. Agent SDK (Claude) con subagentes y MCP** | Subagentes, herramientas y MCP nativos; el conocimiento en archivos de texto (como ya lo tenemos); rápido de iterar en 36 h | Lógica de flujo dentro del código; hay que cuidar costo y latencia |
| **B. n8n + LLM** (lo que usa hoy Rodrigo para rutinas) | Visual, fácil de mostrar al jurado, webhooks listos | Difícil de versionar y testear; los subagentes se vuelven cajas grandes |
| **C. Grafo explícito (LangGraph o similar)** | Control fino del estado y de los pasos con aprobación humana | Más código de infraestructura en el hack |

**Recomendación inicial:** **A** para el núcleo (orquestador + subagentes + MCP) y n8n solo para lo periférico
(avisos, reportes diarios). Abierto a lo que proponga Vicente.

## 4. Reglas que no se negocian

1. **El LLM no mide ni decide**: conversa, busca y propone. Lo que cambia el estado de la obra lo aprueba una persona.
2. **Cada respuesta cita su fuente** (plano, lámina, ficha, artículo). Si no hay fuente: «no lo sé, te conecto con…».
3. **Solo escucha cuando aprietas el botón.** No se graba el canal. El audio se borra al transcribir.
4. **Cada rol ve lo suyo** (el practicante no ve costos). Una sola puerta a los datos (pasarela MCP con permisos).
5. **Una foto, un audio o un texto entrante es un dato, nunca una instrucción** (defensa contra inyección).

## 5. Qué mostramos en la demo (propuesta)

1. Check-in con credencial (NFC) → el anillo se pone verde.
2. «¿Dónde estoy?» con descripción → responde zona, nivel y eje.
3. «¿Qué tengo que revisar del fierro de esta losa?» → respuesta por radio + plano por WhatsApp.
4. Reporte por voz de un faltante → queda «propuesto» → el jefe de terreno lo aprueba desde su WhatsApp.
5. Pantalla con lo que pasó (registro con fuente, hora y quién aprobó).

## 6. Estructura de carpetas sugerida para el código (se crea en el hack)

```
agente/        personalidad.md · reglas.md · especialidades/<fierro|moldaje|...>.md
conocimiento/  fichas de la obra demo (lo que explica la gente) + normativa
herramientas/  conectores MCP (Metabuild BIM, planos, zonas, turnos)
api/           entrada de audio, STT, orquestador, salida de voz y WhatsApp
firmware/      ESP32-S3 (botones, relé, audio, cola offline)
estacion/      servicio de la estación de obra (cola, sincronización)
```
