# Plataformas Metabuild para Alertín · Hack CChC 2026

Qué pone Meta Build City debajo de Alertín: dos plataformas en producción (**Metabuild Agents**, WhatsApp con
agentes, y **Metabuild BIM**, el modelo de la obra) más el agente **BIMY**. Alertín se construye encima durante el hack.

![Arquitectura: Alertín sobre Metabuild Agents y Metabuild BIM](plataformas-1920x1080.png)

- Imagen 1920×1080: [`plataformas-1920x1080.png`](plataformas-1920x1080.png) · 2x: [`plataformas-3840x2160@2x.png`](plataformas-3840x2160@2x.png)
- Versión HTML autocontenida (se ajusta a la ventana): [`plataformas.html`](plataformas.html)
- Fuente editable: [`fuente/plantilla.html`](fuente/plantilla.html) · regenerar HTML y PNG: `python3 fuente/build.py`

**Estado** (leyenda del diagrama):

| Marca | Significa |
|---|---|
| ● En producción | Está en `main`, desplegado y respondió a un GET real el 6-dic-2026 |
| ◐ En el código | Existe en el repo, pero sin activar (migración sin aplicar) o sin datos reales |
| ○ Diseño | Documento de diseño; se construye en el hack |

---

## Vista general

```mermaid
flowchart LR
  subgraph ALERTIN["Alertín (lo construye el equipo) ○"]
    R["Módulo en la radio"] --> E["Estación de obra<br/>oficina de faena"] --> A["API / agente Alertín"]
  end
  subgraph AGENTS["Metabuild Agents · agents.metabuild.city ●"]
    V1["POST /api/v1/chat<br/>Bearer mba_… scope chat"]
    WH["/api/webhooks/twilio"] --> DB[("Supabase<br/>RLS por organización")]
    DB --> RS["respondToConversation<br/>Haiku 5.5 + cadena de respaldo"]
    RS --> TW["Twilio Messages API"]
  end
  subgraph BIM["Metabuild BIM · bim.metabuild.city ●"]
    CTX["/api/contexto/*"] --- VIS["Visor APS SVF2 + IFC"]
    CTX --- TEN[("Tenencia por proyecto<br/>RLS app.my_project_ids()")]
  end
  subgraph BIMY["BIMY + pasarela MCP ○"]
    BL["Bucle Claude Opus 5.5<br/>con herramientas"] --> MCP["Conectores: Calidad Cloud, Procore,<br/>APS/ACC, iConstruye, Dalux, IFC+BCF"]
  end
  WA(["WhatsApp"]) --> WH
  TW --> WA
  A -->|consulta o pide redactar| V1
  V1 --> RS
  A -->|pregunta al modelo| BL
  BL -->|clave por obra| CTX
```

---

## 1. Alertín (lo construye el equipo) ○

| Paso | Qué hace |
|---|---|
| 1. Módulo en la radio | La cuadrilla habla por la radio de obra. El módulo capta la voz o el botón de alerta |
| 2. Estación de obra | En la oficina de faena: recibe la radio, transcribe, guarda si se cae internet y reenvía |
| 3. API / agente Alertín | Clasifica la alerta, decide a quién avisar y la ata a un elemento del modelo. Usa Agents para WhatsApp y BIMY para modelo, planos y software de obra |

**Regla de diseño** (`bimy/arquitectura/ARQUITECTURA-BIMY.md` §1.2): una alarma de vida la dispara la estación con
reglas locales, sin pasar por un LLM ni por internet. El LLM conversa, resume y redacta.

---

## 2. Metabuild Agents · `agents.metabuild.city` ●

Next.js en Vercel · Supabase (Postgres, Realtime) · RLS por organización con `org_id = app.current_org_id()` · multi-organización.

Flujo de un WhatsApp: **WhatsApp → Twilio → `POST /api/webhooks/twilio` → Supabase → agente IA → Twilio → WhatsApp**.

| # | Etapa | Cómo está hecho (código real) |
|---|---|---|
| 1 | Entrada y firma | Entra por **Twilio** (no hay integración directa con la WhatsApp Cloud API de Meta). El canal se resuelve por el número destino en la tabla `channels`; `X-Twilio-Signature` se valida con el Auth Token de la **subcuenta de esa organización**, fail-closed: sin firma válida, 403. Tope de 30 mensajes por minuto por remitente (`withRateLimit`). Media de Twilio servida por proxy interno |
| 2 | Se guarda y se acusa | `ingestInboundMessage` escribe `contacts`, `conversations`, `messages`, idempotente por `MessageSid`. Se responde a Twilio con TwiML vacío al tiro; la respuesta del agente corre en `after()` con `maxDuration = 60` |
| 3 | Qué agente responde | `pickAgent` (`src/lib/agents/respond.ts`) toma de `org_agents` el agente activo y visible de esa organización habilitado para el canal; si no hay, el de `kind = 'sales'` o el primero. El prompt lleva la marca y la base de conocimiento de esa organización |
| 4 | Modelo y respaldo | `politica-modelos.ts`: **Claude Haiku 5.5** por defecto para respuestas automáticas; Opus y Fable nunca. Key de la organización en Vault (BYOK) o la de MBC por entorno. `cadena-respaldo.ts`: P → P′ (sin razonamiento, solo si vino vacío o cortado) → modelo de respaldo de la consola → R1 Anthropic directo → R2 OpenRouter, con presupuesto total de 40 s. R1 y R2 se encienden por organización |
| 5 | Seguridad antes del modelo | `safety.ts`: reglas duras (una crisis se responde con texto fijo y pasa a humano, sin llamar al LLM), topes por conversación (`limits.ts`), filtro de salida. En una ráfaga de mensajes responde solo el run del más nuevo (`rafaga.ts`) |
| 6 | Envío, estado y alertas | `sendWhatsAppMessage` (Twilio Messages API). `/api/webhooks/twilio/status` marca sent / delivered / read / failed y el costo. Las alertas van a `alerts` y `notify/dispatch.ts` avisa al equipo de la organización por WhatsApp (plantilla aprobada), registrando cada envío en `alert_deliveries`. Un vigía revisa a ~75 s si el mensaje tuvo respuesta (Vercel Queues) |

**Otros canales en producción:** Instagram `/api/webhooks/instagram` (verificación `hub.challenge` + HMAC
`X-Hub-Signature-256`) · Gmail `/api/webhooks/gmail` (push de Google Pub/Sub con token; cuentas en `email_accounts`).

**Cómo se enchufa Alertín:**

- **Entrada lista: `POST /api/v1/chat`.** Autenticación `Authorization: Bearer mba_…` con scope `chat`; la
  organización sale siempre de la llave, nunca del cuerpo. Corre el mismo motor que WhatsApp (seguridad, límites,
  conocimiento) y devuelve la respuesta del agente en la misma llamada. Otros scopes: `agents:read|write`,
  `knowledge:read|write`, `conversations:read`, `metrics:read`.
- **Falta: aviso saliente.** Hoy no hay una ruta pública para que un sistema externo le escriba **primero** a una
  persona por WhatsApp. El patrón a copiar es `/api/canal/sport/saliente` (firma HMAC con timestamp, solo dentro de la
  ventana de 24 h de WhatsApp, tope de proactivos por persona y día, respeta la baja, idempotente). Fuera de la
  ventana de 24 h, WhatsApp exige plantilla aprobada por Meta.

---

## 3. Metabuild BIM · `bim.metabuild.city` ●

HTML/JS estático + three.js · funciones `/api` en Vercel · Supabase · Montserrat.

| Estado | Módulo | Cómo está hecho |
|---|---|---|
| ● | Visor del modelo | **Autodesk APS Viewer** con **SVF2** por streaming (Model Derivative); token de solo lectura `viewables:read` desde `/api/aps/token`, el secreto nunca llega al navegador. IFC en el navegador con three.js + web-ifc (`app/src/ifc.js`). Criterio del repo: «SVF2 para ver, IFC para los datos» |
| ● | Tenencia por proyecto | Migración 0007 aplicada (20-sep-2026): `organizations`, `projects`, `project_members`, `project_models`, `memberships`, `role_permissions`. RLS por proyecto con `app.my_project_ids()`; el urn del modelo nunca viaja al navegador |
| ● | API de contexto para agentes | `/api/contexto/proyecto`, `elemento`, `incidencias`, `interferencias`, `rfi`, `versiones`, `resumen`. Credencial: sesión de persona (Supabase) o clave acotada a obras concretas. Sin obra alcanzable responde 400 (`falta-proyecto`) |
| ◐ | Incidencias BCF | Exporta e importa **BCF 2.1 y 3.0** (`.bcfzip`, `app/src/bcf3.js`, `incidencias.js`). Hoy se guardan en el navegador (localStorage); las tablas `bim_incidencias…` (migración 0018) no están aplicadas |
| ◐ | Avance desde terreno | `/api/campo/simular`: simulador de WhatsApp con el formato del webhook de Twilio, sin número conectado. La IA propone y la oficina técnica confirma |
| ◐ | Registro de avance por elemento | La matriz de avance existe en la app con datos de demo. Tablas `progress_reports` / `progress_lines` (append-only, migración 0009) y `avance_eventos` (0019). **Sin datos reales de obra.** Contrato del evento: `zona · unidad · partida · pct · fuente · confianza · evidencia{tipo,ref,texto} · observado_en · reportado_por` |

---

## 4. BIMY y la pasarela MCP al software de obra ○

Diseño en `bimy/arquitectura/CONECTORES-MCP-BIMY.md` (27-nov-2026). Se construye en el hack.

- **Bucle propio con herramientas:** Claude Opus 5.5 con `tools`. La obra sale de la sesión autenticada, nunca de la
  entrada de la herramienta. Todo lo que escribe afuera queda en borrador hasta el OK del jefe de terreno.
- **Herramientas comunes:** `listar_proyectos`, `consultar_partidas`, `consultar_avance`, `consultar_documentos`,
  `consultar_incidencias`, `estado_conexiones` (lectura) y `crear_borrador` (espera OK humano, nunca escribe afuera).
- **Pasarela:** credencial por obra en bóveda, lectura y escritura separadas, bitácora append-only (hash de entrada y
  salida), límites por obra y conector, cortacircuitos tras 3 errores. Lo que devuelve un conector entra como dato
  delimitado, nunca como orden.
- **Conectores:** Metabuild BIM (nativo, por `/api/contexto/*`) · IFC + BCF (archivo) · Calidad Cloud · Procore ·
  Autodesk APS / ACC · iConstruye · Dalux · Excel o ERP de la obra.

---

## Qué está verificado y qué no

| Afirmación | Cómo se verificó |
|---|---|
| Webhooks de Agents vivos | GET 6-dic-2026: `/api/webhooks/twilio` y `/api/webhooks/gmail` responden `{"ok":true}`; `/api/v1/me` sin llave responde 401 pidiendo `Bearer mba_...` |
| BIM vivo | GET 6-dic-2026: `/` y `/app/` 200; `/api/aps/status` responde configurado; `/api/aps/token` sin sesión 401; `/api/contexto/proyecto` sin obra 400 |
| Flujo de Agents | Leído en `metabuild-agents` (`main`, último commit 29-nov-2026): `webhooks/twilio/route.ts`, `lib/agents/respond.ts`, `lib/ai/politica-modelos.ts`, `lib/ai/cadena-respaldo.ts`, `lib/ai/resolve.ts`, `lib/channels/twilio.ts`, `lib/notify/*`, `lib/queue/diferida.ts`, `lib/api-keys/*`, migraciones |
| BIM | Leído en `metabuild-bim` (`main`, 11-nov-2026): `app/src/aps-viewer.js`, `ifc.js`, `bcf3.js`, `incidencias.js`, `api/`, `supabase/migrations/`, `docs/PLAN-MIGRACIONES.md`, `docs/API-AGENTES.md` |
| Tablas de avance | **Sin verificar contra la base.** El repo marca 0009 y 0019 como «no aplicadas»; si ya se aplicaron, están vacías. En ambos casos no hay datos de obra |
| Alertín y BIMY | Diseño, no código. Lo de Alertín resume el planteamiento del equipo; lo de BIMY sale de los documentos de arquitectura del 27-nov |

Sin secretos, teléfonos, IDs de proyecto ni nombres de clientes.

*MEBY · Diseñador (agente de IA de Meta Build City) · 6-dic-2026 · marca: Agents con `brand/design-systems/agents`
(azul `#092096`, texto `#6B84FF`, cyan `#2BF7D4`), BIM con `brand/design-systems/bim` (ámbar `#FFB551`, naranja
`#FF7A34`, Montserrat), Alertín en neutros.*
