# Zona de exclusión bajo carga suspendida de grúa torre: qué sabe la visión por computador y por qué la demo usa una regla geométrica
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (13 DOI/arXiv verificados en Crossref, OpenAlex o arXiv; cifras solo donde el resumen o el texto abierto era legible; Elsevier retiene los resúmenes de Chian 2022 y Fang 2016; productos comerciales con cifras del propio vendedor) · Autor: Investigación asistida por IA · Sirve a: Alertín (alertas de izaje), equipo del hack CChC (momento de riesgo de la demo), desarrollo de IA (detector), revisión legal (cámaras sobre trabajadores)

Convención: [V] = leído el 27-nov-2026 en el resumen, el texto abierto o la fuente oficial · [I] = inferido, cálculo propio o fuente secundaria · «(vendedor)» = afirmación del proveedor, sin validación independiente.

**No se repite** lo que ya está en otras fichas: marco legal de la grúa torre, NCh 2431/2437/2438, señales, operador, rigger y viento (`oficio/grua-torre-regulacion-operacion.md` §1-§8); zona de exclusión, Colbún y ACHS «dos pasos más» (`oficio/prevencion-riesgos-obra.md` §D-E); las referencias 26 (Yang 2019), 27 (Price 2021) y 29 (SynthSite 2026) de `ciencia/lit-safety-vision.md` §6 y su arquitectura de alertas en dos niveles; finalidad, zonas y no personas ante la DT y la Ley 21.719 (`normativa/videovigilancia-laboral-dt-ley21719.md`); precio y montaje de las cámaras A (cenital de avance) y B (de carro) (`research/09-dispositivos-conectividad-presupuesto.md` §2.1). Acá va el delta: la ciencia específica de la **zona de caída de la carga**, sus cifras, los productos y la justificación de la regla de la demo.

## En una frase
El peligro «persona bajo la carga» es **relacional** (depende de la geometría persona-carga y de cuánto dura, no de detectar objetos sueltos), la literatura 2008-2026 lo resuelve con una cámara arriba (pluma, carro o gancho) más una zona que se mueve con la carga, y sus cifras siguen siendo de prototipo (personas vistas desde arriba con AP o mAP@0,5 de 0,63-0,67 en dos estudios); por eso, para una maqueta en 3 días, lo robusto es medir la geometría con marcadores y una homografía del piso, no entrenar un detector.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **La regla de obra es simple y anterior a la tecnología.** Nadie bajo la carga ni en el radio de giro con carga; zona demarcada; la carga no pasa sobre personas; un solo señalero por maniobra y el gruero solo obedece a otro cuando le hacen PARADA [V, ACHS y Colbún citados en `grua-torre-regulacion-operacion` §5 y `prevencion-riesgos-obra` §D]. Ningún sistema de visión reemplaza al señalero, al rigger ni al acordonamiento.
2. **La zona de caída es más grande que la sombra de la carga.** La norma estadounidense la define como el área, «incluida pero no limitada a» la que está directamente bajo la carga, donde es razonablemente previsible que caiga material ante un accidente [V, 29 CFR 1926.1401, eCFR]. Una carga que cae desde 20 m mientras se traslada a 1 m/s avanza unos 2 m en horizontal antes de tocar el piso [I, cálculo: t = √(2h/g) ≈ 2,0 s, sin resistencia del aire]; placas y moldajes planos planean más.
3. **Hay personas que legítimamente están en la zona.** El estrobador que engancha y el que recibe la carga. OSHA lo reconoce: fuera de la zona de caída salvo quien engancha, desengancha o guía la carga, y al aterrizar solo quienes la reciben [V, 29 CFR 1926.1425 (b)-(d)]. Un sistema que alerta por cualquier persona en la zona da **falsos positivos por diseño** en cada enganche y cada recepción: hay que distinguir **traslado** (alerta) de **enganche/recepción** (no alerta o solo registro).
4. **Lo difícil no es la persona: es la carga.** Las cargas de obra no tienen forma ni apariencia fija (moldaje, paquete de fierro, capacho de hormigón, contenedor), por eso los papers la detectan por movimiento y altura [V, Pazari 2023] o con segmentación genérica más consistencia temporal [V, Suzuki & Miura 2025], no con una clase entrenada.
5. **Vista desde arriba, la persona es chica y se confunde.** En la cámara de la cabina de una grúa en Hong Kong, la clase «humano» llegó a mAP@0,5 de 0,629 (mAP@0,5:0,95 0,237), contra 0,83-0,985 de los módulos [V, Wang et al. 2025, arXiv 2506.18938, tabla 4]. Con datos solo sintéticos, un detector de trabajadores en cámara de gancho dio AP de hasta 66,84 % en dos escenarios reales [V, Sutjaritvorakul et al. 2020].
6. **Ningún paper revisado mide accidentes evitados.** Todos reportan precisión de detección, error de distancia o tiempos; ninguno, reducción de incidentes atribuible al sistema [V, revisión de los 13 resúmenes de esta ficha y de `lit-safety-vision` punto 6].
7. **Para la demo del hack: regla geométrica, no reconocimiento de personas.** Figura dentro del círculo de giro de la pluma o dentro de la proyección de la carga más un margen, sostenida en el tiempo. Detalle y razones en «Cómo lo usa Alertín».

## Detalle técnico

### 1. Dónde va la cámara (cuatro familias)

| Posición | Qué ve | Problema | Papers | Marca |
|---|---|---|---|---|
| **Gancho o bloque** («load-view», hacia abajo) | Piso bajo la carga, enganche | Escala cambia con la altura del gancho (personas diminutas a 40 m); balanceo; la carga tapa | Sutjaritvorakul 2020 y 2021 (zoom adaptativo para personas chicas); Nishizawa & Mishima 2024 (cámara + GNSS RTK en el gancho) | [V] |
| **Carro o punta de pluma** (cenital) | Carga y su proyección, piso alrededor | Perspectiva cambia con la posición del carro; sombras | Suzuki & Miura 2025 (cámara en punta de pluma de grúa móvil); Yang 2019 (cámara de grúa torre + Mask R-CNN para distancia segura) | [V] |
| **Cabina o pluma con LiDAR** | «Construction top»: losa en ejecución y módulo izado en 3D | Costo, calibración, fusión | Wang et al. 2025 (cámara + LiDAR Livox en la cabina, giran con ella); Chen et al. 2025 (1.007 pares imagen-nube, 37 izajes) | [V] |
| **Fija en el terreno o estéreo** | Plano de la obra, persona y carga en 3D por profundidad | Oclusión, paralaje, alcance | Pazari et al. 2023 (estéreo, YOLOv7); Chian et al. 2022 (homografía; según un trabajo que la cita, trata el paralaje como fuente de error) | [V metadatos; método I para Chian] |

Un antecedente útil para la conversación con el gruero: en una obra estudiada con escáner láser, **28 %** del área de trabajo de la grúa era invisible desde la cabina, y entre 50 % y 84 % de la duración de los izajes ciegos ocurría en esas zonas muertas; los autores proponen usarlo para ubicar la grúa, los acopios y **los señaleros** [V, Shapira, Filin & Wicnudel 2014]. La cámara en la grúa como ayuda al gruero existe desde 2008, con ahorro de tiempo por ciclo [V, Shapira, Rosenfeld & Mizrahi 2008].

### 2. Cifras reportadas (lo que hay)

| # | Autores, año, fuente, DOI/arXiv | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 1 | Pazari, Didehvar & Alvanchi (2023), *Eng. Proc.* (IOCBD), 10.3390/iocbd2023-15193 | Zona de caída de la carga de grúa torre: carga detectada por **patrón de movimiento y altura**; personas con YOLOv7; posición 3D con estéreo | **8 FPS; precisión 94 %, recall 96,5 %** al decidir si el trabajador está dentro o fuera de la zona | [V resumen] |
| 2 | Chian, Goh, Tian & Guo (2022), *Safety Science* 156:105904, 10.1016/j.ssci.2022.105904 | Identificación **dinámica** de la zona de caída por visión | Resumen no disponible (Elsevier); usa homografía y trata el paralaje como error [I, trabajo que la cita] | [V metadatos] |
| 3 | Wang, Ng, Liang, Chang & Chen (2025), arXiv 2506.18938 | Monitoreo cenital del «construction top» para izaje de módulos (MiC), cámara + LiDAR en la cabina | YOLOv8m 640 px: mAP@0,5 total 0,815; **humano 0,629**; módulo 0,83. Error de localización con K-Means 1,41 m (8 objetos). Zona = módulo + «tolerancia de seguridad predefinida» **sin valor en metros**; sin tasa de falsas alarmas | [V texto arXiv] |
| 4 | Chen, Ng, Chang, Liang & Wang (2025), arXiv 2506.20475 | Sistema de monitoreo de izaje desplegado en obras reales; 1.007 pares imagen-nube de 37 izajes | Error medio de distancia **1,56 m** (módulos) y **0,78 m** (personas); alarma por persona en la zona de peligro; dice reducir la necesidad de señaleros | [V resumen] |
| 5 | Sutjaritvorakul, Vierling & Berns (2020), ISARC, 10.22260/ISARC2020/0119 | Detector de trabajadores en cámara de gancho comercial, entrenado **solo con datos simulados** | AP de hasta **66,84 %** en dos escenarios reales | [V resumen] |
| 6 | Sutjaritvorakul, Nejadfard, Vierling & Berns (2021), ISARC, 10.22260/ISARC2021/0075 | Control de zoom adaptativo (máquina de estados) para que el detector vea personas chicas desde arriba | Detecta objetos pequeños sin reentrenar; sin cifra en el resumen | [V resumen] |
| 7 | Suzuki & Miura (2025), IEEE/ASME AIM, 10.1109/AIM64088.2025.11175854 | Detección de la carga desde cámara en la punta de la pluma con segmentación genérica + consistencia temporal; trayectorias de personas para descartar **sombras**; seguimiento multiobjeto | Probado en imágenes reales y en obra; sin cifra en el resumen | [V resumen] |
| 8 | Shi & Ouyang (2025), ICPECE, 10.1109/ICPECE67187.2025.11435768 | Detector liviano de la carga (DDP-YOLOv10n) para medir el ángulo de balanceo | mAP@0,5 95,5 %, 243,9 FPS, **en laboratorio con set propio** | [V resumen] |
| 9 | Nishizawa & Mishima (2024), CCC, 10.3311/ccc2024-030 | Cámara + GNSS RTK en el gancho (imanes o abrazaderas, LTE) | Detecta operaciones de izaje con 97,7 % y clasifica el material izado con 87,4 % de exactitud promedio | [V resumen] |
| 10 | Kim, Liu, Lee & Kamat (2019), *AutCon* 99:168-182, 10.1016/j.autcon.2018.12.014 | Proximidad entre recursos desde dron con YOLO-V3 + rectificación de imagen para medir distancia real | Error absoluto medio < 0,9 m; error porcentual ~4 % | [V resumen] |
| 11 | Hong, Abraham & Cai (2026), ASCE CRC, 10.1061/9780784486962.094 | Marco: escena 3D previa por fotogrametría + LiDAR y cámara en la punta de la pluma; proximidad por **relaciones geométricas** carga-entorno | Propuesta, sin cifras; dice que hoy la práctica depende del juicio subjetivo del señalero | [V resumen] |
| 12 | Ding, Liu, Ji, Luo, Yi & Chan (2026), *AutCon* 107271, 10.1016/j.autcon.2026.107271 (preprint arXiv 2508.00862) | Revisión de 97 artículos 2010-2024 de monitoreo de proximidad y alerta | Pendientes: detección 3D, reconstrucción dinámica, fusión multimodal | [V resumen] |
| 13 | Deshmukh & Kanade (2026), LNNS, 10.1007/978-3-032-14186-6_27 | Zona de caída de la carga con SAM-2 y YOLO-v11 | Resumen no disponible | [V metadatos] |
| 14 | Lee E. J. & Kim J.-W. (2026), SSRN 6073689 (preprint sin revisión de pares) | Alerta de aproximación de trabajadores a la zona de caída con **GNSS RTK** (sin visión) | Resumen no disponible | [V metadatos] |
| — | Ya en `lit-safety-vision`: Yang 2019 (ref. 26), Price 2021 (ref. 27: centroide de la carga por visión con error 0,454 m), SynthSite 2026 (ref. 29) | | | |

Antecedentes de sistemas no visuales para izajes ciegos: Lee et al. (2012), navegación de grúa torre con BIM y sensores [V metadatos, 10.1016/j.autcon.2012.05.002]; Fang, Cho & Chen (2016), asistencia proactiva en tiempo real para grúas móviles [V metadatos, 10.1016/j.autcon.2016.08.025], y su evaluación cognitiva con operadores (Fang & Cho 2017, *JCEM*, 10.1061/(ASCE)CO.1943-7862.0001258) [V metadatos].

### 3. De dónde salen los falsos positivos y negativos (lo que dicen los papers)

| Fuente de error | Evidencia | Efecto |
|---|---|---|
| Umbral de confianza | Subir el umbral de módulos baja falsos positivos por objetos parecidos pero sube omisiones; para personas usan umbral **bajo** para no perder a nadie, y por eso una detección parcial falsa dentro de la zona dispara la alarma [V, Wang 2025 §limitaciones] | Más falsas alarmas a propósito |
| Sombras de la carga y de personas | Suzuki & Miura usan trayectorias de personas para sacar sombras de la segmentación [V] | La sombra se confunde con la carga |
| Escala desde arriba | Personas de pocos píxeles con el gancho alto; requiere zoom adaptativo [V, Sutjaritvorakul 2021] | Omisiones cuando la carga está más alta, justo cuando la caída es más grave |
| Paralaje y homografía | Una homografía del piso supone que todo está en el plano; la carga en altura queda mal proyectada [I, trabajo que cita a Chian 2022] | Zona corrida si no se usa la altura del gancho |
| Oclusión | Objetos que se tapan entre sí degradan la evaluación [V, Wang 2025] | Persona bajo la carga tapada por la propia carga |
| Personas autorizadas | Enganche y recepción están permitidos [V, 29 CFR 1926.1425] | Alarma en cada maniobra normal si no se modela la fase |
| Fatiga de alertas | Alarmas redundantes llevan a desactivar o ignorar el sistema [V, Chan et al. 2020, en `lit-safety-vision` punto 9] | El sistema se apaga en la segunda semana |

### 4. Productos comerciales

| Producto | Qué hace | Detección de personas | Marca |
|---|---|---|---|
| **Crosby BlokCam / BlokAlert** (KITO Crosby) | Cámara inalámbrica en el gancho para izajes ciegos; BlokAlert es una baliza y sirena en el gancho (2 × 78-107 dB, LED 180°) **que activa el rigger con un control remoto** | No: aviso manual, no detección | (vendedor) [V, folleto Crosby BlokCam EN 04-26] |
| **Versatile CraneView** | Celda de carga + cámara bajo el gancho; peso, ciclos, qué se iza | No es su foco | (vendedor) [V, ya en research 02 §3.1] |
| **Anand Systems** (India) | Dos cámaras en un puente grúa (EOT) de una acería; IA identifica personas y sigue el gancho; **dos zonas circulares que se mueven con la carga**; baliza, bocina y relé que frena la grúa en menos de 1 s | Sí, afinada con imágenes del sitio; sin cifras de exactitud ni de falsas alarmas | (vendedor) [V, Construction World, 12-nov-2026]; puente grúa industrial, no grúa torre |
| **GRIFFY «SCAI Watcher»** (Japón) | Cámara en la grúa + IA que avisa con sonido cuando se acerca un trabajador | Sí, según el resumen del buscador | (vendedor) [I, página no leída: 429] |
| **AMCS / SMIE** (anticolisión y zonificación) | Prohíbe zonas a la pluma y al carro | No ve personas | (vendedor) [ya en `grua-torre-regulacion-operacion` §8] |
| **ObraLink** (Chile) | Robot de captura en la grúa torre para **avance** contra BIM | No es su foco declarado | (vendedor) [V, research 04] |

Lectura: el patrón comercial que existe (Anand) es el mismo de la demo: **seguir el gancho + círculo que se mueve con la carga + persona dentro**. Lo que ningún vendedor publica es la tasa de falsas alarmas.

### 5. Práctica chilena (resumen con puntero, sin repetir)
- Zona de exclusión demarcada bajo la carga y en el radio de giro, vientos (cuerdas guía) para dirigir sin tocar, un solo señalero, plan de izaje para izajes críticos [V, Colbún Estándar Cero Fatalidad n.º 6; detalle en `prevencion-riesgos-obra` §D].
- La carga no pasa sobre personal; el gruero no abandona los controles con carga suspendida [V, ACHS Manual de Equipos de Levante; detalle en `grua-torre-regulacion-operacion` §5].
- Plano de emplazamiento con **radios de giro** en el permiso (OGUC 5.1.3): ese plano es la fuente natural del círculo de la regla geométrica [V, ídem §1].
- Persona bajo carga durante el traslado puede ser **riesgo grave e inminente** (DS 44 art. 18: informar, suspender si no se controla) [V, `lit-safety-vision` §Cómo lo usa Alertín].
- No se encontró una cifra chilena de margen de la zona de caída según la altura [I, búsqueda 27-nov-2026]. En China, GB/T 3608-2008 da radios de caída posible por altura de trabajo; dos fuentes secundarias no calzan en los valores (2/3/4/5 m contra 3/4/5/6 m) y la norma fue reemplazada por GB 3608-2025 desde el 1-may-2026 [I, codeofchina.com y material de Shanghái vía buscador]: **no usar como cifra**.

## Cómo lo usa Alertín en obra (y en la demo del hack)

### La regla geométrica de la demo
Sobre la maqueta, con una cámara cenital fija (la «cámara de grúa» del research 09 sobre trípode) o en el carro de la mini-grúa:

1. **Plano del piso conocido.** Cuatro marcadores ArUco en las esquinas de la losa de la maqueta → homografía píxel → coordenadas de planta (cm). Se calibra una vez [I, método estándar de visión].
2. **Grúa conocida.** Posición del mástil y largo de la pluma = el plano de radios de giro de la OGUC 5.1.3 a escala. Círculo de giro = centro en el mástil, radio = pluma.
3. **Carga conocida.** Un marcador (ArUco o color saturado) en el gancho o en la carga. Su proyección en el piso = punto bajo el marcador (si la cámara está en el carro, la carga está cerca del centro de la imagen). Huella = rectángulo de la carga + margen m.
4. **Figura.** Blob de color o ArUco en la base de cada figura (no su cara ni su forma). En la demo esto **reemplaza** al detector de personas y se dice en voz alta.
5. **Estados:** verde (fuera del círculo o grúa quieta) · amarillo (figura dentro del círculo de giro con la grúa moviendo carga) · rojo (figura dentro de la huella + margen durante el **traslado**) · gris «recepción» (gancho bajo y carga casi detenida: el estrobador puede estar, se registra sin alarma).
6. **Persistencia e histéresis:** rojo solo si se sostiene N cuadros (p. ej. 1 s) y vuelve a verde con un margen mayor que el de entrada, para no parpadear [I, práctica de diseño de alarmas; ver fatiga en `lit-safety-vision` punto 9].
7. **Salida:** alerta a la radio/voz de Alertín y registro «izaje 10:05, figura en zona bajo carga 6 s», sin identidad.

### Por qué esa regla es más robusta que un detector en 3 días
| Criterio | Regla geométrica con marcadores | Detector de personas entrenado |
|---|---|---|
| Qué resuelve | Exactamente el peligro, que es **relacional**: geometría persona-carga + duración [V, SynthSite, arXiv 2607.16351] | Solo «hay una persona»; la relación igual hay que programarla |
| Datos | Ninguno; se calibra con 4 marcadores | Cientos de imágenes etiquetadas; figuras de 3-5 cm vistas desde arriba son ajenas a COCO [I] |
| Exactitud esperable | Determinista con marcadores visibles (falla por oclusión del marcador o por luz) [I] | Personas desde arriba: AP o mAP@0,5 de 0,63-0,67 en dos estudios reales [V, refs. 3 y 5] |
| La carga | Marcada: se sabe dónde está | La parte más difícil de la literatura (forma desconocida, sombras) [V, refs. 1 y 7] |
| Ajuste en vivo | Un número (margen, N cuadros) se cambia frente al jurado | Reentrenar o mover umbrales con efectos opacos |
| Explicable y auditable | «Entró al círculo de 30 cm durante 1,2 s» | «Confianza 0,41» |
| Privacidad | No ve caras ni identifica: condición por zona, como pide la ficha de videovigilancia | Mira personas; más fricción con la DT y la Ley 21.719 |
| Riesgo de demo | Bajo: se prueba igual el sábado y el domingo | Alto: un cambio de luz baja la detección en el escenario |

**Lo que hay que decir con honestidad al jurado:** en una obra real la parte frágil es justamente ver a la persona desde 40 m con sombra y oclusión; la demo muestra la **lógica de decisión** (dónde está la carga, dónde está la zona, cuándo se alerta y cuándo no) y deja el detector de personas como pieza intercambiable, igual que el patrón comercial de Anand. No decir «previene accidentes» ni «detecta personas» (`conocimiento/PLAN.md`, «No se dice afuera»).

### Preguntas que Alertín podrá responder
- «¿Qué es la zona de caída y por qué es más grande que la sombra de la carga?»
- «¿Puede el estrobador estar bajo la carga?» → enganche y recepción sí, traslado no; regla extranjera de referencia OSHA 1926.1425, práctica chilena en `prevencion-riesgos-obra`.
- «¿Qué tan bien detecta personas una cámara en la grúa?» → cifras de esta ficha, con su origen.
- «¿Reemplaza al señalero?» → No.

### Alertas
- «Izaje en traslado: figura en zona bajo carga durante 6 s» (rojo, inmediato).
- «Grúa girando con carga y 2 figuras en el radio de giro» (amarillo).
- «Izaje sobre zona sin acordonar según el plan del día» (resumen diario, cruce con el plano de faena).

## Errores comunes y trampas
- **Confundir radio de giro con zona de caída.** El círculo de giro es el alcance de la pluma; la zona de caída es la huella de la carga más un margen que crece con la altura y la velocidad. La demo usa los dos, con colores distintos.
- **Leer «94 % de precisión» como producto listo.** Pazari 2023 mide la decisión dentro/fuera en su propio set, a 8 FPS, en un congreso en línea [V]; ningún estudio mide accidentes evitados.
- **Copiar el «reduce la necesidad de señaleros» de Chen 2025.** En Chile el señalero es parte del estándar de mandantes y de la práctica de izaje; Alertín no lo reemplaza.
- **Alertar en el enganche.** Genera alarmas en cada ciclo y el sistema se apaga; modelar la fase de recepción.
- **Homografía del piso aplicada a la carga en altura.** La carga a 30 m proyectada como si estuviera en el piso se corre; usar la posición del gancho (carro) o la altura.
- **BlokAlert no es detección automática.** La activa el rigger [V, folleto].
- **Cifras chinas de radio de caída por altura.** No verificadas y la norma cambió en 2026.
- **Usar la cámara para identificar o sancionar.** Condiciones por zona, nunca personas (`videovigilancia-laboral-dt-ley21719`).

## Fuentes (consulta 27-nov-2026)
1. Crossref API `https://api.crossref.org/works?query.bibliographic=...` y `/works/<DOI>`: metadatos de todas las referencias de §2.
2. OpenAlex `https://api.openalex.org/works/doi:<DOI>`: resúmenes de refs. 1, 5, 6, 7, 8, 9, 11, de Shapira 2008, Shapira 2014 y Yang 2019.
3. Semantic Scholar Graph API: resumen de Kim et al. 2019; Chian 2022 y Fang 2016 sin resumen (retenido por el editor).
4. arXiv: `https://export.arxiv.org/api/query?id_list=2506.18938,2508.00862,2607.16351`; `https://arxiv.org/abs/2506.20475`; tablas de `https://arxiv.org/html/2506.18938v1`.
5. eCFR, 29 CFR 1926.1401 (definición de «fall zone») y 1926.1425 «Keeping clear of the load»: `https://www.ecfr.gov/api/versioner/v1/full/2026-11-01/title-29.xml?part=1926&section=1926.1425`.
6. Crosby BlokCam / BlokAlert, folleto EN 04-26 (vendedor): `https://kitocrosby.com/wp-content/uploads/2026/04/Crosby-BlokCam_EN_04-26.pdf`.
7. Construction World, «Anand Systems Unveils AI Safety System for EOT Cranes», 12-nov-2026 (vendedor vía prensa): `https://www.constructionworld.in/heavy-construction-equipment/anand-systems-unveils-ai-safety-system-for-eot-cranes/100296`.
8. GRIFFY SCAI Watcher (no leída, 429): `https://pr.www.ipros.com/en/gembaroid/product/detail/2001534215`.
9. GB/T 3608-2008 reemplazada por GB 3608-2025: `https://codeofchina.com/standard/GBT3608-2008.html` (vía buscador, no leída).
10. Fichas internas: `oficio/grua-torre-regulacion-operacion.md`, `oficio/prevencion-riesgos-obra.md`, `ciencia/lit-safety-vision.md`, `normativa/videovigilancia-laboral-dt-ley21719.md`; `conocimiento/research/02`, `04`, `09`; `conocimiento/PLAN.md`.
- Bloqueados: MDPI y sciforum (403) para el texto completo de Pazari 2023; OUCI y Peeref (403/302) para el resumen de Chian 2022.

## Temas nuevos que abrió esta ficha (para el backlog)
- `calibracion-homografia-aruco-maqueta` (ciencia): calibración de cámara cenital con ArUco, error esperable en cm, efecto de la luz; protocolo de ensayo de la demo.
- `fases-maniobra-izaje-enganche-traslado-recepcion` (oficio): cómo se ve cada fase en datos (altura del gancho, velocidad), quién puede estar en la zona en cada una.
- `zona-caida-margen-altura` (ciencia): margen de la zona de caída según altura, velocidad y tipo de carga (planeo de placas); fuentes de ingeniería y normas extranjeras verificadas.
