# Detección de defectos en hormigón con visión por computador
Área: oficio · Fecha: 2026-11-27 · Confianza: media (literatura y licencias verificadas en fuente; criterio de obra inferido, sin norma leída)

## En una frase
La visión por computador detecta bien fisuras en fotos parecidas a las de su entrenamiento y razonablemente nidos de piedra, armadura expuesta y desconchados, pero cae fuerte cuando cambia la obra, la luz o la escala, no ve el recubrimiento ni el interior del hormigón, y no mide desaplomes desde una foto: Alertín solo puede **alertar un candidato con foto, hora y ubicación (GUID del IFC)** para que un humano lo clasifique y, si es estructural, lo vea el calculista.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
- **Qué se puede pedir a una foto** [I]: fisuras de ancho ≥ 0,3 mm con escala conocida; nidos de piedra (cangrejeras) y desconchados visibles; barras a la vista y manchas de óxido; línea de junta fría marcada. **Qué no**: recubrimiento real (necesita pachómetro/detector de armaduras o GPR), huecos internos (ultrasonido, impacto-eco), resistencia (probetas y testigos, ver `control-hormigon-ensayos-nch.md`), desaplome en mm (necesita nube de puntos o topografía).
- **Las precisiones publicadas son en laboratorio o en un solo set de datos.** Un modelo de nidos entrenado con fotos de internet bajó a ~24 % de precisión en fotos reales de inspectores de obra [V, Kuhnke et al., arXiv 2208.02313, tabla 5, leído 27-nov-2026]. Hay que validar con fotos de la obra chilena antes de creerle a un número.
- **El ancho de fisura sin escala no existe.** Sin una referencia en la foto (regla, tarjeta de fisuras, distancia y lente conocidas) el modelo da píxeles, no milímetros.
- **Los datasets famosos casi todos son de puentes o pavimentos y varios no sirven para un producto comercial**: CODEBRIM y dacl10k son no comerciales; Crack500 no declara licencia; SDNET2018 y «Concrete Crack Images for Classification» son CC BY 4.0 (sección Datasets).
- **Alertín no dictamina.** Un nido en muro sísmico, una fisura que sigue la armadura, barra expuesta en elemento estructural o un desaplome fuera de tolerancia se informa al calculista antes de reparar; maquillar con mortero antes de que lo vea es el error clásico (ver `moldajes-y-hormigon.md`, «Errores comunes»).

## Detalle técnico

### 1. Defectos y qué tan detectables son por imagen
(La descripción de cada patología y su causa ya está en `moldajes-y-hormigon.md` §patologías; aquí solo la parte de visión.)

| Defecto | Señal visual | Detectable por foto | Mejor sensor | Evidencia en literatura | Marca |
|---|---|---|---|---|---|
| Fisura (ancho y patrón) | Línea oscura fina; patrón en malla (retracción plástica), sobre barras (asentamiento), transversal regular (secado), diagonal (corte) | Sí, si ancho ≳ 0,1-0,3 mm y la resolución alcanza | Foto con escala; fisurómetro para confirmar | Cha 2017; Dorafshan 2018; Kim y Cho 2019; Ohsasa 2024 | [V] artículos |
| Nido de piedra / cangrejera (honeycomb) | Árido grueso sin pasta, oquedades | Sí en superficie; profundidad no | Foto + sondeo con martillo; ultrasonido si hay duda | Kuhnke 2022/2024 (HiC) | [V] |
| Armadura expuesta / óxido | Barra visible, mancha café | Sí | Foto | CODEBRIM («exposed bars», «corrosion stain»); Zhang 2020 YOLOv3; dacl10k | [V] |
| Desconchado (spalling) | Pérdida de recubrimiento | Sí; profundidad aproximada solo con 3D | Foto, nube de puntos | German 2012; Zhang 2020 | [V título/DOI; métrica de German no leída] |
| Poros superficiales (bugholes) | Pequeños cráteres en la cara | Sí | Foto | Yao et al. 2019: 96,43 % de exactitud | [V abstract] |
| Junta fría | Línea con cambio de color o textura | Parcial: se confunde con junta de moldaje o marca de panel | Registro de hora de camiones + foto | No se encontró dataset público específico | [I] |
| Desaplome, panza | Borde curvo | **No** medible en mm por foto | Escáner láser o fotogrametría con control; comparar con IFC | Bosché 2010; Kim, Cheng, Sohn, Chang 2015 | [V título/DOI] |
| Recubrimiento insuficiente | Antes de hormigonar: barras tocando el moldaje, calugas faltantes; después: barra o fisura sobre barra | **Solo indirecto** | Foto de enfierradura antes de cerrar moldaje; pachómetro después | ConRebSeg cubre «enfierradura expuesta» (ver research/05) | [I] |

### 2. Precisión reportada (con DOI)

| Trabajo | Qué hace | Datos | Resultado reportado | Límite que declara | Marca |
|---|---|---|---|---|---|
| Cha, Choi, Büyüköztürk 2017, CACAIE, DOI 10.1111/mice.12263 | CNN + ventana deslizante para fisuras | 40.000 recortes 256×256; prueba en 55 fotos 5.888×3.584 de otra estructura | ~98 % de exactitud | Luz fuerte, sombras y fisuras muy finas fueron el banco de prueba | [V abstract vía OpenAlex] |
| Dorafshan, Thomas, Maguire 2018, Constr. Build. Mater., DOI 10.1016/j.conbuildmat.2018.08.011 | Detectores de borde vs AlexNet | 19 fotos HD, 3.420 recortes (319 con fisura) | Bordes: 53-79 % de píxeles de fisura, con ruido; AlexNet: 99 % al etiquetar, ~86 % en transfer learning; fisuras > 0,04-0,08 mm según modo | Muy desbalanceado (9 % con fisura) | [V abstract vía Semantic Scholar] |
| Dorafshan, Thomas, Maguire 2018, Data in Brief, DOI 10.1016/j.dib.2018.11.015 | Publica SDNET2018 | > 56.000 imágenes, losas de puente, muros y pavimento; fisuras 0,06-25 mm | Línea base con AlexNet | Incluye sombras, rugosidad, bordes, hoyos y basura como distractores | [V abstract] |
| Kim y Cho 2019, Struct. Control Health Monit., DOI 10.1002/stc.2381 | Mask R-CNN + morfología para medir ancho | 1.102 regiones en 376 fotos; prueba en muro real con 453 fisuras de < 0,1 a 1,0 mm | Detecta la mayoría ≥ 0,3 mm; ancho con error < 0,1 mm si ≥ 0,3 mm | Bajo 0,3 mm el error crece por resolución | [V abstract] |
| Ohsasa, Kamada, Takase 2024, Case Stud. Constr. Mater., DOI 10.1016/j.cscm.2024.e03779 | Ancho y espaciamiento de fisuras en muros no estructurales | Fotos de ensayos de carga | Ancho medido ~1,67 veces mayor que con fisurómetro; espaciamiento falla con fisuras cercanas | Sesgo sistemático en el ancho | [V abstract] |
| Özgenel y Sorguç 2018, ISARC, DOI 10.22260/ISARC2018/0094 | Compara CNN preentrenadas para fisuras en edificios | Dataset «Concrete Crack Images for Classification» | Análisis de tamaño de set, profundidad y épocas | Fisuras se confunden con textura, objetos e irregularidades de construcción; iluminación no homogénea | [V abstract] |
| Mundt et al. 2019, CVPR, DOI 10.1109/CVPR.2019.01145 | CODEBRIM, clasificación multi-etiqueta de 5 defectos | Puentes | Arquitecturas meta-aprendidas mejoran exactitud multi-etiqueta (cifra no leída) | Superposición de defectos, clima, luz | [V abstract arXiv 1904.08486; cifra I] |
| Flotzinger, Rösch, Braml 2024 (WACV; preprint arXiv 2309.00460) | dacl10k, segmentación semántica | 9.920 imágenes de inspecciones reales de puentes | **mIoU 0,42** del mejor modelo | Muestra lo difícil del problema real multi-clase | [V abstract; DOI WACV no verificado] |
| Zhang, Chang, Jamshidi 2020, CACAIE, DOI 10.1111/mice.12500 | YOLOv3 mejorado: fisura, pop-out, desconchado, armadura expuesta | Fotos de inspección de puentes | Hasta 80 % a IoU 0,5 y 47 % a IoU 0,75 | La localización fina cae mucho | [V abstract] |
| Kuhnke, Kwiatkowski, Hellwich 2024 (Springer, DOI 10.1007/978-3-658-42796-2_13; preprint arXiv 2208.02313) | Nidos de piedra en obra, Mask R-CNN y EfficientNet-B0 | 780 fotos reales de inspectores (Metis Systems, 191 con nido) + 56 de internet | En set de internet (CDC): 96,95 % exactitud; entrenado con web y probado en obra real: precisión ~0,24 y recall ~0,24; entrenado y probado con fotos reales: ~0,6 | Fotos de internet sesgan a nidos «de libro»; escala desconocida impide medir tamaño | [V PDF arXiv, tablas 4-5, leído 27-nov-2026] |
| Yao, Wei, Yang 2019, Adv. Civ. Eng., DOI 10.1155/2019/8582963 | Poros superficiales (bugholes) | < 10.000 recortes 28×28 | 96,43 % de exactitud; robusto a fisuras, diferencias de color e iluminación no uniforme | Recortes muy pequeños | [V abstract] |
| German, Brilakis, DesRoches 2012, Adv. Eng. Inform., DOI 10.1016/j.aei.2012.06.005 | Desconchado post-sismo por entropía | — | Métricas no leídas | — | [V título/DOI; resto I] |
| Bosché 2010, Adv. Eng. Inform., DOI 10.1016/j.aei.2009.08.006 · Kim, Cheng, Sohn, Chang 2015, Autom. Constr., DOI 10.1016/j.autcon.2014.07.010 | Calidad dimensional con escáner láser contra CAD/BIM | — | Métricas no leídas | Es el camino para desaplome, no la foto | [V título/DOI] |
| Koch et al. 2015, DOI 10.1016/j.aei.2015.01.008 · Spencer, Hoskere, Narazaki 2019, DOI 10.1016/j.eng.2018.11.030 | Revisiones del área | — | — | Mayoría de trabajos en mantenimiento, no en obra nueva | [V título/DOI] |

Lectura transversal [I]: exactitud de clasificación de recortes (≈ 96-99 %) no es lo mismo que encontrar y ubicar el defecto en una foto completa de obra (mIoU 0,42; 80 %→47 % al exigir más precisión de ubicación; 0,24 de precisión al cambiar de dominio).

### 3. Datasets públicos y licencia (verificada en el repositorio del autor, 27-nov-2026)
Complementa `research/05-datasets-vision-licencias.md` (que cubre EPP, maquinaria y enfierradura y dejaba «Concrete Crack» como [I]).

| Dataset | Contenido | Licencia exacta | Uso comercial | Fuente | Marca |
|---|---|---|---|---|---|
| **SDNET2018** (Utah State Univ., DOI 10.15142/T3TD19) | > 56.000 recortes 256×256 de losas de puente, muros y pavimento, con/sin fisura | «Creative Commons Attribution 4.0 License» (la insignia de la página dice 3.0; el texto dice 4.0) | **Sí**, con atribución | digitalcommons.usu.edu/all_datasets/48 | [V] |
| **Concrete Crack Images for Classification** (Özgenel, Mendeley 5y9wdsg2zt v2, 2019) | Fisuras, binario | CC BY 4.0 (Mendeley advierte posible contenido de terceros) | **Sí**, con atribución | API Mendeley y DataCite | [V]; esto sube a [V] la fila «Concrete Crack» del research/05 |
| **CODEBRIM** (Zenodo, DOI 10.5281/zenodo.2620293) | 5 defectos de puente: fisura, desconchado, eflorescencia, armadura expuesta, mancha de corrosión | «Other (Non-Commercial)»; license.md: solo investigación no comercial y educación; prohíbe usar modelos entrenados con los datos para lucro; no redistribuir | **No** | zenodo.org/records/2620293 + license.md | [V] |
| **dacl10k** | 9.920 imágenes, segmentación de daños y componentes de puente (incluye Rockpocket = nido, ExposedRebars, Spalling, Crack, Rust) | «Data licence: CC BY-NC 4.0» | **No** | github.com/phiyodr/dacl10k-toolkit | [V] |
| **Crack500** | Fisuras de **pavimento** (no muros) | Sin licencia declarada en el repo; solo pide citar | **No sin permiso** | github.com/fyangneil/pavement-crack-detection | [V ausencia] |
| **HiC (Honeycombs in Concrete)** | Nidos de piedra en obra: HiCIS (instancias, COCO) y HiCC (clasificación); fotos reales de Metis Systems + web | README: «Feel free to use this dataset for non-commercial research»; sin archivo LICENSE | **No** | github.com/jdkuhnke/HiC | [V] |

Conclusión de licencias [I]: para un modelo que se vende solo quedan **SDNET2018** y **Concrete Crack Images** (fisuras, CC BY 4.0). Nidos, armadura expuesta, desconchado y juntas frías **no tienen dataset comercial verificado**: se arman con fotos propias del piloto (con permiso de la constructora y sin rostros) más sintético. Esto lo decide revisión legal.

### 4. Límites operativos
- **Iluminación**: sombras, sol directo y luz rasante cambian la detección; la literatura lo reconoce como el problema central (Cha 2017; Özgenel 2018) [V]. Protocolo propuesto: foto con luz difusa, sin flash directo, o luz rasante solo para resaltar fisuras con referencia [I].
- **Escala y resolución**: el ancho mínimo medible depende de los mm por píxel (Kim y Cho: confiable ≥ 0,3 mm) [V]. Con celular a 1-2 m sin referencia no hay ancho, solo «hay línea» [I].
- **Falsos positivos típicos** [I salvo marca]: juntas y marcas de panel del moldaje, pasadores tapados, manchas de desmoldante, lechada chorreada, bordes, rayas de tiza o plumón del trazado, cables y sombras de alzaprimas; Özgenel nombra «objetos extraños e irregularidades de construcción» [V].
- **Cambio de dominio**: puentes viejos y pavimento ≠ muro recién desmoldado en Santiago. Hay que medir precisión y recall con fotos propias antes de activar alertas [V caso Kuhnke].
- **Lo que la foto no ve**: recubrimiento, huecos internos, resistencia, profundidad del nido [I].

### 5. Criterio de obra: quién decide [I, práctica general; no se reprodujo texto de NCh ni de ACI]
| Hallazgo | Va al calculista (antes de tocar) | Se repara con procedimiento aprobado (EETT/ITO) |
|---|---|---|
| Nido de piedra en muro sísmico, pilar, viga, nudo o zona de anclaje; nido que deja barra a la vista o profundo | Sí | Después de su instrucción |
| Nido superficial en elemento no estructural o poros superficiales | No necesariamente | Sí: picar a sano, limpiar, puente de adherencia, mortero de reparación, con registro |
| Fisura que sigue la armadura, diagonal en muro o viga, en zona de apoyo, o que crece | Sí | — |
| Fisura de retracción plástica fina en losa | Se informa | Sellado o inyección según EETT; el ancho admisible lo fija el proyecto según exposición (ACI 224R trae tabla orientativa, no leída) |
| Armadura expuesta o recubrimiento insuficiente medido | Sí (durabilidad y adherencia; puede afectar resistencia al fuego) | Después de su instrucción |
| Junta fría no planificada | Sí (no conformidad) | Tratamiento que indique |
| Desaplome o panza fuera de la tolerancia de las EETT | Sí si es estructural o afecta recubrimiento | Desbaste o relleno según instrucción |

## Cómo lo usa Alertín en obra
- **Alerta, no dictamen**: «Candidato a nido de piedra en muro M-12 eje C/4, nivel 3 (IfcWall GUID …), foto 14:32 del 27-nov, confianza del modelo 0,71. Revisar en terreno; si es muro estructural, avisar al calculista antes de reparar.»
- Asocia el defecto al GUID del elemento IFC y a la hora del hormigonado (guía del camión) para rastrear causa (ver protocolo de captura en `moldajes-y-hormigon.md`).
- Pide escala: si no hay referencia en la foto, no informa anchos, solo presencia.
- Antes de hormigonar: revisa foto de enfierradura buscando calugas faltantes o barras tocando el moldaje (candidato a recubrimiento insuficiente).
- Desaplome: lo deriva a escaneo o topografía y comparación con IFC (ver `registro-bim-nube-puntos.md`), nunca a la foto.
- Responde: «¿qué dataset puedo usar para entrenar fisuras con fines comerciales?», «¿qué tan confiable es detectar nidos con IA?», «¿quién decide si se repara este nido?».

## Errores comunes y trampas
- Citar «98-99 % de precisión» como si fuera el desempeño en obra: son recortes de laboratorio.
- Medir ancho sin escala, o confiar en el ancho del modelo sin fisurómetro (sesgo de ×1,67 en Ohsasa 2024).
- Usar CODEBRIM, dacl10k, HiC o Crack500 para entrenar el modelo que se vende: sus licencias lo prohíben o no lo autorizan. Evaluar internamente sí (uso de investigación), separando corridas.
- Confundir junta de moldaje o marca de panel con junta fría o fisura.
- Que el aviso automático lleve a «tapar el nido» antes de que lo vea el calculista.
- Tomar la insignia «CC BY 3.0» de SDNET2018 como la licencia: el texto dice 4.0 (en cualquier caso, ambas permiten uso comercial con atribución).
- dacl10k: el README dice 13 daños + 6 objetos y el abstract 12 + 6; no usar la cifra de clases sin mirar la versión.

## Fuentes (consultadas 2026-11-27)
1. Cha, Choi, Büyüköztürk 2017 · https://doi.org/10.1111/mice.12263 (abstract vía api.openalex.org)
2. Dorafshan, Thomas, Maguire 2018 CBM · https://doi.org/10.1016/j.conbuildmat.2018.08.011 (abstract vía api.semanticscholar.org)
3. Dorafshan, Thomas, Maguire 2018 Data in Brief · https://doi.org/10.1016/j.dib.2018.11.015
4. SDNET2018, página y licencia · https://digitalcommons.usu.edu/all_datasets/48/ · DOI 10.15142/T3TD19
5. Kim y Cho 2019 · https://doi.org/10.1002/stc.2381
6. Ohsasa, Kamada, Takase 2024 · https://doi.org/10.1016/j.cscm.2024.e03779
7. Özgenel y Sorguç 2018 · https://doi.org/10.22260/ISARC2018/0094 · dataset Mendeley https://data.mendeley.com/datasets/5y9wdsg2zt (API pública, CC BY 4.0)
8. Mundt et al. 2019 · https://doi.org/10.1109/CVPR.2019.01145 · arXiv 1904.08486 · CODEBRIM https://zenodo.org/records/2620293 y license.md
9. Flotzinger, Rösch, Braml · arXiv 2309.00460 · https://github.com/phiyodr/dacl10k-toolkit
10. Zhang, Chang, Jamshidi 2020 · https://doi.org/10.1111/mice.12500
11. Kuhnke, Kwiatkowski, Hellwich · arXiv 2208.02313 (PDF) · https://doi.org/10.1007/978-3-658-42796-2_13 · https://github.com/jdkuhnke/HiC (README)
12. Yao, Wei, Yang 2019 · https://doi.org/10.1155/2019/8582963
13. German, Brilakis, DesRoches 2012 · https://doi.org/10.1016/j.aei.2012.06.005
14. Bosché 2010 · https://doi.org/10.1016/j.aei.2009.08.006 · Kim, Cheng, Sohn, Chang 2015 · https://doi.org/10.1016/j.autcon.2014.07.010
15. Koch et al. 2015 · https://doi.org/10.1016/j.aei.2015.01.008 · Spencer, Hoskere, Narazaki 2019 · https://doi.org/10.1016/j.eng.2018.11.030
16. Crack500 README · https://github.com/fyangneil/pavement-crack-detection
17. Archivos propios: `fichas/oficio/moldajes-y-hormigon.md`, `fichas/oficio/control-hormigon-ensayos-nch.md`, `research/05-datasets-vision-licencias.md`

## Temas nuevos que abrió esta ficha (para el backlog)
- `reparacion-nidos-y-fisuras` (ya propuesto en moldajes): procedimientos y quién autoriza.
- `medicion-recubrimiento-pachometro-gpr` — ensayos no destructivos de recubrimiento y armaduras en obra.
- `fisurometria-ancho-admisible` — tarjeta de fisuras, fisurómetro, testigos de yeso, umbrales del proyecto y ACI 224R (solo metadatos).
- `protocolo-foto-calidad-obra` — escala, luz, distancia, metadatos y GUID para que las fotos sirvan a un modelo y a la ITO.
- `tolerancias-dimensionales-hormigon` — desaplome y planeidad: qué fija el proyecto, cómo se mide con nube de puntos.
