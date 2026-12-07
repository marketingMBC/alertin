# Gemelos digitales en construcción: qué dice la literatura y cuándo se puede decir «gemelo digital»
Área: ciencia · Fecha: 2026-11-27 · Confianza: media-alta (DOI verificados en Crossref; definiciones de ISO/IEC 30173 e ISO 23247-1 leídas textualmente en las muestras oficiales; Sacks et al. 2020 leído en texto completo; Kritzinger 2018 y Boje 2020 solo por resumen y por citas de terceros) · Autor: Investigación asistida por IA · Sirve a: Alertín (respuestas y límites de lenguaje), pitch del equipo (qué se puede afirmar afuera), equipo del hack CChC

Convención: [V] = leído en la fuente primaria o en sus metadatos oficiales el 27-nov-2026 · [I] = inferido, recordado o de fuente secundaria; confirmar antes de usarlo hacia afuera. Para no repetir: los métodos de visión y nubes de puntos para medir avance (scan-vs-BIM, oclusión, TRL 5-7) están en `fichas/ciencia/lit-progress-monitoring.md`; esta ficha cubre el **concepto** de gemelo y el criterio de lenguaje.

## En una frase
Un gemelo digital no es un modelo 3D bonito: las normas y la literatura coinciden en que es una representación digital **de una entidad física identificada** que se **mantiene sincronizada con datos medidos** de esa entidad a una tasa adecuada al uso, y que (en su forma plena) **devuelve información que cambia lo que pasa en lo físico**; si el 3D no se actualiza con datos de obra, es un modelo (BIM, visor, maqueta), y la literatura de construcción llama «ingenuo» usar «gemelo» como sinónimo de BIM [V, ISO/IEC 30173:2023 §3.1.1; Kritzinger et al. 2018; Sacks et al. 2020].

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **La definición normativa existe y es corta.** ISO/IEC 30173:2023: gemelo digital = «representación digital de una entidad objetivo con conexiones de datos que permiten la convergencia entre los estados físico y digital a una tasa de sincronización adecuada» [V, §3.1.1]. ISO 23247-1:2021 (manufactura): «representación digital adecuada al propósito de un elemento de manufactura observable **con sincronización** entre el elemento y su representación» [V, §3.2.3]. Las dos exigen **sincronización**; ninguna exige tiempo real ni IA.
2. **La escalera clásica: modelo → sombra → gemelo.** Kritzinger et al. (2018) separan **modelo digital** (sin flujo automático de datos con el objeto físico), **sombra digital** (flujo automático solo de lo físico a lo digital) y **gemelo digital** (flujo automático en ambos sentidos) [V nombres de las tres categorías en el resumen; I flujos, por fuentes secundarias concordantes]. Encontraron que la literatura sobre el nivel «gemelo» propiamente tal es **escasa**: casi todo lo publicado es modelo o sombra [V, resumen].
3. **En construcción, la referencia es Sacks et al. (2020), «Digital Twin Construction» (DTC).** Separan la **información de intención** (PII: lo diseñado y planificado) de la **información de estado** (PSI: lo construido y ejecutado, «con sello de fecha y hora del momento en que se midió») y exigen cerrar el lazo: monitorear → interpretar → comparar estado contra intención → corregir diseño o plan → nueva versión [V, §4.3 y §5.1]. Para ellos DTC es «un modo de construir que prioriza cerrar los lazos de control», **no** «una extensión de las herramientas BIM con sensores» [V, resumen].
4. **El lazo de vuelta en obra pasa por personas, y eso está permitido.** En DTC, después de comparar, «el control vuelve a los diseñadores y planificadores», y la evaluación de conformidad «probablemente pedirá juicio del usuario» porque toda tolerancia es un juicio de valor [V, Sacks et al. 2020 §5.1]. Un gemelo de construcción no necesita que la máquina actúe sola sobre la obra; sí necesita que el dato medido llegue de forma sistemática y que la vuelta (plan, alerta, corrección) quede registrada.
5. **El identificador por elemento es requisito, no adorno.** ISO 23247-1 define un «método de identificación digital» para cada elemento observable y su gemelo, con UUID, número de pieza u otro mecanismo [V, §3.2.1], y señala que en edificación y construcción los gemelos se pueden modelar con la serie **ISO 16739 (IFC)** [V, introducción]. En la práctica de Alertín eso es el **IFC GlobalId (GUID)** de cada elemento. El ejemplo de la puerta de Sacks et al. lo muestra: estado «comprada» + sello de tiempo, luego «aprobada» por el inspector + sello de tiempo, colgados de la misma instancia BIM [V, §6].
6. **La crítica al «twin-washing» está en la literatura, aunque con otras palabras.** Sacks et al.: muchos autores usan «gemelo digital» «simplemente (e ingenuamente) como sinónimo» de los modelos BIM, y «la mayoría de las implementaciones autodeclaradas» se limitan a usar el BIM como almacén y visualización [V, §1 y §2.5]. Wright & Davidson (2020) advierten que la vaguedad del término puede hacer que se rechace como «puro hype» [V, resumen]. Agrawal, Fischer & Singh (2022) describen el «rebranding» de predicción, simulación e IA como si fueran partes obligatorias del gemelo [V, resumen]. Deng et al. (2021), con 100 artículos, concluyen que la mayoría «no ha realizado el concepto» y queda en los peldaños bajos [V, resumen]. La palabra «twin-washing» como tal no aparece en la literatura revisada [I, búsqueda 27-nov sin resultados académicos].
7. **Hay casos reales de DTC, pocos y acotados.** Valinejadshoubi, Sacks et al. (2025): silo industrial en Canadá con sensores IoT + BIM + GIS + tableros, con entrega «pull» de acero justo a tiempo, posicionamiento en el moldaje deslizante y seguimiento continuo; reportan **−28 % de plazo y −15 % de pérdida de material** [V, resumen; un solo proyecto, cifra de los autores]. Pal et al. (2023) proponen el marco de control de avance en lazo cerrado con DTC y dicen que faltan brechas por cerrar para hacerlo predictivo y en tiempo real [V, resumen].

## Detalle técnico (cifras, definiciones y referencias, con [V] o [I])

### A. Definiciones de referencia
| Fuente | Definición o idea clave | Qué exige | Marca |
|---|---|---|---|
| ISO/IEC 30173:2023 (ed. 1.0, 2023-11, JTC 1/SC 41), §3.1.1 | «digital representation of a target entity with data connections that enable convergence between the physical and digital states at an appropriate rate of synchronization» | Entidad objetivo + conexiones de datos + convergencia de estados + tasa de sincronización adecuada al caso | [V, muestra oficial vía iTeh/VDE, 27-nov] |
| ISO/IEC 30173:2023, §3.1.20 | Sincronización: «acción de hacer que los estados de la entidad objetivo y la entidad digital queden sincronizados» | Que el estado digital siga al físico | [V] |
| ISO/IEC 30173:2023, §3.1.14 | Lazo de control: el gemelo recibe datos de la entidad y le devuelve datos que modifican su comportamiento | Es una capacidad posible, no parte de la definición mínima (§3.1.1, nota 1 lista capacidades «algunas o todas») | [V] |
| ISO 23247-1:2021 (ed. 1, 2021-10), §3.2.3 | «fit for purpose digital representation of an observable manufacturing element with synchronization between the element and its digital representation» | Elemento observable + sincronización + adecuado al propósito | [V, muestra oficial vía iTeh] |
| ISO 23247-1:2021, §3.2.1 | Método de identificación digital de cada elemento y su gemelo (UUID, número de parte u otro) | Identidad estable por elemento | [V] |
| ISO 23247-1:2021, introducción | El gemelo «monitorea su elemento actualizando constantemente datos operacionales y ambientales»; para edificación y construcción se puede modelar con ISO 16739 (IFC) | Actualización continua; IFC como esquema válido | [V] |
| Kritzinger et al. (2018), IFAC-PapersOnLine 51(11):1016-1022, DOI 10.1016/j.ifacol.2018.08.474 | Modelo digital / sombra digital / gemelo digital según nivel de integración de datos | DM: sin flujo automático · DS: automático físico→digital · DT: automático en ambos sentidos | [V nombres y conclusión en resumen; I flujos] |
| Grieves & Vickers (2017; en línea 2016), en *Transdisciplinary Perspectives on Complex Systems*, pp. 85-113, DOI 10.1007/978-3-319-38756-7_4 · Grieves (2019), DOI 10.2514/5.9781624105654.0175.0200 | El concepto nace en 2002 como modelo de PLM; tipos: **prototipo** (DTP, la versión de diseño), **instancia** (DTI, una por cada artefacto producido) y **agregado** (DTA) | Ojo: en Grieves un modelo de diseño puede llamarse «prototipo de gemelo»; la DTI es la que se vincula al objeto real durante su vida | [V, preprint de Grieves 2019 en ASME; DOI de ambos en Crossref] |
| Bolton et al. (2018), *The Gemini Principles*, CDBB, DOI 10.17863/CAM.32260 | «Representación digital realista de activos, procesos o sistemas del entorno construido o natural» (adoptada por Sacks et al.) | Definición amplia; 9 principios (propósito, confianza, función) | [V, cita textual en Sacks 2020; DOI resuelve al repositorio de Cambridge] |
| Tao, Zhang, Liu & Nee (2019), IEEE TII 15(4):2405-2415, DOI 10.1109/TII.2018.2873186 | Tres elementos: artefacto físico, contraparte digital y la conexión que los une | La conexión (intercambio de datos) es constitutiva | [V, según cita en Sacks 2020; metadatos Crossref] |

### B. Gemelo digital en construcción (DTC y CDT)
| Ref. | Autores, año, revista, DOI | Aporte | Marca |
|---|---|---|---|
| 1 | Sacks, Brilakis, Pikas, Xie & Girolami (2020), *Data-Centric Engineering* 1:e14, 10.1017/dce.2020.16 (acceso abierto, CC BY) | Cuatro dimensiones conceptuales: físico-virtual, producto-proceso, **intención-estado**, dato-información-conocimiento-decisión. Información: PII y PIK (intención), PSI y PSK (estado). Ciclos PDCA concéntricos: tiempo real (seguridad y calidad), diario a semanal (producto y proceso), largo plazo (aprendizaje entre proyectos). Metáfora: gemelo «fetal» (solo diseño), «niño» (obra), «adulto» (operación) | [V, texto completo] |
| 2 | Boje, Guerriero, Kubicki & Rezgui (2020), *AutCon* 114:103179, 10.1016/j.autcon.2020.103179 | Define el «Construction Digital Twin» (CDT) apoyado en la «sincronía de flujos de datos ciberfísicos **bidireccionales**»; BIM carece de completitud semántica para sensores y sistemas de control. Tres generaciones: (1) BIM mejorado en obra, (2) plataforma de monitoreo semántica con IoT, (3) gemelo semántico con agentes de IA «autoactualizable» | [V resumen; generaciones por cita textual en Sacks 2020] |
| 3 | Deng, Menassa & Kamat (2021), *ITcon* 26:58-83, 10.36680/j.itcon.2021.005 | Escalera de 5 niveles: (1) BIM como visualización 3D estática, (2) simulaciones con BIM, (3) BIM + IoT, (4) BIM + IA para predicción, (5) gemelo ideal con retroalimentación y control automático. La mayoría de 100 artículos cae en 2-3 | [V, texto completo] |
| 4 | Opoku, Perera, Osei-Kyei & Rashidi (2021), *J. Building Eng.* 40:102726, 10.1016/j.jobe.2021.102726 | Revisión de aplicaciones de gemelo en la industria | [V metadatos; resumen no disponible] |
| 5 | Radzi, Azmi, Kamaruzzaman, Rahman & Papadonikolaki (2023), *Construction Innovation* 24:811-829, 10.1108/CI-07-2022-0183 | 54 artículos muestran **cuatro relaciones incompatibles** BIM-gemelo en la literatura: BIM ⊂ DT, DT ⊂ BIM, BIM = DT, sin relación. Hay «confusión» que hace que profesionales rechacen el concepto | [V resumen] |
| 6 | Pal, Lin, Hsieh & Golparvar-Fard (2023), *Dev. Built Env.* 16:100247, 10.1016/j.dibe.2023.100247 | Control de avance por visión en el marco DTC; define el gemelo como flujo **bidireccional** y propone el lazo cerrado de control de avance | [V resumen] (también en la ficha de avance) |
| 7 | Valinejadshoubi, Sacks, Valdivieso, Corneau-Gauvin & Kaptué (2025), *J. Constr. Eng. Manage.* 151, 10.1061/JCEMD4.COENG-16588 | Caso real DTC (silo, Canadá): sensores IoT, transmisión y almacenamiento automático, BIM de diseño y plan, tableros; −28 % plazo, −15 % pérdida de material | [V resumen; cifra de los autores, un proyecto] |
| 8 | Jiang, Ma, Broyd & Chen (2021), *AutCon* 130:103838, 10.1016/j.autcon.2021.103838 | Revisión de gemelos en ingeniería civil | [V metadatos; resumen no disponible] |
| 9 | Lu, Parlikad, Woodall et al. (2020), *J. Manage. Eng.* 36(3):05020004, 10.1061/(ASCE)ME.1943-5479.0000763 | Demostrador West Cambridge (edificio y ciudad), foco en operación | [V resumen] |
| 10 | Pregnolato et al. (2022), *AutCon* 141:104421, 10.1016/j.autcon.2022.104421 | Flujo de trabajo de gemelos para infraestructura existente (puentes) | [V metadatos] |
| 11 | Yan, Zhang, Ai, Xu & Yang (2025), *AutCon* 178:106383, 10.1016/j.autcon.2025.106383 | Inspección de calidad geométrica de puentes con gemelo | [V título y DOI; contenido I] |

### C. Críticas y madurez («twin-washing»)
| Ref. | Qué dice | Marca |
|---|---|---|
| Sacks et al. 2020 | Uso «ingenuo» de gemelo como sinónimo de BIM; implementaciones autodeclaradas = BIM como almacén y visor | [V] |
| Wright & Davidson (2020), *Adv. Model. Simul. Eng. Sci.* 7:13, 10.1186/s40323-020-00147-4 | «Cómo distinguir un modelo de un gemelo digital»: el gemelo es modelo + datos medidos que lo actualizan; la vaguedad lleva al rechazo como hype | [V resumen] |
| Agrawal, Fischer & Singh (2022), *J. Manage. Eng.* 38(3):06022001, 10.1061/(ASCE)ME.1943-5479.0001034 | «Rebranding» de predicción, simulación, IA y ML como constituyentes obligatorios; propone elegir el nivel de sofisticación según valor | [V resumen] |
| Kritzinger et al. 2018 | El nivel «gemelo» es escaso en la literatura; abunda modelo y sombra | [V resumen] |
| Deng et al. 2021 | La mayoría de los estudios no alcanza el concepto pleno | [V] |
| Sharma, Kosasih, Zhang, Brintrup & Calinescu (2022), *J. Ind. Inf. Integration* 30:100383, 10.1016/j.jii.2022.100383 | Faltan marco de referencia universal, normas maduras y **métricas de desempeño** del gemelo | [V resumen] |
| Radzi et al. 2023 | Cuatro relaciones BIM-DT contradictorias en la literatura | [V resumen] |
| VanDerHorn & Mahadevan (2021), *Decision Support Systems* 145:113524, 10.1016/j.dss.2021.113524 | Propuesta de definición general y caracterización | [V metadatos; resumen no disponible] |
| Jones, Snider, Nassehi, Yon & Hicks (2020), *CIRP J. Manuf. Sci. Tech.* 29:36-52, 10.1016/j.cirpj.2020.02.002 | Revisión sistemática que caracteriza el gemelo (entidad física, virtual, conexión física→virtual y virtual→físico, fidelidad, tasa) | [V metadatos; contenido I] |
| Madni, Madni & Lucero (2019), *Systems* 7(1):7, 10.3390/systems7010007 | Niveles: pre-gemelo, gemelo, gemelo adaptativo, gemelo inteligente | [V metadatos; niveles I] |

### D. Criterio del equipo: cuándo Alertín y el equipo pueden decir «gemelo digital» [I, recomendación basada en A-C]
Se dice **«gemelo digital de la obra»** solo si se cumplen **las cinco** condiciones; si falta alguna, se usa el nombre del peldaño que sí se cumple.

| # | Condición | Base | Cómo se verifica en Alertín |
|---|---|---|---|
| 1 | **Entidad identificada por elemento**: cada elemento físico que se sigue tiene un identificador estable que lo liga al modelo | ISO 23247-1 §3.2.1; ISO/IEC 30173 «entidad objetivo» | Todo evento cuelga de un **IFC GlobalId** existente en el modelo vigente |
| 2 | **Dato medido, no planificado**: el estado viene de una observación de obra (foto, escaneo, sensor, inspección firmada), con fecha-hora de medición y evidencia | Sacks 2020 PSI «sellado con la fecha en que se midió»; Wright & Davidson | Evento con `timestamp` de captura, fuente y enlace a la evidencia; un % tecleado sin evidencia no cuenta |
| 3 | **Actualización sistemática del modelo** a una tasa definida por el caso de uso (diaria para avance; minutos para seguridad) | ISO/IEC 30173 §3.1.1 «tasa adecuada»; ISO 23247-1 «actualizando constantemente»; Kritzinger (flujo automático físico→digital) | El evento confirmado cambia el estado del elemento sin remodelar a mano; la tasa está escrita |
| 4 | **Intención y estado separados y versionados**, y comparación entre ambos | Sacks 2020 PII/PSI y «Evaluate conformance» | El IFC de diseño y el plan (4D) no se sobrescriben; el estado se guarda aparte por versión y se compara |
| 5 | **Vuelta a lo físico registrada**: la comparación cambia una decisión (plan semanal, alerta, liberación de tarea, NC de calidad), aunque la tome una persona | Sacks 2020 §5.1 (el control vuelve a planificadores); Kritzinger (bidireccional); ISO/IEC 30173 §3.1.14 | Queda registro de la acción tomada a partir del estado (p. ej. tarea liberada o retenida en el Last Planner) |

**Escalera de lenguaje del equipo:**
- Cumple 0: «modelo 3D», «modelo BIM», «visor» o «maqueta digital».
- Cumple 1 y estado cargado a mano: «modelo con estado de avance» (es **modelo digital** en Kritzinger).
- Cumple 1-3: «**sombra digital**» o «modelo sincronizado con la obra» (flujo de ida).
- Cumple 1-5: «**gemelo digital de construcción**» en el sentido de Sacks et al. 2020 (lazo cerrado con decisión humana).
- «Gemelo digital» a secas, que sugiere control automático de la obra, **no se usa** salvo que exista el lazo automático (casi nunca en edificación hoy).

Aplicado a Alertín (hack y piloto): «IFC GUID + eventos confirmados por el jefe de obra a partir de foto» cumple 1-3 si el evento trae fecha de captura y evidencia y actualiza el estado solo; cumple 4 si el IFC y el plan se guardan aparte del estado; cumple 5 solo cuando ese estado alimente una decisión registrada (alerta, plan semanal). En una demo de 48 horas lo honesto es «sombra digital de la obra» o «modelo vivo con estado medido», y decir «gemelo» solo si se muestra la vuelta (p. ej. el estado confirmado bloquea o libera la siguiente tarea del plan).

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- **«¿Esto es un gemelo digital?»** → Alertín pasa la lista de 5 condiciones y responde con el peldaño correcto (modelo, sombra o gemelo de construcción), citando ISO/IEC 30173 y Kritzinger.
- **«El proveedor dice que nos entrega un gemelo digital del edificio.»** → Alertín pregunta: ¿qué dato medido lo actualiza, cada cuánto, con qué identificador por elemento, y qué decisión vuelve a la obra? Si la respuesta es «el modelo as-built al final», es un modelo as-built (AIM en ISO 19650), no un gemelo.
- **«¿Necesito tiempo real o IA para tener un gemelo?»** → No: la norma pide tasa «adecuada»; para avance puede ser diaria. IA y predicción son capacidades opcionales (Agrawal 2022; nota 1 de ISO/IEC 30173 §3.1.1).
- **Alerta de lenguaje:** si un texto del equipo dice «gemelo digital» y el 3D no recibe eventos medidos con GUID, Alertín lo marca y propone el término del peldaño real.
- **Alerta de datos:** si un evento no tiene fecha de captura o evidencia, no entra al estado (no es PSI).

## Errores comunes y trampas
- **Llamar gemelo al BIM o al visor 3D.** Es el error que Sacks et al. llaman «ingenuo». Un BIM con 4D sigue siendo intención (PII), no estado.
- **Llamar gemelo al modelo as-built entregado al final.** Sin actualización posterior es una foto fija; en ISO 19650 es el modelo de información del activo.
- **Confundir «prototipo de gemelo» (Grieves, DTP) con gemelo vinculado a una obra.** El DTP es el diseño; el vínculo con el objeto real empieza en la instancia (DTI).
- **Exigir tiempo real o IA como requisito.** Ninguna de las dos normas lo exige; lo que exigen es sincronización a la tasa del uso.
- **Sobrescribir el diseño con lo construido.** Sin PII y PSI separadas no hay comparación ni conformidad (Sacks 2020).
- **Citar ISO 23247 como norma de construcción.** Es de manufactura; solo menciona que en edificación se puede usar IFC. Para construcción la referencia normativa general es ISO/IEC 30173 (terminología) y el marco académico es Sacks 2020.
- **Citar cifras de un caso (−28 % plazo) como promesa.** Es un proyecto, en Canadá, reportado por los autores.
- **Decir que «twin-washing» es un término académico.** No se encontró en la literatura revisada; la crítica existe con otras palabras.

## Fuentes (consultadas el 27-nov-2026)
- ISO/IEC 30173:2023, muestra oficial (cláusulas 1-3): https://cdn.standards.iteh.ai/samples/81442/13d36e2951ee41eea32dd1650530dff4/ISO-IEC-30173-2023.pdf y https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiec30173%7Bed1.0%7Den.pdf · ficha ISO https://www.iso.org/standard/81442.html (403 al lector automático).
- ISO 23247-1:2021, muestra oficial: https://cdn.standards.iteh.ai/samples/75066/ec0a1c59176e488887873acda6b7ecd9/ISO-23247-1-2021.pdf · ficha ISO https://www.iso.org/standard/75066.html.
- Sacks et al. 2020, PDF de acceso abierto de Cambridge University Press (CC BY), texto completo.
- Deng et al. 2021, PDF de ITcon: https://www.itcon.org/papers/2021_05-ITcon-Deng.pdf.
- Grieves 2019, preprint: https://event.asme.org/Events/media/library/resources/digital-twin/Digital-and-Physical-Twins.pdf.
- Crossref API (`api.crossref.org/works/<DOI>`): metadatos y DOI de todas las referencias.
- OpenAlex (`/works/doi:`): resúmenes de Sacks 2020, Boje 2020, Kritzinger 2018, Wright & Davidson 2020, Agrawal 2022, Deng 2021, Radzi 2023, Pal 2023, Valinejadshoubi 2025, Sharma 2022, Lu 2020.
- Fuentes secundarias para los flujos de Kritzinger (T2/T3, solo corroboración): Wikipedia «Digital twin integration level»; arXiv 2208.14197.
- Semantic Scholar: 429 en todas las consultas de este tema.

## Temas nuevos que abrió esta ficha (para el backlog)
- `iso-19650-aim-pim-gemelo` — ISO 19650 (PIM/AIM) frente a gemelo: qué entrega la constructora al mandante y cómo se usa en Chile (Planbim).
- `ifc-guid-eventos-estado` — modelar estado por elemento en IFC (IfcTask, IfcPropertySet de estado, BCF) sin tocar el modelo de diseño.
- `dtc-casos-reales-cifras` — casos DTC publicados con resultados medidos (Valinejadshoubi 2025 y otros) y su método.
- `gemelo-operacion-edificios-chile` — gemelos en operación y mantenimiento (hospitales concesionados, metro) en Chile.
- `iso-iec-30172-30188-gemelo` — resto de la familia ISO/IEC JTC 1/SC 41 sobre gemelos (casos de uso, arquitectura de referencia): verificar números y estado.
