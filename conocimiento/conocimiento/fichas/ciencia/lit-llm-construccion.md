# LLM, VLM y agentes en la industria AEC: qué dice la literatura científica 2023-2026
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (38 referencias con DOI o arXiv ID verificados en Crossref, OpenAlex o la API de arXiv el 27-nov-2026; los resultados numéricos vienen de los resúmenes, no de los PDF completos; siete trabajos de Elsevier no tienen resumen en las APIs abiertas y de ellos solo uso título, autores y DOI) · Autor: Investigación asistida por IA · Sirve a: Alertín (arquitectura, evals y límites de lo que puede prometer), desarrollo de IA, especialista openBIM, preparación del Hack CChC 2026

Convención: [V] = leído en el resumen o en los metadatos oficiales (Crossref, OpenAlex, arXiv) el 27-nov-2026 · [I] = inferido o de segunda mano: confirmar antes de usarlo hacia afuera. Nada de esto es cifra propia verificada.

Para no repetir: los productos comerciales (Procore, Autodesk, Buildots, Togal…), CMExamSet (arXiv:2504.08779), AECBench (arXiv:2509.18776), CEQuest (arXiv:2508.16081), ConstructionSite 10k, el RAG sobre el código canadiense de Aqib et al. (arXiv:2505.04666) y BIM-GPT en su versión arXiv (2304.09333) ya están en `research/01-estado-del-arte-agentes-construccion.md` §3. Acá solo los cito cuando hace falta para comparar, y profundizo en lo demás.

## En una frase
Entre 2023 y 2026 la investigación pasó de «preguntarle a ChatGPT» a **agentes con herramientas sobre datos estructurados** (IFC, grafos de conocimiento, APIs de Revit o Vectorworks, MCP). El patrón que gana en todos los subcampos es el mismo: **el LLM no responde de memoria, recupera la cláusula o consulta el modelo y se verifica con reglas**. Los benchmarks nuevos muestran el techo: leer texto y normas va bien, pero **contar símbolos en planos (40-55 %), editar BIM (49,5 % de puntaje y 3,4 % de tareas resueltas) y razonar con números** sigue sin resolverse. **No encontré ningún trabajo con normativa de construcción en español ni chilena.**

## Lo esencial (lo que un jefe de obra o un gerente de proyecto debe saber)
1. **El LLM solo, de memoria, no sirve para normativa. Con recuperación (RAG) mejora siempre.** El RAG mejora al LLM base en 5,2, 9,4 y 4,8 % en calidad, relevancia y reproducibilidad al consultar contratos [V, Taiwo et al. 2024]. Un RAG con grafo de conocimiento sobre un código de edificación supera a los LLM generales, evaluado con 661 tripletas pregunta-contexto-respuesta [V, Yang & Zhang 2026].
2. **El tamaño del fragmento (chunk) cambia el resultado.** Los fragmentos cortos dan respuestas más relevantes y los largos dan más precisión [V, Yang & Zhang 2026]. Esto aplica directo a cómo se trocea la OGUC: por artículo y conservando el inciso.
3. **Para consultar un BIM no basta con un método: conviene combinar dos.** IfcLLM envía las preguntas de atributos a una base relacional y las espaciales a un grafo, con un agente que reintenta si falla. Llega a **96 % de exactitud en 30 consultas sobre 3 modelos IFC**, y también corre con modelos abiertos en local [V, Lamsal et al. 2026]. BIM-GPT clasificaba las consultas con 83,5 % sin ejemplos y 99,5 % con 2 % de datos en el prompt [V, Zheng & Fischer 2023].
4. **Editar un BIM sigue siendo muy difícil.** En BIM-Edit (324 tareas de edición IFC), el mejor LLM saca **49,5 %** de puntaje promedio y **ningún modelo resuelve completas más del 3,4 % de las tareas** [V, Nithyanantham et al. 2026]. Que Alertín «modifique el modelo» no es prometible: lo prometible es que lo **consulte**.
5. **Los planos son el punto débil.** En AECV-Bench, el OCR y las preguntas de texto llegan hasta 0,95, pero **contar puertas y ventanas en plantas queda en 0,40-0,55** [V, Kondratenko et al. 2026]. DesignQA (reglamento Formula SAE + CAD) encuentra lo mismo: los modelos fallan al recuperar la regla correcta y al leer dibujos técnicos [V, Doris et al. 2024]. Coincide con el ~40 % en preguntas con figura de CMExamSet (research 01).
6. **El patrón agéntico probado es generar, verificar con reglas y corregir.** Text2BIM pone un verificador de reglas dentro del ciclo del agente para que corrija el modelo generado [V, Du et al. 2025/2026]. Lee et al. (2024) proponen seis pasos: interpretar, completar, emparejar, estructurar, ejecutar y verificar [V].
7. **Seguridad: los LLM ya clasifican bien reportes de accidentes, pero sus planes de riesgo son genéricos.** GPT-4 obtuvo la mayor exactitud clasificando causa raíz, causa de la lesión, parte del cuerpo, gravedad y hora en reportes de accidentes [V, Ahmadi et al. 2024]. En una revisión ciega, GPT-4 superó el promedio de 16 expertos finlandeses en planes de gestión de riesgos, **pero sus estrategias «carecen de practicidad y especificidad»** [V, Nyqvist et al. 2024].
8. **Hay una razón de fondo para las alucinaciones.** Las métricas de exactitud premian adivinar por sobre decir «no sé». Kalai et al. (Nature, 2026) proponen evaluaciones de «rúbrica abierta» que penalizan el error y premian la abstención [V]. Para Alertín esto significa que el eval tiene que **castigar la respuesta inventada más que el «no sé, revisá el art. X con la DOM»**.

## Detalle técnico (referencias, métodos y resultados)

### A. Revisiones y panoramas
| # | Referencia (DOI / arXiv) | Qué hace | Resultado clave | Marca |
|---|---|---|---|---|
| 1 | Ghimire, Kim & Acharya (2024), *Buildings* 14(1):220, 10.3390/buildings14010220 | Oportunidades y desafíos de la IA generativa de texto en construcción (literatura + percepción de la industria) | Marco conceptual de implementación; es la revisión más citada del período (321 citas en OpenAlex) | [V resumen] |
| 2 | Taiwo, Bello, Abdulai, Yussif, Salami & Saka (2024), arXiv:2402.09939 | Estado del arte + marco para que una constructora haga su propia solución con sus datos; caso de estudio: consulta de contratos | **RAG mejora al LLM base en 5,2 / 9,4 / 4,8 %** (calidad, relevancia, reproducibilidad) | [V resumen] |
| 3 | Zhang, Lu & Luo (2025), *Buildings* 15(11):1944, 10.3390/buildings15111944 | Revisión de LLM en AECO: tecnologías y escenarios (contratos, programación, riesgo, operación) | Barreras: calidad de datos, cómputo, adaptabilidad, integración con herramientas, ética | [V resumen] |

### B. Benchmarks (además de CMExamSet, AECBench y CEQuest)
| # | Referencia | Qué mide | Resultado clave | Marca |
|---|---|---|---|---|
| 4 | Doris et al. (2024), **DesignQA**, *J. Comput. Inf. Sci. Eng.* 25(2):021009, 10.1115/1.4067333 · arXiv:2404.07917 | Comprensión, cumplimiento y extracción de reglas de un reglamento técnico (Formula SAE) con imágenes CAD y planos; métricas automáticas | GPT-4o, GPT-4, Claude Opus, Gemini 1.0 y LLaVA fallan al recuperar la regla correcta y al leer dibujos de ingeniería | [V resumen] |
| 5 | Kondratenko, Birhane, Hsain & Maciocci (2026), **AECV-Bench**, arXiv:2601.04819 | 120 plantas (conteo de puertas, ventanas, dormitorios, baños) + 192 preguntas sobre planos | OCR y QA de texto hasta 0,95; **conteo de símbolos 0,40-0,55** con errores proporcionales grandes; usan LLM-as-judge con adjudicación humana | [V resumen] |
| 6 | Nithyanantham et al. (2026), **BIM-Edit**, arXiv:2606.20146 | 324 tareas de edición en lenguaje natural sobre IFC (11 modelos reales, 36 escenas sintéticas); 3 métricas: geometría, semántica y topología | Mejor modelo: **49,5 %**; **≤3,4 %** de tareas resueltas por completo | [V resumen] |
| 7 | Li, Dong & Shao (2025), **DrafterBench**, arXiv:2507.11527 | Agentes que revisan planos técnicos: 12 tipos de tarea, **46 herramientas, 1.920 tareas** | Mide comprensión de datos estructurados, ejecución de funciones, seguimiento de instrucciones y razonamiento crítico; código y datos abiertos | [V resumen] |
| 8 | Yuan et al. (2026), **CivilBench**, arXiv:2611.21105 | VLM en ingeniería civil y desastres: razonamiento secuencial, daño estructural, mundo abierto | El **razonamiento numérico secuencial** es el cuello de botella; los priors numéricos y el conocimiento externo ayudan solo si el modelo los interpreta bien | [V resumen] |

### C. Consultar y operar BIM con lenguaje natural (agentes con herramientas)
| # | Referencia | Arquitectura | Resultado | Marca |
|---|---|---|---|---|
| 9 | Zheng & Fischer (2023), **BIM-GPT**, *Automation in Construction* 155:105067, 10.1016/j.autcon.2023.105067 (preprint arXiv:2304.09333) | Administrador de prompts + plantilla dinámica; el LLM clasifica la consulta y resume lo recuperado; prototipo para un hospital | Clasificación de consultas: **83,5 %** sin datos y **99,5 %** con 2 % de datos en el prompt | [V resumen arXiv] |
| 10 | Du, Nousias & Borrmann (2024), copiloto BIM, arXiv:2406.16903 | Agente que responde dudas del software, interpreta la intención y llama herramientas en Vectorworks | Comparan la planificación de varios LLM con instrucciones complejas (sin cifra en el resumen) | [V resumen] |
| 11 | Du, Esser, Nousias & Borrmann, **Text2BIM**, *J. Comput. Civ. Eng.* 40 (2026), 10.1061/jccee5.cpeng-6386 · arXiv:2408.08054 | Multiagente: el texto se convierte en código que llama a la API del software BIM; **verificador de reglas en el ciclo** que guía la corrección | Modelos editables con recintos, envolvente y semántica; compara 3 LLM; código abierto | [V resumen] |
| 12 | Fernandes, Garg, Nikkel & Güven (2024), **DAVE**, *Buildings* 14(8):2499, 10.3390/buildings14082499 | Asistente por voz o texto sobre Revit (API Revit + API OpenAI) | **94 %** de éxito en consultas de una sola función; incluye análisis de errores y de tiempos | [V resumen] |
| 13 | Lee, Jang & Hyun (2024), arXiv:2409.18345 | Marco general LLM+BIM en 6 pasos (interpretar, completar, emparejar, estructurar, ejecutar, verificar); prototipo *speech-to-BIM* NADIA-S (detalle de muro exterior) | Método de desarrollo, sin benchmark | [V resumen] |
| 14 | Nithyanantham et al. (2025), **MCP4IFC**, arXiv:2511.05533 | Servidor **MCP** sobre IFC: herramientas de consulta, funciones de creación y edición, y generación de código con RAG para lo que no cubren las herramientas | Construye una casa simple, consulta y edita IFC; abierto | [V resumen] |
| 15 | Lamsal, Zlatanova, Xu, Sun & Shen (2026), **IfcLLM**, arXiv:2605.13236 | Dos representaciones (relacional + grafo) con ruteo por tipo de consulta; agente con reintento y refinamiento | **96 %** en 30 escenarios sobre 3 modelos IFC; también con modelos abiertos en local | [V resumen] |
| 16 | Jin, Kim, Lee & Lee (2026), *Automation in Construction* 185:106879, 10.1016/j.autcon.2026.106879 | Evalúa LLM en la interpretación semántica de datos IFC | Resumen no disponible en APIs abiertas (preprint SSRN 10.2139/ssrn.5563440) | [V metadatos] |
| 17 | Abdelsalam, Ashmawi & Nguyen (2026), *Buildings* 16(3):485, 10.3390/buildings16030485 | **MCP** + Revit + base de costos (Craftsman 2025) para presupuesto automático | Partida eléctrica: 187 elementos, de **2,5-3,5 h a 42 s**, con diferencia de **5,1 %** frente a la estimación manual (n = 5, un caso) | [V resumen] |

### D. Normativa: verificación automática de cumplimiento y QA sobre códigos
| # | Referencia | Método | Resultado | Marca |
|---|---|---|---|---|
| 18 | Fuchs, Witbrock, Dimyadi & Amor (2024), *J. Eng. Proj. Prod. Manag.* 14, 10.32738/jeppm-2024-0035 | GPT-3.5 *few-shot* traduce reglamentos a **LegalRuleML**; prueban cadena de pensamiento y autoconsistencia | Aprende la estructura con pocos ejemplos; el conocimiento experto «hay que sacarlo con contextualización cuidadosa» | [V resumen] |
| 19 | Chen, Lin, Jiang & An (2024), *Buildings* 14(7):1983, 10.3390/buildings14071983 | Clasificador de aprendizaje profundo que **preclasifica** las cláusulas + LLM que extrae + ontología | Preclasificar mejora la extracción frente a darle el texto crudo al LLM | [V resumen] |
| 20 | Shi, Solihin & Yeoh (2025), *Advanced Engineering Informatics* 68:103676, 10.1016/j.aei.2025.103676 | Ajuste fino de un LLM para verificar el cumplimiento de reglamentos de edificación | Resumen retenido por la editorial en S2 y OpenAlex | [V metadatos] |
| 21 | Zheng, Han, Chen, Cao, Lu & Lin (2026), *Eng. Appl. Artif. Intell.* 163:112823, 10.1016/j.engappai.2025.112823 | El LLM traduce cláusulas a código ejecutable **emparejando y componiendo funciones** de una biblioteca predefinida | Resumen no disponible en APIs abiertas | [V metadatos] |
| 22 | Yang & Zhang (2026/2027), *J. Comput. Civ. Eng.* 41, 10.1061/jccee5.cpeng-7400 | QA con **RAG + grafo de conocimiento** que aprovecha las relaciones entre artículos | 661 tripletas; supera a los LLM generales; fragmentos cortos dan más relevancia y largos más precisión; el modelo cerrado fue más exacto y rápido que el abierto | [V resumen] |

### E. Contratos, especificaciones y licitaciones
| # | Referencia | Método | Resultado | Marca |
|---|---|---|---|---|
| 23 | Zheng, Wong, Su, Tang, Nawaz & Kassem (2025), *Automation in Construction* 175:106179, 10.1016/j.autcon.2025.106179 · arXiv:2309.12132 | **GraphRAG** con un grafo anidado del contrato (NCKG), sin ajuste fino; contratos EPC internacionales | Evaluación de riesgo más exacta y resúmenes interpretables frente a la línea base | [V resumen arXiv] |
| 24 | Wong, Zheng, Su & Tang (2024), *Computers in Industry* 157-158:104082, 10.1016/j.compind.2024.104082 | Identificación de riesgos contractuales con modelos de lenguaje aumentados con conocimiento | Resumen no disponible en APIs abiertas | [V metadatos] |
| 25 | He, Tang & Chen (2024), ICBDDM, 10.1145/3696500.3696523 | Detección de riesgos con LLM en 26 contratos reales | **76,7 %** de exactitud promedio entre 4 LLM | [V resumen] |
| 26 | Htet, Peansupap & Kaewmoracharoen (2025), *Int. J. Constr. Manag.* 26:1669, 10.1080/15623599.2025.2566404 | RAG para extraer especificaciones de fichas técnicas en PDF (4 tipos de material) | Atributos con nombre claro **~96 %**; con terminología variable **~24 %**; **los PDF a varias columnas restan 30 puntos**; Claude 3 Haiku fue el más robusto | [V resumen] |

No encontré trabajos científicos sobre **bases de licitación pública** con LLM en construcción: lo más cercano son contratos EPC (23-25) y pliegos chinos con métodos anteriores a los LLM [I, búsqueda OpenAlex del 27-nov].

### F. Programación de obra (cronogramas)
| # | Referencia | Método | Resultado | Marca |
|---|---|---|---|---|
| 27 | Prieto, Mengiste & García de Soto (2023), *Buildings* 13(4):857, 10.3390/buildings13040857 | ChatGPT genera el programa de un proyecto simple; lo evalúa un panel de participantes | Programa coherente y lógico; «todavía tiene limitaciones» antes de usarse en la industria | [V resumen] |
| 28 | Zhang & Yang (2025), **CONSTRUCTA**, NAACL Industry, 10.18653/v1/2025.naacl-industry.14 · arXiv:2502.12066 | RAG estático con conocimiento de construcción + muestreo de contexto + **DPO** con preferencias de expertos; plantas de semiconductores | +42,3 % en predicción de valores faltantes, **+79,1 % en dependencias** y +28,9 % en planificación frente a la línea base (datos propietarios) | [V resumen] |

### G. Seguridad y riesgos
| # | Referencia | Método | Resultado | Marca |
|---|---|---|---|---|
| 29 | Ahmadi, Muley & Wang (2024), *J. Intelligent Construction* 3(1), 10.26599/jic.2024.9180039 | GPT-3.5, GPT-4, Gemini Pro y LLaMA 3 clasifican reportes de accidentes en 5 atributos | GPT-4 es el más exacto en la mayoría; Gemini gana en causa de la lesión y LLaMA 3 en gravedad y causa raíz | [V resumen] |
| 30 | Smetana, Salles de Salles, Sukharev & Khazanovich (2024), *Applied Sciences* 14(4):1352, 10.3390/app14041352 | Embeddings + reducción de dimensión + clustering + GPT-3.5 sobre los Severe Injury Reports de OSHA (vialidad) | Identifica tipos principales (calor, golpe por objeto) y patrones comunes | [V resumen] |
| 31 | Uddin, Albert, Ovid & Alsharef (2023), *Sustainability* 15(9):7121, 10.3390/su15097121 | Experimento pre/post con 42 estudiantes de construcción usando ChatGPT para reconocer peligros | Mejora el reconocimiento de peligros (cifra exacta no está en el resumen) | [V resumen] |
| 32 | Nyqvist, Peltokorpi & Seppänen (2024), *ECAM* 31(13):223, 10.1108/ecam-08-2023-0819 | Revisión **ciega** por pares: GPT-4 frente a 16 expertos de constructoras finlandesas en planes de riesgo | GPT-4 supera el promedio humano en puntaje, pero sus estrategias carecen de practicidad y especificidad | [V resumen] |
| 33 | Erfani & Khanjar (2025), *Buildings* 15(18):3379, 10.3390/buildings15183379 | 12 configuraciones (TF-IDF, Word2Vec, BERT, GPT-4 *zero/few-shot*) para clasificar ítems de riesgo | GPT-4 *few-shot* llega a **F1 = 0,81**, sin datos de entrenamiento, frente a **F1 = 0,86** de BERT + SVM entrenado | [V resumen] |
| 34 | Kim, Kim, Chern, Park, Kim & Kim (2025), *Automation in Construction* 180:106510, 10.1016/j.autcon.2025.106510 | Optimización de VLM grandes para evaluar la seguridad según el contexto | Resumen no disponible. Probablemente es el «Kim et al. 2025» que research 01 citó de segunda mano (GPT-4V 53 %): **existe, pero la cifra sigue sin verificar** | [V metadatos] · [I] la cifra |

### H. Alucinación y evaluación (transversal)
| # | Referencia | Aporte | Marca |
|---|---|---|---|
| 35 | Kalai, Nachum, Vempala & Zhang (2026), *Nature* 653:1047, 10.1038/s41586-026-10549-w | Las métricas de exactitud premian adivinar. Proponen evaluaciones de **rúbrica abierta** que declaran cuánto se penaliza el error y miden si el modelo se abstiene según lo que está en juego | [V resumen] |

### I. Español y Latinoamérica
| # | Referencia | Aporte | Marca |
|---|---|---|---|
| 36 | Grandury et al. (2025), **La Leaderboard**, ACL 2025, 10.18653/v1/2025.acl-long.1561 | Leaderboard abierto de LLM para las variedades del español de España y Latinoamérica. No incluye construcción | [V metadatos] |
| 37 | Azuara Herrera, Ripani & Torres Ramírez (2024), BID, 10.18235/0013152 | Exposición de tareas a los LLM en Chile, México y Perú: en Chile, 76 % de los empleos tiene más de 10 % de tareas expuestas, y 20 % más de 40 % | [V resumen] |
| 38 | Vargas Villamizar et al. (2026), *Rev. Colomb. Tecnol. Avanzada* 1(47), 10.24054/rcta.v1i47.4076 | Percepción de estudiantes colombianos sobre ChatGPT al calcular el factor de seguridad geotécnico (docencia, sin benchmark) | [V resumen] |

**Hueco confirmado:** en 6 búsquedas en OpenAlex (español, portugués, «Latin America», «CTE») no apareció ningún benchmark, RAG ni agente sobre normativa de construcción en español [I, ausencia de evidencia en una búsqueda acotada del 27-nov]. Lo que existe en la región es docencia y economía laboral.

## Cómo lo usa Alertín en obra
**Técnicas probadas que conviene copiar (por orden de retorno):**
1. **RAG por artículo con grafo de remisiones** para OGUC, LGUC, DS 594 y Ley 16.744. Cada artículo es un nodo y las remisiones («conforme al art. 5.1.6») son aristas, como en Yang & Zhang [22] y en el GraphRAG de contratos [23]. Probar dos tamaños de fragmento: artículo completo e inciso.
2. **Preclasificar antes de extraer** [19]. Primero el tipo de pregunta (permiso, seguridad, subcontratación, avance) y después la recuperación en ese corpus.
3. **Ruteo dual sobre IFC** [15]. Atributos (cantidades, materiales, Psets) a una tabla, y relaciones espaciales (qué hay en el piso 3, qué muro toca qué losa) a un grafo. Con reintento automático.
4. **Herramientas por MCP sobre IFC** [14][17], en vez de que el LLM escriba IfcOpenShell libre. Funciones cerradas para lo frecuente y generación de código solo como respaldo.
5. **Verificador de reglas en el ciclo** [11][13]. Antes de responder un cálculo o un cumplimiento, una regla determinista (por ejemplo, la altura de baranda o la dotación de baños del DS 594) valida la salida del LLM.
6. **DPO o preferencias de expertos solo si hay datos.** CONSTRUCTA [28] lo hace con datos propietarios; para Alertín es fase 2, después del RAG.

**Métricas de evaluación a adoptar (set «Obra-CL»):**
- Exactitud con **rúbrica abierta** [35]: +1 si acierta, 0 si se abstiene con derivación correcta y **−2 si inventa** un artículo o una cifra.
- **Exactitud de la cita**: ¿el artículo citado existe y dice lo que Alertín afirma? Va aparte de la exactitud de la respuesta.
- Desglose por **nivel cognitivo** (memorizar, comprender, razonar, calcular, aplicar), como AECBench, y por **formato** (texto, tabla, figura), como CMExamSet.
- Para BIM: las 3 métricas de BIM-Edit [6] (geometría, semántica, topología) y la **tasa de tareas resueltas por completo**, no solo el promedio.
- Para planos: **exact match + MAPE** en conteos [5].
- Para clasificación de seguridad o riesgo: **F1 por clase** con clases desbalanceadas [33].
- **LLM-as-judge con adjudicación humana** de los casos borde [5] y una **revisión ciega** experto frente a Alertín [32] para planes de prevención.

**Alertas que Alertín puede dar sobre sí mismo:**
- «Puedo leer el texto del plano, pero no confíes en mis conteos de puertas o ventanas: la literatura los ubica en 40-55 %.»
- «Te propongo un plan de riesgos, pero tiene que bajarlo a la obra el prevencionista: los LLM son exhaustivos y genéricos [32].»
- «Esta ficha técnica viene a dos columnas: verificá el valor, porque la extracción pierde hasta 30 puntos con ese formato [26].»

## Errores comunes y trampas
- **Usar como dato del sistema una cifra de un paper.** El 96 % de IfcLLM son 30 consultas sobre 3 modelos, y el 98,6 % de ahorro en presupuesto [17] es un solo caso eléctrico con n = 5. Son señales, no promesas para un cliente.
- **Confundir la clasificación de la consulta con la respuesta correcta.** El 99,5 % de BIM-GPT es clasificar la intención de la pregunta, no responderla bien.
- **Creer que los benchmarks en inglés transfieren a Chile.** Todos usan normas de EE.UU., Canadá, China o Formula SAE. La OGUC no aparece en ninguno.
- **Medir solo exactitud.** Premia que Alertín invente con confianza [35].
- **Prometer edición de BIM o lectura de planos «con IA».** BIM-Edit y AECV-Bench lo desmienten hoy.
- **Citar «Kim et al. 2025 GPT-4V 53 %».** El paper existe [34], pero la cifra no la verificamos en el original.

## Verificación adversarial
| Conclusión | Fuente que contradice o matiza | Resolución |
|---|---|---|
| «RAG siempre mejora» | Aqib et al. (research 01) muestran que el ajuste fino también mejora; Shi et al. [20] apuestan por el ajuste fino | Se matiza: **RAG primero** (barato y auditable), ajuste fino si el eval lo pide. Las dos técnicas se complementan |
| «Los LLM ya sirven para gestión de riesgos» | Nyqvist et al. [32]: superan en puntaje pero no en practicidad | Se matiza: sirven para **completitud**, no para la decisión en obra |
| «El LLM consulta BIM con 96-99 %» | BIM-Edit [6]: editar llega a 49,5 %; AECV-Bench [5]: los planos llegan a 40-55 % | Se separa: **consultar** IFC estructurado sí; **editar** IFC y **leer planos rasterizados**, no |
| «No hay nada en español» | La Leaderboard [36] sí evalúa español latinoamericano | Se precisa: hay evaluación general en español, pero **nada de construcción ni normativa** |

## Incertidumbres y lo no verificado
- No leí ningún PDF completo: todas las cifras vienen del resumen.
- Sin resumen accesible: [16], [20], [21], [24], [34] (Elsevier). Solo están verificados el título, los autores y el DOI.
- Semantic Scholar devolvió 429 casi toda la sesión; usé OpenAlex, Crossref y arXiv.
- La fecha de Yang & Zhang figura en Crossref como volumen de enero de 2027 (publicación en línea anterior).

## Fuentes (consultadas el 27-nov-2026)
APIs: https://api.openalex.org/works · https://api.crossref.org/works/{doi} · http://export.arxiv.org/api/query · https://api.semanticscholar.org/graph/v1 (parcial, 429). Cada referencia se resuelve en https://doi.org/{DOI} o https://arxiv.org/abs/{ID}:
1 10.3390/buildings14010220 · 2 arXiv:2402.09939 · 3 10.3390/buildings15111944 · 4 10.1115/1.4067333 / arXiv:2404.07917 · 5 arXiv:2601.04819 · 6 arXiv:2606.20146 · 7 arXiv:2507.11527 · 8 arXiv:2611.21105 · 9 10.1016/j.autcon.2023.105067 / arXiv:2304.09333 · 10 arXiv:2406.16903 · 11 10.1061/jccee5.cpeng-6386 / arXiv:2408.08054 · 12 10.3390/buildings14082499 · 13 arXiv:2409.18345 · 14 arXiv:2511.05533 · 15 arXiv:2605.13236 · 16 10.1016/j.autcon.2026.106879 · 17 10.3390/buildings16030485 · 18 10.32738/jeppm-2024-0035 · 19 10.3390/buildings14071983 · 20 10.1016/j.aei.2025.103676 · 21 10.1016/j.engappai.2025.112823 · 22 10.1061/jccee5.cpeng-7400 · 23 10.1016/j.autcon.2025.106179 / arXiv:2309.12132 · 24 10.1016/j.compind.2024.104082 · 25 10.1145/3696500.3696523 · 26 10.1080/15623599.2025.2566404 · 27 10.3390/buildings13040857 · 28 10.18653/v1/2025.naacl-industry.14 / arXiv:2502.12066 · 29 10.26599/jic.2024.9180039 · 30 10.3390/app14041352 · 31 10.3390/su15097121 · 32 10.1108/ecam-08-2023-0819 · 33 10.3390/buildings15183379 · 34 10.1016/j.autcon.2025.106510 · 35 10.1038/s41586-026-10549-w · 36 10.18653/v1/2025.acl-long.1561 · 37 10.18235/0013152 · 38 10.24054/rcta.v1i47.4076

## Temas nuevos que abrió esta ficha (para el backlog)
- `obra-cl-benchmark-diseno` — diseño del set de evals Obra-CL con rúbrica abierta, cita verificada y niveles cognitivos
- `rag-normativa-grafo-remisiones` — cómo trocear OGUC/LGUC por artículo e inciso y modelar las remisiones como grafo
- `ifc-consultas-ruteo-mcp` — ruteo relacional/grafo y servidor MCP sobre IFC para Alertín (IfcLLM, MCP4IFC)
- `llm-licitaciones-mercado-publico` — extracción de bases de licitación de Mercado Público y MOP con LLM (hueco en la literatura)
- `vlm-lectura-planos-limites` — qué puede y qué no puede leer un VLM en planos de arquitectura y estructura chilenos
