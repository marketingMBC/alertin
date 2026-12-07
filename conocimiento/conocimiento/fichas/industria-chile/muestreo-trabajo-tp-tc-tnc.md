# Muestreo del trabajo en obra: TP/TC/TNC, carta de balance de cuadrilla, cómo se hace, cuánto cuesta y qué puede automatizar Alertín
Área: industria-chile · Fecha: 2026-11-27 · Confianza: alta para el método (CDT 2025, Serpell et al. 1996, Toledo et al. 2025 y la memoria USM de 2015, leídos) y para la doctrina DT sobre cámaras (Ord. 2328/130, leído); media para la fórmula de tamaño de muestra (estadística estándar, con el rango 95 % y ±3-5 % leído en APO); baja para el costo en terreno (estimación propia, sin tarifa publicada)

Autor: investigación asistida por IA (para Alertín). Convención: **[V]** leído en la fuente (fecha de consulta 27-nov-2026); **[I]** inferido, calculado o tomado de fuente secundaria.

**Para no duplicar.** La serie histórica DICTUC de TP/TC/TNC (1992 → 2001, meta 60/25/15), las mejoras de Serpell, Alarcón y Ghio (1996) y la advertencia «no hay un % típico» están en `fichas/industria-chile/productividad-construccion-chile.md` §D. Los totales CDT 2025 (48/28/3/21 in situ, 54/22/24 industrializada) y los rendimientos HH por partida están en `fichas/oficio/rendimientos-mano-obra.md`. La bibliografía y el caso de visión de Toledo et al. (2025) están en `fichas/ciencia/lit-productividad-lean-chile.md`. Esta ficha agrega **el método**: cómo se muestrea, cuántas observaciones, cómo se clasifica, cómo se arma la carta de balance, qué cuesta y cómo lo automatizaría Alertín sin vigilar personas.

## En una frase
El muestreo del trabajo mide **qué fracción de la jornada** de una cuadrilla se va en trabajo productivo (TP), contributivo (TC) y no contributivo (TNC) con observaciones instantáneas, y con unas 400 observaciones da el TP de una cuadrilla con ±5 puntos al 95 %. Sirve para encontrar pérdidas (transporte, esperas, cuadrillas sobredotadas), pero **no mide productividad**: no cuenta lo producido. La visión por computador hoy reconoce bien el TP en una tarea entrenada y casi nada el TC; el TNC no lo clasifica.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Tres categorías, escuela Oglesby-Parker-Howell (1989), adoptada en Chile por la PUC.** TP agrega valor al producto; TC es apoyo necesario que no agrega valor directo; TNC no agrega valor ni apoya [V, Toledo et al. 2025 p. 812, citando a Oglesby et al. 1989]. En lean: TP = agrega valor, TC = no agrega valor pero es necesario, TNC = pérdida [V, misma fuente; ver la nota sobre la errata en `lit-productividad-lean-chile.md`].
2. **No hay una sola taxonomía.** La CDT usa hoy **cuatro** categorías (productivas, soporte, detención autorizada, no agregan valor) [V, CDT jun-2025 p. 2]; la literatura nórdica usa trabajo directo, indirecto y desperdicio [V, Lerche et al. 2022 p. 543]; y una memoria USM de 2015 contó el **retrabajo dentro del TP** [V, Caldera 2015 §3.1.2]. Antes de comparar porcentajes hay que saber qué taxonomía se usó.
3. **Dos formas de muestrear.** (a) **Muestreo general del trabajo**: rondas a horas aleatorias por toda la obra o la cuadrilla, una «foto mental» instantánea por trabajador [V, Caulef 2004 §2.3.2: «las observaciones de muestreo deben ser hechas en forma aleatoria»]. (b) **Carta de balance de cuadrilla (CBC)**: se sigue a **una cuadrilla en una tarea** a intervalos fijos (cada pocos segundos o minutos) y se grafica por trabajador y por intervalo [V, Toledo et al. 2025 p. 812 y fig. 8]. El primero dice cuánto se pierde; la segunda dice **dónde** y por qué en la secuencia.
4. **Tamaño de muestra**: con 95 % de confianza y ±5 puntos de error absoluto hacen falta ~385 observaciones si no se conoce nada (p = 0,5); con ±3 puntos, ~1.070 [I, cálculo propio con la fórmula de proporción; el rango «95 % y ±3-5 %» es el que recomienda APO, V]. Una ronda a una cuadrilla de 6 da 6 observaciones.
5. **El muestreo no mide productividad.** Thomas (1981, 1991) sostuvo que la relación entre trabajo directo y productividad es débil o nula, porque el muestreo no mira el producto; una revisión de 2020 con datos de cuatro décadas en Norteamérica encontró una relación estadísticamente significativa a nivel nacional [V, Lerche et al. 2022 p. 543, resumiendo ambos; Neve et al. 2020, resumen]. **En obra se combina** con cubicación de lo producido (HH/unidad, ver `rendimientos-mano-obra.md`) y con una encuesta de detenciones a capataces [V, Serpell et al. 1996 §«Diagnostic»].
6. **El efecto observador existe.** La CDT lo nombra como factor y midió desde distancia prudente para reducirlo [V, CDT 2025 pp. 1-2].
7. **Privacidad y Derecho laboral.** El muestreo se informa **por cuadrilla y por partida**, nunca por trabajador. La DT dictaminó que la videocámara solo es lícita si se justifica por exigencias técnicas del proceso o por seguridad, y que el control de la actividad del trabajador debe ser «un resultado secundario o accidental»; usarla «únicamente como una forma de vigilancia y fiscalización de la actividad del trabajador no resulta lícita» [V, DT Ord. 2328/130, 19-jul-2002, conclusiones 1 y 2].

## Detalle técnico

### A. Categorías: definiciones operativas que se usan en Chile
| Categoría | Qué entra (ejemplos de obra) | Fuente |
|---|---|---|
| **TP** | Materializar la obra (colocar, instalar, hormigonar, armar) y preparar materiales (corte y doblado de fierro, confección de moldaje) | [V, Caldera 2015 §3.1.2.1 y tabla de códigos MO/PM] |
| **TC** | Mover material dentro del lugar de trabajo, retirar escombro y limpiar, charla de inicio (seguridad y planificación), instrucciones del capataz, trazado y medición, carga y descarga | [V, Caldera 2015 §3.1.2.2.1] |
| **TNC** | Caminar sin motivo aparente, no visto en el puesto, en el puesto sin trabajar, esperas por falta de material, herramienta, equipo o instrucciones, ocio, rehacer trabajo mal hecho, traslados a buscar material a más de 10 m | [V, Caldera 2015 §3.1.2.2.2] |
| **Detención autorizada** (solo CDT) | Pausas reglamentarias, reuniones, reubicación de personal | [V, CDT 2025 p. 2 y p. 7] |
| Fuera del cálculo | Inclemencia climática y ausencia (se excluyen antes de sacar porcentajes) | [V, Caldera 2015 tabla 5-6] |

Contradicción a tener a mano: Caldera (2015) codifica «Rehaciendo trabajo» (RT) **como TP** y a la vez define que la reconstrucción de trabajos mal hechos es TNC [V, §3.1.2.1 y §3.1.2.2.2]. En sus datos RT pesó ≤ 0,13 %, así que no mueve el resultado [V, tabla 15], pero el criterio para Alertín es: **el retrabajo es TNC**.

### B. Procedimiento del muestreo (pasos estándar)
Pasos que enseña la escuela chilena: definir el objetivo, seleccionar las categorías, definir la forma y frecuencia de observación, analizar por categoría y acumular estadística para tendencias [V, Caulef 2004 §2.3.2]. APO agrega: estudio piloto, cálculo del número de observaciones, período del estudio (días o semanas para absorber la variación) y **horas de observación aleatorias** [V, APO, «Work sampling», pasos generales].

Protocolo práctico para una obra chilena [I, síntesis de las fuentes anteriores]:
1. **Elegir la cuadrilla y la partida** (por ejemplo, moldaje de losa, piso 8) y la pregunta («¿por qué la losa se demora 4 días si el programa dice 3?»).
2. **Taxonomía cerrada** de 8-10 códigos (como MO/PM/MM/LP/OT/CA/NO/NT) y una regla para dudosos.
3. **Piloto de medio día** para estimar p (el TP esperado) y afinar códigos.
4. **Calcular N** (tabla C) y repartir las rondas a horas aleatorias en **al menos 2-3 días distintos** (lunes y viernes rinden distinto).
5. **Ronda**: el observador llega, mira cada trabajador **en el instante** de verlo (no lo que va a hacer), anota el código y sigue. Sin cronometrar, sin nombre.
6. **Encuesta de detenciones al capataz** el mismo día (qué los paró: material, grúa, planos, otra cuadrilla) [V, herramienta «Foremen Delay Survey» en Serpell et al. 1996, citando a Oglesby et al. 1989].
7. **Cubicar lo producido** en el mismo período para tener HH/unidad.
8. **Informe por cuadrilla**: % TP/TC/TNC con su intervalo, desglose por código, causas de detención, 2-3 acciones (layout, abastecimiento, tamaño de cuadrilla).

### C. Tamaño de muestra
Fórmula para una proporción: **N = z² · p · (1 − p) / E²**, con z = 1,96 al 95 % y E el error absoluto en puntos [I, estadística estándar; APO usa una versión equivalente con «95 % y ±3-5 %», V].

| p esperado | Error E | N (z = 1,96) | N (z ≈ 2, versión clásica 4p(1−p)/E²) |
|---|---|---|---|
| 0,50 (no se sabe) | ±5 pts | 385 | 400 |
| 0,40 | ±5 pts | 369 | 384 |
| 0,25 (para medir el TNC) | ±5 pts | 289 | 300 |
| 0,50 | ±3 pts | 1.068 | 1.112 |
| 0,50 | ±10 pts | 97 | 100 |
[I, cálculo propio el 27-nov-2026]

Trampas: (1) «±5 %» **relativo** sobre un 25 % (es decir, ±1,25 puntos) exige ~4.600-4.800 observaciones; siempre decir si el error es en puntos o relativo [I, cálculo propio]. (2) Las observaciones de **la misma ronda** sobre una cuadrilla están correlacionadas (si falta material, paran todos): la confianza real es menor que la de la fórmula; por eso se reparten en días distintos [I]. (3) La CDT reconoce que partidas con **1-2 mediciones** le dieron productividades «aparentemente elevadas» por sesgo [V, CDT 2025 p. 4].

### D. Carta de balance de cuadrilla (CBC)
- **Qué es**: un gráfico de barras apiladas, una barra por trabajador (o por intervalo), coloreada por TP/TC/TNC, que muestra cómo se reparte el tiempo **dentro** de la cuadrilla [V, Toledo et al. 2025 p. 812 y fig. 8].
- **Para qué**: ver si la cuadrilla está **sobredotada** (un ayudante siempre en TC acarreando), si el cuello de botella es una persona o un equipo (la grúa), y rediseñar la secuencia. «Crew balance charts» aparece entre las herramientas del diagnóstico del marco de mejoramiento de la PUC [V, Serpell et al. 1996, fig. 3].
- **Intervalo**: en el caso chileno de Toledo et al., imágenes **cada 5 s** (12 por minuto) [V, p. 817]. En observación humana se usan intervalos de minutos [I].
- **Ojo con la escala**: la CBC «real» que publicó Toledo et al. para la tarea de paneles corresponde a **un solo trabajador** en una ventana de ~8,5 minutos (106 imágenes) [V, p. 816-817]. Es una prueba de concepto, no una medición de cuadrilla.

### E. «Método CDT» (2023-2025)
- Observaciones sistemáticas **continuas en períodos de 60 minutos** (no rondas aleatorias), clasificadas en cuatro categorías según un instructivo de la CDT de 2023 [V, CDT 2025 p. 2; el instructivo no lo encontré publicado, I].
- Jornada completa, observadores estudiantes de Ingeniería en Construcción de la UBB, 127 mediciones en 5 meses de 2024 en Biobío, datos pasados a planilla [V, pp. 1-2].
- Hallazgos que no están en las otras fichas: en la obra in situ, la **techumbre** fue la partida con más soporte (fabricación lejos del punto de instalación) y el **hormigón de losa** la de más tiempo que no agrega valor, por la logística de camiones mixer; la CDT describe inactividad con uso del celular en esas esperas [V, p. 6]. En la planta industrializada las detenciones autorizadas fueron < 1 % y las terminaciones siguen esperando material [V, pp. 4-5 y 8].

### F. Cuánto cuesta hacerlo a mano [I, estimación propia, no hay tarifa publicada]
- **Tiempo de observador**: 385-400 observaciones de una cuadrilla de 6 = 65-70 rondas. Con rondas aleatorias de 1-2 minutos cada una, caben en **1,5-3 jornadas** de un observador repartidas en varios días, más **medio día** de análisis y cubicación.
- **Quién lo hace en Chile**: memoristas y estudiantes en práctica (las mediciones CDT 2025 y las memorias USM), la oficina técnica, o consultoras de productividad [V para estudiantes, CDT 2025 p. 2; Caldera 2015 midió de lunes a viernes durante toda la jornada, §3.1].
- **Costo oculto**: el muestreo continuo tipo Caldera (513 y 355 mediciones en 3 meses, todos los días) ocupa a una persona casi a tiempo completo [V para el número de mediciones, citado en `rendimientos-mano-obra.md`; I para la dedicación].
- Por eso se hace poco: en 11 obras de 7 constructoras chilenas, solo 9 % estandarizaba procesos y 27 % medía el PCR [V, Salvatierra et al. 2015, ya en `lit-productividad-lean-chile.md`]; no encontré una medición equivalente de cuántas obras hacen muestreo del trabajo [I].

### G. Cómo automatizarlo con cámaras, y por qué la visión acierta poco en TC/TNC
| Problema | Evidencia | Consecuencia para Alertín |
|---|---|---|
| El TP de una tarea entrenada se detecta bastante | Paneles de moldaje: 34 de 47 imágenes TP (72 %) [V, Toledo et al. 2025 tabla 1] | Útil para «¿la cuadrilla estaba instalando?» en una tarea repetitiva |
| El TC casi no se detecta | 0 de 12 imágenes TC (cargar paneles) [V, misma tabla; fig. 7b: la postura de acarreo no se detectó] | No reportar TC automático sin revisión humana |
| El TNC no se clasifica | Lo que no está en la taxonomía de posturas se rotula como «no productivo» o «ausente» en el manual, y el algoritmo solo entrega «sin detección» [V, Toledo et al. 2025 p. 817] | «Sin detección» ≠ TNC: puede ser TC fuera de cuadro, oclusión o una postura no entrenada |
| El TC y el TNC dependen del **contexto**, no de la postura | Caminar con un panel es TC; caminar sin nada a más de 10 m es TNC; estar quieto puede ser esperar la grúa (TNC) o recibir instrucciones (TC) [I, derivado de las definiciones de Caldera 2015] | Una sola imagen no alcanza: hace falta secuencia, objeto en mano y evento de obra (grúa, camión) |
| El mAP de entrenamiento engaña | mAP 0,5 de 0,85-0,996 en entrenamiento contra 58 % de acierto en la medición real (34 de 59) [V, Toledo et al. 2025] | Validar siempre contra una CBC manual sobre el mismo set de imágenes |

**Diseño propuesto para Alertín** [I, propuesta, no probado en obra]:
1. **Asistencia, no reemplazo**: Alertín muestrea fotogramas a horas aleatorias de la cámara de faena ya instalada (o del 360 de recorrido), cuenta personas por zona y propone una clasificación; un humano confirma una muestra.
2. **Anonimizar en el borde**: difuminar rostros y no guardar identidades; el dato que sale es «cuadrilla de moldaje, losa piso 8, 10:42, 6 personas, 4 TP / 1 TC / 1 sin clasificar».
3. **Agregar siempre**: solo por cuadrilla, partida y franja horaria, con N mínimo (≥ 100 observaciones) antes de mostrar un porcentaje.
4. **Cruzar con eventos**: grúa ocupada, camión mixer atrasado, restricciones del lookahead, para explicar el TNC con causas y no con personas.
5. **Base legal**: la cámara se justifica por seguridad o por el proceso; la medición de productividad agregada es un uso secundario, previsto en el **Reglamento Interno de Orden, Higiene y Seguridad** e informado a los trabajadores [V para el criterio de finalidad, DT Ord. 2328/130; I para la recomendación de Reglamento Interno, citado por dictámenes posteriores según fuentes secundarias]. Con la Ley 21.719 de datos personales hay que revisar su vigencia antes de citarla (su entrada en vigor se postergó, I).

## Cómo lo usa Alertín en obra
- **Responder**: «¿Cuántas observaciones necesito para el TP de la cuadrilla de enfierradura con ±5 puntos?» (≈ 385-400) · «¿Qué es TC y qué es TNC?» · «¿Cómo armo una carta de balance?» · «¿El 48 % de TP de la CDT es bueno?» (remitir a la serie y al «no hay % típico»).
- **Alertar**: un porcentaje de TP calculado con menos de ~100 observaciones o con 1-2 mediciones por partida · una comparación entre obras con taxonomías distintas (3 contra 4 categorías, retrabajo como TP) · un informe que nombre o rankee trabajadores.
- **Proponer**: muestreo base antes de prometer mejoras de productividad, combinado con cubicación y encuesta de detenciones al capataz · CBC de la cuadrilla crítica del ciclo de losa cuando el ciclo se atrasa.
- **Calibrar expectativas** cuando un cliente pide «medir productividad con IA»: TP sí con revisión; TC y TNC no confiables todavía.

## Errores comunes y trampas
- **Llamar «productividad» al % de TP.** Es utilización de la jornada; productividad es producto por HH.
- **Cronometrar a una persona y llamarlo muestreo.** El muestreo es instantáneo, aleatorio y por categoría; el estudio de tiempos es otra técnica.
- **Rondas a hora fija** (siempre a las 10:00 y 15:00): sesgan hacia los momentos de colación, entrega de material o charla.
- **Confundir error relativo y absoluto** en el tamaño de muestra (factor 16 en el ejemplo del 25 %).
- **Mezclar taxonomías**: el 78-80 % de TP de Caldera (2015, retrabajo dentro de TP, mediciones continuas) no se compara con el 48 % de la CDT (cuatro categorías) ni con la serie DICTUC.
- **Usar el resultado para evaluar o sancionar personas.** Rompe la confianza, sube el efecto observador y choca con la doctrina DT sobre control de la actividad.
- **Tomar «sin detección» de la cámara como TNC.**

## Verificación adversarial
| Conclusión | Fuente que la contradice | Resolución |
|---|---|---|
| El muestreo sirve para mejorar productividad | Thomas (1981, 1991): relación débil o nula entre trabajo directo y productividad | Neve et al. (2020) halla relación significativa a nivel nacional; en obra, usar el muestreo para **encontrar pérdidas** y medir productividad con cubicación |
| Hay tres categorías TP/TC/TNC | CDT 2025 usa cuatro; la literatura nórdica usa DW/IW/WW | Reportar con la taxonomía declarada; para Chile, TP/TC/TNC + detención autorizada opcional |
| El retrabajo es TNC | Caldera (2015) lo codifica como TP | Peso despreciable en ese estudio; criterio Alertín: TNC |
| La visión puede medir TP/TC | Toledo et al. 2025: 0/12 en TC, sin TNC | Solo asistencia con validación humana |

## Incertidumbres / no verificado
- No leí Oglesby, Parker y Howell (1989) ni Serpell (2002) (libros); sus definiciones las tomo de quienes los citan.
- No encontré el instructivo CDT 2023 del «Método CDT».
- Thomas (1981, 1991) y Gouett et al. (2011): solo metadatos; el resumen está retenido por ASCE.
- No hay tarifa pública de un estudio de muestreo en Chile; el costo de la §F es estimación.
- El texto de los dictámenes DT posteriores a 2328/130 que exigen el Reglamento Interno no lo leí.

## Fuentes (consultadas el 27-nov-2026)
1. CDT, *Reporte: Medición de productividad: empresa industrializada v/s construcción in situ*, jun-2025, 11 pp. https://cms.cdt.cl/wp-content/uploads/2025/09/2-Informe-Tecnico_-REPORTE-MEDICION-DE-PRODUCTIVIDAD-EMPRESA-INDUSTRIALIZADA-VS-CONSTRUCCION-IN-SITU.pdf (T1 gremial)
2. Toledo, M. J., Lorca, M., y Mora, M. (2025). *Use of Computer Vision and Object Detection to Measure Construction Productivity Using Crew Balance Charts*. IGLC-33, pp. 810-821. https://doi.org/10.24928/2025/0184 · PDF https://www.iglc.net/papers/details/2360/pdf (T1)
3. Serpell, A., Alarcón, L. F., y Ghio, V. (1996). *A General Framework for Improvement of the Construction Process*. IGLC-4. https://www.iglc.net/papers/details/13/pdf (T1)
4. Caldera Le Clercq, F. (2015). *Propuesta y estudio de método de medición de productividad para obras civiles*, memoria UTFSM, §3.1 y tablas 5, 6, 14, 15. https://repositorio.usm.cl/bitstreams/cd422e5e-8260-4d07-b25f-cad6d94b6f85/download (T1 académica)
5. Caulef M., T. (c. 2004-2005). *Sistema de control de Horas Hombre y Productividad en un Proyecto de Edificación*, memoria UTFSM, §2.3.2 «El muestreo de trabajo». https://repositorio.usm.cl/bitstreams/4f83be63-df84-41b5-84ad-1a5f06d61a9c/download (T1 académica)
6. Lerche, J., Wandahl, S., y Neve, H. (2022). *Identifying the Impact on Labor Productivity From Design Choices Through Work Sampling*. IGLC-30, pp. 541-552. https://doi.org/10.24928/2022/0159 · PDF https://iglcstorage.blob.core.windows.net/papers/attachment-c6500cd6-9900-4631-a3e0-eb7b6a14e619.pdf (T1)
7. Neve, H., Wandahl, S., Lindhard, S., Teizer, J., y Lerche, J. (2020). *Determining the Relationship between Direct Work and Construction Labor Productivity in North America: Four Decades of Insights*. JCEM 146(9) 04020110. https://doi.org/10.1061/(ASCE)CO.1943-7862.0001887 · ficha https://vbn.aau.dk/da/publications/5e4d0fb5-34aa-46fc-b348-9a59d872cc72 (resumen leído; PDF bloqueado)
8. Thomas, H. R. (1991). *Labor Productivity and Work Sampling: The Bottom Line*. JCEM 117(3):423. https://doi.org/10.1061/(ASCE)0733-9364(1991)117:3(423) (metadatos)
9. Asian Productivity Organization, Lee, K. S., *Work sampling* (Productivity Methodologies, Tools and Techniques). https://apo-tokyo.org/wp-content/uploads/2014/07/pmtt_010.pdf (T2 institucional)
10. Dirección del Trabajo, Ord. N° 2328/130, 19-jul-2002, mecanismos de control audiovisual. https://www.dt.gob.cl/legislacion/1624/w3-article-63600.html (T1)

## Temas nuevos que abrió esta ficha (para el backlog)
- `encuesta-detenciones-capataz`: Foreman Delay Survey, formato chileno y cómo cruzarla con CNC del Last Planner.
- `videovigilancia-obra-derecho-laboral`: cámaras en faena, Ord. DT 2328/130 y posteriores, Reglamento Interno, Ley 21.719 (vigencia), anonimización.
- `metodo-cdt-medicion-productividad`: buscar el instructivo CDT 2023 y su taxonomía de cuatro categorías.
- `piloto-cbc-camara-faena`: protocolo de piloto de muestreo asistido por cámara con validación manual (N, anonimización, métricas de acuerdo).
