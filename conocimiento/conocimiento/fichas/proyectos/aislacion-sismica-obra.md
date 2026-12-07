# Aislación sísmica y disipación de energía en obra: tipos, NCh 2745 y NCh 3411, ensayos, montaje e interfaz
Área: proyectos · Fecha: 2026-11-27 · Confianza: media (metadatos INN de NCh 2745 y NCh 3411 leídos en el catálogo oficial; casos chilenos con fuente universitaria o de prensa mayor; criterios de ensayo leídos en un informe FHWA/MCEER de puentes que sirve de referencia pero no es la norma chilena; tolerancias y protección en obra son [I] porque las fija cada fabricante y cada especificación técnica) · Autor: Investigación asistida por IA · Sirve a: Alertín (preguntas de obra en edificios y hospitales aislados, checklist de montaje e interfaz)

Convención: [V] = leído el 27-nov-2026 en la fuente indicada. [I] = inferido, práctica de obra o fuente secundaria no leída completa: confirmar contra la especificación técnica (ET) del proyecto antes de usarlo hacia afuera. Para no repetir: la exigencia de aislación en los hospitales concesionados y la lista de hospitales DGC están en `fichas/proyectos/hospitales-concesiones.md`; la evidencia instrumental post 27F (Moroni 2012, aceleración de techo ~20 % del gemelo fijo) y los papers de aislación, en `fichas/ciencia/lit-sismica-edificios-chile.md` §D; NCh 433, DS 61 y el RPCE, en `fichas/normativa/nch433-sismica-metadatos.md`.

## En una frase
Un edificio aislado se apoya sobre aisladores (de goma con o sin núcleo de plomo, o deslizantes de péndulo friccional) que alargan su período y concentran el movimiento sísmico en una sola interfaz, y un edificio con disipadores (viscosos, metálicos, friccionales o un amortiguador de masa sintonizada en la azotea) absorbe energía dentro de la estructura; en Chile el diseño de lo primero se rige por NCh 2745 y lo segundo por NCh 3411, y en obra lo que más falla no es el aislador sino lo que lo rodea: la cota y la nivelación de las placas, la protección durante la faena, el foso que se llena de escombros y la cañería que cruza la interfaz sin conexión flexible.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Dos familias, dos normas.** NCh 2745 cubre el análisis y diseño de edificios con aislación sísmica, los elementos no estructurales soportados por ellos y los ensayos del sistema de aislación; excluye los edificios con disipadores en la superestructura [V, INN, alcance de NCh2745:2013 y :2022]. NCh 3411:2017 cubre el diseño **y la construcción** de edificios con sistemas pasivos de disipación (histeréticos o de fricción, que dependen del desplazamiento; viscosos o viscoelásticos, que dependen de la velocidad), y **no aplica a los amortiguadores de masa sintonizada (AMS/TMD)** [V, INN, alcance de NCh3411:2017].
2. **Ediciones vigentes (catálogo INN, 27-nov-2026):** NCh2745:2003 no vigente; **NCh2745:2013 en español, vigente** (80 págs., con la nota «visualización gratuita disponible en www.minvu.cl»); NCh2745:2022 **EN** vigente (91 págs., en inglés); **NCh3411:2017** vigente (49 págs., publicada el 27-jun-2017) [V, ecommerce.inn.cl]. Ojo: la edición «2022» del catálogo es en inglés; la que se compra en español es la de 2013 [V]. Si la 2022 EN cambia contenido técnico o solo traduce la 2013 no se pudo leer [I].
3. **No es obligatorio aislar por ley.** El DS 61 (diseño sísmico de edificios) no menciona la aislación ni la disipación [V, texto LeyChile idNorma 1034101 sin coincidencias para «aislaci» ni «disipa», 27-nov-2026]. Se aísla por decisión del mandante o por las bases (hospitales MOP/MINSAL) y, si se aísla, se diseña con NCh 2745. No se encontró el decreto MINVU que oficializa NCh 2745 o NCh 3411 [I: la nota «visualización gratuita en minvu.cl» del INN sugiere que NCh2745:2013 es norma oficial, sin decreto leído].
4. **Tipos de aislador que se ven en Chile:** goma de alto amortiguamiento (HDR), goma con núcleo de plomo (LRB), goma de bajo amortiguamiento (LDR) y deslizantes friccionales; la NCh2745-2003 ya traía ciclos fuerza-deformación de LDR, LRB, HDR y mecanismos friccionales en su comentario [V, índice de figuras C.6 a C.14 del borrador final de comité, abr-2003]. Una nota de la U. de Chile confirma núcleos de plomo, deslizadores friccionales, resortes y disipadores instalados en estructuras nacionales [V, Beauchef Magazine, 2021].
5. **Ensayos: prototipo antes de fabricar, producción a cada unidad.** NCh 2745 tiene un capítulo de ensayos requeridos para el sistema de aislación (prototipos, curvas fuerza-deformación, aprobación del sistema, propiedades de diseño) y otro de revisión de diseño y construcción [V, índice NCh2745-2003, cap. 13 y 14]. En la práctica internacional se ensayan al menos dos prototipos por tipo y **todas** las unidades de producción en compresión y en compresión-corte [V, MCEER-06-SP07 §5.3-5.4 y App. B].
6. **La interfaz es obra, no solo cálculo.** Todo lo que cruza el plano de aislación (escaleras, rampas, juntas, cañerías de agua, oxígeno, gas, electricidad) necesita detalle deslizante o flexible capaz de seguir el desplazamiento de diseño; los aisladores deben quedar accesibles para inspección visual periódica; el fabricante debe dar tolerancias de instalación y supervisar el montaje para que valga la garantía [V, OPS/PAHO, Smart technical guideline on base isolation in hospital design, 26-feb-2026].
7. **Costo:** la OPS estima que aislar un hospital encarece la construcción inicial **entre ~5 % y 15 %**, compensado en ciclo de vida por menos daño y menos tiempo fuera de servicio [V, PAHO 2026, T1 organismo internacional, cifra general, no chilena]. No se encontró una cifra chilena publicada de sobrecosto [I]; una memoria USM (2019) calcula que, para su caso, aislar se paga en costos de reparación desde un PGA ≈ 0,83 g [V resumen].

## Detalle técnico

### 1. Cómo funciona cada sistema (explicación propia)
| Sistema | Qué hace | Dónde va | Qué vigilar en obra |
|---|---|---|---|
| **Aislador elastomérico HDR** | Capas de goma de alto amortiguamiento intercaladas con láminas de acero: muy rígido en vertical, flexible en horizontal; alarga el período a 2 s o más | Bajo columnas o muros, entre la losa o pedestal inferior y la losa o viga superior | Daño a la goma (cortes, soldadura cercana, aceite, sol), placas de anclaje a nivel |
| **Aislador con núcleo de plomo (LRB)** | Igual que el anterior, con un cilindro de plomo que fluye y disipa energía | Ídem | Tapas que confinan el plomo (protegen el núcleo en transporte y montaje) [V, MCEER §6] |
| **Péndulo friccional / deslizador (FPS, doble cóncavo)** | Una articulación desliza sobre una superficie curva de acero inoxidable; el radio fija el período | Ídem; sirve para estructuras pesadas y grandes desplazamientos [V, PAHO] | Orientación correcta (superficie cóncava hacia abajo si así lo pide la ET), no desarmar en terreno, sellos contra contaminación [V, MCEER §7 para puentes: AASHTO 1999 recomienda instalar la superficie de inoxidable hacia abajo y no desarmar en terreno] |
| **Disipador viscoso** | Pistón con fluido; fuerza proporcional a la velocidad | Diagonales o «chevron» en la superestructura | Conexiones (pasadores, rótulas), fugas de fluido, protección de vástago |
| **Disipador metálico (ADAS, TADAS, BRB, placas de fluencia)** | Acero que fluye en ciclos y disipa; depende del desplazamiento | Diagonales, muros o vigas de acople | Soldaduras, pandeo, reemplazo después de un sismo fuerte |
| **Disipador friccional** | Placas que deslizan con una fuerza de roce calibrada | Diagonales o conexiones | Torque de pernos (fija la fuerza de deslizamiento) |
| **AMS / TMD (amortiguador de masa sintonizada)** | Una masa grande en la azotea, sobre aisladores o colgada, sintonizada con el modo del edificio | Azotea o piso de máquinas | Masa real vs. diseño, holguras para que la masa se mueva, accesos de mantención. **No lo cubre NCh 3411** [V INN] |

Período: un aislador busca llevar el período de un edificio bajo de 0,1-0,15 s a 2 s o más; Sarrazín afirma que así la energía que recibe el edificio puede ser hasta diez veces menor [V lo que dice el académico, Beauchef Magazine 2021; T2]. La UC (nota sin fecha, ~2015) habla de reducción «hasta ocho veces» con aisladores y de 40 % menos deformación con disipadores [V lo que dice la nota; cifras de difusión, no de diseño].

### 2. NCh 2745 y NCh 3411: metadatos y estructura (sin texto de la norma)
| Norma | Título (INN) | Edición | Estado | Págs. | ICS |
|---|---|---|---|---|---|
| NCh2745:2003 | Análisis y diseño de edificios con aislación sísmica | 29-may-2003 | No vigente | 87 | 91.080.01; 91.120.25 |
| NCh2745:2013 ES | Análisis y diseño de edificios con aislación sísmica | 25-oct-2013 | Vigente | 80 | ídem |
| NCh2745:2022 EN | Analysis and design of seismically isolated structures | 23-jun-2022 | Vigente | 91 | ídem |
| NCh3411:2017 | Diseño sísmico de edificios con sistemas pasivos de disipación de energía. Requisitos y métodos de ensayo | 27-jun-2017 | Vigente | 49 | ídem |
[V, ecommerce.inn.cl, 27-nov-2026]

Estructura de NCh 2745 (según el índice del borrador final de comité de abril-2003, que circula público; la 2013 puede haber cambiado la numeración) [V índice; contenido no leído]: criterio de selección y bases de diseño; estabilidad del sistema de aislación; procedimiento estático; procedimiento dinámico; carga lateral en elementos no estructurales soportados; **requisitos detallados del sistema de aislación**; fundaciones; **revisión de diseño y construcción**; **ensayos requeridos para el sistema de aislación** (prototipos, características fuerza-deformación, aprobación del sistema, propiedades de diseño). La 2003 declara haber tomado como referencia el Uniform Building Code, NCh 432 y NCh 433 [V preámbulo]. Participaron en el comité, entre otros, PUC, U. de Chile, USM, VMB, RCP, Arze Reciné y Marcial Baeza [V].

Lo que NCh 3411 agrega en su título y alcance [V INN]: requisitos **y métodos de ensayo** de disipadores, aplicación al diseño y la construcción, y la regla de borde de que si hay amortiguadores en la interfaz de un edificio aislado, los desplazamientos, velocidades y aceleraciones se calculan con NCh 2745. Sus conceptos pueden extenderse a puentes, plantas, instalaciones industriales y portuarias, que además cumplen su propia norma [V INN].

### 3. Ensayos de prototipo y de producción (qué pedir en obra)
Lo que la NCh 2745 exige en detalle no se pudo leer (texto INN pagado). Como referencia de práctica, el informe FHWA/MCEER «Seismic Isolation of Highway Bridges» (Buckle, Constantinou, Dicleli, Ghasemi, 2006) ordena así los ensayos [V, MCEER-06-SP07 §5.1-5.4, App. B; ojo: es para puentes, con AASHTO 1999]:
- **Caracterización** (del fabricante, una vez): efecto de carga axial, velocidad, desplazamiento, temperatura y recorrido acumulado.
- **Prototipo** (por proyecto, antes de fabricar la serie): típicamente **dos aisladores de tamaño real por tipo**; secuencia de ciclos a distintas fracciones del desplazamiento total de diseño (el primer ciclo a 1,0 mide las propiedades «vírgenes», sin scragging), ciclos repetidos para medir degradación, y un **ensayo de estabilidad** con carga vertical máxima y mínima al desplazamiento máximo. Un prototipo que falla se rechaza y no entra a la obra; uno que pasa puede usarse solo si además pasa el control de producción y lo aprueba el ingeniero.
- **Producción («proof test», a cada unidad):** (1) compresión sostenida **5 minutos a 1,5 veces la carga muerta más viva máxima**, revisando abultamientos de la goma, grietas o, en deslizantes, flujo del PTFE; (2) compresión con corte cíclico, comparando la **rigidez efectiva (Keff)** y la **energía disipada por ciclo (EDC)** con los valores de diseño. Criterio AASHTO 1999 citado: Keff de cada unidad dentro de ±20 % del diseño y del grupo dentro de ±10 %; EDC de cada unidad no menor en más de 25 % y del grupo en más de 15 %. El ejemplo de especificación del Apéndice B usa ±15 %.
- **Rotulado:** cada unidad ensayada lleva placa de acero inoxidable con **número de lote, fecha de fabricación, carga de diseño y número de contrato** en dos de sus cuatro caras [V, MCEER App. B].
Disipadores: NCh 3411 incluye métodos de ensayo propios [V título INN]; el detalle no se leyó [I].

Historia chilena de ensayos: los primeros prototipos de aisladores de goma de alto amortiguamiento (30 cm de diámetro, 30 capas de goma de 7 mm y 29 láminas de acero de 1 mm) se fabricaron en Chile por vulcanización por compresión y se ensayaron en el IDIEM entre 1988 y 1990 para un edificio de vivienda económica de cuatro pisos [V, memoria U. de Chile, Descouvieres 2016, resumen].

### 4. Montaje en obra: secuencia y puntos de control [I salvo donde se indica]
La OPS pide que el fabricante entregue especificaciones y **tolerancias de instalación** y que **supervise el montaje** para asegurar la garantía y el control de calidad [V, PAHO 2026]. No se encontró una fuente pública chilena con tolerancias numéricas: se piden por escrito al fabricante y al calculista antes de hormigonar el pedestal. Secuencia típica [I, práctica de obra]:
1. **Pedestal o losa inferior** con placa de anclaje y pernos embebidos: control topográfico de cota, posición en planta y planitud antes y después del hormigonado.
2. **Mortero de nivelación (grout)** bajo la placa inferior: sin vacíos, para que el aislador apoye en toda su superficie; los proveedores de grout ofrecen sistemas específicos para aisladores con «95 %+ de área efectiva de apoyo» (vendedor) [V, ficha Five Star, 2022].
3. **Recepción del aislador:** placa de identificación, protocolo de ensayo de producción de esa unidad, inspección visual (sin cortes, sin abultamientos, tapas del plomo intactas), almacenamiento a la sombra y lejos de aceites y solventes. La OPS señala que proteger los aisladores de sol, agua, ozono y roedores alarga su vida [V, PAHO].
4. **Montaje y apernado** con el torque de la ET; verificación de verticalidad del eje y nivel de la placa superior.
5. **Protección durante la faena:** sin soldar ni oxicortar cerca de la goma sin pantalla térmica; cubrir contra lechada del hormigón de la losa superior; no usar el aislador para apoyar alzaprimas ni cargas no previstas; bloqueos temporales solo si los define el calculista y con registro de su retiro [I].
6. **Losa o vigas sobre aisladores** y retiro de bloqueos temporales según secuencia del calculista [I].
7. **Foso perimetral (junta de aislación)** limpio de tierra, escombros, moldajes y alzaprimas en todo su ancho y profundidad; tapajuntas que permitan el movimiento [I, basado en el principio de PAHO de dejar holguras sísmicas alrededor].
8. **Protección contra fuego** de los aisladores si la ET la exige (frecuente cuando el nivel de aislación es ocupable o estacionamiento) [I].
9. **Inspección antes de recepción:** todas las unidades accesibles, rotuladas y registradas; foso libre; todas las conexiones flexibles instaladas.

### 5. Interfaz con instalaciones y arquitectura
La OPS lista lo que hay que revisar: juntas de dilatación, escaleras y rampas que pueden necesitar detalles deslizantes y flexibles, y líneas eléctricas, de agua y de oxígeno con conexiones flexibles que acepten el desplazamiento del aislador [V, PAHO 2026]. En obra eso se traduce en [I salvo donde se indica]:
- **Cañerías** (agua, alcantarillado, gas, gases clínicos, red húmeda y seca): conexión flexible certificada para el desplazamiento total máximo en cualquier dirección, con su soportación en el lado correcto de la junta.
- **Electricidad y datos:** bucles de cable con holgura, nunca canalización rígida cruzando.
- **Ascensores:** foso colgado de la superestructura o plano de aislación bajado localmente [I].
- **Escaleras y rampas:** apoyo deslizante en un extremo.
- **Fachadas, pisos y cielos en el perímetro:** tapajuntas y cubrejuntas que no se traben.
- **Daño no estructural con aislación:** igual existe si los elementos no se diseñan para las aceleraciones de piso; ver la memoria USM 2025 citada en `hospitales-concesiones.md` [V allá].
Una tesis de la UNAB registra una inspección técnica de las juntas entre la parte de base fija y la aislada del Hospital Militar de La Reina, construido por OHL con diseño de aislación de SIRVE [I, solo metadatos del repositorio vistos en buscador; el repositorio responde 403].

### 6. Edificios chilenos con aislación o disipación (con fuente)
| Edificio | Año | Sistema | Fuente |
|---|---|---|---|
| Comunidad Andalucía, Santiago Sur (vivienda social, 4 pisos; uno aislado y su gemelo sin aislar, ambos con acelerógrafos) | 1992 | Aisladores de goma desarrollados en la U. de Chile con Corvi; primer edificio aislado del país | [V, Beauchef Magazine 2021; T2] |
| Clínica UC San Carlos de Apoquindo | pre 2004 | Aislación basal; origen de SIRVE | [I, Cooperativa 2008 vía buscador; de la Llera et al. 2004 solo metadatos] |
| Hospital Militar de La Reina | inaugurado 27-abr-2009 | Aisladores sísmicos | [V, Beauchef Magazine 2021 lo nombra; fecha de inauguración en EcuRed vía buscador, T3] |
| Torre Titanium La Portada, Las Condes | s/f (año no verificado) | Disipadores de energía distribuidos en altura | [V, nota UC ~2015 la lista; tipo metálico según tesis UCSC, I] |
| Hospitales La Florida, Antofagasta, Maipú; viviendas sociales 26 de Septiembre (Santa Cruz); Centro de Innovación UC; muelle Puerto Coronel | 2010-2015 | Proyectos SIRVE (aislación o disipación, sin detalle por obra) | [V, nota UC ~2015] |
| Edificio Parque Araucano (oficinas, 22 pisos + 6 subterráneos) | 2006 | Dos AMS (160 t c/u según SIRVE; 150 t según Breschi y Castillo) | [V, Lobos 2015 tabla II-1 citando sirve.cl; discrepancia de masa] |
| Geocentro Agustinas (36 pisos), Cerro Colorado Torre B (15), Las Condes Capital (19), Jardines de Infante (22) | 2010-2011 | Dos AMS de 100 a 200 t c/u; reducción de respuesta declarada 15-35 % (vendedor) | [V, Lobos 2015 tabla II-1 citando sirve.cl] |
| Puentes Marga Marga (Viña del Mar) y Amolanas (Ruta 5 Norte) | s/f | Aisladores | [V, Beauchef Magazine 2021] |

Cuántos hay: de 13 edificios con protección sísmica antes del 27F a 112 en feb-2017 (19 hospitales, 37 residenciales, 32 oficinas, 13 industriales, 7 educación, 3 templos; 10 aún en diseño), según Juan Carlos de la Llera (UC) [V, Diario Financiero, 23-feb-2017; T2, dato de 2017]. «Más de 100 edificios en Santiago» con aisladores [V, Beauchef Magazine 2021]. No se encontró un catastro oficial actualizado [I].

### 7. Costos relativos
| Dato | Valor | Fuente |
|---|---|---|
| Sobrecosto inicial de aislar un hospital | ~5 % a 15 % | [V, PAHO 2026, general internacional] |
| Umbral en que aislar se paga en reparaciones (caso de estudio) | PGA ≈ 0,83 g | [V, Salgado 2019, memoria USM, resumen] |
| Sobrecosto chileno típico en edificio habitacional | Sin fuente pública | [I: no usar cifra] |
Lo que mueve el costo en obra [I]: losa o vigas adicionales sobre aisladores (diafragma de aislación), pedestales, foso perimetral y muros de contención, conexiones flexibles de instalaciones, ensayos de prototipo (a veces en el extranjero, con plazo), supervisión del fabricante y protección contra fuego.

## Cómo lo usa Alertín en obra
- **Checklist de montaje por aislador** (una fila por unidad en el modelo o planilla): ID y lote, protocolo de producción adjunto y dentro de criterio, cota y nivel de placas medidas, grout sin vacíos, torque registrado, foto antes y después de la losa superior, protección instalada, bloqueo temporal retirado (si lo hubo).
- **Checklist de interfaz antes de cerrar losas y antes de recepción:** foso libre en todo el perímetro (foto por tramo), cada cañería, ducto y bandeja que cruza la junta con conexión flexible aprobada por el calculista, escaleras y ascensores con su detalle, tapajuntas instalados.
- **Alertas:** «se va a soldar a menos de X m de un aislador» (X lo fija la ET), «foso con material acopiado», «aislador recibido sin protocolo de producción», «instalación cruzando la junta sin flexible», «hospital aislado: la red de oxígeno cruza la interfaz».
- **Sensores que podría leer:** topografía de cota y nivel de placas; fotos 360 del nivel de aislación; trazadores o reglas de desplazamiento en la interfaz para registrar el máximo después de un sismo [I]; acelerómetros sobre y bajo la interfaz como en Comunidad Andalucía [V caso] para comparar respuesta; inspección visual periódica de goma (agrietamiento por ozono, abultamientos) y de deslizantes (lubricación, desgaste, corrosión) [V, PAHO].
- **Preguntas que responde:** qué norma rige un edificio con disipadores vs. uno aislado, si un TMD cae bajo NCh 3411 (no), qué ensayos pedir al fabricante, qué revisar después de un sismo fuerte (la OPS pide inspeccionar si hay que reemplazar o recentrar aisladores) [V].

## Errores comunes y trampas
1. **Decir que la aislación es obligatoria por norma.** No: el DS 61 no la trata; es decisión del mandante o exigencia de bases. Si se usa, NCh 2745 rige el diseño.
2. **Citar «NCh 2745:2022» como la versión en español.** La 2022 del INN es la edición en inglés; la española vigente es 2013 [V INN]. Corrige lo dicho en `hospitales-concesiones.md` («ediciones 2003 y 2022»), que es incompleto.
3. **Meter el AMS/TMD dentro de NCh 3411.** Su alcance lo excluye expresamente [V INN].
4. **Usar las cifras de difusión («hasta 10 veces», «hasta 8 veces», «40 %») como dato de diseño.** Son declaraciones de académicos y empresas; el desempeño lo da la memoria de cálculo.
5. **Aplicar los criterios de AASHTO/MCEER como si fueran chilenos.** Son de puentes en EE. UU.; sirven para saber qué preguntar, no como requisito.
6. **Creer que aislado = sin daño no estructural.** Las aceleraciones de piso igual dañan cielos, tabiques y redes si no se diseñan.
7. **Llenar el foso con escombro o tierra, o pasar una cañería rígida.** Anula el sistema justo donde concentra el movimiento [I con base PAHO].
8. **Dar por buenas las masas de AMS de una sola fuente:** Parque Araucano figura con 160 t (SIRVE vía Lobos) y 150 t (Breschi y Castillo).
9. **Error de fecha en una fuente:** la tesis de Lobos (2015) escribe «27/03/2010» para el terremoto del Maule; es 27-feb-2010.

### Verificación adversarial
| Conclusión | Fuente que contradice o matiza | Resolución |
|---|---|---|
| NCh2745 vigente en español es la 2013 | `hospitales-concesiones.md` habla de «2003 y 2022» | El catálogo INN muestra 2003 no vigente, 2013 ES vigente y 2022 EN vigente; la ficha de hospitales queda incompleta, no falsa |
| Más de 100 edificios protegidos | DF 2017 (112, todo Chile, incluye disipadores) vs. Beauchef 2021 («más de 100 en Santiago», aisladores) | Son universos distintos; citar ambos con su alcance y fecha; no hay catastro oficial |
| Sobrecosto 5-15 % | Sin fuente chilena | Se usa solo como rango internacional de la OPS para hospitales |
| Criterios de producción ±20/±10 % | Apéndice B del mismo informe usa ±15 % | Dependen de la especificación; se pide la ET del proyecto |

## Fuentes (URL, fecha de consulta)
1. INN, NCh3411:2017, ficha de catálogo con alcance: https://ecommerce.inn.cl/nch3411201753337 · 27-nov-2026 (T1 metadatos).
2. INN, NCh2745:2013 ES: https://ecommerce.inn.cl/nch27452013-es45896 · 27-nov-2026 (T1 metadatos).
3. INN, NCh2745:2022 EN: https://ecommerce.inn.cl/nch27452022-en82015 · 27-nov-2026 (T1 metadatos).
4. INN, NCh2745:2003 (no vigente): https://ecommerce.inn.cl/nch2745200344575 · 27-nov-2026 (T1 metadatos).
5. NCh2745-2003, versión final de comité (abr-2003), solo preámbulo e índice: https://ingenieria-civil.github.io/chile/normas/NCh2745_2003.pdf · 27-nov-2026 (copia no oficial; no se copia texto).
6. LeyChile, DS 61 (V. y U.) 2011, idNorma 1034101 (sin menciones a aislación ni disipación): https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=1034101 · 27-nov-2026 (T1).
7. OPS/PAHO, «Smart technical guideline on base isolation in Hospital Design», 26-feb-2026: https://www.paho.org/sites/default/files/2026/04/smart-technical-guideline-baseisolation-hospitals-26-02-2026.pdf · 27-nov-2026 (T1 organismo internacional).
8. Buckle, Constantinou, Dicleli, Ghasemi, «Seismic Isolation of Highway Bridges», MCEER-06-SP07 (FHWA), 21-ago-2006, §5 y App. B: https://www.eng.buffalo.edu/mceer-reports/06/06-SP07.pdf · 27-nov-2026 (T1 técnico, puentes EE. UU.).
9. C. Espinoza, «Mauricio Sarrazín, gestor de los primeros experimentos sobre aislación sísmica en Chile», Beauchef Magazine (FCFM U. de Chile), PDF de jul-2021: https://revistasdex.uchile.cl/index.php/bm/article/download/2509/2444/9135 · 27-nov-2026 (T2).
10. C. Descouvieres V., «Registro del estudio pionero en Chile de aisladores sísmicos elastoméricos para aplicación en edificios de baja altura», U. de Chile, 2016: https://repositorio.uchile.cl/handle/2250/143351 · 27-nov-2026 (T2 académica).
11. Diario Financiero, «Edificios con protección sísmica en Chile se dispararon ocho veces desde el 27F», 23-feb-2017: https://www.df.cl/empresas/infraestructura-inmobiliaria/edificios-con-proteccion-sismica-en-chile-se-dispararon-ocho-veces-desde · 27-nov-2026 (T2).
12. UC, «Tecnología antisísmica made in Chile se abre al mercado mundial» (sin fecha visible, ~jun-2015): https://www.uc.cl/noticias/foto-tecnologia-antisismica-made-in-chile-se-abre-al-mercado-mundial/ · 27-nov-2026 (T2, institución con interés en SIRVE).
13. D. Lobos U., «Reducción en la respuesta sísmica del edificio Santiago Norte a través del uso de un AMS compuesto por la losa de azotea», Magíster PUC, abr-2015, tabla II-1: https://masterieg.uc.cl/wp-content/uploads/2022/04/2015-04_DARÍO_LOBOS_UBERUAGA.pdf · 27-nov-2026 (T2; la tabla cita sirve.cl, vendedor).
14. C. Salgado T., «Comparación a nivel de costos de reparación entre una estructura con aislación sísmica y una de base fija», USM, nov-2019: https://repositorio.usm.cl/handle/123456789/61187 · 27-nov-2026 (T2 académica).
15. Five Star Products, «Seismic Base Isolator Grouting», ficha 2022: https://www.fivestarproducts.com/wp-content/uploads/2023/11/Flyer-SeismicBaseIsolatorGrouting-na13320eng-rA.pdf · 27-nov-2026 (vendedor).
16. de la Llera, Lüders, Leigh & Sady (2004), EESD, 10.1002/eqe.360 (solo metadatos en Semantic Scholar; resumen retenido por la editorial) · 27-nov-2026.
17. Repositorio UNAB, tesis sobre juntas de dilatación en edificios aislados (HOSMIL): https://repositorio.unab.cl/items/0ba5dbda-37bd-403e-ad62-42b0685b1d49 · 27-nov-2026 (403; solo vista en buscador).

## Temas nuevos que abrió esta ficha (para el backlog)
- `conexiones-flexibles-interfaz-aislacion` (oficio): fichas técnicas de flexibles para agua, gas, gases clínicos y red seca; desplazamientos certificados; quién los aprueba (P1).
- `proteccion-fuego-aisladores` (normativa/oficio): exigencias de resistencia al fuego en el nivel de aislación y soluciones del Listado Oficial MINVU (P2).
- `inspeccion-post-sismo-edificios-aislados` (oficio): qué revisar en aisladores y disipadores tras un sismo fuerte, recentrado, reemplazo y registro de desplazamientos (P1).
- `oficializacion-nch2745-nch3411` (normativa): buscar el decreto MINVU que las declara oficiales y si la 2022 EN cambia contenido técnico (P2).
- `amortiguadores-masa-sintonizada-chile` (proyectos): catastro de AMS en edificios chilenos y su desempeño en 2010-2015 (P2).
