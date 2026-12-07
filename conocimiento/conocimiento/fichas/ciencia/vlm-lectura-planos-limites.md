# Qué puede leer (y qué no) un modelo de visión-lenguaje en un plano de construcción
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (20 trabajos con arXiv ID o DOI verificados en la API de arXiv, Crossref o la página de la editorial el 27-nov-2026; las cifras de DrawingVQA y Handoff-H1 salen de las tablas del texto completo en arxiv.org/html; el resto, de los resúmenes. Ningún benchmark usa planos chilenos ni en español) · Autor: Investigación asistida por IA · Sirve a: Alertín (qué promete y qué deriva), especialista openBIM (IFC/IDS), desarrollo de IA, Hack CChC 2026

Convención: [V] = leído en la fuente indicada el 27-nov-2026 · [I] = inferido o práctica de obra chilena sin fuente primaria leída. Nada de esto es cifra propia verificada: son señales de laboratorio, no promesas a cliente.

Para no repetir: AECV-Bench (arXiv:2601.04819, conteo de puertas y ventanas 0,40-0,55), DesignQA (arXiv:2404.07917), DrafterBench (arXiv:2507.11527), IfcLLM (arXiv:2605.13236, 96 % en consultas IFC) y BIM-Edit (arXiv:2606.20146) ya están en `fichas/ciencia/lit-llm-construccion.md`. El conteo con visión (sacos, fierros) está en `vision-conteo-materiales`. Acá van los benchmarks de planos nuevos, los modos de falla y la regla operativa.

## En una frase
Un VLM de frontera **lee bien el texto de un plano y sirve para resumirlo y ubicar cosas**, pero **en cubicación, cotas, símbolos densos y planos escaneados se equivoca de forma frecuente y segura de sí misma**. Lo confiable viene de herramientas deterministas (OCR por mosaicos, detectores, validadores de reglas, IFC) con el VLM como orquestador, y de una persona que firma.

## Lo esencial (lo que un jefe de obra o un gerente de proyecto debe saber)
1. **El techo actual en planos reales de construcción está bajo el nivel de un profesional.** En DrawingVQA (33 planos «Issued for Construction», 92 preguntas) el mejor modelo de la tabla principal saca 71,7 % y Gemini-3-pro-preview 77,2 %; **profesionales del rubro sacan 94,9 %**. En preguntas de razonamiento de experto, los modelos bajan a 33-70 % [V, Jung, Fu & Golparvar-Fard 2026, tabla 2].
2. **Cubicar desde el PDF es lo más débil.** En DrawingVQA, la categoría peor para todos los modelos es la cubicación (QTO): el mejor llega a 41,7 % [V, misma fuente]. En un benchmark de cubicación residencial (10 juegos de planos, 1.348 partidas), siete modelos de frontera trabajando desde el PDF quedan entre **34,7 y 61,4** de puntaje compuesto y su precisión de cantidad (dentro de ±25 %) va de 40 a 53 %; los cubicadores humanos, 77,6 compuesto y 87,9 % de precisión [V, Chicelli et al. 2026, tabla 1, **paper de la empresa que vende el sistema**].
3. **Un modelo solo, «a pelo», sobre un plano estructural escaneado no sirve.** Extraer vigas de 300 láminas escaneadas de marcos de hormigón armado: **F1 0,301 con un solo modelo sin ayuda** contra 0,994 cuando el modelo trabaja con OCR, visión y validadores de reglas estructurales que le hacen revisar la zona en conflicto [V, Xu et al. 2026, BlueprintAgent].
4. **Los errores típicos se repiten en todos los trabajos:** símbolos mal contados, cotas y escala que no se aterrizan a la geometría, referencias entre láminas que no se siguen hasta el final, tablas desalineadas, notas al pie y exclusiones que se saltan, ruido de escaneo y revisiones que reemplazan a otras [V, GDP.pdf 2026; DrawingVQA 2026].
5. **Leer la planilla de enfierradura sí tiene solución, pero no con un VLM general.** Un sistema dedicado (mosaicos con traslape + detector YOLOv11 + reconocedor TrOCR) logra 2,8 % de error por carácter en anotaciones de armadura y planillas [V, Hong et al. 2026, ISARC]. Un 2,8 % por carácter igual puede romper una de cada cinco anotaciones del tipo «Ø12@150» si los errores fueran independientes [I, cálculo propio con 7 caracteres]: sirve para pre-llenar, no para verificar.
6. **Si existe IFC actualizado, se consulta el modelo, no la imagen.** Consultar IFC estructurado llega a 96 % en un estudio chico (ver `lit-llm-construccion` [15]); leer el plano rasterizado, 40-77 % según la tarea. La brecha es de método, no de modelo.

## Detalle técnico

### Benchmarks de lectura de planos 2024-2026 (nuevos respecto de `lit-llm-construccion`)
| # | Trabajo | Qué mide | Resultado | Marca |
|---|---|---|---|---|
| 1 | Jung, Fu & Golparvar-Fard (2026), **DrawingVQA**, arXiv:2607.15418 | 33 planos reales emitidos para construcción, 92 preguntas en 3 niveles: percepción (R1), interpretación de contexto (R2), razonamiento de experto (R3); 12 modelos | Gemini-2.5-pro 71,7 (R1 80,6 · R2 76,5 · R3 55,6); o3 58,7; Claude-4.5-Sonnet 57,6 (R3 40,7); GPT-4o 48,9; azar 27,2. Humanos: pregrado 62,8, posgrado y jóvenes profesionales 78,2, **profesionales 94,9**. QTO es la peor categoría (máx. 41,7) | [V tabla 2, arxiv.org/html/2607.15418v1] |
| 2 | Chicelli et al. (2026), **Handoff-H1**, arXiv:2608.15032 (vendedor) | Cubicación de materiales desde 10 juegos de planos residenciales con cubicación experta consensuada (2.009 partidas; 1.348 puntuadas) | Modelos solos desde el PDF: 34,7-61,4 compuesto; cobertura 26,7-77,3 %; precisión ±25 % 40,0-52,8 %. Cubicadores humanos 77,6 (cobertura 65,5 %, precisión 87,9 %). Su sistema con herramientas 81,6. **«La cobertura supera a la precisión en los siete modelos»**: encuentran la partida pero yerran la cantidad. Tabiquería y estructura de madera son lo peor (≤57 y ≤54) porque exigen derivar (espesor de muro, pendiente de techo, modulación) | [V tabla 1 y texto] |
| 3 | Xu, Yang, Wang, Fan & Wang (2026), **BlueprintAgent**, arXiv:2609.07362 | 300 láminas escaneadas reales de 20 proyectos de marcos de hormigón armado → modelo estructural para análisis | Un solo VLM sin ayuda: F1 vigas 0,301; flujo fijo: 0,820; agente con validadores de reglas que disparan relectura local: 0,994. Los errores del modelo solo violan apoyos viga-columna, número de vanos y continuidad entre pisos | [V resumen] |
| 4 | Hong, Im, Xu, Shim, Wang & Kim (2026), ISARC, doi:10.22260/ISARC2026/0197 | Planos estructurales y **planillas de armaduras** reales: detección de texto (YOLOv11) + reconocimiento (TrOCR) con mosaicos traslapados | Error por carácter de hasta 0,028 en anotaciones densas de armadura y tablas; plantea el cruce plano-planilla como objetivo, no lo reporta resuelto | [V resumen, iaarc.org] |
| 5 | Garre, Ritchie, Mehta & Chen (2026), **GDP.pdf**, arXiv:2607.11192 | 100 preguntas de profesionales de 10 rubros sobre PDF reales (incluye planos de construcción), filtradas para que al menos 2 modelos fallen | Mejor de 17 modelos aprueba 30,7 %; fallas recurrentes: tablas desalineadas, notas y exclusiones saltadas, **símbolos de planta mal contados, ruido de escaneo, enmiendas que reemplazan texto anterior** | [V resumen] |
| 6 | Huang et al. (2026), arXiv:2607.18997 | Detección de zonas de la lámina (viñeta, tablas, vistas, notas) en planos AEC | RF-DETR mAP50 0,949; Qwen3-VL F1 0,911; los modelos entrenados con documentos genéricos se degradan («interferencia de dominio») | [V resumen] |
| 7 | Bai et al. (2026), **K-OPSD**, arXiv:2609.34082 | Post-entrenamiento de Qwen3-VL sobre AECV-Bench con verificador | Puntaje juez 0,819 y exactitud combinada 0,738: el ajuste de dominio sube el piso, pero sigue lejos del profesional | [V resumen] |
| 8 | Gadekar, Sakhinana & Runkana (2026), arXiv:2609.05880 | 3.000 preguntas de topología sobre diagramas P&ID (qué conecta con qué) | Solo imagen: 36,7-41,3 % exacto; obligando a responder consultando un grafo recuperado del dibujo: 74,3-76,0 %. El grafo mismo acierta F1 0,742 en conexiones: el error de percepción se arrastra | [V resumen] |
| 9 | Subedi et al. (2026), **PlanSightRAG**, arXiv:2608.26091 | Búsqueda y cumplimiento sobre 1.898 láminas tipo de 5 DOT de EE. UU. | Ubicar la lámina correcta: 91,5 % Recall@5. El veredicto de cumplimiento llega a 100 % **solo si se le entrega el umbral de la regla ya resuelto**; un OCR sin VLM ya llegaba a 76,4 % | [V resumen] |
| 10 | Shi, Gan & Jiang (2026), arXiv:2610.09313 | Por qué los VLM pierden objetos chicos (planos, documentos); ~187.000 consultas a 12 VLM | Pierden lo chico por pocos tokens visuales por objeto y por pedir demasiado en una sola llamada; dividir la imagen en mosaicos sin alejar el zoom subió el recall hasta de 0,62 a 0,90 | [V resumen] |
| 11 | Petersson et al. (2025), **Blueprint-Bench**, arXiv:2509.25229 | Reconstruir la planta desde ~20 fotos por departamento (50 departamentos) | La mayoría de los modelos rinde **igual o peor que el azar**; los agentes con iteración no mejoran | [V resumen] |
| 12 | Parikh & Garcia del Castillo y Lopez (2026), **ARCH-B**, arXiv:2609.34047 | Reconocer el mismo edificio entre foto, planta, elevación, corte y render (354 preguntas, 25 modelos) | 10,5-83,9 %; lo más débil es **relacionar planta con foto** | [V resumen] |
| 13 | DeFazio et al. (2024), arXiv:2409.12842 | Usar una planta tipo mapa para planificar recorridos (robots) | 0,96 de éxito en tareas de 9 pasos; **cae en áreas grandes y abiertas** | [V resumen] |
| 14 | Khan et al. (2024), arXiv:2411.03707 | Extraer tolerancias GD&T de 400 planos mecánicos | Un modelo chico ajustado (Florence-2, 0,23 B) supera en F1 a GPT-4o y Claude-3.5-Sonnet sin ajuste en 52,4 %, con 43,2 % menos alucinación | [V resumen] |
| 15 | Kou et al. (2026), **MechVQA**, arXiv:2605.30794 | 3,3 mil planos mecánicos, 21 mil preguntas | Los MLLM son frágiles con alta densidad de anotación y reglas de proyección; un modelo de dominio supera al mejor cerrado por 7,6 puntos | [V resumen] |
| 16 | Valverde et al. (2026), **Blueprint2CAD**, arXiv:2611.02433 | ¿Este plano y este render son la misma pieza? | VLM sin ajuste: 0,52-0,67 de exactitud (azar 0,5) con sesgo a responder sí o no | [V resumen] |

### Lo que sí funciona en planos: herramientas específicas, no el VLM solo
| Trabajo | Tarea | Resultado | Marca |
|---|---|---|---|
| Luo et al. (2025), **ArchCAD-400K**, arXiv:2503.22346 | Detección de símbolos en planos CAD de arquitectura (413.062 trozos de 5.538 planos) | Dataset 26 veces mayor que los previos; modelo base DPSS estado del arte | [V resumen] |
| Dosi et al. (2025), **SkeySpot**, arXiv:2508.10449 | Símbolos eléctricos en 45 planos **escaneados** (2.450 instancias, 34 clases) | YOLOv8 mAP 82,5 % | [V resumen] |
| Chen et al. (2026), **SALI-FP**, arXiv:2609.25615 | Plantas de arquitectura → polígonos y relaciones revisables | 11.534 plantas procesadas, 752.510 objetos con polígono válido; salida pensada para revisión humana antes de CAD/BIM | [V resumen] |
| Castaño Molina & García de Soto (2026), **Pano2BIM**, arXiv:2611.00097 | IFC4 LOD 200 desde planta con medidas + una foto 360° | El VLM falla en ubicar en metros; con herramientas geométricas, IoU 0,53 vs 0,44; un solo laboratorio | [V resumen] |

### Modos de falla y qué los resuelve
| Falla | Evidencia | Mitigación conocida |
|---|---|---|
| **Escala y cotas**: no aterriza la cota a la geometría; mide «a ojo» | DrawingVQA nombra escala y acotado como punto débil [1]; Pano2BIM: VLM no ubica en metros [Pano2BIM] | Leer la cota como texto y citarla; **nunca medir sobre la imagen**; si hace falta una medida derivada, ir al IFC o a CAD |
| **Derivar cantidades** (largo de muro con o sin espesor, área de techo por pendiente, modulación) | Handoff-H1 [2]: tabiquería ≤57, estructura ≤54 | Reglas de cubicación explícitas (en Chile, NCh 353, ver ficha `nch353-cubicacion-reglas`) y cubicador humano |
| **Símbolos densos y chicos** | AECV-Bench 0,40-0,55; GDP.pdf [5]; DrawingVQA: soldadura y símbolos estructurales [1] | Detector entrenado (ArchCAD, SkeySpot) + mosaicos [10]; dar el conteo como estimado |
| **Referencias entre láminas** (llamadas a detalle, cortes, ejes) | DrawingVQA: se detiene en el primer vínculo plausible [1] | Índice de láminas + búsqueda (PlanSightRAG [9]); persona confirma |
| **Tablas y planillas** (cuadro de recintos, planilla de armaduras, cuadro de puertas) | GDP.pdf: tablas desalineadas [5] | Extraer texto del PDF vectorial o OCR dedicado [4]; cruce con totales |
| **Planos escaneados** | GDP.pdf: ruido de escaneo [5]; BlueprintAgent: modelo solo F1 0,301 [3] | OCR + validadores de reglas [3]; si es antiguo y crítico, levantamiento en terreno |
| **Revisiones** (lámina B reemplaza a A) | GDP.pdf: enmiendas que reemplazan texto [5] | Control documental: Alertín pregunta la revisión vigente antes de leer [I] |
| **Seguridad aparente**: responde fluido aunque esté mal | P&ID: inventa o pierde conexiones [8]; Blueprint2CAD: sesgo sí/no [16] | Obligar a citar lámina y zona; responder «no puedo confirmarlo» |

### Plano vs. IFC/BIM: cuándo gana cada uno
| Pregunta | Fuente preferida | Por qué |
|---|---|---|
| Cantidades, áreas, volúmenes, largos | IFC (cantidades y Psets) o planilla nativa | Dato estructurado y trazable; el VLM tiene 40-53 % de precisión en cantidades [2] |
| ¿Qué hay en el piso 3? ¿Qué muro toca qué losa? | IFC (grafo espacial) | IfcLLM 96 % en 30 consultas [lit-llm-construccion 15] |
| Armadura de un elemento | Planilla de armaduras (texto) + plano de cálculo firmado; IFC solo si se modeló la armadura | Muchas veces la armadura no viene modelada en el IFC de arquitectura o estructura [I] |
| Nota general, especificación en lámina, rótulo, revisión | Plano (texto del PDF) | Está solo en el plano; el texto se lee bien (hasta 0,95 en OCR, AECV-Bench) |
| Qué es contractual | **El plano emitido y firmado** | En obra chilena el documento que manda suele ser el plano aprobado y las EETT, no el modelo, salvo que el contrato diga otra cosa [I]: si IFC y plano no calzan, se reporta la diferencia, no se elige uno |

## Cómo lo usa Alertín en obra

### Regla de lectura de planos (semáforo)
**Verde: puede leer el plano y responder, citando lámina, revisión y zona.**
- Resumir una lámina o un juego de planos («qué trae la lámina E-201»).
- Leer viñeta: proyecto, especialidad, escala declarada, revisión, fecha, profesional.
- Ubicar recintos, ejes y en qué lámina está algo («¿dónde está el detalle de la escalera?»).
- Leer notas generales y textos de especificación tal como están escritos.

**Amarillo: puede leer, pero entrega como estimado y pide confirmación.**
- Contar puertas, ventanas, artefactos, luminarias o enchufes (literatura: 40-55 % de exactitud). Siempre con «estimado, confirmar con el cuadro o el IFC».
- Transcribir una cota individual legible, **como texto citado**, nunca derivada ni medida en la imagen.
- Seguir una llamada a detalle o corte en otra lámina.
- Cualquier lectura sobre un plano escaneado o una foto de plano.

**Rojo: no lo hace desde la imagen. Va al IFC, a la planilla nativa o a una persona.**
- **Cubicar** (m², m³, kg de fierro, ml): al IFC o a la planilla y al cubicador; regla NCh 353.
- **Verificar armaduras** (diámetro, espaciamiento, empalmes, anclajes, cruce plano-planilla): al calculista o al ITO. Un error aquí es estructural.
- **Cotas críticas**: niveles de piso terminado, ejes, distanciamientos, rasantes, pendientes de alcantarillado, alturas libres: a la cota escrita en el plano firmado y al topógrafo o al arquitecto.
- Compatibilizar especialidades (interferencias): al modelo federado o a la reunión de coordinación.
- Decidir si se hormigona, se recibe una partida o se aprueba un cambio: siempre una persona.

Orden de consulta de Alertín: **IFC vigente → texto del PDF vectorial o planilla nativa → VLM sobre la imagen (solo verde y amarillo) → persona**. Si la lámina no indica revisión o hay dos revisiones, pregunta antes de leer [I].

### Preguntas que podrá responder
- «¿Puedes cubicar el hormigón de la losa del piso 4 desde este PDF?» → No desde la imagen; pide el IFC o la planilla y explica por qué (QTO máx. 41,7 % en DrawingVQA).
- «¿Qué dice la nota 3 de la lámina A-101?» → Sí, citando.
- «¿Cuántas ventanas tiene el piso tipo?» → Estimado con advertencia y recomienda el cuadro de ventanas.

### Alertas que podrá dar
- «Este plano es escaneado: mi lectura de cotas y símbolos no es confiable.»
- «La cantidad del IFC y la del plano no calzan: hay que ver cuál es la revisión vigente.»
- «Me pediste verificar la enfierradura: eso lo firma el calculista o el ITO; te dejo lo que leí marcado como no verificado.»

## Errores comunes y trampas
- **Creer que el puntaje alto de un modelo se traslada a tu obra.** DrawingVQA tiene 92 preguntas; Handoff-H1, 10 juegos de planos de EE. UU. en pulgadas. Ninguno usa planos chilenos, NCh ni nomenclatura local («planilla de enfierradura», «cuadro de recintos») [V, ausencia en los resúmenes leídos].
- **«Gemini superó al humano promedio».** Es cierto en DrawingVQA (71,7 vs 68,4), pero el promedio mezcla estudiantes de pregrado; frente a profesionales (94,9) la brecha es de 17-23 puntos [V, tabla 2].
- **Tomar el benchmark del vendedor como verdad.** Handoff-H1 lo publica la empresa que vende el sistema y su conjunto de datos no es público (solo «a pedido») [V resumen]. Sus cifras de los siete modelos son útiles como orden de magnitud.
- **Medir sobre la imagen con la escala de la viñeta.** El PDF pudo imprimirse a otra escala, y el VLM no mide en píxeles de forma confiable [I + Pano2BIM].
- **Usar «0,028 de error» como exactitud de anotación.** Es por carácter; por anotación el error es mayor [I].
- **Confundir texto bien leído con plano entendido.** OCR llega a 0,95 y el conteo de símbolos queda en 0,40-0,55 (AECV-Bench): leer no es interpretar.
- **Asumir que el IFC siempre tiene la respuesta.** Puede estar desactualizado frente al plano emitido o no traer la armadura [I]: se reporta la diferencia.

## Verificación adversarial
| Conclusión | Fuente que la contradice | Resolución |
|---|---|---|
| Los VLM no leen bien planos | DeFazio 2024: 0,96 en navegación sobre plantas; DrawingVQA: Gemini supera al humano promedio | Leen bien topología simple y texto; fallan en cantidades, cotas, símbolos densos y razonamiento de experto. La regla es por tarea, no «sí o no» |
| No se puede cubicar con IA | Handoff-H1: 81,6 compuesto, sobre cubicadores humanos | Lo logra un sistema con visión dedicada y base de conocimiento, no un VLM solo, y lo reporta el vendedor sobre 10 juegos. Alertín no tiene ese sistema: cubicación queda en rojo |
| Planos escaneados son ilegibles | BlueprintAgent: F1 0,994 en 300 láminas escaneadas | Con OCR, visión y validadores estructurales sí; el modelo solo da 0,301. Sin esas herramientas, rojo |
| La planilla de armaduras se puede automatizar | Hong 2026: CER 0,028 | Pre-llenado sí; la verificación sigue siendo humana porque el error por anotación no es despreciable [I] |

## Fuentes (todas consultadas el 27-nov-2026)
1. Jung, Fu & Golparvar-Fard (2026). DrawingVQA. arXiv:2607.15418 · https://arxiv.org/html/2607.15418v1 (tabla 2)
2. Chicelli, Alves, Anselmo, Weinberg, Lemos & Baryla (2026). Handoff-H1. arXiv:2608.15032 · https://arxiv.org/html/2608.15032v1 (tabla 1) · vendedor
3. Xu, Yang, Wang, Fan & Wang (2026). BlueprintAgent. arXiv:2609.07362
4. Hong, Im, Xu, Shim, Wang & Kim (2026). Automatic Semantic Parsing of Structural Drawings and Rebar Schedules… Proc. 43rd ISARC, pp. 1538-1545. doi:10.22260/ISARC2026/0197 (resumen en la página del DOI)
5. Garre, Ritchie, Mehta & Chen (2026). GDP.pdf. arXiv:2607.11192
6. Huang, Lombardi, Elnagar et al. (2026). Benchmarking Deep Learning Approaches for AEC Engineering Drawing Layout Detection… arXiv:2607.18997
7. Bai, Chionna, Amol, KC & Tinnemeyer (2026). K-OPSD. arXiv:2609.34082
8. Gadekar, Sakhinana & Runkana (2026). Grounded and Faithful P&ID Reasoning. arXiv:2609.05880
9. Subedi, Datta, Abdelaty & Sheshappanavar (2026). PlanSightRAG. arXiv:2608.26091
10. Shi, Gan & Jiang (2026). Why VLMs Miss Small Objects, and When Zooming In Is Safe. arXiv:2610.09313
11. Petersson et al. (2025). Blueprint-Bench. arXiv:2509.25229
12. Parikh & Garcia del Castillo y Lopez (2026). ARCH-B. arXiv:2609.34047
13. DeFazio et al. (2024). Vision Language Models Can Parse Floor Plan Maps. arXiv:2409.12842
14. Khan, Chen, Ng, Feng, Tan & Moon (2024). Fine-Tuning VLM for Automated Engineering Drawing Information Extraction. arXiv:2411.03707
15. Kou et al. (2026). MechVQA. arXiv:2605.30794
16. Valverde, Xie-Li, Wang & Conde (2026). Blueprint2CAD. arXiv:2611.02433
17. Luo et al. (2025). ArchCAD-400K. arXiv:2503.22346
18. Dosi, Meena, Rajpura & Meena (2025). SkeySpot. arXiv:2508.10449
19. Chen et al. (2026). SALI-FP: Evidence-gated multimodal parsing and vectorization of architectural floor plans. arXiv:2609.25615
20. Castaño Molina & García de Soto (2026). Pano2BIM. arXiv:2611.00097
- Citados desde `fichas/ciencia/lit-llm-construccion.md` (sin repetir): AECV-Bench arXiv:2601.04819 (resumen releído hoy), DesignQA arXiv:2404.07917, DrafterBench arXiv:2507.11527, IfcLLM arXiv:2605.13236, BIM-Edit arXiv:2606.20146.
- No verificado: Ying et al., «Automated Detection and Recognition of Steel Rebar Annotations in Engineering Drawings Using Deep Learning», SSRN doi:10.2139/ssrn.5254630 (Crossref sin resumen; no leído).

## Temas nuevos que abrió esta ficha (para el backlog)
- `planilla-enfierradura-lectura` — cómo es la planilla de armaduras chilena (formato, marcas, Ø, largos, kg) y qué se puede extraer de forma automática
- `eval-planos-chilenos` — set propio de 30-50 preguntas sobre planos chilenos reales (con permiso) para medir a Alertín con el semáforo
- `control-documental-revisiones-planos` — revisiones, transmittals y plano vigente en obra chilena (qué manda si IFC y plano no calzan)
- `ocr-mosaicos-planos-pdf` — pipeline de texto del PDF vectorial + mosaicos para láminas grandes antes del VLM
