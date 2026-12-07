# Plan previo del hack (27-28 nov 2026)

> **Histórico.** Es el plan anterior a las reuniones del 5 y 6 de diciembre: el foco era la cámara bajo la grúa. El modelo vigente
> (Alertín como agente de obra, conectores MCP y subagentes por especialidad) está en `../README.md`,
> `../CONTEXTO-EQUIPO.md` y `../PROPUESTA-ORQUESTACION.md`. Se conserva por las reglas y la investigación que lo respaldan.

Track 02 «Agentes para la obra» del Hack CChC (18-20 dic). Fuentes: `research/01..10`, `arquitectura/*`, base de conocimiento (`conocimiento/`, ~160 fichas).

## 1. Qué es Alertín (versión que aguanta la evidencia)
Alertín es el agente de construcción que **vive en tu obra**: aprende los documentos del proyecto (bases, planos, programa, CIP, mecánica de suelos) y la normativa chilena, y ayuda a la gente en terreno por donde ya se comunica:
- **Walkie-talkie (canal principal de voz, decisión de Rodrigo 27-nov noche):** Alertín vive en un canal de radio; cualquiera cambia al canal y pregunta («necesito el detalle de la viga del eje B, piso 8»). Responde por radio y, si hace falta, manda el plano por WhatsApp.
- **WhatsApp:** fotos de avance, planos, aprobaciones con «sí».
- **Ojos:** cámara bajo la pluma de la grúa torre (moldaje → fierro → hormigón), cámaras en terreno, Bicho (robot) recorriendo, teléfonos.
Alertín mide, compara con el modelo BIM y propone (avance por elemento, alertas, borrador de estado de pago); **una persona aprueba**. Se conecta por MCP al software que la obra ya usa (research/08).

**Cómo funciona la radio (técnica honesta, ficha `radio-obra-puente-voz`):** las radios del equipo son radios normales en un canal FRS de uso libre (462/467 MHz, ≤0,5 W, con QR del importador; PMR446 NO es legal en Chile). Alertín vive en una **estación base** en la oficina de faena: una radio conectada (conector K1 → tarjeta de sonido USB → computador o Raspberry Pi con internet; VOX o PTT por GPIO). En subterráneos responde donde llega la señal de radio; puede requerir repetidor. Nunca transmite en el canal de la grúa (operador-señalero). Canal abierto: sin datos sensibles. La transcripción de audio de radio se equivoca mucho → frases cortas y Alertín repite lo que entendió antes de registrar.

**No se dice afuera:** «se autoentrena/aprende solo», «se integra a cualquier software», «controla cualquier máquina», «previene accidentes», «siempre online en el -3», «primeros en Chile» (ObraLink ya pone cámara en grúa), «gemelo digital» (decir «sombra digital» o «modelo BIM»), «certificado buildingSMART», precios o cifras sin fuente verificada.

## 2. Dueño del agente y roles (corrección de Rodrigo)
Configura la **oficina técnica**; gobiernan y aprueban el **jefe de terreno** y el **administrador de obra**. Jefe de obra y capataces (muchos de subcontratos) usan radio y WhatsApp desde terreno. Alertín actúa siempre (recorridos, alertas, noticias que afectan la obra), mide, compara y propone; se corrige en la plataforma de la obra; botón de pausa; todo queda registrado.

## 3. Demo del hack (versión 27-nov + radio)
- **Base: «un avance, tres ojos»** — misma maqueta de losa/muro con estados moldaje/fierro/hormigón; cámara fija bajo la pluma de una mini-grúa impresa (camino crítico), Bicho y teléfono por WhatsApp como ojos extra; Alertín concilia, pregunta «¿piso y eje?», registra por elemento del IFC propio y deja borrador de EP que aprueba el jefe de terreno. 7/7.
- **Nuevo (Rodrigo, 27-nov noche): momento radio** — el jurado toma un walkie-talkie, cambia al canal de Alertín, pregunta por un detalle y recibe respuesta por radio + el plano por WhatsApp. Requiere 2 radios FRS legales (hoy hay 1). Extra hasta probarlo; si pasa el ensayo del sáb 19-dic, sube a momento central.
- **Condicionado:** momento de riesgo (figura en el radio de giro → alerta + llamada de voz) solo si la base pasa el ensayo del sábado 22:00.
- Rechazados: bodega como demo principal y escaneo LiDAR en vivo.
- Se construye en el hack: bot de WhatsApp con número propio, puente radio, conciliación de fuentes, registro de avance por elemento contra el modelo de la obra, borrador de EP. Se declara el 15-dic: IFC propio, maqueta, hardware, base de conocimiento.

## 4. Perfiles buscados (27-nov)
Constructor/a civil con 1-3 años en oficina técnica · dev full-stack IA (WhatsApp, Next.js/Supabase, voz) · visión por computador (OpenCV, ArUco, Raspberry) · modelador/a BIM openBIM · maker (opcional; suma ahora por el puente radio). 23-35 años, diversos. Acuerdo de PI antes del 18-dic.

## 5. Plan hasta el hack
| Cuándo | Qué | Quién |
|---|---|---|
| → 5-dic | Aprobar demo y gasto (impresión 3D, cámaras, mini-grúa, 2 radios FRS, cables K1, chip WhatsApp) | Rodrigo |
| → 6-dic 23:59 | Postulación (enviada) | Rodrigo |
| → 10-dic | Correo a Calidad Cloud (clave de lectura) y a buildingSMART si se usa Schependomlaan | Rodrigo |
| → 12-dic | IFC propio del equipo (5-7 h, `hack-prep/PLAN-IFC-PROPIO.md`) — pendiente de OK | equipo |
| 12-13 dic | Impresión 3D y montaje; prueba de radios | equipo |
| 15-dic | Declaración de estado inicial | equipo |
| 18-20 dic | Hack | equipo |

## 6. Decisiones abiertas (27-nov)
1. Demo: base de los tres ojos + momento radio + riesgo condicionado.
2. IFC propio del equipo.
3. Gasto de la demo antes del 5-dic.
4. Examen de Alertín: hasta USD 35 (`evals/DECISION-COSTO.md`) y firma de 60 críticas con prevencionista.
5. Licencias: correo a SODA, consulta INN, clave de API LeyChile, autorización Diario Oficial/Contraloría.
6. Hardware propio vs comprado (presupuesto torre 22 pisos: `research/09`).
7. ObraLink: alianza o competir.

## 7. Reglas que ya están fijadas
- **Cámaras** (ficha `videovigilancia-laboral-dt-ley21719`): Alertín mide zonas, no personas; difuminado en el borde; sin audio ni biometría; nunca para sancionar; cámaras en reglamento interno, señalizadas, fuera de baños, comedores y vestidores. Doctrina DT 2328/130, ORD 798 y 408.
- **Productividad** (ficha `muestreo-trabajo-tp-tc-tnc`): no medir a personas; solo agregado por cuadrilla.
- **Planos** (ficha `vlm-lectura-planos-limites`): IFC → PDF vectorial → imagen → persona. Nunca cubicar ni verificar armaduras desde una imagen.
- **Vocabulario** (ficha `lit-digital-twin-construccion`): «gemelo digital» solo con los 5 criterios de Sacks 2020.
- **Fuentes** (`arquitectura/VIGIA-NORMATIVO.md`): respetar robots.txt; Diario Oficial y Contraloría no se consultan por script; NCh del INN: solo metadatos y fichas propias.

## 8. Material
- Investigación: `research/01-10` (mapa ConTech, presupuesto de dispositivos, licencias). Arquitectura: `arquitectura/`. Preparación: `hack-prep/`. Examen: `evals/`. Corpus legal: `corpus-legal/`. Hardware: `hardware/`.

## 9. Conectores MCP (27-28 nov, arquitectura/CONECTORES-MCP.md)
- Pasarela MCP propia de Alertín (registro, auth por obra, solo lectura, escritura como borrador aprobado, bitácora, aislamiento por obra) + un servidor MCP por proveedor sobre su API oficial.
- 19 sistemas: 12 en vivo (API nube), 4 de escritorio por IFC/BCF/NWC o APS (Revit, AutoCAD, Navisworks, ArchiCAD), 3 por acuerdo (Foco en Obra, iBuilder —grupo iConstruye, sin API—, Buk).
- Hack: vie pasarela + un conector en vivo; sáb IFC/BCF + Procore sandbox o Calidad Cloud; dom pantallas e inyección. Resto en catálogo como «en desarrollo».
- Por decidir: cuenta Procore dev, pedido de clave a Calidad Cloud, key/workspace de IA propio para Alertín con tope, conector 3.

## 10. Radio WOKY en 3D (28-nov, hardware/woky/)
- Modelo paramétrico Blender (bpy), regenerable con `hardware/woky/scripts/generar_todo.sh` (~15 min). 4 formatos: Pebble (disco Ø108×30), Classic (62×145×32), Clip (54×108×24), **Hack v0** (82×200×46, envuelve ESP32-S3-BOX-3 real). 26 piezas STL/3MF verificadas sin errores de malla; diseño y distancias en `hardware/woky/DISENO-WOKY.md`.
- Comprar el **kit ESP32-S3-BOX-3 completo** (no la «3B»: solo el completo trae el adaptador BREAD). Antes de imprimir el Hack: medir la placa real (radio de esquina, micrófonos, BREAD, botón 22 mm) e imprimir trozo de prueba (~40 min).
- Por decidir: formato, compra, colores y nombre definitivo («WOKY» es de trabajo; la carcasa dice ALERTÍN).
