# Visión por computador para conteo e inventario de materiales de construcción (fierro, tubos, sacos, pallets, ladrillos, acopios)
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (24 referencias con DOI, arXiv o repositorio verificados en Crossref, arXiv, Semantic Scholar, GitHub o figshare el 27-nov-2026; cifras solo donde el resumen era legible; tres papers de ASCE sin resumen accesible quedan sin cifra) · Autor: Investigación asistida por IA · Sirve a: Alertín (respuestas sobre conteo y alertas de bodega), demo de bodega del Hack CChC (`hack-prep/DEMO-BODEGA.md`), desarrollo de IA

Convención: [V] = leído el 27-nov-2026 en el resumen, metadatos oficiales, README o registro del repositorio. [I] = inferido, de fuente secundaria o de práctica: confirmar antes de usarlo hacia afuera. Cifras de proveedores marcadas «(vendedor)». Para no duplicar: la **gestión de bodega** (recepción, guía de despacho, vales, mermas, acopio) está en `fichas/oficio/bodega-y-materiales.md`; las licencias de datasets de obra en general, en `research/05-datasets-vision-licencias.md`; Ultralytics AGPL y la cascada detector/VLM, en `research/02-vision-sensores-maquinas.md`. Esta ficha cubre **cómo se cuenta con cámara** y qué dice la ciencia.

## En una frase
Contar material con cámara funciona muy bien cuando el problema está acotado (una vista frontal de las **secciones** de un paquete de fierro o de tubos, fondo y luz controlados): los papers reportan AP sobre 90 % y F1 sobre 0,99 en sus propios datos; lo que no está resuelto es contar **lo que no se ve** (sacos tapados en un pallet, barras ocultas) y medir **volumen** sin un sensor de profundidad, y los modelos de visión y lenguaje (VLM) siguen fallando justo cuando los objetos están juntos.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El fierro por sección es el caso más estudiado y el más maduro.** Li, Lu & Chen (2021) cuentan barras en fotos de la cara de corte con un YOLOv3 mejorado: **AP 99,7 % a IoU 0,5** sobre un set de **74.824 secciones** de obras reales [V, doi 10.1016/j.autcon.2021.103602]. MaskID (Mask R-CNN + reglas de limpieza) da **F1 > 0,99** en todos sus sets, incluido uno de competencia abierta [V, doi 10.1371/journal.pone.0271051]. Ojo: son cifras en el set del autor, con la cara de corte de frente.
2. **Contar no es lo mismo que detectar.** Chen et al. (2024) reportan las dos cosas para fierro, tubos redondos, tubos cuadrados y vigas I: AP máxima **91,41 %** y **error absoluto medio (MAE) de 4,07 piezas** por foto en tubos cuadrados; pusieron el modelo en una app y un mini-programa de WeChat con **más de 28.000 usuarios registrados** [V, doi 10.3390/buildings14061661]. Un AP alto puede convivir con varias piezas de error por foto en paquetes densos.
3. **Con homografía, la cámara también mide.** Shin, Heo, Han & Kim (2021) cuentan y estiman el **diámetro** de barras en paquetes combinando segmentación (YOLACT) con homografía: 622 imágenes, **186.522 secciones** y 409 etiquetas de paquete («poly tags») anotadas; reportan Box y Mask «sobre 30 mAP» [V, doi 10.3390/buildings11100463]. Es el mismo truco geométrico que usa la demo con ArUco.
4. **Tubos: el diámetro sale bien, el espesor no tanto.** Shin & Kim (2022) segmentan círculo interior y exterior de tubos apilados: error **< 7,8 % en diámetro exterior** y **15 % en espesor** en 50 imágenes de prueba [V, doi 10.3390/s22124517].
5. **Fierro instalado, desde un dron.** Wang, Eum, Park & Kim publicaron un dataset de enfierradura de pilares visto desde arriba (DJI Phantom 4 Pro, 1-2 m sobre cada pilar, 5 obras en Corea): 874 imágenes crudas, partición 524/175/175; Faster R-CNN con AP50 promedio ~90,5 % entre aumentos [V, doi 10.1016/j.dib.2024.110720 vía PMC11295459]. El dataset está en figshare con **CC BY 4.0** [V, doi 10.6084/m9.figshare.23633703.v4]. El paper con el modelo (JCEM 2023) no tiene resumen accesible [V metadatos, doi 10.1061/JCEMD4.COENG-13686].
6. **Pallets y logística: hay datasets abiertos de verdad.** LOCO (TU Múnich): 39.101 imágenes, 5.593 anotadas, **151.428 instancias** de pallets, cajas de carga pequeñas, jaulas, grúas horquilla y transpaletas, con captura pensada para proteger la privacidad de los trabajadores [V, doi 10.1109/ICMLA51294.2020.00102]; el repositorio declara **CC0 1.0**, uso comercial permitido [V, github.com/tum-fml/loco]. En detección de pallets con una cámara RGB, Faster R-CNN y SSD rindieron mejor que YOLOv4 [V, doi 10.1109/ICCP51029.2020.9266168].
7. **Lo tapado se infiere, no se ve.** En bodegas comerciales, los drones cuentan cajas por pallet «inferidas» y las comparan con el WMS; Gather AI declara 99,9 % de exactitud WMS-estante (vendedor) [I, gather.ai, búsqueda 27-nov]. Ningún paper revisado cuenta sacos de cemento ocultos en un pallet: la cifra es siempre caras visibles × capas, una suposición.
8. **Volumen de acopios (áridos, tierra) = fotogrametría o LiDAR, no conteo.** Dron vs GNSS en acopios mineros: diferencias de 0,03-0,08 % en 4 acopios [V, Mantey & Aduah 2021, doi 10.4314/gm.v21i1.1]; la normativa minera citada exige ±3 % del total [V, Raeva et al. 2016, doi 10.5194/isprs-archives-XLI-B1-999-2016]. El LiDAR del iPhone 12 Pro da **±1 cm** en objetos sobre 10 cm y ±10 cm en un acantilado de 130 m [V, doi 10.1038/s41598-021-01763-9].
9. **Los VLM no son contadores confiables.** En BlindTest, cuatro VLM de punta promediaron **58,07 %** en tareas visuales simples (incluye contar círculos); el mejor, Claude 3.5 Sonnet, 77,84 %; aciertan casi 100 % **cuando las formas están separadas** y fallan cuando se tocan o se superponen [V, arXiv 2407.06581]. CLIP no codifica bien el conteo y hubo que entrenarlo aparte (CountBench) [V, arXiv 2302.12066].
10. **La licencia del detector decide si se puede vender.** RF-DETR: el paquete `rfdetr`, los detectores Nano, Small, Medium y Large y **todas** las tallas de segmentación son **Apache 2.0**; Atto, Femto, Pico, XL y 2XL vienen en `rfdetr[plus]` bajo la Platform Model License 1.0 (auto-hospedaje comercial = add-on Enterprise) [V, README github.com/roboflow/rf-detr, 27-nov]. Ultralytics YOLO es AGPL-3.0: **no se recomienda** para Alertín (ver research 02).

## Detalle técnico (cifras, métodos y datasets, con [V] o [I])

### A. Las cuatro familias de métodos
| Familia | Cómo cuenta | Cuándo sirve | Cuándo se rompe | Referencias |
|---|---|---|---|---|
| **Visión clásica** (umbral de color o gris, morfología, contornos, transformada de distancia + watershed, transformada de Hough para círculos) | Un contorno = una pieza; piezas pegadas se separan por distancia al borde | Luz, fondo y colores controlados; piezas sin superponerse | Luz que cambia, reflejos, sombras, fondos con el mismo tono | Primeros conteos de fierro por imagen: Ying et al. 2010, doi 10.1109/ICECE.2010.405 [V metadatos]; Zhang et al. 2008, doi 10.1109/CISP.2008.664 [V metadatos]; watershed: tutorial OpenCV («coins are touching each other») [V] |
| **Detección + conteo** (una caja por objeto, se cuentan las cajas) | Detector entrenado (Faster R-CNN, SSD, YOLO, DETR) | Objetos de tamaño medio, poca superposición: secciones de barra, tubos, pallets | Objetos muy densos y chicos: el NMS fusiona vecinos | Li et al. 2021; Chen et al. 2024; Li & Chen 2022 (tubos, JCEM 148:04021178, sin cifras leídas) [V metadatos] |
| **Segmentación de instancias** | Una máscara por objeto; permite medir área y diámetro | Paquetes con piezas en contacto; cuando además se quiere tamaño | Costo de anotar máscaras | MaskID 2023; Shin et al. 2021 (YOLACT); Shin & Kim 2022 |
| **Mapas de densidad** (regresión: la suma del mapa = el conteo) | La red predice una «densidad»; no hay cajas | Multitudes, cientos o miles de objetos chicos y tapados | No dice dónde está cada pieza; no sirve para «falta el saco de B1» | Lempitsky & Zisserman, NeurIPS 2010 [V título, papers.nips.cc]; MCNN, Zhang et al. CVPR 2016, doi 10.1109/CVPR.2016.70 [V]; CSRNet, arXiv 1802.10062 (MAE 47,3 % menor en ShanghaiTech B) [V] |
| **Conteo con pocos ejemplos o por texto** (clase no vista) | Se marcan 2-3 ejemplos o se escribe «sacos azules» | Prototipo rápido sin entrenar | Menos exacto que un detector entrenado; pesado para tiempo real | FamNet / FSC-147 (147 categorías, > 6.000 imágenes), arXiv 2104.08391, código MIT [V]; CountGD (GroundingDINO + ejemplos), arXiv 2407.04619, código MIT [V]; CountGD++ (permite decir qué **no** contar), arXiv 2512.23351 [V] |

### B. Fierro, tubos y perfiles
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 1 | Li, Lu & Chen (2021), *Automation in Construction* 124:103602, 10.1016/j.autcon.2021.103602 | YOLOv3 + pirámide extra + pérdida CIoU y focal; fotos de la cara de corte | AP **99,7 %** @IoU 0,5; 74.824 secciones | [V resumen S2] |
| 2 | Li, Cheng, Chen, Xue et al. (2023), *PLOS ONE* 18:e0271051, 10.1371/journal.pone.0271051 | Mask R-CNN mejorada (partir y reescalar la imagen) + limpieza por razón de aspecto, superposición, distribución y ruido | F1 **> 0,99** en todos los sets; luz difícil: amanecer, noche, luz fuerte | [V resumen Crossref] |
| 3 | Shin, Heo, Han & Kim (2021), *Buildings* 11(10):463, 10.3390/buildings11100463 | YOLACT + homografía: conteo y diámetro de barras en paquetes; detecta la etiqueta del paquete | 622 imgs, 186.522 secciones; Box y Mask > 30 mAP | [V resumen S2] |
| 4 | Chen, Huang, Chen, Li & Chen (2024), *Buildings* 14(6):1661, 10.3390/buildings14061661 | YOLOv4 mejorado para fierro, tubo redondo, tubo cuadrado y viga I; app móvil + WeChat | AP máx. **91,41 %**, MAE **4,07** (tubos cuadrados); > 28.000 usuarios | [V resumen Crossref] |
| 5 | Shin & Kim (2022), *Sensors* 22(12):4517, 10.3390/s22124517 | Segmentación de círculos interior y exterior de tubos apilados | Error diámetro ext. < 7,8 %; espesor 15 %; 50 imgs | [V resumen Crossref] |
| 6 | Li & Chen (2022), *J. Constr. Eng. Manage.* 148:04021178, 10.1061/(ASCE)CO.1943-7862.0002217 | YOLOv3 adaptado para tubos densos; publican dataset | Mejor que YOLOv3 base en AP, MAE y RMSE; cifras no leídas | [V metadatos; resultado I, snippet] |
| 7 | Wang, Kim, Hae, Cao & Kim (2023), *JCEM* 149:04023111, 10.1061/JCEMD4.COENG-13686 | Conteo de fierro de pilares desde dron | Sin resumen accesible | [V metadatos] |
| 8 | Wang, Eum, Park & Kim (2024), *Data in Brief* 55:110720, 10.1016/j.dib.2024.110720 | Dataset de dron, VOC XML | 874 imgs crudas (el texto dice 728 en otra sección: inconsistencia del paper); AP50 Faster R-CNN 88,5-92,5 % según aumento | [V PMC11295459] |
| 9 | Zhang & Liu (2026), *AutCon* 192:107256, 10.1016/j.autcon.2026.107256 | Medición de **espaciamiento** de barras en obra con deep learning + geometría | Sin resumen leído | [V metadatos] |

### C. Ladrillos, materiales y pallets
| Ref. | Autores, año, DOI | Qué aportan | Marca |
|---|---|---|---|
| 10 | Hui & Brilakis (2013), Computing in Civil Eng. 818-824, 10.1061/9780784413029.102; Hui, Park & Brilakis (2015), *J. Comput. Civ. Eng.*, 10.1061/(ASCE)CP.1943-5487.0000423 | Conteo automático de ladrillos colocados en fachada desde fotos o video, para medir avance | [V TLDR; cifras no leídas] |
| 11 | Dimitrov & Golparvar-Fard (2014), *AEI* 28(1), 10.1016/j.aei.2013.11.002 | Clasificar el **material** (hormigón, ladrillo, madera, etc.) en fotos de obra; expone los límites de los clasificadores con luz y punto de vista desconocidos | [V TLDR] |
| 12 | Mayershofer, Holm, Molter & Fottner (2020), ICMLA, 10.1109/ICMLA51294.2020.00102 | Dataset LOCO (pallets, transpaletas, grúas horquilla), CC0 | [V resumen + README] |
| 13 | Zaccaria, Monica & Aleotti (2020), ICCP 417-422, 10.1109/ICCP51029.2020.9266168 | Pallet = frente + bolsillos; Faster R-CNN y SSD > YOLOv4 | [V resumen] |

### D. Volumen y profundidad (LiDAR, ToF, fotogrametría)
| Ref. | DOI | Resultado | Para qué sirve en obra | Marca |
|---|---|---|---|---|
| 14 | Luetzenburg, Kroon & Bjørk (2021), *Sci. Rep.*, 10.1038/s41598-021-01763-9 | LiDAR iPhone 12 Pro: ±1 cm en objetos > 10 cm; ±10 cm a escala de 130 m | Cubicar un acopio chico o un pallet con el teléfono [I] | [V] |
| 15 | Raeva, Filipova & Filipov (2016), ISPRS Archives XLI-B1:999-1004, 10.5194/isprs-archives-XLI-B1-999-2016 | Dron vs GNSS en un acopio de cantera; normativa minera citada: ±3 % | Acopio de áridos o tierra en movimiento de tierra | [V] |
| 16 | Mantey & Aduah (2021), *Ghana Mining J.* 21:1-10, 10.4314/gm.v21i1.1 | Diferencias dron vs real 0,03-0,08 % en 4 acopios | idem | [V] |
| 17 | Mullins et al. (2023), ASABE, 10.13031/aim.202301443 | Cámara ToF 3D para volumen a granel en tiempo real | Tolva o pila bajo cámara fija [I] | [V metadatos] |

### E. Modelos de base, licencias y marcadores
| Ref. | Fuente | Dato | Marca |
|---|---|---|---|
| 18 | RF-DETR, Robinson et al., arXiv 2511.09554 | Nano 48,0 AP en COCO; búsqueda de arquitectura para elegir precisión-latencia sin reentrenar | [V] |
| 19 | github.com/roboflow/rf-detr README | Apache 2.0: paquete, N/S/M/L detección, todas las tallas Seg, Keypoint; PML 1.0: Atto, Femto, Pico, XL, 2XL (`rfdetr[plus]`) | [V 27-nov] |
| 20 | SAM 2, Ravi et al., arXiv 2408.00714; github.com/facebookresearch/sam2 | Segmenta y sigue en video; 6× más rápido que SAM; Apache 2.0 | [V] |
| 21 | Rahmanzadehgervi et al., arXiv 2407.06581 | VLM 58,07 % promedio en BlindTest; casi 100 % si se separan las formas | [V] |
| 22 | Paiss et al., arXiv 2302.12066 | CLIP no cuenta; CountBench | [V] |
| 23 | Garrido-Jurado, Muñoz-Salinas, Madrid-Cuevas & Marín-Jiménez (2014), *Pattern Recognition* 47:2280-2292, 10.1016/j.patcog.2014.01.005 | Origen de ArUco: diccionarios que maximizan distancia entre marcadores, robustos a oclusión | [V TLDR] |
| 24 | Tutorial OpenCV `aruco_detection` (fuente en github.com/opencv/opencv, rama 4.x) | ArUco vive en `objdetect` desde OpenCV ≥ 4.7.0; «se recomienda elegir el diccionario más chico que sirva»: más distancia entre marcadores = más robusto | [V] |
| 25 | Tutorial OpenCV de espacios de color | En OpenCV el tono H va de 0 a 179 (S y V 0-255): un rojo queda en los dos extremos | [V] |

Licencias de código verificadas en la API de GitHub (27-nov): OpenCV y opencv_contrib Apache-2.0; FamNet MIT; CountGD MIT; CSRNet-pytorch **sin licencia** (no usar el código tal cual). Las imágenes de FSC-147 no traen licencia declarada en el README [V]: solo evaluación.

### F. Productos comerciales (todo «(vendedor)», ninguno con prueba independiente encontrada)
| Producto | Qué hace | Precio / dato | Marca |
|---|---|---|---|
| CountThings (Dynamic Ventures; apps CountPipes, CountRods) | Cuenta en fotos o video con «plantillas» por tipo de objeto (tubos, troncos, madera, volcanita); corre **en el dispositivo**; plantilla a medida si la pieza difiere | USD 120/mes o 1.200/año por dispositivo; 0,80 por conteo; video USD 600/mes; **sin cifra de exactitud** («accurate results every time») (vendedor) | [V countthings.com, 27-nov] |
| Apps de conteo de fierro (Count Rebar, CountCam, SnapCount, Pipe Counter) | Foto → conteo con marcas editables | Sin cifras de exactitud en las fichas (vendedor) | [I, App Store / Google Play, búsqueda 27-nov] |
| App de Chen et al. 2024 (WeChat) | Fierro, tubos, vigas I | > 28.000 usuarios (declarado en el paper) | [V] |
| Gather AI | Dron autónomo en bodega; cajas por pallet inferidas vs WMS | 99,9 % exactitud WMS-estante (vendedor) | [I, gather.ai vía búsqueda] |
| Corvus Robotics · Dexory | Dron sin balizas · robot terrestre con cámaras para inventario de racks | Sin cifras leídas | [I, mmh.com, búsqueda] |

No se encontró un producto en Chile que cuente material de construcción en bodega de obra con cámara fija [I, búsqueda acotada].

## Cómo lo usa Alertín en obra
**Preguntas que podrá responder:**
- «¿Se puede contar el fierro de un paquete con una foto?» → Sí, por la cara de corte y de frente; la literatura llega a AP 99,7 % en su set (Li 2021), pero hay que validarlo con fotos propias; con barras tapadas o en ángulo, baja.
- «¿Puedo saber cuántos sacos hay en un pallet con una cámara?» → Solo las caras visibles; lo demás es una suposición (caras × capas) que hay que declarar como tal.
- «¿Cómo cubico el acopio de arena?» → Dron con fotogrametría o LiDAR, no conteo; errores de décimas de punto contra GNSS en los estudios mineros revisados.
- «¿Le pregunto a ChatGPT/Claude cuántos fierros hay en la foto?» → No como cifra: los VLM fallan cuando las piezas se tocan (BlindTest).

**Alertas que podrá dar:** diferencia entre conteo y stock esperado (con foto anotada y nivel de confianza); «conteo con confianza baja» cuando hay piezas pegadas, mano en cuadro o luz fuera de rango; «la etiqueta del paquete no calza con el diámetro estimado» (idea de Shin 2021) [I].

### Lecciones para la demo de bodega (piezas impresas de colores en maqueta)
| # | Lección | Base | Qué hacer en la demo |
|---|---|---|---|
| 1 | El caso de la demo (pocas piezas, separadas, colores elegidos, luz propia) es exactamente donde la visión clásica rinde; mapas de densidad y conteo con pocos ejemplos son para cientos de objetos tapados | Tabla A | **Camino crítico = HSV + contornos + ArUco**, como dice `DEMO-BODEGA.md`. No meter redes en el camino crítico |
| 2 | Piezas que se tocan: transformada de distancia + watershed es el método canónico | Tutorial OpenCV [V] | Usarlo solo en el rango 1,6-2,6 × A1 de la regla de conteo; si no separa, «revisar», nunca un número inventado |
| 3 | La homografía convierte la cámara en instrumento de medida (tamaño en mm) | Shin 2021 [V]; OpenCV ArUco [V] | Medir `A1` y las áreas en la vista enderezada (mm²), no en píxeles: el conteo sobrevive a que alguien mueva el trípode |
| 4 | Diccionario ArUco más chico que sirva = más robusto | OpenCV [V] | `DICT_4X4_50` está bien; no subir a 6×6/250 «por si acaso» |
| 5 | El rojo está partido en dos rangos de tono en OpenCV | OpenCV [V] | Confirma la decisión de no usar rojo |
| 6 | AP no es error de conteo | Chen 2024 (AP 91,41 % con MAE 4,07) [V] | Medir la demo con **exactitud de conteo exacto por zona** y **MAE** en ≥ 100 ensayos (meter y sacar piezas), y anotarlo; no hablar de «mAP» en el pitch |
| 7 | RF-DETR como apoyo, no como reemplazo | Licencia [V] | Si se entrena: `pip install rfdetr` (Apache), talla Nano/Small o Seg-Nano; **nunca** `rfdetr[plus]` ni Ultralytics. Uso: segunda opinión en la vista de Bicho (640×480), donde el color se lava [I] |
| 8 | El VLM falla al contar objetos juntos y acierta cuando están separados | BlindTest [V] | El VLM solo **narra** la foto anotada ya contada por OpenCV («veo 4 sacos azules en B1»); el número sale del pipeline, jamás del VLM. Si se le pide verificar, que compare contra el número, con peso bajo |
| 9 | Lo oculto se infiere | Gather AI (vendedor); sin paper | En el pitch: «en una bodega real, la cámara cuenta lo que ve; lo de atrás se cruza con el ingreso y el consumo esperado». Coincide con la validación cruzada de §3.4 |
| 10 | El número del paper no viaja | research 02 §1.2; Dimitrov 2014 [V] | No citar «99,7 %» como promesa de Alertín; si se cita, con autor, set y «en su propio set» (y la cifra no es del equipo, no va como métrica propia) |

## Errores comunes y trampas
- **Confundir AP/mAP con exactitud de conteo.** Un detector con 90 % de AP puede errar por varias piezas por foto en un paquete denso (MAE 4,07 en Chen 2024).
- **Creer que una foto de costado cuenta un paquete de fierro.** Todos los métodos de fierro revisados usan la cara de corte o la vista cenital de pilares; de costado, las barras se tapan.
- **Usar un VLM como contador.** Falla cuando los objetos se tocan; además no es determinista entre corridas [I].
- **Licencia del fork.** Hay decenas de copias de datasets de fierro en Roboflow Universe con licencias distintas: vale la del autor original (research 05). El dataset de dron coreano sí es CC BY 4.0 en figshare [V]; el de la competencia que usa MaskID no se verificó [sin verificar].
- **`rfdetr[plus]` parece Apache y no lo es** (PML 1.0 para Atto/Femto/Pico/XL/2XL).
- **Código sin licencia** (CSRNet-pytorch): todos los derechos reservados.
- **Volumen con una sola cámara RGB** sin escala ni profundidad: no sirve; hace falta ArUco/regla de escala, varias vistas o un sensor de profundidad.
- **Contar sacos en pallet como si se vieran todos.** Declarar siempre «visible» vs «inferido».

## Fuentes (URL, fecha de consulta: 27-nov-2026)
1. https://doi.org/10.1016/j.autcon.2021.103602 (resumen vía api.semanticscholar.org)
2. https://doi.org/10.1371/journal.pone.0271051 (resumen vía api.crossref.org)
3. https://doi.org/10.3390/buildings11100463 (resumen vía api.semanticscholar.org)
4. https://doi.org/10.3390/buildings14061661 (resumen vía api.crossref.org)
5. https://doi.org/10.3390/s22124517 (resumen vía api.crossref.org)
6. https://doi.org/10.1061/(ASCE)CO.1943-7862.0002217 (metadatos Crossref; resultado relativo por snippet de ascelibrary.com)
7. https://doi.org/10.1061/JCEMD4.COENG-13686 (metadatos Crossref)
8. https://doi.org/10.1016/j.dib.2024.110720 · https://pmc.ncbi.nlm.nih.gov/articles/PMC11295459 · https://api.figshare.com/v2/articles/23633703
9. https://doi.org/10.1016/j.autcon.2026.107256 (metadatos)
10. https://doi.org/10.1061/9780784413029.102 · https://doi.org/10.1061/(ASCE)CP.1943-5487.0000423
11. https://doi.org/10.1016/j.aei.2013.11.002
12. https://doi.org/10.1109/ICMLA51294.2020.00102 · https://github.com/tum-fml/loco
13. https://doi.org/10.1109/ICCP51029.2020.9266168
14. https://doi.org/10.1038/s41598-021-01763-9
15. https://doi.org/10.5194/isprs-archives-XLI-B1-999-2016
16. https://doi.org/10.4314/gm.v21i1.1
17. https://doi.org/10.13031/aim.202301443 (metadatos)
18. https://arxiv.org/abs/2511.09554 · https://github.com/roboflow/rf-detr
19. https://arxiv.org/abs/2408.00714 · https://github.com/facebookresearch/sam2
20. https://arxiv.org/abs/2407.06581 · https://arxiv.org/abs/2302.12066
21. https://arxiv.org/abs/2104.08391 · https://arxiv.org/abs/1802.10062 · https://arxiv.org/abs/2407.04619 · https://arxiv.org/abs/2512.23351
22. https://papers.nips.cc/paper_files/paper/2010/hash/fe73f687e5bc5280214e0486b273a5f9-Abstract.html (Lempitsky & Zisserman 2010) · https://doi.org/10.1109/CVPR.2016.70
23. https://doi.org/10.1016/j.patcog.2014.01.005 · https://github.com/opencv/opencv/blob/4.x/doc/tutorials/objdetect/aruco_detection/aruco_detection.markdown · py_colorspaces y py_watershed (misma rama)
24. https://doi.org/10.1109/ICECE.2010.405 · https://doi.org/10.1109/CISP.2008.664 (metadatos)
25. https://countthings.com (vendedor) · https://gather.ai/platform/vision/drone (vendedor, vía búsqueda) · https://www.mmh.com/article/eyeing_vision_for_inventory_improvements

## Temas nuevos que abrió esta ficha (para el backlog)
- `volumen-acopios-dron-lidar` (P2): cubicación de áridos y tierra con dron o LiDAR de teléfono; normativa y precisión exigida en Chile.
- `trazabilidad-fierro-etiquetas` (P2): lectura de la etiqueta del paquete (OCR) + diámetro estimado vs guía de despacho y certificado; cruza con el reglamento de rotulado en trámite (ver `bodega-y-materiales.md`).
- `protocolo-medicion-demo-vision` (P1, hack): cómo medir y reportar la exactitud de la demo (exactitud de conteo exacto, MAE, ensayos con manos y luces) para el jurado y la declaración del 15-dic.
