# Glosario · Visión por computador para conteo e inventario de materiales
Fecha: 2026-11-27 · Autor: Investigación asistida por IA · [V] = definido o usado así en la fuente citada (leída el 27-nov-2026) · [I] = uso habitual en la disciplina o en obra, sin fuente primaria leída

- **conteo por sección (de fierro)**: contar las barras de un paquete fotografiando la cara de corte, donde cada barra se ve como un círculo; es el caso más estudiado. En obra chilena se dice «contar el fierro» o «contar las barras del paquete». Li, Lu y Chen 2021, doi 10.1016/j.autcon.2021.103602 [V].
- **detección + conteo**: método que dibuja una caja por objeto y cuenta las cajas. Chen et al. 2024, doi 10.3390/buildings14061661 [V].
- **segmentación de instancias**: una máscara por objeto (no solo una caja); permite medir área o diámetro además de contar. MaskID 2023, doi 10.1371/journal.pone.0271051 [V].
- **mapa de densidad**: imagen que predice la red cuya suma da el número de objetos; sirve para multitudes o cientos de objetos tapados, no dice dónde está cada uno. Lempitsky y Zisserman, NeurIPS 2010; CSRNet, arXiv 1802.10062 [V].
- **conteo con pocos ejemplos (few-shot / open-world counting)**: contar una clase nueva marcando 2-3 ejemplos o escribiéndola en texto, sin entrenar. FamNet arXiv 2104.08391; CountGD arXiv 2407.04619 [V].
- **AP / mAP (precisión promedio)**: métrica de calidad de detección a uno o varios umbrales de IoU; no es el error de conteo. Chen et al. 2024 reportan AP 91,41 % con MAE 4,07 [V].
- **MAE de conteo (error absoluto medio)**: promedio de |contado − real| por imagen; la métrica que importa para inventario. Chen et al. 2024 [V].
- **IoU (intersección sobre unión)**: superposición entre la caja predicha y la real; «AP a IoU 0,5» exige 50 % de superposición. Li et al. 2021 [V].
- **HSV**: espacio de color tono-saturación-valor; en OpenCV el tono va de 0 a 179, por eso el rojo queda partido en los dos extremos. Tutorial OpenCV de espacios de color [V].
- **contorno**: borde cerrado de una mancha binaria; en visión clásica, un contorno válido por área y forma = una pieza. [I]
- **transformada de distancia + watershed**: técnica para separar objetos que se tocan a partir de la distancia de cada píxel al borde. Tutorial OpenCV py_watershed [V].
- **homografía**: transformación que lleva un plano visto en perspectiva a una vista frontal; con ella se mide en mm. Shin et al. 2021, doi 10.3390/buildings11100463 [V].
- **ArUco**: marcador fiduciario cuadrado blanco y negro con un ID codificado; sirve para ubicar y enderezar la imagen. Garrido-Jurado et al. 2014, doi 10.1016/j.patcog.2014.01.005 [V].
- **diccionario ArUco**: conjunto de marcadores posibles (p. ej. DICT_4X4_50 = 50 marcadores de 4×4 bits); mientras más chico, más robusto. Tutorial OpenCV aruco_detection [V].
- **etiqueta de paquete (poly tag)**: etiqueta plástica colgada del paquete de fierro con diámetro, grado y colada; Shin et al. 2021 la detectan junto con las barras [V]. En Chile se habla de la «etiqueta del paquete» [I].
- **conteo inferido**: número estimado de unidades que no se ven (sacos o cajas de atrás en un pallet), a partir de las caras visibles y del patrón de paletizado. Gather AI (vendedor) [I].
- **pallet / transpaleta / grúa horquilla**: clases del dataset LOCO; en obra chilena «pallet», «transpaleta» y «grúa horquilla» u «horquilla». Mayershofer et al. 2020, doi 10.1109/ICMLA51294.2020.00102 [V].
- **acopio / cubicación de acopio**: pila de áridos, tierra o material; cubicar es calcular su volumen, hoy con dron (fotogrametría) o LiDAR. Mantey y Aduah 2021, doi 10.4314/gm.v21i1.1 [V].
- **LiDAR / ToF (tiempo de vuelo)**: sensores que miden distancia por el tiempo que tarda la luz en volver; dan profundidad y permiten medir volumen. iPhone 12 Pro: ±1 cm en objetos > 10 cm, doi 10.1038/s41598-021-01763-9 [V].
- **VLM (modelo de visión y lenguaje)**: modelo que recibe imagen y texto y responde en texto (GPT-4o, Gemini, Claude); falla al contar objetos que se tocan. arXiv 2407.06581 [V].
- **RF-DETR**: detector en tiempo real de Roboflow; Nano a Large y la segmentación son Apache 2.0, las tallas de `rfdetr[plus]` no. README github.com/roboflow/rf-detr [V].
- **AGPL-3.0**: licencia «copyleft de red» de Ultralytics YOLO; obliga a abrir el código de la aplicación aunque se use por API; por eso no se recomienda para Alertín. research/02 [V].
