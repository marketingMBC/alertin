# Equipo y roles

**Al 16-dic-2026.** Dos cosas distintas: quién hace qué **en el equipo** (§1-§3) y qué **cargos de obra** usa Alertín
(§4). Los cargos y permisos de obra viven en [`equipo/ORGANIGRAMA-Y-ROLES.md`](../../equipo/ORGANIGRAMA-Y-ROLES.md) y su
versión implementable en [`../arquitectura/PERMISOS.md`](../arquitectura/PERMISOS.md).

---

## 1. El equipo

| Quién | Aporta | En el hack (sugerido) | En escena | Fuente |
|---|---|---|---|---|
| **Rodrigo Requena** | Constructor civil UC con años en terreno. Orquestación de agentes y conectores MCP | Conectores, WhatsApp, propuestas, «el maestro enseña», pitch. Sale del código el sábado 18:00 | Narra; hace de maestro | [`CONTEXTO-EQUIPO.md`](../../CONTEXTO-EQUIPO.md); [`pitch/PITCH.md`](../../pitch/PITCH.md) |
| **Vicente Rosales** | Software, IA agéntica, arquitecturas escalables. Tiene un *edge gateway* Bluetooth con un profesor | Pasarela, orquestación, base de datos, portal. Decide stack y camino A vs C | En el computador; aprueba como jefe de terreno y administrador | CONTEXTO-EQUIPO; [`ORQUESTACION-LANGGRAPH.md`](../../ORQUESTACION-LANGGRAPH.md) §11 |
| **Martín Aguilar** | Hardware: módulo, materiales, armado, carcasas; investigación de organigrama y permisos | Módulo de cintura, firmware, red. Suelda Vicente cuando la protoboard funciona | Con la radio; hace de practicante | [`equipo/AL-16-DIC.md`](../../equipo/AL-16-DIC.md); [`equipo/fuentes/martin-materiales-y-armado-15dic.txt`](../../equipo/fuentes/martin-materiales-y-armado-15dic.txt) |

Apoyo externo: el **profe Felipe** presta el lector RC522, el micrófono y las tarjetas, y según Martín pone la mayoría de
los materiales (AL-16-DIC, 15 y 16-dic). Víctor («Bicho»): por confirmar si se suma (CONTEXTO-EQUIPO, tareas).

## 2. Reglas del equipo

| Regla | Fuente |
|---|---|
| Lo construido es de los tres. Acuerdo corto de propiedad intelectual antes del evento | [`README.md`](../../README.md) «Reglas del equipo» |
| Se potencia a cada uno en su área | CONTEXTO-EQUIPO |
| Rodrigo puso 100-200 mil pesos para componentes y no le pide gasto a nadie | CONTEXTO-EQUIPO |
| Lo que corre en la demo se escribe en el evento; lo preparado se declara | README |
| Nada de secretos en el repo; llaves en `.env.local` por canal privado | README |
| Ninguna marca de empresas de los integrantes en el repo, la demo ni el pitch | [`REFERENCIA-HACK.md`](../../REFERENCIA-HACK.md) checklist; [`pitch/PITCH.md`](../../pitch/PITCH.md) «Reglas de texto» |

## 3. Turnos y cortes (36 h)

| Regla | Fuente |
|---|---|
| Siempre uno despierto y uno durmiendo | [`pitch/PLAN-HACK.md`](../../pitch/PLAN-HACK.md) «Vie 18» |
| Sábado 14:00: el hilo pasa completo o se congela alcance | [`DECISIONES-CONSEJO-2026-12-08.md`](../../DECISIONES-CONSEJO-2026-12-08.md) §a regla 9 |
| Plan B grabado antes del control de avance del sábado | DECISIONES-CONSEJO §a |
| Domingo solo ensayo | DECISIONES-CONSEJO §a |

---

## 4. Cargos de obra que usa Alertín

Caso base decidido con Martín: **edificación en altura a suma alzada**, estructura contractual tradicional
(ORGANIGRAMA §7).

| Nivel | Cargos | Usa Alertín por | Fuente |
|---|---|---|---|
| N1 | Mandante, gerente de proyecto | App | ORGANIGRAMA §2.3 |
| N2 | Administrador de obra (dueño de Alertín en la obra) | App y WhatsApp | ORGANIGRAMA §3; DECISIONES-CONSEJO §b |
| N3 | Oficina técnica, jefe de terreno, prevencionista, calidad, administrativo | App y WhatsApp | ORGANIGRAMA §3 |
| N4 | Capataz, bodeguero | Radio y WhatsApp | ORGANIGRAMA §3 |
| N5 | Maestro, jefe de cuadrilla, ayudante, personal de subcontratos | Radio | ORGANIGRAMA §3 |
| Lateral | ITO, proyectistas | App | ORGANIGRAMA §3 |

Tres reglas (ORGANIGRAMA §0): negocio en pirámide invertida · **seguridad completa a todos** · datos personales por
necesidad, no por jerarquía.

### Quién manda sobre qué

| Acción | Quién | Fuente |
|---|---|---|
| Crea la obra y nombra al administrador de obra | Admin de empresa | DECISIONES-CONSEJO §b |
| Invita, asigna cargo y tarjeta, aprueba permisos de conectores y compras, pausa, revoca | Administrador de obra | DECISIONES-CONSEJO §b |
| Conecta software, configura especialidades, aprueba especialistas nuevos | Oficina técnica | DECISIONES-CONSEJO §b; ORQUESTACION-LANGGRAPH §3.5 |
| Aprueba avance y lo que enseña un maestro | Jefe de terreno | DECISIONES-CONSEJO §b |
| Confirma o descarta alertas (nunca las silencia) | Prevencionista | `conocimiento/hack-prep/obras-ficticias/matriz-permisos.json` |
| Elige su propio cargo | **Nadie** | DECISIONES-CONSEJO §b (10 de 10) |

### Para la demo bastan tres cargos

1. **Maestro:** «¿qué hago hoy?» → su tarea y su riesgo.
2. **Capataz:** «¿cuánto cuesta esta partida?» → se niega con educación y deriva.
3. **Jefe de terreno:** recibe el resumen y aprueba.

Fuente: ORGANIGRAMA §6.4. El guion del pitch usa además la tarjeta ADMINISTRADOR para «misma pregunta, dos tarjetas»
(DECISIONES-CONSEJO §a).
