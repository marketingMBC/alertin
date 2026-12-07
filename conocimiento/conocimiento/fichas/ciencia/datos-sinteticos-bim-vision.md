# Datos sintéticos desde BIM/IFC para entrenar visión de obra
Área: ciencia · Fecha: 2026-11-27 · Confianza: media-alta (DOI y arXiv verificados en Crossref y en la API de arXiv; Unity Perception, Baubriaud 2024, Hong 2020 y Nowruzi 2019 leídos en texto completo; Ying 2023, Hong 2021, Barrera-Animas 2023, Núñez-Morales 2024 y Wei & Akinci 2022 solo por metadatos o fragmento del resumen; licencias leídas en GitHub y en la documentación oficial) · Autor: Investigación asistida por IA · Sirve a: Alertín, desarrollo 3D (render), desarrollo de IA (entrenamiento), especialista openBIM (IFC), revisión legal (licencias)

No repite la ficha `lit-progress-monitoring.md` (Braun & Borrmann 2019, Baubriaud 2024, Choi & Cha 2026, iVISION-2DCD), ni `vision-conteo-materiales.md` (visión clásica de la bodega, RF-DETR), ni `research/05-datasets-vision-licencias.md` (datasets reales). Acá van el método sintético, cuánto dato real hace falta, las herramientas y sus licencias, y cómo se aplica a Schependomlaan y a las piezas impresas de la demo.

## En una frase
Renderizar el IFC (o los STL) con variación aleatoria de luz, cámara, fondo y textura entrega miles de imágenes **etiquetadas gratis por GUID**, pero la evidencia es consistente en que **solo sintético rinde menos que real**, y que **sintético + un poco de real (entre 10 % y 20 %, o del orden de 100 imágenes) rinde igual o mejor que todo el real**; el test siempre es con fotos reales.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Para qué sirve.** El cuello de botella de la visión de obra es el dato etiquetado. Un IFC ya trae la geometría y la identidad (GlobalId) de cada losa, muro y pilar; si se renderiza, cada píxel sale con su etiqueta sin que nadie dibuje cajas [V, Hong et al. 2020; Baubriaud et al. 2024].
2. **La técnica base es la aleatorización de dominio.** Se varían luz, pose, texturas, fondo y distractores, incluso de forma poco realista, para que la red aprenda la forma del objeto y no el «look» del render. Tobin et al. (2017) entrenaron un detector solo con simulación y texturas aleatorias y llegaron a 1,5 cm de precisión de localización en el mundo real; Tremblay et al. (2018) mostraron que con ajuste fino en real se supera al modelo entrenado solo con real [V, arXiv 1703.06907 y 1804.06516].
3. **Solo sintético no alcanza; sintético + poco real sí.** Unity Perception (comestibles en góndola, Faster R-CNN): 760 fotos reales dan mAP 0,450; 400.000 sintéticas solas dan 0,381; **400.000 sintéticas + 76 reales dan 0,528**, ya sobre el modelo con todas las reales; con 760 reales, 0,684 [V, Borkman et al. 2021, tabla 3]. En construcción (instalaciones MEP interiores, YOLOv8): sintético puro 30 % de precisión, real (142 imágenes) 77 %, sintético + 10 % real 71 %, **sintético + 20 % real 80 %** [V, Baubriaud et al. 2024, tabla 3].
4. **Mientras más real hay, menos aporta el sintético.** Preentrenar en sintético le gana a preentrenar en COCO cuando hay 45 fotos reales (mAP50 de cajas 53 % contra 42 %), pero la diferencia casi desaparece con 131 (47 % contra 43 %) [V, Baubriaud 2024, tabla 2]. El sintético es un acelerador del arranque, no un reemplazo permanente.
5. **El contexto importa.** Poner los objetos donde realmente aparecerían (aleatorización estructurada) rinde más que tirarlos al azar en el cuadro [V, Prakash et al. 2019, arXiv 1810.10093]. En obra: el moldaje va sobre la losa del piso anterior, no flotando.
6. **Herramientas y licencias, en corto.** Blender (GPL, pero la GPL no alcanza a lo que se crea con él) y BlenderProc (**GPL-3.0, no MIT**) son la ruta abierta; Unity Perception es Apache-2.0 pero **Unity lo discontinuó**; Isaac Sim/Omniverse Replicator es Apache-2.0 en su código pero depende de componentes NVIDIA con licencia propia, solo en GPU NVIDIA y sin derecho a redistribuir [V, ver tabla §B].
7. **Para la demo de bodega del hack no hace falta sintético**: el camino crítico es OpenCV clásico (color + contorno + ArUco), que no se entrena (`DEMO-BODEGA.md`). El sintético desde STL tiene sentido solo si después se entrena el detector RF-DETR, y aun así conviene más fotografiar las 36 piezas reales en la maqueta [I, ver §D].

## Detalle técnico

### A. Evidencia: sintético desde BIM y cuánto real hace falta

| # | Trabajo (DOI / arXiv) | Qué hicieron | Hallazgo útil | Estado |
|---|---|---|---|---|
| 1 | Tobin, Fong, Ray, Schneider, Zaremba & Abbeel (2017), IROS, arXiv 1703.06907 | Aleatorización de dominio con texturas no realistas, solo simulación | Detector real con 1,5 cm de precisión, robusto a distractores y oclusión parcial, sin ninguna imagen real | [V resumen arXiv, leído 27-nov] |
| 2 | Tremblay, Prakash, Acuna et al. (2018), CVPR Workshops, arXiv 1804.06516 | DR para detección de autos en KITTI | Sintético «no artístico» rinde; **con ajuste fino en real supera a solo real** | [V resumen] |
| 3 | Prakash, Boochoon, Brophy et al. (2019), ICRA, arXiv 1810.10093 | DR estructurada (objetos según el contexto de la escena) | Supera a DR uniforme y a datasets sintéticos fotorrealistas; SDR + real > solo real | [V resumen] |
| 4 | Dwibedi, Misra & Hebert (2017), ICCV, arXiv 1708.01642 | «Cortar y pegar» recortes reales de objetos sobre fondos aleatorios | Basta realismo a nivel de parche; combinado con real mejora >21 % relativo | [V resumen] |
| 5 | Nowruzi, Kapoor, Kolhatkar et al. (2019), ICML Workshop, arXiv 1907.07061 | Mezclas sintético-real con 10 %, 5 % y 2,5 % del real | Con mezcla y 10 % del real superaron al modelo con todo el real en «persona»; en «auto» no, aunque mejoró sobre 10 % real solo | [V texto completo §4.3] |
| 6 | Borkman, Crespi, Dhakad et al. (2021), arXiv 2107.04259 (Unity Perception) | 63 productos de supermercado; 400.000 sintéticas; 1.267 reales (760 de entrenamiento) | Tabla 3: real 760 = 0,450 mAP; sintético 400k = 0,381; +76 reales = 0,528; +380 = 0,644; +760 = 0,684 (5 repeticiones, p < 0,001 salvo mAP50 con 76) | [V texto completo] |
| 7 | Denninger et al. (2019) arXiv 1911.01911; BlenderProc2: Denninger, Winkelbauer, Sundermeyer, Boerdijk et al. (2023), *JOSS* 8(82):4901, 10.21105/joss.04901 | Pipeline procedural sobre Blender | Herramienta; exporta COCO y BOP; carga .obj, .ply, .dae y **.stl** | [V Crossref + código `ObjectLoader.py`, 27-nov] |
| 8 | Greff et al. (2022), CVPR, arXiv 2203.03570 (Kubric) | Generador escalable (PyBullet + Blender) | Herramienta Apache-2.0 para escenas multiobjeto y video | [V resumen + GitHub] |
| 9 | Soltani, Zhu & Hammad (2016), *AutCon* 62, 10.1016/j.autcon.2015.10.002 | Imágenes sintéticas de maquinaria de obra para anotación automática | Antecedente temprano en construcción (97 citas en S2) | [V metadatos; resumen no leído] |
| 10 | Hong, Park & Kim (2020), ISARC, 10.22260/ISARC2020/0048 | Vistas 3D de un BIM en Revit (564 imágenes) + **CycleGAN** para darles estilo fotográfico (550 fotos de un pasillo) | Las imágenes BIM crudas difieren de las fotos en el mapa de características; la transferencia de estilo achica la brecha | [V texto completo] |
| 11 | Hong, Park, Kim & Kim (2021), *AutCon* 130:103871, 10.1016/j.autcon.2021.103871 | Versión de revista del anterior | 67 citas en S2 | [V metadatos; resumen no leído] |
| 12 | Wei & Akinci (2022), ASCE Computing in Civil Eng. 2021, 10.1061/9780784483893.115 | BIM + **Unreal Engine** para escenas que cambian (obra) | Muestra la ruta motor de videojuego | [V metadatos] |
| 13 | Ying, Sacks & Degani (2023), *AutCon* 154:105016, 10.1016/j.autcon.2023.105016 | BIM + gráfica por computador para entender escenas de edificios | El resumen reporta generación eficiente desde varios BIM y eficacia «prometedora» en entrenamiento | [V metadatos Crossref; resumen por fragmento] |
| 14 | Barrera-Animas & Davila Delgado (2023), *AutCon* 151:104850, 10.1016/j.autcon.2023.104850 | Datasets sintéticos «parecidos al mundo real» para aplicaciones en obra | 48 citas en S2 | [V metadatos; resumen no leído] |
| 15 | Núñez-Morales, Hsu & Golparvar-Fard (2024), ASCE Computing in Civil Eng. 2023, 10.1061/9780784485224.034 | Generación sintética a escala para segmentación 2D en control de avance | Del grupo de Golparvar-Fard (Reconstruct) | [V metadatos] |
| 16 | Baubriaud, Derrode, Chalon & Kernn (2024), ISARC, 10.22260/ISARC2024/0103 | 3 modelos BIM de SPIE → **Isaac Sim/Omniverse** con path tracing y cámara de gama baja simulada → YOLOv8-seg | Ver cifras en Lo esencial 3 y 4; corrieron en un notebook con Quadro RTX 3000 | [V texto completo, tablas 2 y 3] |
| 17 | Alawadhi & Yan (2021), arXiv 2105.04103 (BIMrAI) | Render fotorrealista + etiquetas BIM → GAN | Identifican objetos en fotos sin fotos en el entrenamiento (un caso) | [V resumen] |
| 18 | Zhou, Lin, Pan, Pan & Brilakis (2025), *AutCon*, 10.1016/j.autcon.2025.105963 (arXiv 2412.19145) | Nubes de puntos sintéticas desde BIM | Color real +8,2 % sobre color uniforme; >70 % sintético en la mezcla suele ser mejor; para elementos grandes y planos lo sintético **puede reemplazar** a lo real | [V resumen; ya citado en `research/01` §2.6] |

Lectura conjunta [I]: los números vienen de dominios distintos (góndolas, MEP interior, autos) y de pocas obras; ninguno es de cámara de grúa ni de hormigón armado en Chile. La regla que sí se sostiene en todos: **mezclar y medir en real**.

### B. Herramientas y licencias (leído 27-nov-2026)

| Herramienta | Licencia del software | ¿Y lo que se renderiza? | Estado | Fuente |
|---|---|---|---|---|
| Blender | GPL (v2 o posterior) | «La GPL solo aplica a la aplicación Blender y no a la obra que se crea con ella» | Activo | [V, manual Blender «License», docs.blender.org] |
| BlenderProc / BlenderProc2 | **GPL-3.0** | Las imágenes y anotaciones no son código; la GPL obliga al distribuir el programa o un derivado, no por uso interno [I] | Activo; última versión v2.8.0 (22-oct-2024), commits hasta ene-2026 | [V, GitHub API y README] |
| Bonsai (ex BlenderBIM) | GPL-3.0 | Igual que Blender [I] | Activo | [V, `src/bonsai/COPYING`] |
| IfcOpenShell | LGPL-3.0 | No aplica | Activo (commit 27-nov-2026) | [V, GitHub API] |
| Kubric | Apache-2.0 | No aplica | Activo | [V, GitHub API] |
| Unity Perception | Apache-2.0 | La salida es del usuario según términos de Unity [I, no leído] | **Discontinuado por Unity**; insignias solo para Unity 2021.3 y 2022.1 | [V, README y LICENSE.md del repo] |
| Isaac Sim (trae Replicator) | Código Apache-2.0, **más** componentes NVIDIA (Omniverse Kit, modelos, texturas) bajo licencia adicional | La licencia adicional no trae cláusula sobre la salida ni sobre entrenar modelos con ella; prohíbe redistribuir el software, limita el uso a «sistemas con GPU NVIDIA» (§1) y NVIDIA puede terminarla con 30 días de aviso (§9.1) | Activo | [V, `LICENSE` de isaac-sim/IsaacSim; licencia adicional nvidia.com, mod. 9-jun-2025] |
| Licencia general de Omniverse | No leída: la página de NVIDIA respondió 403 | — | — | [sin verificar] |
| three.js (motor que el equipo ya usa) | MIT | No aplica | Activo | [I, conocido; no releído hoy] |

Trampa de licencias de **activos** (texturas, modelos de distractores, HDRI): la licencia del render no limpia la del activo. Usar CC0 (Poly Haven, ambientCG) o propios [I]; nada del Unity Asset Store suelto fuera de un build, por licencia.

### C. Schependomlaan: lo que trae para un pipeline sintético (leído 27-nov)
- En `hack-prep/ifc/` están el **modelo de diseño** (IFC2X3, ArchiCAD, 49 MB: 934 muros, 279 losas, 174 vigas, 23 pilares, 259 ventanas, 205 puertas, 1.262 revestimientos, 63 materiales) y el **as-planned de la semana 28** (exportado desde Synchro, con 125 `IfcTask` y `IfcWorkSchedule`) [V, conteo de entidades en los archivos locales].
- El dataset original trae además **as-planned por semana** (26, 27, 28, 29, 30 y 37), **nubes de puntos as-built de las semanas 26 a 30**, un Excel de comparación as-planned/as-built, event logs y un **enlace a imágenes y videos de dron** (en mega.nz, no abierto) [V, árbol de `openBIMstandards/Archive-DataSetSchependomlaan` y README-old].
- Consecuencia: es de los pocos casos públicos con **intención por semana + estado real medido** de la misma obra. Sirve para renderizar los estados de las semanas 26-30 y medir el sintético contra lo real (nube de puntos o fotos de dron), justo lo que pide el plan («el test es siempre real»).
- **Choque de licencia a resolver:** el `LICENSE` dice CC BY 4.0 («(C) original owners»), pero el README antiguo dice que los dueños dieron permiso «para fines científicos y académicos». Gana el archivo de licencia mientras revisión legal no diga otra cosa; para algo comercial, consultarlo [V ambos textos; resolución I].
- **Brecha de dominio de obra:** es vivienda holandesa (albañilería, prefabricados, revestimientos); la obra chilena típica de altura es hormigón armado con moldaje y enfierradura. Un detector de «estado de losa» chileno no sale de este modelo; sirve para validar el pipeline, no para el modelo final [I].

### D. Piezas impresas de la demo de bodega: ¿sintetizar desde sus STL?
- **Técnicamente sí:** BlenderProc carga `.stl` directamente y exporta COCO [V, código]. Las 3 formas (saco, barril, caja) son simples y se renderizan en minutos.
- **Para el hack no se necesita:** el conteo es OpenCV clásico calibrado con fotos reales de la primera bandeja (`DEMO-BODEGA.md` §1.2 y §3) [V, documento interno].
- **Si después se entrena RF-DETR**, lo más barato y con mejor evidencia es fotografiar las piezas reales en la maqueta (100-200 fotos con conteo variable) y, si falta volumen, **cortar y pegar** recortes reales sobre fondos de repisa (Dwibedi 2017) antes que render puro [I apoyado en #4 y #6].
- **Trampa propia de este caso:** la aleatorización de dominio clásica cambia el color de las texturas, pero aquí el color **es** la clase (azul = cemento, verde = aditivo, magenta = cerámica). Si se sintetiza, se randomiza luz, temperatura de color en el rango de la maqueta (5.000-5.600 K), pose, oclusión y fondo, y el tono solo dentro de la banda HSV medida en la bandeja de prueba [I].

### E. Pipeline propuesto para avance desde IFC (especificación, no código)
| Paso | Herramienta | Salida | Regla |
|---|---|---|---|
| 1. Estados por fase | IfcOpenShell: elementos por `IfcTask`/semana (Schependomlaan) o por piso | Lista GUID → estado | Sin estado inventado: sale del plan 4D |
| 2. Escena | Blender + Bonsai (o three.js, que el equipo domina) | Escena por estado | Contexto estructurado: moldaje y acopio donde corresponden (SDR) |
| 3. Cámara | Cámara virtual = cámara real (grúa o maqueta), calibrada con ArUco o puntos de control | Pose e intrínsecos | Simular la cámara barata (ruido, distorsión), como Baubriaud |
| 4. Aleatorización | BlenderProc | Imágenes + máscaras por GUID + COCO | Luz, clima, polvo, texturas de hormigón, distractores |
| 5. Mezcla | RF-DETR (Apache-2.0) | Pesos | Arrancar con ≥ 20 % real y ≥ ~100 reales por escenario [I, de #6 y #16] |
| 6. Prueba | Set real fijo, nunca tocado en entrenamiento | mAP en real | El sintético se juzga por cuánto sube el mAP real, no por cómo se ve |

## Cómo lo usa Alertín en obra
- Responde «¿podemos entrenar con el BIM en vez de sacar fotos?»: sí para arrancar, no para terminar; hace falta un piso de fotos reales etiquetadas y un test real.
- Alerta cuando alguien muestra un detector «entrenado solo con renders» sin test en fotos reales de la obra.
- Explica por qué el modelo de una obra holandesa no detecta la enfierradura de una losa chilena (brecha de dominio de método constructivo).
- Avisa la trampa de licencias: GPL de BlenderProc al distribuir código, términos NVIDIA de Isaac Sim, activos sin licencia en la escena.
- En la demo, si el jurado pregunta «¿cómo lo entrenaron?», la respuesta honesta es: no se entrenó; es visión clásica calibrada; el sintético desde IFC es la ruta para el avance de losas.

## Errores comunes y trampas
- **Creer que BlenderProc es MIT.** Es GPL-3.0 [V]. Para uso interno no cambia nada; para entregar el generador a un cliente, sí.
- **Medir el sintético con sintético.** Todo número debe venir de un set real; el sintético sale «perfecto» contra sí mismo.
- **Más sintético no es mejor sin límite.** En Baubriaud, con 131 fotos reales la ventaja del preentrenamiento sintético casi se borra y el recall incluso baja (45 → 40) [V, tabla 2].
- **Aleatorizar lo que define la clase** (el color en la bodega, la textura en «hormigón fresco vs fraguado»).
- **Usar Unity Perception como base nueva**: está discontinuado y amarrado a Unity 2021-2022; el equipo ya tiene Unity 2022.3 sin soporte.
- **Confundir licencia de software con licencia de activos y del modelo**: el IFC Schependomlaan exige atribución «DataSet Schependomlaan, openBIMstandards, CC BY 4.0» en cada pieza que lo muestre.
- **Prometer afuera cifras de estos papers** como si fueran del equipo; no son cifras propias verificadas.

## Fuentes (consultadas 27-nov-2026)
1. arXiv API: 1703.06907, 1804.06516, 1810.10093, 1708.01642, 1907.07061 (texto completo), 2107.04259 (texto completo), 1911.01911, 2203.03570, 2105.04103, 2412.19145 — https://export.arxiv.org/api/query
2. Crossref: 10.1016/j.autcon.2023.105016 · 10.1016/j.autcon.2021.103871 · 10.1016/j.autcon.2023.104850 · 10.1061/9780784485224.034 · 10.1061/9780784483893.115 · 10.1016/j.autcon.2015.10.002 · 10.22260/isarc2024/0103 · 10.22260/isarc2020/0048 · 10.21105/joss.04901 — https://api.crossref.org/works/
3. Semantic Scholar Graph API por DOI (metadatos y conteo de citas; sin resúmenes para Elsevier/ASCE).
4. Hong, Park & Kim, ISARC 2020, PDF: https://www.iaarc.org/publications/fulltext/ISARC_2020_Paper_406.pdf
5. Baubriaud et al., ISARC 2024, PDF: https://www.iaarc.org/publications/fulltext/102_ISARC_2024_Paper_178.pdf
6. Fragmento del resumen de Ying, Sacks & Degani 2023 (ResearchGate, vía buscador): https://researchgate.net/profile/Huaquan-Ying/publication/372418428
7. Blender, manual «License»: https://docs.blender.org/manual/en/latest/getting_started/about/license.html (blender.org/about/license respondió 403)
8. BlenderProc: https://github.com/DLR-RM/BlenderProc (README, `blenderproc/python/loader/ObjectLoader.py`, `writer/`)
9. Unity Perception: https://github.com/Unity-Technologies/com.unity.perception (README y LICENSE.md)
10. Isaac Sim: https://github.com/isaac-sim/IsaacSim (LICENSE) · https://www.nvidia.com/en-us/agreements/enterprise-software/isaac-sim-additional-software-and-materials-license/
11. IfcOpenShell y Bonsai: https://github.com/IfcOpenShell/IfcOpenShell (`src/bonsai/COPYING`) · Kubric: https://github.com/google-research/kubric
12. Schependomlaan: https://github.com/openBIMstandards/Archive-DataSetSchependomlaan (LICENSE.MD, README-old.md, árbol) y archivos locales `conocimiento/hack-prep/ifc/schependomlaan-ifc2x3/`
13. Documentos internos: `conocimiento/arquitectura/PLAN-ENTRENAMIENTO.md` §c.4 · `conocimiento/hack-prep/DEMO-BODEGA.md` · `conocimiento/research/01-estado-del-arte-agentes-construccion.md` §2.6

No verificado: resúmenes completos de #9, #11, #13, #14, #15 (paywall; el cupo de búsqueda web se agotó en esta sesión); licencia general de Omniverse (403); contenido y licencia de las imágenes de dron de Schependomlaan (enlace mega.nz sin abrir).

## Temas nuevos que abrió esta ficha (para el backlog)
- `schependomlaan-as-built-vs-planned` — usar las nubes de puntos semanas 26-30 y las imágenes de dron como test real del sintético; verificar licencia y acceso del enlace de dron.
- `adaptacion-dominio-sintetico-real` — CycleGAN, transferencia de estilo y difusión controlada (ControlNet) sobre renders BIM; qué rinde mejor con pocos datos.
- `texturas-hormigon-moldaje-cc0` — bibliotecas CC0 de materiales de obra (hormigón fresco, enfierradura, moldaje fenólico) para renders creíbles de obra chilena.
- `calibracion-camara-grua` — intrínsecos y pose de cámaras de grúa reales para empatar la cámara virtual.
