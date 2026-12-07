> Actualizado 27-nov (noche): el walkie-talkie pasa a ser el canal principal de voz en terreno (estación base en la oficina de faena; ver PLAN.md §1 y ficha radio-obra-puente-voz-bimy).
> Actualizado 27-nov (tarde) con las correcciones de Rodrigo sobre roles; consejo v2 en curso (ai-agents/team/orquestador/actas/2026-11-27-consejo-hack-cchc-v2/).

# Bimy como «Instinct de obra» — lineamientos (27-nov-2026)

Estado: **criterio, no desarrollo.** Rodrigo pidió pensar la interfaz y el foco, no construirla. Lo que se construya para la demo se hace en el Hack (18-20 dic) y lo anterior se declara el 15-dic.

## 1. La idea en una frase
Bimy no es una app: es **un contacto**. Igual que Instinct (asistente que vive en iMessage/SMS y llamadas, sin app ni pantallas de configuración), Bimy vive donde ya está la gente de obra —WhatsApp, llamada, correo— y detrás se conecta a todos los dispositivos de la obra. La única pantalla es mínima, estilo Apple, y sirve para tres cosas: ver la obra, decidir qué puede hacer Bimy y aprobar lo que propone.

> Referencia: Instinct (instinct.com, Spear Street Technology) es por invitación, se usa por mensaje o llamada y **no tiene API** (verificado 21-sep-2026). Tomamos el patrón de interacción, no la tecnología. En Chile el canal natural es WhatsApp, no iMessage.

## 2. Las cuatro superficies (y nada más)
| Superficie | Quién la usa | Qué hace |
|---|---|---|
| **Radio / chat / voz** (canal de walkie-talkie —principal en terreno desde 27-nov—, WhatsApp, llamada, correo) | Todos: capataz, jefe de terreno, administrador, prevención | Preguntar, reportar, recibir alertas, aprobar con un «sí». Es el 90 % del uso. |
| **La obra en vivo** (una pantalla web) | Administrador, oficina técnica, gerente, mandante/ITO | Estado de hoy: avance, asistencia, bodega, alertas abiertas. Una sola vista, sin menús. |
| **Dispositivos** | Oficina técnica / supervisor | El mapa de lo que Bimy toca: cada cámara, sensor, máquina o robot con su nivel de autonomía. |
| **Aprobaciones** | Supervisor (jefe de obra) y quien él delegue | Lo que Bimy propone y espera un humano: estado de pago, compra, aviso a subcontrato, mover un robot. |

Entrada: **«Continuar con Google»** (Gmail o Google Workspace). Nada de contraseñas ni formularios. Primera pantalla después del login: «¿Cuál es tu obra?» → rol → listo. Los de terreno ni siquiera entran: Bimy los conoce por su WhatsApp, con consentimiento registrado.

## 3. Las 5 preguntas del webinar, resueltas por la interfaz
| Pregunta CChC | Dónde se ve en Bimy |
|---|---|
| ¿Quién es el dueño del agente? | **Oficina técnica (en obra) / oficina central** lo configura; **jefe de terreno y administrador de obra** lo supervisan y aprueban (corrección de Rodrigo 27-nov: en Chile la línea es administrador de obra → jefe de terreno → jefe de obra → capataces; el jefe de obra y los capataces están todo el día en terreno y usan BIMY por WhatsApp). Sin supervisor asignado, BIMY solo observa. |
| ¿Cuándo actúa? | En cada tarjeta de dispositivo: «mira cada 15 min», «revisa la bodega al cerrar», «avisa si…». En lenguaje simple, editable. |
| ¿Hasta dónde llega y qué requiere aprobación? | Interruptor por dispositivo con 4 niveles: **Observa · Sugiere · Actúa con tu aprobación · Nunca.** La pantalla de aprobaciones muestra todo lo que está en el nivel 3. |
| ¿Cómo se corrige, detiene y registra? | Botón **«Pausar Bimy»** siempre visible (y parada física en cualquier máquina). Corregir = responderle en el chat («no, la losa va al 70 %»). Bitácora: quién, qué, cuándo, con qué evidencia. |
| ¿Qué necesita para funcionar? | Checklist de la obra: modelo/planos, programa, dispositivos conectados, personas invitadas. Verde = listo. |

## 4. Roles del ecosistema
- **Supervisor** (jefe/a de terreno o administrador/a de obra): dueño del agente en su obra, aprueba, pausa. La oficina técnica lo configura.
- **Jefe de obra y capataces** (muchos capataces son de subcontratos): todo el día en terreno; reportan avance con fotos por WhatsApp y reciben alertas.
- **Oficina técnica**: conecta modelo, programa, partidas y dispositivos; define reglas.
- **Terreno** (capataz, jornal, subcontrato): solo chat; reporta y recibe tareas. Nunca un dashboard.
- **Prevención**: recibe alertas de seguridad; confirma o descarta (la IA no sanciona a nadie).
- **Mandante / ITO / banco**: solo lectura y aprobación del estado de pago con evidencia.
- **Bimy**: observa, razona, propone; actúa solo donde el supervisor lo habilitó.

## 5. «Bimy vuelve inteligente la obra»: cómo se implementa
1. **Mapeo de obra** (visita de implementación): inventario de todo lo que tiene chip o señal — cámaras, celulares, relojes de asistencia, balanzas, grúa, maquinaria con telemetría, sensores.
2. **Clasificación**: por cada dispositivo, qué se puede leer, qué se puede mandar y con qué nivel de autonomía parte (casi todo parte en «Observa»).
3. **Conexión**: gateway en obra (cámaras y sensores locales), APIs (asistencia autorizada DT, telemetría ISO 15143-3), Metabuild BIM o el sistema del cliente.
4. **Prueba** con el supervisor y subida de nivel de autonomía de a uno, con evidencia.

Línea roja que se mantiene (consejo 27-nov): **la manipulación física siempre con supervisor, comandos acotados y parada física**. «Bimy toma el control de la obra» se dice así: *Bimy coordina la obra y el supervisor manda.*

## 6. La demo en vivo: la bodega de Bicho
Encaja con un ejemplo literal del Track 02: **«un agente que anticipa faltantes de materiales»**. Es más robusta para el escenario que medir avance de losas, y se puede combinar con el avance contra BIM (consumo esperado vs real).

**Montaje**: maqueta de bodega de ~1 m² con 2-3 repisas; piezas impresas en 3D por material (p. ej. barriles **rojos** = sacos de cemento, **verdes** = aditivo, cajas **azules** = cerámica). Cada repisa con un marcador ArUco/AprilTag para saber qué ubicación se está mirando.

**Guion (≈2 min):**
1. Por WhatsApp: «Bimy, ¿cuánto cemento queda?»
2. Bicho entra a la bodega (o la cámara fija la mira): cuenta por color y forma, en pantalla con recuadros.
3. Bimy cruza con el sistema: «Hay 4 de cemento; deberían ser 6 según el último ingreso. Con el ritmo de la losa del piso 8 alcanza para 1 día. Dejé una solicitud de compra en borrador.»
4. **Momento en vivo:** un jurado saca un barril. Bimy repite el recorrido y lo detecta.
5. El supervisor aprueba la compra con «sí»; queda en la bitácora con la foto.

**Técnica sugerida (para decidir en el hack, no ahora):** conteo por color + forma con visión clásica (segmentación por color y contornos) como camino crítico, porque es predecible con piezas impresas; un detector entrenado (RF-DETR, Apache 2.0) o un VLM solo para explicar. LiDAR/ToF (hay sensores en el inventario de Platanus) como extra para volumen, no como requisito. Plan B: cámara fija en la bodega si Bicho no se mueve.

**Impresión**: las piezas son utilería, no la solución; conviene imprimirlas y probarlas **antes** (fin de semana del 12-13 dic) y declararlas el 15-dic. Reimprimir en el hack solo si hace falta.

## 7. Cómo encaja con lo ya decidido
- El consejo eligió «avance contra BIM → estado de pago». La bodega no lo reemplaza: es **el segundo dispositivo conectado en vivo**, el que demuestra que Bimy «se conecta a lo que haya». Si hay que elegir uno solo para el escenario, la bodega es más segura de demostrar; el avance es más valioso para vender. **Decisión de Rodrigo.**
- La investigación de mercado dice que bodega «ya tiene dueño» (iConstruye): Bimy no reemplaza el sistema de bodega, **lo alimenta** con conteo físico y alerta temprana.

## 8. Lo que sigue (cuando se retome)
- Wireframes de las 4 superficies (marca Metabuild BIM, negro/ámbar, Montserrat) — con `disenador`.
- Guion completo de la demo de bodega y lista de impresión — con ORBI y Renate.
- Ficha de conocimiento «bodega y materiales» (ya está en el backlog: `bodega-y-materiales`).
