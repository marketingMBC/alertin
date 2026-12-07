# Visión por computador para seguridad en obra: qué dice la literatura científica (2018-2026)
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (45 DOI/arXiv verificados en Crossref o arXiv; cifras solo donde el resumen era legible en Semantic Scholar u OpenAlex: Elsevier retiene muchos resúmenes) · Autor: Investigación asistida por IA · Sirve a: Alertín (respuestas y alertas de seguridad), desarrollo de IA (detector del piloto), revisión legal (cámaras sobre trabajadores)

Convención: [V] = leído el 27-nov-2026 en el resumen o metadatos oficiales (Crossref, Semantic Scholar, OpenAlex, arXiv). [I] = inferido, recordado o de fuente secundaria: confirmar antes de usarlo hacia afuera. Para no repetir: datasets, licencias (Ultralytics AGPL, RF-DETR Apache), modelos preentrenados, hardware y el benchmark ConstructionSite10k de VLM están en `research/02-vision-sensores-maquinas.md` §1-2 y §6. Esta ficha cubre la ciencia: qué se midió, con qué cifras y dónde se rompe.

## En una frase
Detectar personas y casco en una foto de obra ya es un problema resuelto en laboratorio (precisión y recall sobre 90 %), pero lo que importa para no matar gente en Chile (**persona en borde sin protección, arnés conectado o no, persona bajo carga izada, distancia real a la máquina**) sigue en etapa de prototipo con cifras de 75-90 %, casi siempre medidas en el mismo set de datos del autor; ningún paper revisado reporta una reducción medida de accidentes atribuible al sistema.

## Lo esencial (lo que un jefe de obra / prevencionista / gerente de proyecto debe saber)
1. **El campo nace en 2015-2018 y lo dominan dos escuelas.** La de Huazhong-Curtin (Weili Fang, Lieyun Ding, Hanbin Luo, Peter E. D. Love), con datos de obras de Wuhan, y la de Michigan-Illinois-PolyU (SangHyun Lee, JoonOh Seo, Mani Golparvar-Fard, Heng Li). La revisión fundacional es Seo, Han, Lee & Kim (2015): detección de objetos, seguimiento y reconocimiento de acciones como los tres bloques de todo sistema [V TLDR, doi 10.1016/j.aei.2015.02.001].
2. **Casco: maduro en datos propios, frágil fuera de ellos.** GDUT-HWD (Wu et al. 2019): 83,89 % mAP con SSD a 512×512 en 3.174 imágenes [V]. Con pose del cuerpo como ancla (cabeza→casco, torso→chaleco), Xiong & Tang (2021) llegan a F1 0,97 en casco y 0,95 en chaleco [V]. Pero PPE-YOLO cae de 92,36 % a 66,70 % mAP al cambiar de set [I, research 02 §1.2]: **el número del paper no viaja a una obra chilena**.
3. **Arnés: se detecta si lo lleva puesto, casi nunca si está conectado.** Fang, Ding, Luo & Love (2018): detector de persona con precisión 99 % y recall 95 %; clasificador de arnés con **precisión 80 %** y recall 98 %, en fotos de varias obras de Wuhan [V, doi 10.1016/j.autcon.2018.02.018]. Kang et al. (2026) suman un barómetro (BMP280) que enciende la visión solo cuando el trabajador está en altura: YOLOv5s con 91,1 % precisión, 92,0 % recall, mAP@0,5 0,853 con umbral de confianza 0,6; el peor caso fue **arnés azul de noche** y el ángulo de cámara pesó más que la distancia [V, doi 10.1016/j.kscej.2026.100782]. Verificar el **mosquetón enganchado a la línea de vida** por visión casi no aparece; la literatura reciente lo resuelve con ganchos instrumentados (sensores en el mosquetón) [I, títulos en OpenAlex 2026 no leídos].
4. **Borde sin protección: hay más ciencia sobre la persona que sobre la baranda.** Fang et al. (2019) detectan personas cruzando sobre vigas y soportes (atajos en altura) con Mask R-CNN: recall 90 %, precisión 75 % [V, doi 10.1016/j.aei.2018.12.005]. Chian, Fang, Goh & Tian (2021) detectan **barreras faltantes** comparando máscaras o con un detector de «objeto ausente»; el segundo rinde mejor [V TLDR, doi 10.1016/j.autcon.2021.103862]. Esto calza con el DS 44 art. 9: la protección colectiva (baranda) va antes que el EPP (arnés).
5. **Proximidad persona-máquina: el error está en la profundidad, no en la detección.** Desde un dron, Kim, Liu, Lee & Kamat (2019) miden distancias con error absoluto medio **< 0,9 m** (MAPE ~4 %) tras rectificar la imagen [V]. Con una sola cámara fija, la distancia 2D se distorsiona y la máquina se tapa a sí misma; Yan, Zhang & Li (2020) reconstruyen cajas 3D para corregirlo [V]. Shin & Kim (2022) usan la postura del trabajador para dibujar una «elipse de seguridad» en planta con homografía [V].
6. **Carga izada: casi sin datos públicos.** Price, Chen, Park & Cho (2021), prueba de campo de un sistema multisensor para izajes ciegos: error de altura de la carga 0,33 m con encoders, error del centroide de la carga por visión 0,454 m, del trabajador 0,023 m, y una lista de lecciones sobre lo que falla en un sistema real [V]. El primer benchmark público de «trabajador bajo carga suspendida» es **sintético** (SynthSite, 55 clips, 2026) precisamente porque el peligro es raro y no se puede escenificar [V, arXiv 2607.16351]. Guo et al. (2025) detectan gancho y pestillo de seguridad con 97,0 % precisión, 83,4 % recall, 90,4 % mAP@0,5 [V].
7. **Acto inseguro como secuencia, no como foto.** Ding et al. (2018) combinan CNN + LSTM para reconocer acciones inseguras en video (subir escalas) y superan a los descriptores clásicos [V, cifras no en el resumen]. Kong et al. (2021) intentan **predecir** el acto inseguro antes de que ocurra [V metadatos]. Fang et al. (2023, IEEE TEM) emparejan imágenes con reglas de seguridad escritas (Metro de Wuhan) [V]. Tang, Roberts & Golparvar-Fard (2020) muestran el techo: interacción persona-herramienta con 79,8 % precisión / 77,6 % recall para casco [V].
8. **Los modelos de visión y lenguaje (VLM) entraron en 2025-2026 pero alucinan.** Adil et al. (2025) evaluaron GPT-4o, Gemini, Llama 3.2 e InternVL2 en 1.100 imágenes: GPT-4o y Gemini 1.5 Pro dan BERTScore 0,906 y 0,888, pero **el tiempo de proceso impide el tiempo real** [V, arXiv 2504.09083]. Orooje et al. (2026) anclan el VLM con recuperación de imágenes similares y una taxonomía de peligros: F1 0,917 (precisión 0,939) y tasa de alucinación **6,1 %** en 260 imágenes [V, doi 10.36680/j.itcon.2026.045]. El estudio de ConstructionSite10k (precisión 18,2 % de GPT-4V en EPP) está en research 02 §2.1.
9. **El problema práctico número uno es la fatiga de alertas.** Chan, Louis & Albert (2020): las alarmas de proximidad que no consideran si el trabajador ya vio el peligro generan alarmas redundantes, y la fatiga lleva a **desactivar el sistema o ignorar las alarmas**, lo que sube el riesgo [V, doi 10.3390/s20030806]. Un detector con 80 % de precisión en una obra de 100 personas genera ruido suficiente para que el prevencionista deje de mirar [I, inferencia].
10. **La aceptación depende de la privacidad y del para qué.** En 220 profesionales chinos, el riesgo de privacidad baja la intención de uso de sistemas de vigilancia inteligente; utilidad, facilidad y ahorro la suben [V, Lu & Deng 2022]. Choi, Hwang & Lee (2017) estudiaron la aceptación de wearables de localización por trabajadores [V metadatos; resultados no leídos]. Sebastian, Ehinger & Miller (2025) advierten que la vigilancia por visión capta lenguaje corporal y estado emocional, más intrusiva que vigilar el correo [V]. Calvetti et al. (2024) muestran que el trabajador de obra tiene poca agencia sobre los datos de monitoreo electrónico [V].

## Detalle técnico (cifras, métodos y datasets, con [V] o [I])

### A. Revisiones y marcos (leer primero)
| Ref. | Autores, año, revista, DOI | Qué aportan | Marca |
|---|---|---|---|
| 1 | Seo, Han, Lee & Kim (2015), *Adv. Eng. Informatics* 29:239-251, 10.1016/j.aei.2015.02.001 | Taxonomía: detección, seguimiento, reconocimiento de acciones para condiciones y actos inseguros | [V TLDR] |
| 2 | Fang, Love, Luo & Ding (2020), *AEI* 43:100980, 10.1016/j.aei.2019.100980 | Visión al servicio de la seguridad basada en el comportamiento (BBS): observar y registrar, entender por qué, aprender, predecir; la generalización es la barrera | [V resumen] |
| 3 | Paneru & Jeelani (2021), *AutCon* 132:103940, 10.1016/j.autcon.2021.103940 | Estado del arte de visión en construcción, oportunidades y retos | [V metadatos] |
| 4 | Liu, Meng, Li & Hu (2021), *Buildings* 11(9):409, 10.3390/buildings11090409 | Bibliometría y análisis de contenido de visión para actos inseguros | [V resumen] |
| 5 | Fang, Ma, Love, Luo, Ding & Zhou (2020), *AutCon* 119:103310, 10.1016/j.autcon.2020.103310 | Grafo de conocimiento + ontología + visión para identificar peligros | [V metadatos] |

### B. EPP: casco, chaleco, arnés
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 6 | Fang Q., Li, Luo, Ding, Luo, Rose & An (2018), *AutCon* 85:1-9, 10.1016/j.autcon.2017.09.018 | Faster R-CNN para «no uso de casco» en video de vigilancia lejano | «Alta precisión, alto recall y rapidez» en varias condiciones de obra; cifras exactas no leídas | [V TLDR; cifras I] |
| 7 | Fang W., Ding, Luo & Love (2018), *AutCon* 91:53-61, 10.1016/j.autcon.2018.02.018 | Dos CNN: persona (Faster R-CNN) + arnés (CNN profunda); fotos de obras en Wuhan | Persona: P 99 % / R 95 %; arnés: **P 80 % / R 98 %** | [V resumen] |
| 8 | Wu, Cai, Chen, Wang & Wang (2019), *AutCon* 106:102894, 10.1016/j.autcon.2019.102894 | SSD con atención; dataset GDUT-HWD (3.174 imgs) con color de casco | **83,89 % mAP** (512×512) | [V resumen] |
| 9 | Nath, Behzadan & Paal (2020), *AutCon* 112:103085, 10.1016/j.autcon.2020.103085 | Tres enfoques YOLOv3 para casco y chaleco en tiempo real; dataset Pictor-PPE | Mejor enfoque ~72 % mAP a ~11 FPS | [V metadatos; cifras I, de memoria, no leídas hoy] |
| 10 | Chen & Demachi (2021), *AutCon* 125:103619, 10.1016/j.autcon.2021.103619 | Detección + relaciones geométricas + grafo de escena jerárquico por zona de obra | Uso **indebido** de EPP: **P 94,47 % / R 83,20 %**, 15,62 FPS | [V resumen] |
| 11 | Xiong & Tang (2021), *AutCon* 130:103828, 10.1016/j.autcon.2021.103828 | Pose del cuerpo como ancla para buscar el EPP en la región que corresponde | F1 **0,97** casco, **0,95** chaleco (dataset CPPE) | [V resumen] |
| 12 | Cheng, Wong, Luo, Wang & Leung (2022), *AutCon* 139:104312, 10.1016/j.autcon.2022.104312 | **Re-identificación multicámara** + clasificación de EPP con pesos por clase desbalanceada | +4 % en ReID y +13 % en clasificación de EPP sobre la base, en datos de obra real | [V resumen] |
| 13 | Wang, Cai & Wu (2023), *J. Comput. Des. Eng.* 10:1158-1175, 10.1093/jcde/qwad042 | YOLOX mejorado + CLAHE para **poca luz y objetos chicos** (túneles) | 86,94 % mAP (+4,23 %), +7,17 % en clases pequeñas, 22 FPS | [V resumen] |
| 14 | Kang, Samdani, Ju & Choi (2026), *KSCE J. Civ. Eng.* 30:100782, 10.1016/j.kscej.2026.100782 | Barómetro decide cuándo correr el detector de arnés | P 91,1 % / R 92,0 % / F1 0,915 a **confianza 0,6**; mAP@0,5 0,853; 50 % menos inferencias con ciclo 0,5 en altura; peor caso arnés azul de noche | [V resumen] |

### C. Trabajo en altura y bordes
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 15 | Fang W., Zhong, Zhao, Love, Luo, Xue & Xu (2019), *AEI* 39:170-177, 10.1016/j.aei.2018.12.005 | Mask R-CNN: persona + relación con vigas/soportes de hormigón o acero | Superposición: **R 90 % / P 75 %** | [V resumen] |
| 16 | Chian, Fang, Goh & Tian (2021), *AutCon* 131:103862, 10.1016/j.autcon.2021.103862 | Dos enfoques para **barrera faltante** (comparar máscaras vs detectar el objeto ausente) | El de objeto ausente rinde mejor y es más fácil de implementar | [V TLDR] |
| 17 | Fang Q., Li, Luo, Ding, Rose, An & Yu (2018), *AEI* 35:56-68, 10.1016/j.aei.2018.01.001 | Detecta a quien hace un trabajo **para el que no está certificado** (identidad + tarea) | «Confiable y preciso»; cifras no leídas. Implica identificar personas: dato personal | [V TLDR] |
| 18 | Li, Xu, Zhang, Mei & Huang (2026), *AutCon* 183:106790, 10.1016/j.autcon.2026.106790 | VLM adaptado para identificar peligros de **caída** y redactar la descripción | Cifras no leídas (resumen retenido) | [V metadatos] |

### D. Proximidad, maquinaria e izaje
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 19 | Kim H., Kim K. & Kim H. (2016), *J. Comput. Civ. Eng.* 30(4):04015075, 10.1061/(ASCE)CP.1943-5487.0000562 | Evaluación de riesgo de golpe por objeto en movimiento con visión + lógica difusa | Antecedente del enfoque «nivel de riesgo», no binario | [V metadatos] |
| 20 | Fang W., Ding, Zhong, Love & Luo (2018), *AEI* 37:139-149, 10.1016/j.aei.2018.05.003 | Faster R-CNN para trabajadores y maquinaria pesada | Cifras no leídas | [V metadatos] |
| 21 | Son, Choi, Seong & Kim (2019), *AutCon* 99:27-38, 10.1016/j.autcon.2018.11.033 | ResNet-152 + Faster R-CNN para trabajadores en poses variadas, cámara fija y móvil, obra real | Exactitud 94,3 %, **P 96,03 % / R 98,13 %** en 3.241 imgs; 5 FPS | [V resumen] |
| 22 | Kim D., Liu, Lee S. & Kamat (2019), *AutCon* 99:168-182, 10.1016/j.autcon.2018.12.014 | Dron + YOLOv3 + rectificación de imagen para medir distancias reales | Error absoluto medio **< 0,9 m**, MAPE ~4 % en video aéreo de obra real | [V resumen] |
| 23 | Yan, Zhang & Li (2020), *CACAIE* 35:1023-1038, 10.1111/mice.12536 | Cajas 3D, profundidad monocular y relación espacial 3D trabajador-vehículo | Resuelve la distorsión 2D y la autoocultación de la máquina; «tiempo real e invariante a la vista» | [V resumen] |
| 24 | Zhang, Cao, Yang & Zhao (2020), *J. Constr. Eng. Manage.* 146(6):04020051, 10.1061/(ASCE)CO.1943-7862.0001802 | Visión + inferencia difusa para nivel de seguridad de colisión | Cifras no leídas | [V metadatos] |
| 25 | Shin & Kim (2022), *Sustainability* 14:7934, 10.3390/su14137934 | CCTV + pose + homografía: «elipse de seguridad» según postura y espacio del camión | Mapa en planta de proximidad personalizada | [V resumen] |
| 26 | Yang, Yuan, Zhang, Zhao, Zhang & Tian (2019), *Sensors* 19:2789, 10.3390/s19122789 | Mask R-CNN para distancia de seguridad para el operador de grúa | Cifras no leídas | [V metadatos] |
| 27 | Price, Chen, Park & Cho (2021), *AutCon* 124:103552, 10.1016/j.autcon.2021.103552 | Sistema multisensor (encoders, visión, láser) para **izajes ciegos**, prueba de campo | Altura de carga ±0,33 m; centroide de carga por visión 0,454 m; trabajador 0,023 m; lecciones de despliegue | [V resumen] |
| 28 | Guo, Xiao, Ruan, Li & Wang (2025), *Appl. Sci.* 15:9878, 10.3390/app15189878 | YOLO-HOOK: gancho y pestillo de seguridad | **P 97,0 % / R 83,4 %**, mAP@0,5 90,4 %, 310 FPS | [V resumen] |
| 29 | Singh, Seif et al. (2026), arXiv 2607.16351 | **SynthSite**: 55 clips sintéticos de trabajador bajo carga suspendida; cinco condiciones de anonimización | Ofuscar la apariencia conservando la estructura del cuerpo mantiene la utilidad para reconocer el peligro mejor que suavizar | [V resumen] |

### E. Actividad, pose, seguimiento y reglas
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 30 | Yu, Guo, Ding, Li & Skitmore (2017), *AutCon* 82:193-206, 10.1016/j.autcon.2017.05.002 | Esqueleto (Kinect) para actos inseguros en tiempo real, experimento | Antecedente de pose | [V metadatos] |
| 31 | Ding, Fang, Luo, Love, Zhong & Ouyang (2018), *AutCon* 86:118-124, 10.1016/j.autcon.2017.11.002 | CNN + LSTM sobre video | Supera a descriptores clásicos; luz y punto de vista como retos | [V resumen] |
| 32 | Luo, Xiong, Fang, Love, Zhang & Ouyang (2018), *AutCon* 94:282-289, 10.1016/j.autcon.2018.06.007 | CNN de tres flujos (RGB, flujo óptico, gris) para actividades de **enfierradura** | «Detecta con precisión»; cifras no leídas | [V resumen] |
| 33 | Konstantinou, Lasenby & Brilakis (2019), *AutCon* 103:168-184, 10.1016/j.autcon.2019.01.018 | Seguimiento 2D adaptativo de varios trabajadores con congestión, oclusión y apariencia similar | Supera al estado del arte de la época | [V resumen] |
| 34 | Roberts, Torres Calderon, Tang & Golparvar-Fard (2020), *J. Comput. Civ. Eng.* 34(4):04020017, 10.1061/(ASCE)CP.1943-5487.0000898 | Actividad del trabajador a partir de la postura | Cifras no leídas | [V metadatos] |
| 35 | Tang, Roberts & Golparvar-Fard (2020), *AutCon* 120:103356, 10.1016/j.autcon.2020.103356 | Interacción persona-objeto para inspección automática | Detector 52,9 % mAP (10 clases), 89,4 % AP trabajador; casco P 79,78 % / R 77,64 %; guantes con herramienta P 66,2 % / R 64,86 % | [V resumen] |
| 36 | Kong, Fang, Love, Luo, Xu & Li (2021), *AEI* 50:101400, 10.1016/j.aei.2021.101400 | Visión + LSTM para **predecir** el acto inseguro | Cifras no leídas | [V metadatos] |
| 37 | Fang W., Love, Ding, Xu, Kong & Li (2023), *IEEE Trans. Eng. Manage.* 70:4120-4132, 10.1109/TEM.2021.3093166 | Emparejar imagen de acto inseguro con la regla escrita que se infringe (Metro de Wuhan) | «Robusto»; cifras no en el resumen | [V resumen] |
| 38 | Duan, Deng, Tian, Deng & Lin (2022), *AutCon* 142:104499, 10.1016/j.autcon.2022.104499 | Dataset SODA (19.846 imgs, 15 clases) | YOLOv3/v4 máx. **81,47 % mAP** | [V resumen; licencia en research 02] |

### F. VLM (2025-2026)
| Ref. | Autores, año, fuente, ID | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 39 | Adil, Lee, Gonzalez & Mei (2025), arXiv 2504.09083 | Marco de prompts que estructura la normativa; 4 VLM, 1.100 imgs | GPT-4o BERTScore 0,906; Gemini 1.5 Pro 0,888; **latencia impide tiempo real** | [V resumen] |
| 40 | Orooje, Re Cecconi, Lee, Mei & Adil (2026), *ITcon* 31:1067, 10.36680/j.itcon.2026.045 | VLM + recuperación de imágenes similares + taxonomía + verificación normativa | F1 0,917 (P 0,939 / R 0,896), alucinación 6,1 %; puerta de verificación P 0,987 | [V resumen] |
| 41 | Chen & Zou (2025), arXiv 2508.11011 | ConstructionSite10k | GPT-4V en EPP: P 18,2 % / R 89,4 % | [V, ya en research 02] |

### G. Aceptación, privacidad y fatiga de alertas
| Ref. | Autores, año, revista, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 42 | Choi, Hwang & Lee (2017), *AutCon* 84:31-41, 10.1016/j.autcon.2017.08.005 | Aceptación de wearables (localización interior, salud) por trabajadores de construcción | Resultados no leídos (resumen retenido); se cita como el estudio de referencia del grupo de SangHyun Lee | [V metadatos] |
| 43 | Lu & Deng (2022), *Buildings* 12:104, 10.3390/buildings12020104 | Modelo TAM extendido (12 variables), 220 profesionales, ecuaciones estructurales | Riesgo de privacidad ↓ intención de uso; utilidad, facilidad y ahorro ↑; capacitación, apoyo técnico y acción del gobierno ↑ indirectamente | [V resumen] |
| 44 | Sebastian, Ehinger & Miller (2025), *AI and Ethics* 5:3557-3577, 10.1007/s43681-025-00726-4 | Marco ético por intención y prioridad para vigilancia laboral por visión | Más intrusiva que la vigilancia electrónica clásica; criterios: privacidad, seguridad de datos, equidad, transparencia, dignidad, confiabilidad | [V resumen] |
| 45 | Calvetti, Kifokeris, Mêda & Sousa (2024), *ITcon* 29:722-749, 10.36680/j.itcon.2024.032 | Interacción humano-dato en monitoreo electrónico de desempeño en obra | Agencia limitada del trabajador sobre sus datos; riesgo de descuidar su bienestar | [V resumen] |
| 46 | Chan, Louis & Albert (2020), *Sensors* 20:806, 10.3390/s20030806 | Alarmas de proximidad que consideran el campo visual del trabajador (IMU + localización) | Las alarmas redundantes causan **fatiga de alarma**: se desactiva el sistema o se ignora | [V resumen] |

### H. Laboratorio frente a campo (síntesis)
| Problema | Evidencia | Marca |
|---|---|---|
| Cambio de dominio | PPE-YOLO 92,36 % → 66,70 % mAP fuera de su set; 300 imágenes propias mejoran mucho en un sitio nuevo | [I, research 02 §1.2] |
| Luz | Arnés azul de noche, el peor caso (Kang 2026); túneles requieren realce CLAHE (Wang 2023) | [V] |
| Oclusión y aglomeración | El seguimiento multiobjeto falla con congestión y apariencia similar (Konstantinou 2019); la máquina se tapa a sí misma (Yan 2020) | [V] |
| Ángulo | En Kang 2026 el ángulo de la cámara pesó más que la distancia | [V] |
| Datos de un solo país | La mayoría de los datasets son de Wuhan, Hong Kong o EE. UU.; ninguno chileno | [I, research 02] |
| Reducción de accidentes | En los 46 trabajos revisados **ningún resumen reporta una reducción medida de accidentes o incidentes** atribuible al sistema; reportan precisión del detector | [I, conclusión de esta revisión] |

## Cómo lo usa Alertín en obra (qué significa para Alertín)

### Qué detector es defendible en un piloto chileno
1. **Prioridad por mortalidad chilena, no por facilidad técnica.** La caída de altura fue el 30 % de los fatales sin vehículo en 2025 y 498 de 1.770 graves fueron caídas sobre 1,8 m [V, SUSESO vía ficha `accidentabilidad-construccion`]. Una caída sobre 1,8 m es accidente grave: suspender, avisar al 600 42 000 22, DIAT [V, ficha `ley-16744-ds44`]. Por eso el orden del piloto es: (a) **borde o vano sin baranda** en losa recién hormigonada; (b) **persona en zona de borde sin arnés visible**; (c) persona bajo carga izada; (d) casco y chaleco al final, aunque sean lo más fácil.
2. **Coherente con el DS 44 art. 9** (eliminar → ingeniería → administrativo → EPP): Alertín alerta primero por la baranda faltante (protección colectiva, ref. 16) y después por el arnés (EPP). El arnés no reemplaza la baranda [V, DS 44 art. 9 vía ficha `ley-16744-ds44`].
3. **Arquitectura defendible:** detector de objetos con licencia Apache (RF-DETR) o YOLO con licencia Enterprise [V, research 02], afinado con **300-1.000 imágenes de obras chilenas** con consentimiento y rostros difuminados; anclaje por pose para EPP (ref. 11); disparo condicionado (solo zonas de borde definidas desde el BIM o el plano de losa, como el barómetro de ref. 14); VLM solo para redactar y verificar lo ya marcado, con recuperación de casos (ref. 40), nunca como alarma (refs. 39, 41).
4. **Lo que Alertín NO promete:** verificar por cámara que el mosquetón está enganchado a la línea de vida (no hay evidencia de que funcione); distancias exactas a la máquina con una cámara fija sin calibrar; reducción de accidentes (nadie la midió).

### Qué umbral de alerta es defendible
[I, propuesta de diseño basada en refs. 7, 14, 40, 46; validar en el piloto]
- **Umbral de confianza calibrado en datos chilenos, no copiado del paper.** Punto de partida 0,6 (el que reportó Kang 2026 para arnés), ajustado en un set de validación propio hasta que la precisión de la clase «persona en borde sin protección» sea **≥ 0,90** con recall medido y publicado al prevencionista. Un clasificador de arnés como el de Fang 2018 (P 0,80) daría 1 falsa alarma por cada 4 verdaderas: no basta para alertar en caliente.
- **Persistencia:** alertar solo si la condición se mantiene en k de n cuadros (por ejemplo 3-5 s seguidos) y en la misma persona seguida, para no alertar por un cuadro.
- **Dos niveles:** (1) **inmediato** al prevencionista y al capataz solo para borde sin protección con persona expuesta y persona bajo carga izada, porque pueden ser **riesgo grave e inminente** (DS 44 art. 18: informar, suspender si no se puede controlar, el trabajador puede retirarse); (2) **resumen diario** para casco, chaleco y hallazgos de menor confianza, que alimenta la revisión de la MIPER (DS 44 art. 7) y la charla de 5 minutos.
- **Presupuesto de alertas:** fijar con el prevencionista un tope de alertas inmediatas por turno y medir cuántas fueron verdaderas; si la precisión en campo cae bajo el umbral, la clase baja al resumen diario. Así se evita la fatiga de alarma (ref. 46).
- **Humano en el lazo y sin sanción automática:** Alertín no identifica personas por rostro ni nombre, no castiga, no registra asistencia (Res. Ex. DT 38/2024, ficha `asistencia-dt-res38`); reporta condiciones y zonas. La pregunta que Alertín podrá responder: «¿en qué losas hubo personas en borde sin baranda esta semana y a qué hora?», no «¿quién fue?».

### Privacidad y legal (lo revisa un abogado)
- Cámaras con analítica sobre trabajadores = datos personales; el rostro usado para identificar = biométrico sensible (Ley 21.719 art. 16 ter). **La Ley 21.719 rige desde el 15-oct-2027**, no el 1-dic-2026: la Ley 21.855 (Diario Oficial 23-nov-2026) movió la fecha; hasta entonces rige la Ley 19.628 [I aquí; V en `research/03-normativa-y-datos-chile.md` §0].
- La videovigilancia laboral debe estar en el Reglamento Interno, con fin de seguridad, sin vigilancia directa y permanente del trabajador, respetando su dignidad (art. 154 CT; Dictamen DT 2328/130 de 2002) [I, extractos en research 03 §4].
- Recomendación de diseño: anonimizar en el borde conservando el esqueleto (ref. 29 muestra que conservar la estructura mantiene la utilidad), informar a los trabajadores y al Comité Paritario antes de encender, y mostrar el propósito (ref. 43: la privacidad percibida baja la aceptación).

### Alertas que podrá dar
- «Losa nivel 7: persona a menos de 2 m del borde poniente, sin baranda detectada, 14:32 (4 s). Posible riesgo grave e inminente: verificar ahora.»
- «Izaje de moldaje 10:05: persona dentro de la zona bajo la carga durante 6 s.»
- «Resumen del día: 12 detecciones sin casco en acceso norte (confianza media), revisar si es el mismo punto: proponer señalética.»

## Errores comunes y trampas
- **Citar el mAP del paper como desempeño esperado en Chile.** Es del set del autor; fuera de él cae fuerte (ref. H).
- **Confundir «lleva arnés» con «está conectado».** La visión ve lo primero; lo segundo casi no está resuelto.
- **Prometer reducción de accidentes.** Ningún estudio revisado la mide.
- **Usar un VLM (ChatGPT, Gemini, Claude) como detector en tiempo real.** Baja precisión sin anclaje (18,2 % en EPP) y latencia alta.
- **Alertar todo.** Fatiga de alarma = sistema apagado.
- **Identificar trabajadores** (ref. 17, re-ID de ref. 12) sin base legal: en Chile choca con el art. 154 CT y desde 2027 con la Ley 21.719.
- **Decir que la Ley 21.719 rige el 1-dic-2026.** Corregido por la Ley 21.855.
- **Cifras de proveedores** de cámaras de seguridad con IA: siempre «(vendedor)».

## Fuentes (URL, fecha de consulta)
Todas consultadas el 27-nov-2026.
- Crossref API, metadatos de las refs. 1-38, 40, 42-46: `https://api.crossref.org/works/<DOI>`.
- Semantic Scholar Graph API (resúmenes y TLDR; dio 429 una vez, se reintentó): `https://api.semanticscholar.org/graph/v1/paper/batch`.
- OpenAlex (resúmenes de MDPI, ITcon, Springer, Oxford, KSCE y búsquedas): `https://api.openalex.org/works/doi:<DOI>`.
- arXiv API (2504.09083, 2508.11011, 2607.16351): `https://export.arxiv.org/api/query?id_list=...`.
- Alertín interno: `research/02-vision-sensores-maquinas.md` (datasets, licencias, hardware), `research/03-normativa-y-datos-chile.md` (Ley 21.855, cámaras DT), fichas `ley-16744-ds44`, `accidentabilidad-construccion`, `asistencia-dt-res38`.
- No verificado: cifras de Nath et al. 2020 (ref. 9) y de Fang Q. et al. 2018 (ref. 6); resultados de Choi, Hwang & Lee 2017 (ref. 42); títulos de ganchos instrumentados 2026 (vistos en OpenAlex, no leídos).

## Temas nuevos que abrió esta ficha (para el backlog)
- `videovigilancia-laboral-dt-ley21719` (normativa): cámaras con analítica sobre trabajadores en obra: art. 154 CT, dictámenes DT, reglamento interno, Ley 21.719 desde 15-oct-2027.
- `izaje-carga-suspendida-zona-exclusion` (oficio): zona bajo carga, señalero/rigger, radio de exclusión en grúa torre y móvil en Chile.
- `fatiga-alertas-diseno-alarmas` (ciencia): diseño de alarmas en seguridad laboral, tasa de falsas alarmas tolerable, evidencia de otros sectores.
- `lit-wearables-proximidad-obra` (ciencia): UWB, BLE, IMU y ganchos instrumentados para arnés y proximidad; aceptación por trabajadores.
- `protocolo-dataset-epp-chile` (ciencia): cómo capturar, anonimizar y etiquetar 300-1.000 imágenes de obra chilena con consentimiento.
