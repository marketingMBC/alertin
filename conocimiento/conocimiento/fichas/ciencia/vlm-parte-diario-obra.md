# Modelos de visión y lenguaje (VLM) para armar el parte diario de obra desde fotos, audios y mensajes
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (24 referencias con DOI o arXiv ID verificados en Crossref, la API de arXiv o el repositorio institucional el 27-nov-2026; las cifras vienen de los resúmenes, no de los PDF completos; siete trabajos de Elsevier no tienen resumen en las APIs abiertas y de ellos solo uso título, autores, revista y DOI; OpenAlex devolvió 429 toda la sesión) · Autor: Investigación asistida por IA · Sirve a: Alertín (diseño del parte diario por WhatsApp + cámaras), desarrollo de IA, especialista openBIM (evals), preparación del Hack CChC 2026

Convención: [V] = leído en el resumen o en los metadatos oficiales el 27-nov-2026 · [I] = inferido, de práctica o de segunda mano: confirmar antes de usarlo hacia afuera. Nada de esto es cifra propia verificada.

Para no repetir: el panorama general LLM/VLM en AEC (AECV-Bench, CivilBench, DesignQA, DrafterBench, RAG normativo) está en `lit-llm-construccion.md`; VisualSiteDiary y ConRank (avance por fotos) en `lit-progress-monitoring.md`; BlindTest y conteo de materiales en `vision-conteo-materiales.md`; Adil et al. 2025, Orooje et al. 2026 y ConstructionSite10k (GPT-4V con P 18,2 % en EPP) en `lit-safety-vision.md`. Acá solo los cito para comparar y me concentro en **generar el reporte**, **medir la alucinación** y **qué campo del parte puede llenar Alertín solo**.

## En una frase
Hay al menos seis trabajos 2023-2026 que generan reportes de obra con un LLM o un VLM (desde video, fotos de un dron o un robot, o un chatbot en mensajería), pero **ninguno publica en su resumen una exactitud por campo del parte diario**: demuestran que se puede, no cuánto se equivoca. Donde sí hay cifras (seguridad), los VLM dan **recall alto y precisión baja**, alucinan objetos que «suelen estar» en una obra y no cuentan bien. Para Alertín, el patrón respaldado es **borrador con evidencia enlazada a cada frase, campos numéricos desde fuentes estructuradas y firma del jefe de terreno**.

## Lo esencial (lo que un jefe de obra o un gerente de proyecto debe saber)
1. **El parte diario automático ya se publicó, pero sin exactitud medida en el resumen.** Xiao et al. (2024) extraen productividad y actividad de video con visión por computador y se lo pasan a ChatGPT; validaron con una app web en una obra de Hong Kong durante **un mes** [V, resumen en repositorio MTU]. AutoRepo (Pu et al. 2023) genera informes de inspección con un vehículo no tripulado y un LLM multimodal en una obra real y los califica de «alta calidad» sin cifra en el resumen [V, arXiv 2310.07944].
2. **El canal de mensajería funciona, y lo prefieren los subcontratos.** Cho, Lee, Song & Jeong (2023) montaron un chatbot dentro de un mensajero para que los subcontratistas reporten su faena y una app para el contratista general; en **3 obras** el chatbot cubrió todas las tareas del reporte diario y bajó el tiempo, y la prueba de usabilidad favoreció esa división (chatbot para subcontratos, app para el GC) [V, resumen vía índice Structurae; ficha de Automation in Construction 154:105007]. Es el antecedente más cercano a «Alertín por WhatsApp».
3. **Donde hay cifras, el patrón es recall alto y precisión baja.** SiteShield (fotos + audio + RAG) llega a F1 0,82 con **precisión 0,76 y recall 0,96** [V, arXiv 2510.04145]; GPT-4V en ConstructionSite10k, P 18,2 % y R 89,4 % en EPP [V, ya en `lit-safety-vision`]. En un parte diario eso se traduce en **muchas observaciones de más**: el VLM rara vez se le escapa algo, pero inventa o exagera.
4. **Los VLM alucinan justo lo que es típico de una obra.** POPE muestra que se alucinan con más frecuencia los objetos **frecuentes en los datos de entrenamiento o que suelen aparecer junto a los que sí están** [V, arXiv 2305.10355]. En obra: casco, andamio, betonera, malla, aparecen en la descripción porque «van con» la escena [I, extrapolación]. En HallusionBench, GPT-4V logró **31,42 %** de exactitud por par de preguntas y el resto de los 15 modelos, menos de 16 % [V, arXiv 2310.14566].
5. **Los audios también alucinan.** Whisper transcribió con precisión la mayoría de los audios, pero **cerca de 1 %** trajo frases enteras que no estaban en el audio, 38 % de esas con daños explícitos (asociaciones falsas, autoridad inventada), y más en hablantes con **pausas largas** [V, Koenecke et al. 2024, FAccT, arXiv 2402.08021]. Un audio de WhatsApp en obra con ruido de fondo y silencios entre frases cae en el caso de riesgo [I]. No encontré ningún paper de reconocimiento de voz con ruido de obra ni con español de Chile.
6. **Lo que mejora los números: estructura antes del VLM.** Poner un detector antes del VLM chico subió el F1 de **34,5 % a 50,6 %** (Gemma-3 4B) con solo 2,5 ms extra por imagen [V, arXiv 2604.05210]; marcar regiones en la imagen (Set-of-Mark) mejoró los informes en escenas complejas [V, ISARC 2024]; el ajuste fino con LoRA de Qwen3-VL-8B (0,25 % de los parámetros) llegó a **P 0,890 / R 0,842 / F1 0,861** en 21 clases de peligro, pero sigue confundiendo clases parecidas y escenas complicadas [V, Buildings 16:4498, 2026]; la cadena de pensamiento (CoT) fue la mejor estrategia de prompt en 5 modelos [V, arXiv 2506.07436, IEEE Access 2026].
7. **Los benchmarks de obra muestran el techo.** En SafeBuild-Bench (3.314 instancias de más de 3.000 imágenes verificadas por expertos, archivos reales de inspección con variación de obra y de mes), **el mejor MLLM queda cerca de 60** de puntaje [V, arXiv 2608.00068]. CARES, que convierte una conversación en parte diario con RAG normativo, logró **fidelidad 0,74** (respuestas respaldadas en la fuente) con 15 estudiantes [V, arXiv 2609.19429]: aproximadamente una de cada cuatro afirmaciones sin respaldo completo [I, lectura de la métrica].
8. **Identifica etapas y máquinas; no localiza ni mide.** GPT-4V sobre imágenes aéreas identifica etapas, materiales y maquinaria, pero falla en localizar y segmentar con precisión [V, arXiv 2412.16108]. Un detector de vocabulario abierto rinde menos que uno chico ajustado a la obra (instalaciones MEP vistas desde un robot) [V, arXiv 2501.09267]; OWLv2 llegó a AP 0,649 en cascos sin entrenamiento [V, arXiv 2410.12225].
9. **El estado del arte recomienda dejar a la vista los pasos intermedios.** El pipeline de Naderi et al. (2025) separa descripción de escena (VLM), recuperación de la norma, evaluación por regla (VLM) e informe (LLM), y **expone cada artefacto intermedio con humano en el ciclo**; recall alto y precisión competitiva, pero validado solo en laboratorio [V, arXiv 2512.13974]. PROVE encontró que **muy pocos VLM equilibran utilidad y veracidad** en respuestas abiertas [V, arXiv 2410.13121].
10. **Nada en español ni con jerga chilena.** Todos los datasets citados están en inglés o chino; ninguno usa partidas tipo «moldaje», «enfierradura», «descimbre», ni formato de Libro de Obras [I, ausencia en los resúmenes revisados].

## Detalle técnico

### 1. Trabajos que generan reportes de obra (2023-2026)
| # | Referencia (DOI / arXiv) | Entrada → salida | Resultado en el resumen | Marca |
|---|---|---|---|---|
| 1 | Xiao, Wang, Zhang, Chen & Darko (2024), *Automation in Construction* 168:105874, 10.1016/j.autcon.2024.105874 | Video de obra → visión por computador (productividad, actividades) → ChatGPT → **parte diario** | App web validada **1 mes** en una obra de Hong Kong; sin exactitud en el resumen | [V, resumen en digitalcommons.mtu.edu] |
| 2 | Cho, Lee, Song & Jeong (2023), *Automation in Construction* 154:105007, 10.1016/j.autcon.2023.105007 | Chatbot en mensajero (subcontratos) + app (contratista) → **reporte diario de trabajo** | 3 obras; cubre todas las tareas del reporte, reduce tiempo; usabilidad favorece chatbot + app | [V, resumen vía Structurae; metadatos Crossref] |
| 3 | Pu, Yang, Li, Guo & Li (2023), **AutoRepo**, arXiv:2310.07944 | Vehículo no tripulado + MLLM → informe de inspección | Probado en obra real; «alta calidad» sin cifra | [V resumen] |
| 4 | Pu, Yang, Shi & Jin (2024), ISARC, 10.22260/isarc2024/0130 | Fotos con marcas Set-of-Mark → MLLM → informe de inspección | Cumple lo básico; SoM mejora calidad en escenas complejas; sin cifra | [V resumen S2] |
| 5 | Wang et al. (2025), **SiteShield**, arXiv:2510.04145 | Fotos + **audio** + RAG → informe de seguridad | **F1 0,82, P 0,76, R 0,96, Hamming loss 0,04**; supera a LLM unimodales sin RAG | [V resumen] |
| 6 | Naderi, Shojaei, Agee, Afsari & Akanmu (2025), arXiv:2512.13974 | Robot con SLAM → VLM describe → RAG (OSHA) → VLM evalúa → LLM redacta | Recall alto, precisión competitiva con modelos cerrados; **solo laboratorio**, 3 escenarios | [V resumen] |
| 7 | Yang, Wu, Tian & Zhang (2026), **CARES**, arXiv:2609.19429 | Diálogo multiagente + RAG normativo → **parte diario estructurado** con fuentes a la vista | Fidelidad **0,74**, relevancia 1,00; recuperación a mejorar; 15 estudiantes | [V resumen] |
| 8 | Chen & Yin (2025), **ChatCH**, *Adv. Eng. Informatics* 66:103478, 10.1016/j.aei.2025.103478 | VLM ajustado → identificación de peligros → informe estructurado | Robusto con pocos ejemplos (sin cifra en lo leído) | [I, snippet de búsqueda; resumen no accesible] |
| 9 | Ye, Luo & Zhao (2026), *Buildings* 16:4498, 10.3390/buildings16224498 | Qwen3-VL-8B + LoRA → peligro + **medida correctiva** con norma | P 0,890 / R 0,842 / F1 0,861 (21 clases); confunde clases parecidas | [V resumen Crossref] |
| 10 | Uhm, Kim & Lee (2025; autores según el preprint SSRN 10.2139/ssrn.4983046), **Accivid**, *AutCon* 106363, 10.1016/j.autcon.2025.106363 | Video de accidentes → LMM + GraphRAG → análisis | Solo metadatos | [V metadatos] |

### 2. Captioning y VQA de escenas de obra
| # | Referencia | Qué hace | Resultado | Marca |
|---|---|---|---|---|
| 11 | Jung, Cho, Hsu & Golparvar-Fard (2024), **VisualSiteDiary**, *AutCon* 165:105483 | Pie de foto del registro fotográfico para el parte | Ver `lit-progress-monitoring` #27 | [V, otra ficha] |
| 12 | Gil & Lee (2024), *AutCon* 164:105470, 10.1016/j.autcon.2024.105470 | EPP sin entrenamiento vía captioning | Solo metadatos | [V metadatos] |
| 13 | Li, Xu, Zhang, Mei & Huang (2026), *AutCon* 183:106790, 10.1016/j.autcon.2026.106790 | Peligro de caída + captioning con VLM adaptado | Solo metadatos | [V metadatos] |
| 14 | Yong, Liu & Lee (2024), CRC 2024 pp. 709-718, 10.1061/9780784485293.071 | Captioning ergonómico con aumento de pies de foto | Solo metadatos | [V metadatos] |
| 15 | Hussain, Lee, Abbas, Zaidi, Pedro & Park (2026), *AutCon* 182:106728, 10.1016/j.autcon.2025.106728 | Asistente VLM para inspección de seguridad | Solo metadatos | [V metadatos] |
| 16 | Jeong (2027), *AutCon* 193:107347, 10.1016/j.autcon.2026.107347 | Ubicar en el tiempo acciones de maquinaria en video con VLM jerárquico | Solo metadatos; relevante para «horas de máquina» | [V metadatos] |
| 17 | Chaudhary, Uddin, Chandra, Ovid & Albert (2025), arXiv:2506.07436 (IEEE Access 2026, 10.1109/ACCESS.2026.3691685) | 5 MLLM × zero-shot/few-shot/CoT en peligros | CoT siempre mejor; GPT-4.5 y o3 lideran | [V resumen] |
| 18 | Adil, Ahmed, Aqib, Gonzalez, Lee & Mei (2026), arXiv:2604.05210 | YOLOv11n + 6 VLM chicos (≤4B) | F1 34,5 % → **50,6 %**; BERTScore 0,61 → 0,82; +2,5 ms | [V resumen] |
| 19 | Sahraoui (2025), tesis, arXiv:2511.15720 | Molmo 7B y Qwen2-VL 2B en ConstructionSite10k | Competitivos «en algunas configuraciones de prompt» | [V resumen] |
| 20 | Cui et al. (2026), **SafeBuild-Bench**, arXiv:2608.00068 (10.1145/3770855.3817581) | 3.314 instancias, variación temporal y de obra | Mejor MLLM ≈ **60** | [V resumen] |
| 21 | Ersoz (2024), IPCMC 2024, arXiv:2412.16108 | GPT-4V sobre fotos aéreas de avance | Etapas, materiales y máquinas sí; localización y segmentación no | [V resumen] |
| 22 | Abdalwhab et al. (2025), arXiv:2501.09267 | Vocabulario abierto vs detector ajustado (MEP, robot) | El ajustado gana | [V resumen] |
| 23 | Choi & Greer (2024), arXiv:2410.12225 | OWLv2 en cascos, 5.210 imágenes | AP 0,649 | [V resumen] |

### 3. Cómo se mide la alucinación (métodos generales, aplicables al parte)
| Método | Qué mide | Cifra | Cómo se traslada a Alertín |
|---|---|---|---|
| **POPE** (Li et al. 2023, arXiv:2305.10355) | Preguntas sí/no por objeto («¿hay una betonera?»), incluidos objetos ausentes frecuentes o co-ocurrentes | Alucinación «severa» en los LVLM de 2023; más en objetos frecuentes | Banco de preguntas sí/no con objetos **ausentes pero típicos de obra** por foto del set dorado [I] |
| **HallusionBench** (Guan et al. 2023, arXiv:2310.14566) | Pares de preguntas con grupo control (alucinación de lenguaje vs ilusión visual) | GPT-4V 31,42 %; otros < 16 % | Pares «antes/después» de la misma zona para detectar respuestas que no miran la imagen [I] |
| **PROVE** (Prabhu et al. 2024, arXiv:2410.13121) | Verificación programática de cada afirmación contra un grafo de escena | Pocos VLM equilibran utilidad y veracidad | Cada frase del parte debe apuntar a una foto o mensaje y poder verificarse [I] |
| **LLM-as-judge + adjudicación humana** (AECV-Bench) | Exactitud en QA abierto | Ver `lit-llm-construccion` #5 | Juez automático para el volumen; el jefe de terreno decide los empates [I] |
| **Fidelidad RAG** (CARES) | Fracción de la respuesta respaldada por la fuente recuperada | 0,74 | Medir qué fracción del parte está respaldada por evidencia del día [I] |
| **Hallucination rate de ASR** (Koenecke et al. 2024, 10.1145/3630106.3658996) | Frases inventadas en la transcripción | ≈ 1 %, 38 % dañinas | Cotejar la transcripción con el audio en cifras, nombres y compromisos [I] |

### 4. Qué campo del parte diario puede llenar Alertín y con qué evidencia
Semáforo [I], derivado de las cifras de arriba; se ajusta cuando exista el set dorado propio.

| Campo del parte | Fuente recomendada | Confiabilidad del VLM/LLM | Regla para Alertín |
|---|---|---|---|
| Fecha, hora, obra, frente | Hora del mensaje en la API de WhatsApp y número que reporta | Alta (no depende del VLM) | Automático. No confiar en la fecha de la foto: WhatsApp recomprime las imágenes y puede quitar metadatos [I] |
| Clima | Servicio meteorológico por coordenadas | No usar el VLM | Automático desde la fuente; el VLM solo marca «lluvia visible» como observación |
| Dotación por empresa y especialidad | Asistencia (ver `asistencia-dt-res38`) y lo que reporta cada subcontrato | **Baja** si sale de contar personas en fotos (conteo con oclusión; BlindTest en `vision-conteo-materiales`) | Nunca contar personas en foto para el parte. Usar el registro de asistencia; el VLM puede avisar «se ven más personas que las reportadas» como alerta a confirmar |
| Actividades ejecutadas (partida y ubicación) | Mensajes del capataz + foto con eje/piso | Media: identifica etapa y elemento, no ubica ni confirma término | Borrador con foto enlazada; el jefe de terreno confirma |
| Cantidades ejecutadas (m², m³, kg) | Cubicación, guías, protocolo de hormigonado | **Muy baja** por foto | Nunca desde la foto; solo desde el dato que entrega una persona o un documento |
| Materiales recibidos | Foto de la guía de despacho | Media-alta en leer texto (OCR hasta 0,95 en AECV-Bench), baja en contar bultos | Leer folio, proveedor y cantidades de la guía; mostrar la foto; confirmar diferencias |
| Maquinaria en obra | Foto/cámara + reporte del operador | Media en presencia (GPT-4V identifica maquinaria); horas de uso sin validar | Presencia como sugerencia; horas desde el operador o el equipo |
| Observaciones de seguridad | Foto + norma recuperada | Recall alto, precisión baja (P 0,18-0,89 según estudio) | Lista «posibles hallazgos a revisar», cada uno con su foto; nunca afirmarlos como hechos ni nombrar trabajadores |
| Atrasos, interferencias, causas | Mensajes de texto y audios | Media (extracción de texto); audios con riesgo de frases inventadas | Citar el mensaje de origen; cifras y nombres de audios se confirman por escrito |
| Firma | Jefe de terreno | No aplica | Sin firma no es parte. El parte no reemplaza al Libro de Obras, que lleva anotaciones firmadas e individualizadas (OGUC 1.2.7, ver `oguc-1-2-profesionales-ito-revisor-independiente`) |

### 5. Cómo evaluar el parte de Alertín (propuesta [I], basada en los métodos de la sección 3)
1. **Set dorado**: 20-30 días de una obra real con fotos, audios y mensajes, y el parte que firmó el jefe de terreno como referencia.
2. **Métricas por campo**: coincidencia exacta en números (dotación, cantidades, folios); precisión, recall y F1 en listas (actividades, máquinas, hallazgos); **tasa de frases sin evidencia** (frases que no apuntan a una foto o mensaje); **tasa de edición** del jefe de terreno (campos corregidos / campos propuestos).
3. **Sondas de alucinación tipo POPE**: por foto, 3-5 preguntas sí/no con objetos ausentes pero típicos de la etapa.
4. **Audios**: 30-50 audios reales con transcripción humana; medir errores en **cifras, nombres de empresas y ejes/pisos**, más la tasa de frases inventadas.
5. **Abstención**: medir cuántas veces Alertín dice «no lo puedo ver en la foto» cuando corresponde; premiar la abstención correcta.
6. **Corrida triple** en los casos críticos (pass^3, como en `evals/investigador.md`), porque la salida varía entre corridas [I].

## Cómo lo usa Alertín en obra
- **Arma el borrador del parte al cierre del día** desde WhatsApp (texto, audio, fotos) y cámaras, con una columna de evidencia por línea (id de foto o mensaje) y un estado: *confirmado por documento*, *sugerido por IA*, *pendiente*.
- **Separa lo que sabe de lo que ve**: «Hormigonado losa piso 5, 42 m³ (guía 18.233, protocolo firmado)» frente a «Se observa moldaje en piso 6 (foto 14:22), por confirmar».
- **Pregunta en vez de inventar**: si falta la dotación de un subcontrato, le escribe al capataz antes del cierre; no la estima desde la foto.
- **Alertas que puede dar**: foto sin baranda en borde de losa (posible hallazgo, revisar); audio que menciona una cifra distinta a la del mensaje escrito; actividad reportada sin ninguna foto del frente.
- **Preguntas que podrá responder**: «¿qué tan confiable es que el parte diga que llegaron 3 camiones?» (alto si viene de 3 guías leídas; bajo si viene de contar camiones en una foto); «¿puede Alertín reemplazar el Libro de Obras?» (no: lo firma el profesional y lo exige la OGUC).
- **Lo que no promete**: medir avance físico o cantidades por foto, contar personas, ni anotar en el Libro de Obras.

## Errores comunes y trampas
- **Creerle a la demo.** Casi todos los trabajos de generación de reportes validan factibilidad en una obra o en laboratorio, sin exactitud por campo; no son evidencia de que funcione en una obra chilena.
- **Recall alto leído como «detecta todo bien».** Con precisión 0,18-0,76, la mayoría de las alertas pueden ser falsas; un parte lleno de hallazgos inventados es un riesgo contractual y de relación con el subcontrato [I].
- **Contar con el VLM** (personas, sacos, fierros, puertas en planos): ver `vision-conteo-materiales` y AECV-Bench.
- **Objetos «típicos» que no están**: el VLM escribe «trabajadores con casco y arnés» porque es lo esperable (sesgo de co-ocurrencia, POPE).
- **Fotos reenviadas o de otro día**: en WhatsApp una foto reenviada parece nueva; sin hora de captura confiable, el parte puede mezclar días [I].
- **Audios con pausas y ruido**: el ASR puede rellenar silencios con frases inventadas (Whisper, ≈1 %). Una cifra oída no entra al parte sin confirmación escrita (regla de casa: una transcripción de audio no es fuente escrita).
- **Clases parecidas**: «baranda provisoria» vs «línea de vida», «moldaje» vs «alzaprima»; el ajuste fino mejora pero sigue confundiendo [V, Buildings 2026].
- **Latencia y costo**: los VLM grandes son lentos para tiempo real [V, Adil et al. 2025]; para el parte diario no importa (es por lotes), para alertas en vivo sí [I].
- **Datos personales**: fotos y audios identifican trabajadores; un parte con nombres asociados a faltas es delicado. Revisar con revisión legal el marco vigente (ver backlog `videovigilancia-laboral-dt-ley21719`) antes de usar cámaras para algo más que avance [I].
- **Idioma**: modelos y datasets en inglés; la jerga chilena («descimbre», «enfierradura», «radier») puede traducirse mal o confundirse [I].

## Fuentes (URL, fecha de consulta 27-nov-2026)
APIs: http://export.arxiv.org/api/query · https://api.crossref.org/works/{doi} · https://api.semanticscholar.org/graph/v1 (por DOI; sin resumen para Elsevier) · OpenAlex con 429 toda la sesión. Cada referencia se resuelve en https://doi.org/{DOI} o https://arxiv.org/abs/{ID}.
1. 10.1016/j.autcon.2024.105874 · resumen: https://digitalcommons.mtu.edu/michigantech-p2/1204
2. 10.1016/j.autcon.2023.105007 · resumen vía https://structurae.net/en/literature/journal-article/chatbot-engaged-construction-daily-work-report-using-mobile-messenger
3. arXiv:2310.07944
4. 10.22260/isarc2024/0130
5. arXiv:2510.04145
6. arXiv:2512.13974
7. arXiv:2609.19429
8. 10.1016/j.aei.2025.103478 · página del autor https://qhcv.github.io/chenasuny/publications/chatch (no leída)
9. 10.3390/buildings16224498
10. 10.1016/j.autcon.2025.106363
11. 10.1016/j.autcon.2024.105483
12. 10.1016/j.autcon.2024.105470
13. 10.1016/j.autcon.2026.106790
14. 10.1061/9780784485293.071
15. 10.1016/j.autcon.2025.106728
16. 10.1016/j.autcon.2026.107347
17. arXiv:2506.07436 · 10.1109/ACCESS.2026.3691685
18. arXiv:2604.05210
19. arXiv:2511.15720
20. arXiv:2608.00068 · 10.1145/3770855.3817581
21. arXiv:2412.16108
22. arXiv:2501.09267
23. arXiv:2410.12225
24. arXiv:2305.10355 (POPE) · arXiv:2310.14566 (HallusionBench) · arXiv:2410.13121 (PROVE) · arXiv:2402.08021 / 10.1145/3630106.3658996 (Careless Whisper) · arXiv:2601.04819 (AECV-Bench, comparación) · arXiv:2508.11011 / 10.1017/dce.2026.10044 (ConstructionSite10k, comparación)

No verificado: resultados numéricos de los trabajos de Elsevier sin resumen (#8, #10, #12-#16); los detalles de Cho et al. vienen de un índice secundario (Structurae), no de la editorial.

## Temas nuevos que abrió esta ficha (para el backlog)
- `asr-audios-whatsapp-obra` — transcripción de audios de obra en español de Chile: ruido, jerga, pausas, tasa de frases inventadas; cómo evaluarla.
- `set-dorado-parte-diario` — diseñar y levantar el set de evaluación propio (20-30 días reales, métricas por campo, sondas POPE).
- `evidencia-foto-whatsapp-metadatos` — qué metadatos conserva una foto enviada por WhatsApp y cómo fechar evidencia de obra (cadena de custodia para disputas).
- `parte-diario-formato-chile` — campos que exigen en la práctica constructoras, ITO y mandantes públicos en el parte diario o informe diario (distinto del Libro de Obras).
