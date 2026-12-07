# Monitoreo automático de avance de obra: qué dice la literatura científica (2009-2026)
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (metadatos y DOI verificados en Crossref; resultados cuantitativos solo donde el resumen era legible: muchos resúmenes de Elsevier no están en las APIs abiertas) · Autor: Investigación asistida por IA · Sirve a: Alertín (respuestas sobre avance y su límite), demo del hack, piloto con constructora

Convención: [V] = leído en el resumen o metadatos oficiales (Crossref, Semantic Scholar, OpenAlex, arXiv) el 27-nov-2026 · [I] = inferido, recordado o de fuente secundaria, confirmar antes de usarlo hacia afuera. Para no repetir: el panorama comercial (Buildots, OpenSpace + Disperse, Doxel, ObraLink en Chile) ya está en `research/01-estado-del-arte-agentes-construccion.md` §1.2 y §2.3-2.4; esta ficha cubre la ciencia de fondo.

## En una frase
Después de 15 años de investigación (Golparvar-Fard, Bosché, Turkan, Braun/Borrmann y otros) el monitoreo automático de avance funciona bien para **elementos grandes y visibles de obra gruesa** (pilares, losas, muros, prefabricados) comparando fotos o nubes de puntos contra el BIM 4D, pero sigue siendo **de laboratorio o piloto** para interiores, terminaciones e instalaciones ocultas: una revisión de 2026 sobre 117 artículos no encontró **ningún** sistema en TRL 8-9 (uso industrial) [V, Rana & Dang 2026].

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Hay dos grandes familias.** (a) **Geometría contra BIM** («scan-vs-BIM»): se captura una nube de puntos (láser o fotogrametría), se registra contra el modelo y se decide elemento por elemento si «está construido» [V, Bosché 2010; Turkan et al. 2012; Golparvar-Fard et al. 2015]. (b) **Visión por computador 2D**: detectores o segmentadores (YOLO, Mask R-CNN) que reconocen elementos o estados en fotos o video, a veces proyectando el BIM sobre la imagen [V, Braun et al. 2020; Wei et al. 2022; Wang et al. 2021].
2. **Lo que mejor funciona es la obra gruesa medida contra BIM.** Con láser terrestre, Maalek et al. (2019) extrajeron **132 de 133 pilares** en cinco campañas de una obra de hormigón armado y calcularon el avance a nivel de actividad y de proyecto con valor ganado [V]. Turkan et al. (2012) reportan una precisión de seguimiento automático que «iguala o supera el seguimiento manual típico» en un edificio de la Universidad de Waterloo [V].
3. **La oclusión es el enemigo número uno.** Moldajes, alzaprimas, andamios, acopios, maquinaria y la propia secuencia constructiva tapan lo que se quiere medir. Golparvar-Fard et al. (2015) lo atacan con un modelo bayesiano que razona sobre la visibilidad esperada de cada elemento [V]. Braun et al. (2020) suben **hasta 50 %** la detección de elementos construidos al combinar geometría (SfM) con un detector de imagen que usa el conocimiento de precedencias del BIM («si la losa del piso 5 está, los pilares del 4 tienen que estar») [V].
4. **Interiores y terminaciones están mucho menos resueltos.** La revisión de Ekanayake et al. (2021) concluye que la investigación se ha concentrado en exteriores y que el interior está claramente subestudiado [V]. Los trabajos de interior reconocen estados discretos de tabiquería (montantes, aislación, placa instalada, empastada, pintada) [V, Hamledari et al. 2017], no un «% de avance» continuo.
5. **Casi todo sigue necesitando un humano.** La revisión sistemática de Rehman, Shafiq y Ullah (2022, 2011-2021) concluye que la mayoría de las técnicas requieren intervención humana en alguna de las cuatro etapas (captura, extracción de información, estimación de avance, visualización) y que siguen siendo «experimentales» [V]. Coincide con lo que hacen los proveedores: OpenSpace declara «AI powered and human verified» (research 01, §1.2).
6. **Madurez real: TRL 5-7.** Rana & Dang (2026) evaluaron 117 artículos: ~88 % de los marcos están en TRL 5-7, solo 18 % llega a TRL 7, **ninguno a TRL 8-9**, y 82 % opera con interoperabilidad de datos manual o por archivo (DIM 0-1) [V].
7. **El dato de entrenamiento es el cuello de botella, y el BIM sirve para fabricarlo.** Braun & Borrmann (2019) proyectan el BIM sobre las fotos ya alineadas y obtienen **más de 30.000 elementos etiquetados automáticamente** [V]. La línea de datos sintéticos desde BIM con motor gráfico (Baubriaud et al. 2024; Choi & Cha 2026) apunta a lo mismo [V].
8. **Lo nuevo (2024-2026): modelos de visión y lenguaje (VLM).** Ya no solo detectan: escriben el parte diario desde las fotos (VisualSiteDiary, Jung et al. 2024) u ordenan cronológicamente imágenes de avance (ConRank, Jeong et al. 2026) [V]. Siguen sin medir cantidades ejecutadas.

## Detalle técnico (cifras, métodos y datasets, con [V] o [I])

### A. Papers fundacionales y de referencia (antes de 2018, se citan porque todo lo posterior los usa)
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 1 | Bosché, Haas & Akinci (2009), *J. Comput. Civ. Eng.* 23(6):311-318, 10.1061/(ASCE)0887-3801(2009)23:6(311) | Reconocimiento automático de objetos del modelo 3D en escaneos láser del sitio, para visualizar el estado 3D | Base del enfoque scan-vs-BIM | [V metadatos Crossref] |
| 2 | Bosché (2010), *Advanced Engineering Informatics* 24(1):107-118, 10.1016/j.aei.2009.08.006 | Reconoce objetos CAD en nubes láser y calcula dimensiones as-built para control de cumplimiento dimensional | Escaneo láser + modelo → control dimensional por elemento | [V metadatos] |
| 3 | Son & Kim (2010), *Automation in Construction* 19(7):844-854, 10.1016/j.autcon.2010.03.003 | Reconoce componentes estructurales con color + datos 3D para avance | Cifras: [I] no leídas | [V metadatos] |
| 4 | Turkan, Bosché, Haas & Haas (2012), *AutCon* 22:414-421, 10.1016/j.autcon.2011.10.003 | Combina reconocimiento 3D de objetos (láser) con el programa: seguimiento 4D orientado a objetos | Probado en el Engineering V Building (U. Waterloo); precisión que «iguala o supera» el seguimiento manual típico | [V resumen, S2] |
| 5 | Kim, Son & Kim (2013), *AutCon* 31:75-82, 10.1016/j.autcon.2012.11.041 · y (2013) *AutCon* 35:587-594, 10.1016/j.autcon.2013.01.005 | Medición de avance con BIM 4D + datos 3D; registro totalmente automático de la nube al modelo | Cifras: [I] no leídas | [V metadatos] |
| 6 | Golparvar-Fard, Peña-Mora & Savarese (2015; en línea 2012), *J. Comput. Civ. Eng.* 29(1):04014025, 10.1061/(ASCE)CP.1943-5487.0000205 | Fotos diarias **desordenadas y sin calibrar** → SfM + estéreo multivista + «voxel coloring» → nube 4D; registro con BIM IFC; modelo bayesiano que decide «construido/no» considerando oclusión | Probado en dos obras con iluminación variable y **oclusión severa**; primer modelo probabilístico que integra BIM y fotos diarias; muestra que el avance a nivel de actividad del programa «podría» automatizarse | [V resumen, OpenAlex] |
| 7 | Bosché, Ahmed, Turkan, Haas & Haas (2015), *AutCon* 49:201-213, 10.1016/j.autcon.2014.05.014 | Integra Scan-to-BIM (transformada de Hough) y Scan-vs-BIM para cañerías y ductos cilíndricos (MEP) | Base para valor ganado automático y «% construido según lo planificado» en instalaciones | [V TLDR, S2] |
| 8 | Han & Golparvar-Fard (2015), *AutCon* 53:44-57, 10.1016/j.autcon.2015.02.007 | Clasifica el **material** visible (hormigón, moldaje, etc.) en parches de imagen proyectados desde el BIM 4D: el material más frecuente decide si el elemento está «en proceso» o «terminado» | Avance a nivel de **operación** (no solo «existe/no existe»). Cifras del paper: [I] no leídas | [V metadatos; método por fuente secundaria] |
| 9 | Omar & Nehdi (2016), *AutCon* 70:143-155, 10.1016/j.autcon.2016.06.016 | Revisión de tecnologías de captura (TI, geoespacial, imagen 3D, RA) | Recomendaciones de qué tecnología según el tipo de proyecto | [V TLDR] |
| 10 | Hamledari, McCabe & Davari (2017), *AutCon* 74:78-94, 10.1016/j.autcon.2016.11.009 | Visión por computador (forma + color) para tabiques interiores en construcción: montantes, aislación, enchufes y **3 estados de placa** (instalada, empastada, pintada) | Validado con imágenes de cuadricóptero, celular e internet; reportan «alta precisión»; cifras por componente [I] no leídas | [V resumen vía catálogo] |
| 11 | Rebolj, Pučko, Babič, Bizjak & Mongus (2017), *AutCon* 84:323-334, 10.1016/j.autcon.2017.09.021 | ¿Qué calidad de nube (densidad, precisión) se necesita para que scan-vs-BIM identifique cada clase de elemento? Proponen una métrica y criterios estadísticos por clase | Criterios probados con tres métodos de escaneo; sirven para **elegir el método de captura** antes de ir a obra. Dataset en Mendeley Data | [V resumen vía AMiner] |
| 12 | Tuttas, Braun, Borrmann & Stilla (2017), *PFG* 85:3-15, 10.1007/s41064-016-0002-z | Adquisición y registro consecutivo de nubes fotogramétricas contra BIM 4D | El grupo TUM usó cámara en grúa y dron [I] | [V metadatos] |

### B. 2018-2023: aprendizaje profundo, interiores, fusión con BIM
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 13 | Kropp, Koch & König (2018), *AutCon* 86:11-32, 10.1016/j.autcon.2017.10.027 | Video de interiores registrado contra BIM 4D; reconoce el **estado** de actividades de terminación (catálogo de objetos por avance y punto de vista) | Cifras: [I] no leídas | [V metadatos; método por página del grupo, U. Weimar] |
| 14 | Han, Degol & Golparvar-Fard (2018), *J. Constr. Eng. Manage.* 144(2):04017110, 10.1061/(ASCE)CO.1943-7862.0001428 | Razonamiento combinado de **geometría y apariencia** para avance | Cifras: [I] no leídas | [V metadatos] |
| 15 | Maalek, Lichti & Ruwanpura (2019), *Remote Sensing* 11(9):1102, 10.3390/rs11091102 | Láser terrestre en obra de hormigón armado; extrae pilares y losas por primitivas geométricas, compara con BIM y calcula valor ganado | **132/133 pilares** extraídos; 98,79 % de exactitud al eliminar superficies redundantes; 127/132 pilares y todas las losas dentro de las dimensiones del BIM; cinco campañas | [V resumen, S2] |
| 16 | Braun & Borrmann (2019), *AutCon* 106:102879, 10.1016/j.autcon.2019.102879 | **Fotogrametría inversa**: proyecta cada elemento del BIM en las fotos alineadas para etiquetarlas solas | **Más de 30.000 elementos** etiquetados automáticamente en varias obras reales | [V resumen, S2] |
| 17 | Pour Rahimian, Seyedzadeh, Oliver, Rodriguez & Dawood (2020), *AutCon* 110:103012, 10.1016/j.autcon.2019.103012 | Prototipo en **Unity**: segmentación semántica de fotos de obra superpuesta al BIM en realidad virtual | Prueba de concepto; actualiza el entorno 3D con el estado de obra | [V resumen, S2] |
| 18 | Braun, Tuttas, Borrmann & Stilla (2020), *AutCon* 116:103210, 10.1016/j.autcon.2020.103210 | Fusiona nube fotogramétrica, semántica y precedencias del BIM con detección de objetos en imagen | Detección de elementos construidos **hasta +50 %** frente a la comparación solo geométrica, según tipo de obra y oclusión | [V resumen, S2] |
| 19 | Wang, Zhang, Yang, Wu, Lei & Zhang (2021), *J. Comput. Civ. Eng.* 35(1):04020056, 10.1061/(ASCE)CP.1943-5487.0000933 | **Cámaras de vigilancia fijas**: detección + segmentación de instancias + seguimiento multiobjeto de **muros prefabricados**; estado → JSON → BIM con sello de tiempo | Factibilidad demostrada en proyecto real; métricas por módulo en el paper [I] | [V resumen, OpenAlex] |
| 20 | Ekanayake, Wong, Fini & Smith (2021), *AutCon* 127:103705, 10.1016/j.autcon.2021.103705 | Revisión sistemática de avance **interior** por visión | El interior está mucho menos estudiado que el exterior; agenda de hibridar CV con otras tecnologías | [V resumen, S2] |
| 21 | Rehman, Shafiq & Ullah (2022), *Buildings* 12(7):1037, 10.3390/buildings12071037 | Revisión sistemática CV-CPM 2011-2021 | Proceso en 4 etapas; la mayoría requiere intervención humana y no hay conexión entre etapas; investigación «experimental» | [V resumen, S2] |
| 22 | Reja, Varghese & Ha (2022), *AutCon* 138:104245, 10.1016/j.autcon.2022.104245 | Revisión PRISMA de avance por visión | Marco en 3 etapas (captura y reconstrucción 3D, modelado as-built, evaluación de avance) y **4 niveles** de monitoreo | [V resumen vía repositorio UTS, según buscador] |
| 23 | Wei, Lu, Zhong, Li & Liu (2022), *AutCon* 140:104327, 10.1016/j.autcon.2022.104327 | Mask R-CNN + BIM para avance interior | Cifras: [I] no leídas | [V metadatos] |
| 24 | Meyer, Brunn & Stilla (2022), *AutCon* 104442, 10.1016/j.autcon.2022.104442 | Detección de cambios en interiores con BIM, nubes de puntos e **incertidumbres** | Cifras: [I] no leídas | [V título y DOI, Crossref] |
| 25 | Pal, Lin, Hsieh & Golparvar-Fard (2023), *Developments in the Built Environment* 16:100247, 10.1016/j.dibe.2023.100247 | Revisión + marco de **Digital Twin Construction** para control de avance en lazo cerrado | Identifica brechas para monitoreo predictivo en tiempo real | [V resumen, OpenAlex] |

### C. 2024-2026: drones, 360°, sintético, VLM y madurez
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 26 | Samsami (2024), *CivilEng* 5(1):14, 10.3390/civileng5010014 | Revisión de inspección y avance automáticos (láser, UAS, robots, RFID, RA/RV, CV, BIM) | Retos: poca generalización, calidad de datos, integración, tiempo real; faltan estudios legales y éticos | [V resumen, S2] |
| 27 | Jung, Cho, Hsu & Golparvar-Fard (2024), *AutCon* 105483, 10.1016/j.autcon.2024.105483 | **VisualSiteDiary**: modelo visión-lenguaje que redacta el pie de foto del registro fotográfico para el parte diario; dataset VSD | Supera a mPLUG en recuperación de imágenes por +0,6 % de precisión y +0,9 % de recall | [V resumen, OpenAlex] |
| 28 | Zhang, Lu, Luo & Pan (2024), *AutCon* 105796, 10.1016/j.autcon.2024.105796 | Registro global BIM-nube y asociación elemento a elemento | Cifras: [I] no leídas | [V título y DOI] |
| 29 | Han, Hsu & Huang (2024), *AutCon* 105827, 10.1016/j.autcon.2024.105827 · Ersoz & Pekcan (2025), *AutCon* 106211, 10.1016/j.autcon.2025.106211 | **Dron** + aprendizaje automático para avance de urbanización y de **movimiento de tierra** (con «inpainting» para tapar oclusiones) | Cifras: [I] no leídas | [V títulos y DOI] |
| 30 | Shamsollahi, Moselhi & Khorasani (2024), *AutCon* 105778, 10.1016/j.autcon.2024.105778 | Fusión de aprendizaje profundo con **RTLS** (localización en tiempo real) | Cifras: [I] no leídas | [V título y DOI] |
| 31 | Chua & Cheah (2024), *Sensors* 24(21):7074, 10.3390/s24217074 | Avance de construcción **modular volumétrica (PPVC)** contando módulos por sus **ventanas** con YOLOv5 a dos escalas, imitando cómo cuenta un humano | Diseñado justamente porque los detectores puros fallan con oclusión y distorsión | [V resumen, S2] |
| 32 | Baubriaud, Derrode, Chalon & Kernn (2024), ISARC, 10.22260/ISARC2024/0103 | Imágenes **sintéticas desde BIM** con motor fotorrealista para entrenar segmentación de instalaciones interiores + transferencia a datos reales | Resultados «prometedores», sin cifras en el resumen | [V resumen, IAARC] |
| 33 | Choi & Cha (2026), *Construction Innovation*, 10.1108/CI-06-2025-0279 | Adaptación de dominio sintético→real minimizando MMD por clase (hormigón, aislación) con YOLOv8 | El dataset híbrido (sintético crudo + transformado) dio la mejor detección en todos los escenarios | [V resumen, S2] |
| 34 | Jeong, Kang & Kim (2026), *Buildings* 16(21):4281, 10.3390/buildings16214281 | **ConRank**: VLM entrenado a ordenar imágenes de obra «antes/después» y a describir el avance | Mejora el orden local y global y produce descripciones más ancladas en el tiempo | [V resumen, S2] |
| 35 | Mao, Lin, Ebadi, Zelek, Wong & Chen (2026), arXiv 2607.03553 (sin DOI) | **iVISION-2DCD**: dataset sintético (desde LiDAR denso) para detección de cambios 2D en obra exterior desde cualquier punto de vista | Primer benchmark abierto en esa intersección; los algoritmos del estado del arte tienen dificultades | [V resumen, arXiv] |
| 36 | Rana & Dang (2026), *J. Infrastructure Preservation and Resilience*, 10.1186/s43065-026-00205-y | Revisión mixta de 117 artículos con TRL y madurez de interoperabilidad | ~88 % TRL 5-7; 18 % TRL 7; **0 % TRL 8-9**; 12 % TRL ≤ 4,5; 82 % DIM 0-1; acuerdo entre evaluadores κ = 0,82 | [V resumen, S2] |
| 37 | Hsieh, Chen, Chen & Wu (2026), *AutCon* 106783, 10.1016/j.autcon.2026.106783 | Avance y control con reconocimiento de imagen por IA + BIM | Cifras: [I] no leídas | [V título y DOI] |

### D. Por modo de captura: qué dice la literatura
| Captura | Fortalezas | Limitaciones reportadas | Refs. |
|---|---|---|---|
| **Láser terrestre (TLS)** | Precisión milimétrica; mejor resultado en pilares y losas (132/133) | Caro, lento, requiere estaciones; la calidad mínima de la nube depende de la clase de elemento | 2, 4, 11, 15 |
| **Fotogrametría (fotos sueltas o diarias, SfM)** | Barata (fotos que ya se toman); reconstrucción 4D | Ruido y huecos; oclusión; registro con BIM es delicado | 6, 12, 16, 18 |
| **Cámara fija / vigilancia / en grúa** | Continua, sin operador; buena para prefabricados y montaje | Punto de vista único → oclusión y alcance limitado; interior invisible | 19; Bohn & Teizer 2010 (JCEM 136(6):632-640, 10.1061/(ASCE)CO.1943-7862.0000164) [V metadatos]; Yang et al. 2015 (AEI 29(2):211-224, 10.1016/j.aei.2015.01.011) [V metadatos] |
| **Dron (UAV)** | Cubre exterior, movimiento de tierra, urbanización | Seguridad de vuelo en obra activa limita trayectorias (señalado en 35); no entra al interior | 29, 35; Ham et al. 2016 (Vis. Eng. 4:1, 10.1186/s40327-015-0029-z) [V metadatos] |
| **360° caminando** | Captura rápida de interiores; es la base comercial (OpenSpace, Buildots) | Literatura académica escasa con métricas por elemento; registro (SLAM) contra BIM en desarrollo (Hwang, Bagh & Han 2026, JCEM, 10.1061/JCEMD4.COENG-18279) [V título] | research 01 §1.2 |
| **Video interior registrado al BIM** | Estados de terminaciones | Pocas obras de prueba; cifras de laboratorio | 13, 10, 23 |

### E. Datasets
- **No existe un dataset público grande y estándar de avance por elemento contra BIM** [I, coincide con 35 que se presenta como «el primero» en su nicho y con 21-22]. Los grupos publican datos propios y chicos (p. ej. Rebolj et al. en Mendeley Data [V, búsqueda 27-nov]).
- Datasets abiertos de **objetos** de obra (útiles para pre-entrenar, no miden avance): **MOCS**, An et al. (2021), *AutCon* 122:103482, 10.1016/j.autcon.2020.103482 [V metadatos]; **SODA**, Duan et al. (2022), *AutCon* 142:104499, 10.1016/j.autcon.2022.104499 [V metadatos]. Tamaños (~41.000 y ~20.000 imágenes): [I] sin leer.
- **VSD** (pies de foto de obra, 27) y **iVISION-2DCD** (cambios 2D, 35) son los más cercanos a «avance» [V].
- Etiquetado automático desde BIM (16) y sintético (32, 33) son la respuesta de la literatura a la falta de datos [V].

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- **«¿Puede la IA decirme el % de avance de la obra con fotos?»** → Sí para elementos grandes y visibles (losas, muros, pilares, prefabricados) con BIM y buena captura, y siempre con verificación humana; no de forma confiable para instalaciones embutidas, terminaciones finas o lo que queda tapado.
- **«¿Láser, dron, 360° o cámara en grúa?»** → Según la tabla D: grúa/fija para montaje y obra gruesa continua; dron para exterior y tierras; 360° para interiores; láser cuando se necesita precisión dimensional (control de tolerancias).
- **Alerta de expectativa:** si alguien promete «avance automático por elemento sin humano», Alertín cita Rana & Dang 2026 (0 % en TRL 8-9) y Rehman et al. 2022.
- **Alerta de método:** pedir BIM con la **secuencia constructiva** (4D) antes de prometer medición: sin programa vinculado, la comparación no sabe qué debería estar.

### Qué significa para Alertín (hack y piloto) [I, recomendación de la investigación]
**En el hack (horas, sin obra real):**
- Realista: (1) **parte diario desde fotos** con un VLM (estilo VisualSiteDiary): «qué se ve, qué partida, qué piso», con confirmación del jefe de obra; (2) **detección de 3 a 5 clases** de obra gruesa (losa hormigonada, moldaje, enfierradura, muro, pilar) con un detector pre-entrenado y unas decenas de fotos, mostrando precisión honesta en un set chico; (3) **proyección del IFC sobre una foto** con cámara conocida (idea de Braun & Borrmann 2019) para mostrar «qué debería verse aquí según el programa» y que el humano marque construido/no construido.
- No realista: % de avance por elemento automático y validado; nubes de puntos registradas al BIM en vivo; interiores y MEP.
- Mensaje: «Alertín propone, el jefe de obra confirma, el modelo aprende» (coincide con research 01).

**En un piloto (4-12 semanas con una constructora):**
- Medir **avance de obra gruesa por piso** (losas y muros hormigonados) con fotos 360° o cámara en grúa, contra el BIM 4D, y comparar con el avance que reporta la oficina técnica para el estado de pago. Métrica de éxito propuesta: concordancia por elemento (precisión/recall de «construido») y error en % de avance por partida, con muestra auditada a mano.
- Construir el **dataset propio etiquetado desde el IFC** (fotogrametría inversa + sintético desde Unity/three.js, que el equipo ya domina) como activo diferenciador; es el cuello de botella reconocido por la literatura.
- Dejar fuera del alcance: instalaciones embutidas, terminaciones y cualquier uso del dato para pago automático sin firma humana.

## Errores comunes y trampas
- **Confundir «detectar el objeto» con «medir avance».** Un detector que ve «moldaje» no sabe qué elemento del BIM es ni si está en el plazo; falta el registro con el modelo y el programa.
- **Citar cifras de laboratorio como desempeño en obra.** Las precisiones altas suelen venir de una o dos obras, con condiciones controladas (Rehman 2022: «experimental»).
- **Olvidar la oclusión estructural del proceso.** Lo que se tapa (enfierradura bajo hormigón, instalaciones dentro del tabique) solo se puede inferir por precedencia o captura en el momento justo.
- **Suponer que existe un dataset público de avance.** No lo hay para avance por elemento; hay de objetos (MOCS, SODA).
- **Tomar el «% construido» de un proveedor como dato.** Es cifra de vendedor y casi siempre incluye verificación humana.
- **Pensar que sin BIM no se puede.** Sin BIM se pueden contar módulos o detectar cambios (31, 35), pero no comparar contra lo planificado elemento por elemento.

## Fuentes (consultadas el 27-nov-2026)
- Crossref API `api.crossref.org/works/<DOI>` y búsqueda bibliográfica: metadatos y DOI de todas las referencias 1-37 (las que llevan DOI).
- Semantic Scholar Graph API (`/paper/batch`): resúmenes de 4, 7, 9, 10 (TLDR), 15, 16, 17, 18, 20, 21, 26, 31, 33, 34, 36.
- OpenAlex (`/works/doi:`): resúmenes de 6, 19, 25, 27 (rate limit 429 en varias consultas).
- arXiv API: 35 (2607.03553) y Trzeciakiewicz et al. 2025 (2503.03422, análisis de tabiquería con Mask R-CNN modificada; sin cifras en el resumen).
- IAARC (ISARC 2024): 32. AMiner (resumen de 11). Página del grupo de monitoreo de avance, Bauhaus-Universität Weimar (13). Repositorio UTS vía buscador (22).
- Contexto comercial: `conocimiento/research/01-estado-del-arte-agentes-construccion.md` §1.2, §2.3-2.4 (19-oct / 27-nov-2026).

## Temas nuevos que abrió esta ficha (para el backlog)
- `datos-sinteticos-bim-vision` — generar imágenes etiquetadas desde IFC en Unity/three.js y adaptación de dominio sintético→real.
- `registro-bim-nube-puntos` — cómo se alinea una nube (láser, fotogrametría, SLAM 360°) con el modelo: métodos, errores típicos, tolerancias.
- `avance-fisico-estado-de-pago-chile` — cómo se mide y certifica hoy el avance en Chile (curva S, estado de pago, ITO, valor ganado) para saber contra qué compara Alertín.
- `vlm-parte-diario-obra` — modelos visión-lenguaje para libro de obra y parte diario: evaluación, alucinación y formato chileno.
- `captura-360-protocolo-obra` — protocolo de captura 360° y cámara en grúa en obra chilena (frecuencia, recorrido, privacidad de trabajadores).
