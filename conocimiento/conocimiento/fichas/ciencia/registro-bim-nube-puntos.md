# Registro (alineación) entre nube de puntos o fotogrametría y modelo BIM: métodos, errores, tolerancias y por qué la demo usa marcadores
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (DOI y metadatos de los 23 papers verificados en Crossref; resúmenes leídos en 8; licencias de software leídas en la fuente; los rangos LOA de USIBD **no** se pudieron leer en el documento oficial, que exige cuenta) · Autor: Investigación asistida por IA · Sirve a: Alertín (preguntas sobre «cómo se compara una nube con el BIM» y sus límites), especialista openBIM y hardware (demo del hack), piloto con constructora

Convención: [V] = leído en la fuente primaria o en sus metadatos oficiales (Crossref, Semantic Scholar, documentación oficial, archivo IFC local) el 27-nov-2026 · [I] = inferido, recordado o de fuente secundaria; confirmar antes de usarlo hacia afuera.
Para no duplicar: el panorama de **monitoreo de avance** (familias de métodos, oclusión, TRL, sensores por uso, papers 1-37) está en `fichas/ciencia/lit-progress-monitoring.md`; el **lenguaje de «gemelo digital»** en `fichas/ciencia/lit-digital-twin-construccion.md`. Esta ficha cubre solo el paso que ambas dan por resuelto: **poner la nube y el modelo en el mismo sistema de coordenadas**, cuánto error trae eso y qué se puede concluir después.

## En una frase
Antes de decir «este muro está construido» o «esta losa está 12 mm fuera», hay que **registrar** la nube (láser, SLAM, iPhone, dron, fotos) contra el BIM con una transformación rígida; se hace en dos pasos, **grueso** (targets, georreferencia, planos o descriptores) y **fino** (ICP), y si el error de registro es del mismo orden que la desviación que se quiere medir, la comparación no sirve: por eso en 3 días un **marcador ArUco amarrado a un GUID** es el camino honesto, y escalar a nubes reales exige control topográfico, un IFC bien georreferenciado y un presupuesto de error declarado.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Registrar = encontrar la rotación y traslación (6 grados de libertad, a veces + escala) que lleva la nube al sistema del modelo.** Sin eso, la comparación elemento por elemento no tiene sentido. En AEC se hace en dos etapas: registro grueso y luego fino [V, Bosché 2012, resumen].
2. **ICP es el estándar para el paso fino, y solo funciona si se parte cerca.** ICP itera «emparejar cada punto con el más cercano → resolver la transformación → repetir» [V, Besl & McKay 1992; Chen & Medioni 1992]. Converge a un mínimo local: necesita una alineación inicial aproximada, que normalmente sale de un registro global [V, documentación Open3D, leída 27-nov]. Go-ICP da óptimo global pero a costo de cómputo alto [V título, Yang et al. 2016].
3. **El paso grueso es donde está el trabajo en obra.** Opciones: (a) **targets o esferas** medidos con estación total (lo que hace la topografía de obra), (b) **georreferencia** del escáner y del modelo, (c) **planos** (losas, muros) emparejados a mano o automáticamente [V, Bosché 2012; Bueno et al. 2018], (d) **descriptores geométricos + RANSAC** (FPFH, TEASER++) o (e) **aprendizaje profundo** (PREDATOR, GeoTransformer) [V títulos]. Bosché (2012) muestra que en AEC el registro totalmente automático es «muy complejo y a menudo mal planteado», y que un sistema semiautomático por planos logra calidad al menos igual que los programas comerciales, más simple y rápido [V resumen].
4. **La obra en curso no se parece al modelo, y eso rompe el registro automático.** Faltan elementos (no se han construido), sobran cosas (moldajes, alzaprimas, andamios, acopios, personas) y la geometría es repetitiva (pisos tipo, grillas de pilares). Un algoritmo puede «calzar» el piso 3 escaneado con el piso 4 del modelo y dar un RMSE bajísimo. Por eso Bueno et al. (2018) entregan una **lista ordenada de transformaciones candidatas** para que el usuario elija la correcta [V TLDR].
5. **Hay que separar tres errores que se suman**: precisión del sensor, error de registro, y desviación real de la obra. Solo la tercera interesa al jefe de obra. Si el registro trae ±2 cm, no se puede afirmar una desviación de 1 cm. Esto es la idea detrás del LOA de USIBD (precisión **medida** vs. **representada**) [I: documento oficial no leído, ver Detalle].
6. **Para avance (está / no está) basta poco; para calidad (planitud, plomo, cota) hace falta mucho.** Detectar presencia de una losa tolera centímetros; controlar planitud con escáner exige registro y sensor de milímetros [V título, Bosché & Guenet 2014; I la regla general].
7. **Sensores: la precisión cae de láser terrestre a SLAM a iPhone a fotos sin control.** El iPhone 12 Pro LiDAR logró ±1 cm absoluto en objetos pequeños (>10 cm) y ±10 cm en un acantilado de 130 m [V, Luetzenburg et al. 2021]: sirve para levantar un recinto, no para controlar tolerancias de un edificio. El SLAM portátil puede reemplazar al láser terrestre en interiores según una comparación de 2023, con ventaja de tiempo [V resumen, Yiğit et al. 2023]; las cifras de error por equipo dependen del modelo y la trayectoria [I].

## Detalle técnico

### A. Métodos de registro
| Método | Cómo funciona | Cuándo sirve en obra | Falla típica | Fuente |
|---|---|---|---|---|
| **ICP punto a punto** | Empareja cada punto con el más cercano y minimiza la suma de distancias al cuadrado; itera | Afinar una alineación ya cercana (centímetros a pocos decímetros, pocos grados) | Mínimo local si parte lejos; se «pega» a moldajes y acopios | [V] Besl & McKay 1992, 10.1109/34.121791 |
| **ICP punto a plano** | Minimiza la distancia a lo largo de la normal de la superficie destino | Edificios: muchas superficies planas; converge más rápido | Pasillos largos y fachadas lisas: deslizamiento a lo largo del plano (degeneración) [I] | [V] Chen & Medioni 1992, 10.1016/0262-8856(92)90066-C; Open3D docs |
| **Variantes de ICP** | Muestreo, rechazo de pares malos, ponderación | Acelerar y robustecer | — | [V título] Rusinkiewicz & Levoy 2001, 10.1109/IM.2001.924423 |
| **Go-ICP** | Búsqueda global (branch-and-bound) del óptimo de ICP | Cuando no hay alineación inicial y la escena es chica | Lento en nubes grandes | [V título] Yang et al. 2016, 10.1109/TPAMI.2015.2513405 |
| **Targets / esferas / dianas** | Puntos de control medidos por topografía; la transformación sale de 3+ correspondencias | Es la práctica de topografía de obra; da trazabilidad al sistema de coordenadas del proyecto | Targets movidos o tapados; mala geometría de los targets | [I] práctica estándar |
| **Georreferencia** | Escáner con GNSS/estación total y modelo con coordenadas del proyecto | Exterior, dron, movimiento de tierra | Interior sin GNSS; IFC sin georreferencia o con origen falso (ver §D) | [I] |
| **Por planos (semiautomático)** | Extrae planos de la nube (RANSAC) y del modelo; el usuario empareja planos | Obra gruesa con losas y muros visibles | Pocos planos no paralelos → indeterminado | [V resumen] Bosché 2012, 10.1016/j.aei.2011.08.009 |
| **4-Plane Congruent Sets (4-PlCS)** | Versión con planos del algoritmo 4PCS; devuelve un ranking de transformaciones | Registro grueso automático de nube as-is con BIM | Simetría y repetición: por eso el ranking | [V TLDR] Bueno et al. 2018, 10.1016/j.autcon.2018.01.014 |
| **Totalmente automático a CAD 4D** | Registro automático de datos 3D al modelo para avance | Avance | Cifras no leídas | [V metadatos + TLDR] Kim, Son & Kim 2013, 10.1016/j.autcon.2013.01.005 |
| **Descriptores + RANSAC** | FPFH (histograma de normales locales) + consenso aleatorio para hipótesis robustas | Registro global sin targets | Ruido y baja superposición | [V título] Rusu et al. 2009, 10.1109/ROBOT.2009.5152473; Fischler & Bolles 1981, 10.1145/358669.358692 |
| **Fast Global Registration** | Optimización robusta sobre correspondencias de descriptores, sin RANSAC | Igual que arriba, más rápido | — | [V título] Zhou, Park & Koltun 2016, 10.1007/978-3-319-46475-6_47 |
| **TEASER / TEASER++** | Registro robusto y **certificable** con muchísimos pares erróneos | Cuando la mayoría de las correspondencias son malas (obra en curso) | — | [V título] Yang, Shi & Carlone 2021, 10.1109/TRO.2020.3033695 |
| **Aprendizaje profundo (grueso)** | Redes que predicen correspondencias en zonas de solape: PREDATOR (bajo solape), GeoTransformer | Escaneos con poco solape; investigación | Entrenadas con escenas que no son obra; generalización dudosa [I] | [V títulos] Huang et al. 2021, 10.1109/CVPR46437.2021.00425; Qin et al. 2022, 10.1109/CVPR52688.2022.01086 |
| **Aprendizaje + BIM (2024-2026)** | Registro global BIM-nube con asociación elemento a elemento; registro local con mapas de visibilidad; imágenes de dron a BIM sin GPS con puntos clave semánticos | Avance y calidad, nivel investigación | Cifras no leídas | [V títulos y DOI] Zhang et al. 2024, 10.1016/j.autcon.2024.105796; Wang et al. 2025, 10.1016/j.autcon.2025.106551; Chen & Zhang 2026, 10.1016/j.autcon.2026.106788 |

**Coarse-to-fine en la práctica:** grueso (targets, georreferencia, planos o descriptores) → ICP punto a plano → evaluar. Open3D reporta dos métricas: **fitness** (fracción de puntos con par dentro del umbral, mide solape) e **inlier RMSE** (error medio de los pares, mide ajuste) [V, Open3D docs]. Ojo: un RMSE bajo con fitness bajo indica que alineó una parte chica, posiblemente la equivocada [I].

### B. Errores típicos (orden de magnitud y por qué)
| Error | Causa en obra | Cómo se nota | Mitigación |
|---|---|---|---|
| Registro al piso o eje equivocado | Pisos tipo, grilla repetida | RMSE bajo pero elementos «faltantes» en bloque | Control topográfico, targets con ID, ranking de candidatos [V Bueno 2018; I resto] |
| Deslizamiento en pasillos | ICP punto a plano sin restricción a lo largo del plano | Desplazamiento longitudinal no visible en el RMSE | Incluir quiebres (pilares, vanos) o targets [I] |
| Atracción por temporales | Moldajes, alzaprimas, andamio, acopios | Se ajusta a lo que no está en el modelo | Recortar por zona, filtrar por elementos del modelo visibles [I] |
| Deriva de SLAM | Error acumulado en trayectorias largas | Muros dobles, escaleras que no cierran | Cierre de lazo, puntos de control [I] |
| Escala en fotogrametría | SfM sin control queda a escala arbitraria | Todo «proporcional» pero mal medido | Barras de escala, targets medidos o GNSS [V Schönberger & Frahm 2016 método; I la regla] |
| Modelo ≠ obra por diseño | Modelo de diseño sin cambios de obra | Desviaciones «reales» que son del modelo | Usar modelo de construcción vigente; declarar versión (hash) [I] |

### C. Tolerancias y precisión: LOA de USIBD
- **USIBD Level of Accuracy (LOA) Specification**: versión vigente **3.1** según la página oficial; incluye una sección nueva para especificar tolerancias con desviación estándar y elegir el LOA según la tolerancia requerida; se descarga con cuenta gratuita [V, usibd.org/level-of-accuracy, leído 27-nov].
- Rangos por nivel (**[I], recordados, no leídos en el documento**): LOA10 > 50 mm · LOA20 15-50 mm · LOA30 5-15 mm · LOA40 1-5 mm · LOA50 0-1 mm, expresados a 2σ (≈95 %), y se distingue **precisión medida** (de la nube) de **precisión representada** (del modelo que se hace con ella). Antes de citarlo hacia afuera, descargar el PDF 3.1 y confirmar.
- Regla práctica [I]: el error de registro + sensor debería ser al menos 3 veces menor que la tolerancia que se quiere verificar. Para comparar con tolerancias chilenas de terminación y obra gruesa, ver el glosario «Manual de Tolerancias para Edificaciones» (CDT) y el tema `manual-tolerancias-cdt-edificaciones` del backlog.
- Planitud de losas con láser + BIM: Bosché & Guenet (2014) automatizan el control de planitud (índices F-number y «straightedge») [V título; I método].

### D. Georreferencia del modelo de la demo (verificado en el archivo)
- `design-model.ifc` (Schependomlaan, IFC2X3) **no** tiene `IfcMapConversion` (0 ocurrencias; esa entidad es de IFC4) [V, grep 27-nov].
- `IfcSite` trae RefLatitude (52, 9, 0, 0) y RefLongitude (5, 23, 0, 0), elevación 20.000 mm [V, línea #74]. Esa coordenada cae cerca de Amersfoort, origen del sistema RD holandés, y no en Nijmegen (~51,8° N, 5,9° E) donde está el edificio según el dataset [I]: probablemente un valor por defecto. Conclusión: **el modelo de la demo no está georreferenciado en forma útil**; cualquier registro con una nube real tendría que hacerse por targets o por geometría.

### E. Herramientas abiertas y licencias
| Herramienta | Qué hace aquí | Licencia | Consecuencia para Alertín | Fuente |
|---|---|---|---|---|
| **CloudCompare** | Visualizar, registrar (por puntos, ICP), distancia nube-malla (C2M) | GPL (el README enlaza GPL v3) | Usarla como programa: libre. Mezclar su código con software cerrado que se distribuye: **no** | [V] README del repo, leído 27-nov |
| **Open3D** | ICP punto a punto/plano, RANSAC+FPFH, FGR, `evaluate_registration` | MIT | Se puede integrar en código propio con atribución | [V] LICENSE del repo + docs, 27-nov |
| **COLMAP** | SfM y estéreo multivista (fotos → nube) | «new BSD» (BSD-3); sus dependencias tienen licencias propias que pueden cambiar la licencia resultante | Revisar dependencias antes de distribuir binarios | [V] colmap.github.io/license.html, 27-nov; método: Schönberger & Frahm 2016, 10.1109/CVPR.2016.445 |
| **OpenCV contrib (ArUco)** | Detectar marcadores y estimar pose | Apache-2.0 (repo `opencv_contrib`) | Compatible con uso comercial | [V] API GitHub, 27-nov; ArUco: Garrido-Jurado et al. 2014, 10.1016/j.patcog.2014.01.005 |

### F. Por qué marcadores ArUco en la demo de 3 días, y qué haría falta para escalar
**El camino honesto en 3 días (hack CChC 18-20 dic):**
1. **El registro lo resuelve el marcador.** Cada ArUco trae su ID y su pose; las anclas 0-3 dan pose y escala de la maqueta, y los IDs 10-21 apuntan a un GUID y un paño (`hack-prep/MAPEO-MARCADORES.md` §3) [V archivo local]. No hay correspondencia que adivinar: la ambigüedad de pisos repetidos (ver §B) desaparece porque el ID dice qué elemento es. ArUco fue diseñado para detección confiable bajo oclusión parcial [V título, Garrido-Jurado 2014].
2. **Se mide «está / no está», que es lo que la evidencia sostiene.** La literatura dice que la presencia de elementos grandes de obra gruesa es lo más maduro; % por elemento automático y validado en obra real sigue siendo investigación (`lit-progress-monitoring.md`, Rana & Dang 2026: 0 % TRL 8-9) [V vía esa ficha].
3. **Es medible y falsable en el evento.** El protocolo del equipo de hardware mide error silencioso con intervalo de Wilson (`PROTOCOLO-MEDICION-VISION.md`) [V archivo local]; con una nube habría que medir además error de registro, que no se puede validar sin topografía en 48 h.
4. **No hay sensor ni modelo para hacerlo bien.** Un iPhone da ±1 cm en objetos chicos y ±10 cm en escenas grandes [V Luetzenburg 2021]; la maqueta es a escala, el IFC no está georreferenciado (§D) y no hay modelo de construcción vigente. Cualquier «nube vs BIM» en 3 días sería un ICP sin control, con un número que nadie puede auditar.
5. **Frase para la demo:** «Medimos presencia por paño con marcadores amarrados al GUID IFC; en obra real el marcador se reemplaza por una nube registrada con control topográfico, y eso trae un error de registro que hay que declarar».

**Para escalar a nubes reales (piloto con constructora), en orden:**
1. **Sistema de coordenadas común**: modelo de construcción con coordenadas de proyecto (IFC4 con `IfcMapConversion` o puntos de control del proyecto) y 4-6 **targets permanentes** por piso medidos por topografía [I].
2. **Sensor según la pregunta**: avance de obra gruesa → SLAM portátil o 360° registrado; control de tolerancias → láser terrestre con targets; exterior y tierras → dron con puntos de control [I + tabla D de `lit-progress-monitoring.md`].
3. **Registro coarse-to-fine con control**: targets/planos → ICP punto a plano en Open3D → reporte de fitness, RMSE y residuos en los targets; si los residuos superan el umbral, no se publica el avance [I].
4. **Presupuesto de error declarado** por campaña (sensor + registro) y su LOA equivalente, comparado con la tolerancia de la partida [I].
5. **Decisión por elemento con oclusión explícita**: «visible y presente», «visible y ausente», «no visible» (tres estados, no dos) [I, idea de Golparvar-Fard 2015 vía `lit-progress-monitoring.md`].
6. **El GUID se conserva**: el marcador de hoy y la nube de mañana tienen que apuntar al mismo GlobalId; los modelos 4D exportados desde otro software pueden perder GUID (0 comunes de 1.552 en Schependomlaan, `MAPEO-MARCADORES.md` §3) [V archivo local].
7. **Validación**: muestra de elementos medidos a mano por el topógrafo vs. lo que dice el sistema, con intervalo de confianza, antes de pagar un estado de pago con eso [I].

## Cómo lo usa Alertín en obra
Preguntas que podrá responder:
- «¿Podemos medir el avance con un escáner?» → Sí para obra gruesa visible, con registro por targets y declarando el error; no para terminaciones ocultas.
- «¿Por qué el informe del escáner dice que falta el muro del piso 3?» → Primero revisar el registro: fitness bajo, piso equivocado, o muro tapado (no visible ≠ ausente).
- «¿Sirve el LiDAR del iPhone?» → Para levantar un recinto o una pieza chica; no para controlar tolerancias de un edificio (±10 cm en escena grande, Luetzenburg 2021).
- «¿Qué LOA pido en el contrato de escaneo?» → Depende de la tolerancia de la partida; para avance basta un LOA bajo, para planitud o plomo uno alto. Confirmar rangos en el PDF de USIBD 3.1.
- «¿Puedo usar CloudCompare en el producto?» → Como programa sí; su código dentro de software cerrado no (GPL). Open3D sí (MIT).
Alertas:
- Desviación informada menor que el error de registro declarado → «no concluyente».
- RMSE bajo con fitness bajo → «posible registro a la zona equivocada».
- Modelo sin georreferencia y sin targets → no se compara, se pide control topográfico.
- Elemento «ausente» sin línea de vista registrada → se marca «no visible», nunca «no ejecutado».

## Errores comunes y trampas
- **Leer el RMSE de ICP como precisión de la obra.** Es el ajuste de los pares, no la exactitud absoluta; puede ser bajo y estar mal registrado.
- **Comparar contra el modelo de diseño.** Las desviaciones «reales» pueden ser cambios aprobados en obra que el modelo no tiene.
- **Confiar en la georreferencia del IFC sin mirarla.** El de la demo trae un origen genérico (§D).
- **Mezclar fuentes de GUID.** Modelos 4D reexportados pierden GlobalId; el vínculo con el estado de pago se rompe.
- **Prometer «scan-vs-BIM» en la demo.** Lo que se muestra es presencia por marcador; decirlo así.
- **Citar los rangos LOA sin el documento.** Aquí van [I]; confirmar en USIBD 3.1.
- **Licencias:** CloudCompare GPL no se embebe en producto cerrado; COLMAP BSD pero con dependencias de licencia propia; evitar Ultralytics AGPL (ya en el protocolo del equipo de hardware).

## Verificación adversarial
| Conclusión | Fuente que la tensiona | Resolución |
|---|---|---|
| El registro automático en obra es difícil | Kim, Son & Kim 2013 dicen «totalmente automático» | Lo logran en su caso de prueba; Bosché 2012 y Bueno 2018 muestran que la repetición y lo incompleto vuelven ambiguo el problema, por eso entregan ranking o pasos manuales. Se mantiene: automatizable en casos acotados, no garantizado. |
| El iPhone no sirve para tolerancias | Luetzenburg 2021: ±1 cm | Ese ±1 cm es en objetos de >10 cm; en escena de 130 m cae a ±10 cm. Se mantiene para edificios. |
| SLAM puede reemplazar al TLS | Yiğit et al. 2023 | Lo dicen para mapeo interior en sus 4 áreas; no para control de tolerancias. Se matiza. |
| Rangos LOA | Sin documento leído | Quedan [I]; acción: descargar USIBD 3.1. |

## Fuentes (consultadas 27-nov-2026)
1. Besl, P. & McKay, N. (1992). A method for registration of 3-D shapes. *IEEE TPAMI* 14(2):239-256. 10.1109/34.121791 [V Crossref]
2. Chen, Y. & Medioni, G. (1992). Object modelling by registration of multiple range images. *Image and Vision Computing* 10(3):145-155. 10.1016/0262-8856(92)90066-C [V Crossref]
3. Rusinkiewicz, S. & Levoy, M. (2001). Efficient variants of the ICP algorithm. 3DIM, pp. 145-152. 10.1109/IM.2001.924423 [V Crossref]
4. Yang, J., Li, H., Campbell, D. & Jia, Y. (2016). Go-ICP. *IEEE TPAMI* 38:2241-2254. 10.1109/TPAMI.2015.2513405 [V Crossref]
5. Fischler, M. & Bolles, R. (1981). Random sample consensus. *CACM* 24:381-395. 10.1145/358669.358692 [V Crossref]
6. Rusu, R., Blodow, N. & Beetz, M. (2009). Fast Point Feature Histograms (FPFH) for 3D registration. ICRA, pp. 3212-3217. 10.1109/ROBOT.2009.5152473 [V Crossref]
7. Zhou, Q.-Y., Park, J. & Koltun, V. (2016). Fast Global Registration. ECCV, LNCS pp. 766-782. 10.1007/978-3-319-46475-6_47 [V Crossref]
8. Yang, H., Shi, J. & Carlone, L. (2021). TEASER: Fast and certifiable point cloud registration. *IEEE T-RO* 37:314-333. 10.1109/TRO.2020.3033695 [V Crossref]
9. Huang, S. et al. (2021). PREDATOR: Registration of 3D point clouds with low overlap. CVPR. 10.1109/CVPR46437.2021.00425 [V Crossref]
10. Qin, Z. et al. (2022). Geometric Transformer for fast and robust point cloud registration. CVPR. 10.1109/CVPR52688.2022.01086 [V Crossref]
11. Bosché, F. (2010). Automated recognition of 3D CAD model objects in laser scans and calculation of as-built dimensions. *AEI* 24(1):107-118. 10.1016/j.aei.2009.08.006 [V Crossref]
12. Bosché, F. (2012). Plane-based registration of construction laser scans with 3D/4D building models. *AEI* 26(1):90-102. 10.1016/j.aei.2011.08.009 [V resumen, Semantic Scholar]
13. Turkan, Y., Bosché, F., Haas, C. & Haas, R. (2012). Automated progress tracking using 4D schedule and 3D sensing technologies. *AutCon* 22:414-421. 10.1016/j.autcon.2011.10.003 [V Crossref]
14. Kim, C., Son, H. & Kim, C. (2013). Fully automated registration of 3D data to a 3D CAD model for project progress monitoring. *AutCon* 35:587-594. 10.1016/j.autcon.2013.01.005 [V TLDR]
15. Bosché, F. & Guenet, E. (2014). Automating surface flatness control using terrestrial laser scanning and BIM models. *AutCon* 44:212-226. 10.1016/j.autcon.2014.03.028 [V Crossref]
16. Bueno, M., Bosché, F., González-Jorge, H., Martínez-Sánchez, J. & Arias, P. (2018). 4-Plane congruent sets for automatic registration of as-is 3D point clouds with 3D BIM models. *AutCon* 89:120-134. 10.1016/j.autcon.2018.01.014 [V TLDR]
17. Tang, P., Huber, D., Akinci, B., Lipman, R. & Lytle, A. (2010). Automatic reconstruction of as-built BIM from laser-scanned point clouds: a review. *AutCon* 19(7):829-843. 10.1016/j.autcon.2010.06.007 [V Crossref]
18. Zhang et al. (2024). Global BIM-point cloud registration and association for construction progress monitoring. *AutCon* 105796. 10.1016/j.autcon.2024.105796 [V Crossref]
19. Wang et al. (2025). Aligning as-built and as-designed: local point cloud to BIM registration via hybrid visibility map encoding. *AutCon* 106551. 10.1016/j.autcon.2025.106551 [V Crossref]
20. Chen & Zhang (2026). GPS-free automated registration of UAV-captured façade image sequences to BIM using semantic key points. *AutCon* 106788. 10.1016/j.autcon.2026.106788 [V Crossref]
21. Luetzenburg, G., Kroon, A. & Bjørk, A. (2021). Evaluation of the Apple iPhone 12 Pro LiDAR for an application in geosciences. *Scientific Reports* 11:22221. 10.1038/s41598-021-01763-9 [V resumen]
22. Yiğit, A. Y., Gamze Hamal, S. N., Ulvi, A. & Yakar, M. (2023). Comparative analysis of mobile laser scanning and terrestrial laser scanning for the indoor mapping. *Building Research & Information* 52:402-417. 10.1080/09613218.2023.2227900 [V resumen]
23. Schönberger, J. & Frahm, J.-M. (2016). Structure-from-Motion Revisited. CVPR, pp. 4104-4113. 10.1109/CVPR.2016.445 [V Crossref]
24. Garrido-Jurado, S. et al. (2014). Automatic generation and detection of highly reliable fiducial markers under occlusion. *Pattern Recognition* 47(6):2280-2292. 10.1016/j.patcog.2014.01.005 [V Crossref]
25. USIBD, Level of Accuracy (LOA) Specification v3.1: https://usibd.org/level-of-accuracy/ [V página; contenido del PDF no leído]
26. Open3D, ICP registration y Global registration: https://www.open3d.org/docs/release/tutorial/pipelines/icp_registration.html · .../global_registration.html [V]
27. Licencias: github.com/CloudCompare/CloudCompare (README) · github.com/isl-org/Open3D (LICENSE, MIT) · https://colmap.github.io/license.html · api.github.com/repos/opencv/opencv_contrib (Apache-2.0) [V]
28. Archivos locales: `conocimiento/hack-prep/MAPEO-MARCADORES.md`, `conocimiento/hack-prep/PROTOCOLO-MEDICION-VISION.md`, `conocimiento/hack-prep/ifc/schependomlaan-ifc2x3/design-model.ifc` (#74 IfcSite) [V]

Incertidumbres / no verificado: rangos LOA10-50 y su nivel sigma; cifras de error de Kim 2013, Bueno 2018, Zhang 2024, Wang 2025 y Chen 2026 (resúmenes de Elsevier no disponibles en APIs abiertas); precisión por modelo de SLAM portátil; la búsqueda web se agotó durante esta ficha (presupuesto de la sesión), así que no se buscaron normas ISO/ASTM de escaneo ni guías chilenas de topografía de obra.

## Temas nuevos que abrió esta ficha (para el backlog)
- `usibd-loa-especificacion` — descargar USIBD LOA 3.1 y fijar rangos, sigma, medida vs. representada, cómo pedir LOA en un contrato de escaneo (ciencia/oficio).
- `georreferenciacion-ifc-chile` — IfcMapConversion (IFC4), SIRGAS-Chile/UTM, coordenadas de proyecto vs. topografía de obra, puntos de control (normativa/oficio).
- `control-planitud-losas-escaner` — F-numbers, regla de 3 m, Bosché & Guenet 2014 vs. tolerancias CDT (oficio/ciencia).
- `topografia-de-obra-replanteo` — estación total, PR (puntos de referencia), replanteo y control de ejes en obra chilena (oficio).
