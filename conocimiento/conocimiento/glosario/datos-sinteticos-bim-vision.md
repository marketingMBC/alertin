# Glosario · Datos sintéticos desde BIM para visión de obra
Fecha: 2026-11-27 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/ciencia/datos-sinteticos-bim-vision.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso técnico sin fuente escrita verificada. No repite términos ya definidos en otros glosarios (datos sintéticos, adaptación de dominio, cambio de dominio, mAP, IoU, segmentación de instancias, detección de objetos, as-planned/as-built, BIM 4D, RF-DETR, AGPL-3.0, ArUco, HSV).

## Método
- **aleatorización de dominio (domain randomization, DR)**: variar al azar luz, pose, texturas, fondo y distractores del render, incluso de forma no realista, para que la red aprenda la forma del objeto y el mundo real le parezca una variación más. Fuente: Tobin et al. 2017, arXiv 1703.06907 [V, 27-nov-2026].
- **aleatorización estructurada (SDR)**: variante de la anterior que ubica objetos y distractores según el contexto real de la escena (el moldaje sobre la losa, no flotando); rinde más que la aleatoria uniforme. Fuente: Prakash et al. 2019, arXiv 1810.10093 [V].
- **brecha de realidad (reality gap, sim-to-real gap)**: diferencia de rendimiento entre lo que un modelo logra en imágenes simuladas y en fotos reales; es el caso particular del cambio de dominio cuando se entrena con renders. Fuente: Tobin et al. 2017 [V].
- **etiquetado automático desde BIM**: obtener cajas o máscaras sin dibujo humano porque cada píxel del render sabe a qué elemento IFC (GlobalId) pertenece. Fuente: Baubriaud et al. 2024, ISARC [V].
- **máscara por GUID**: imagen en que cada elemento del IFC se pinta con un identificador propio, para segmentar por elemento y no solo por clase. [I]
- **transferencia de estilo (CycleGAN)**: red que convierte imágenes de un dominio al otro sin pares (vista BIM → «estilo foto»); se usó para acercar vistas de Revit a fotos de pasillo. Fuente: Hong, Park & Kim 2020, ISARC [V].
- **cortar y pegar (cut-paste)**: generar datos pegando recortes reales de los objetos sobre fondos aleatorios; basta realismo a nivel de parche. Alternativa barata al render para objetos pocos y conocidos (piezas de la bodega). Fuente: Dwibedi et al. 2017, arXiv 1708.01642 [V].
- **preentrenamiento sintético + ajuste fino**: entrenar primero con renders y después afinar con pocas fotos reales; su ventaja cae a medida que hay más fotos reales. Fuente: Baubriaud et al. 2024, tabla 2 [V].
- **proporción de mezcla**: porcentaje de imágenes reales dentro del set de entrenamiento mixto; con 20 % real se igualó o superó al real solo en MEP interior. Fuente: Baubriaud et al. 2024, tabla 3 [V].
- **set de prueba real (held-out)**: fotos reales separadas desde el inicio que nunca entran al entrenamiento; es la única vara válida para juzgar el sintético. Fuente: `PLAN-ENTRENAMIENTO.md` §c.4 [V].
- **distractores**: objetos ajenos a las clases que se agregan al render para que la red aprenda a ignorarlos (herramientas, escombro, personas). Fuente: Tobin et al. 2017 [V].

## Render y cámara
- **path tracing**: render que simula el recorrido físico de la luz; más fiel que la rasterización de un motor de juego, más lento. Baubriaud lo usó en Isaac Sim. Fuente: Baubriaud et al. 2024 [V].
- **cámara virtual calibrada**: cámara del render con los mismos intrínsecos (focal, distorsión) y pose que la cámara real de grúa o de maqueta, calibrada con ArUco o puntos de control. Fuente: `PLAN-ENTRENAMIENTO.md` §c.4 [V].
- **formato COCO / BOP**: formatos estándar de anotación (cajas y máscaras; y pose 6D en BOP) que BlenderProc escribe directo. Fuente: `blenderproc/python/writer/` en GitHub [V, 27-nov-2026].

## Licencias
- **copyleft (GPL)**: licencia que obliga a liberar el código de un derivado cuando se distribuye; Blender, Bonsai y BlenderProc son GPL, pero la GPL no alcanza a las imágenes que se generan. Fuente: manual de Blender, «License» [V].
- **LGPL**: copyleft débil; se puede enlazar la librería (IfcOpenShell) desde código cerrado si la librería se mantiene reemplazable. Fuente: licencia en GitHub de IfcOpenShell [V]; alcance [I].
- **activo CC0**: textura, modelo o HDRI cedido al dominio público; es lo seguro para poblar escenas sintéticas, porque la licencia del render no limpia la del activo. [I]
