# Monitoreo con sensores en obra y en edificios: vibraciones, geotecnia, madurez del hormigón, polvo y sismo
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (lo legal chileno de material particulado, DS 12/2022 y DS 12/2011 del MMA, está leído en LeyChile; el procedimiento de madurez está leído en TxDOT Tex-426-A, que remite a ASTM C1074; las fichas de vendedor de Geokon, Worldsensing y Leica están leídas y marcadas «(vendedor)»; **los umbrales de DIN 4150-3 y BS 7385-2 van [I]: son normas de pago no leídas hoy**; los umbrales leídos de vibración están en Caltrans 2020, citados en `relacion-vecinos-danos-obra`; los costos son [I] sin cotización) · Autor: Investigación asistida por IA · Sirve a: Alertín (dominio de sensores del gateway), especialista openBIM, hardware, revisión legal

Convención: [V] = leído en la fuente el 27-nov-2026 (documento y sección). [I] = inferido, práctica de obra o fuente secundaria: confirmar antes de usarlo hacia afuera o para decidir. «(vendedor)» = cifra del fabricante.

**Para no repetir.** Esta ficha junta los instrumentos y cómo Alertín los leería. No repite: la literatura de SHM sísmico chileno (Coquimbo, CSN, temperatura-frecuencia) que está en `fichas/ciencia/lit-sismica-edificios-chile.md`; el proyecto de socalzado, anclajes y su control (MINVU 2025 §9.5, caso Beauchef con inclinómetros) en `fichas/oficio/socalzado-pilas-anclajes.md`; piezómetros, caudal y turbidez del agotamiento en `fichas/proyectos/napa-freatica-agotamiento-obra.md`; la tabla de Caltrans 2020 (PPV por tipo de edificio), testigos de yeso, catastro previo y BRE en `fichas/proyectos/relacion-vecinos-danos-obra.md`; sonómetros y límites del DS 38 en `fichas/normativa/ds38-ruido-construccion.md`; probetas, testigos y temperatura del hormigón fresco en `fichas/oficio/control-hormigon-ensayos-nch.md` y `moldajes-y-hormigon.md`; sílice y vibración ocupacional en `fichas/normativa/ds594-condiciones-sanitarias.md`.

## En una frase
Una obra puede tener una docena de sensores que miden cosas muy distintas (velocidad de vibración en la casa vecina, giro de una pila, presión del agua, carga de un anclaje, temperatura dentro de una losa, polvo en el deslinde, aceleración en un sismo) y Alertín puede leerlos todos por el gateway y compararlos contra **umbrales que fija un especialista antes de empezar**, pero nunca decide: avisa al calculista, al mecánico de suelos, al ingeniero de entibación o al prevencionista con el dato, la tendencia y la evidencia, y deja que ellos resuelvan.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Sin umbral firmado no hay alerta.** Cada instrumento necesita una línea base (lecturas antes de excavar, demoler o bombear) y umbrales de dos o tres niveles (verde, amarillo = alerta, rojo = alarma) definidos por el proyecto. Es el «método observacional» de la geotecnia: diseñar con lo más probable, medir y tener un plan de acción por nivel [I; Peck 1969, *Géotechnique* 19(2), [V metadatos Crossref]]. Alertín compara contra esos números; si no existen, la alerta que da es «falta el umbral» y se lo pide al especialista.
2. **No hay norma chilena de vibraciones de construcción con umbrales de daño** [I, búsqueda en LeyChile y MINVU sin resultado; ver `relacion-vecinos-danos-obra`]. Se usan DIN 4150-3 (Alemania), BS 7385-2 (Reino Unido) o Caltrans/FTA (EE. UU.), y el proyecto elige una y la escribe. El descriptor de daño es la **velocidad peak de partícula (PPV, mm/s) junto con su frecuencia**; un mismo PPV es más dañino a baja frecuencia [I].
3. **La tendencia vale más que el valor.** Un inclinómetro que se mueve 2 mm en un mes y 2 mm en un día es el mismo número con dos riesgos distintos. Alertín reporta valor, velocidad de cambio y comparación con la lectura anterior [I].
4. **El polvo tiene norma de aire, no de emisión de obra.** Los límites de MP10 (130 µg/m³N en 24 h, 50 anual; DS 12/2022 MMA) y MP2,5 (50 µg/m³ en 24 h, 20 anual; DS 12/2011 MMA) se evalúan en estaciones oficiales (EMRP) con métodos de referencia de la USEPA o equivalentes, no con un sensor láser en el cierre de la obra [V, LeyChile, leído 27-nov-2026]. Un sensor barato sirve como alerta interna para regar o parar un corte, no para probar cumplimiento ni para acusar a nadie.
5. **La madurez estima resistencia solo con curva calibrada para esa mezcla.** Un sensor de temperatura embebido calcula «madurez» (temperatura × tiempo) y la curva resistencia-madurez del laboratorio la convierte en MPa estimados; si cambia el cemento, el árido, un aditivo o la razón a/c en más de 0,05, la curva ya no sirve [V, TxDOT Tex-426-A §2.1.4, dic-2023, que complementa ASTM C1074]. El descimbre lo autoriza el calculista, no el sensor.
6. **El sensor de bajo costo no reemplaza al instrumento de referencia.** Un MEMS de USD 20 sirve para detectar que hubo un evento y su orden de magnitud; la medición que se presenta ante un vecino, un juez o la SMA se hace con un sismógrafo de vibraciones calibrado o un sonómetro clase 1-2 certificado por el ISP [I para vibración; V para ruido, ver DS 38].
7. **Los datos de estos sensores no son personales**, salvo cámaras o tags de personas. Pueden pasar por el bus de Alertín como `datos_personales: ninguno` (ver `arquitectura/ARQUITECTURA-AGENTE.md` §1.3).
8. **La alarma física no pasa por el LLM.** Si un nivel rojo requiere sirena o detener una faena (por ejemplo, un anclaje que pierde carga rápido), la regla vive en el gateway o en el datalogger del instrumento; Alertín registra, explica y avisa (ARQUITECTURA-AGENTE §1.2, «Alarma de vida»).

## Detalle técnico

### 1. Cómo llegan los datos a Alertín
La instrumentación geotécnica profesional casi nunca habla MQTT directo: el sensor (cuerda vibrante, MEMS, extensómetro) va a un **datalogger** del fabricante que lo lee y lo manda a la **nube del fabricante**; Alertín tiene tres puertas [I salvo marca]:

| Puerta | Cuándo | Cómo | Riesgo |
|---|---|---|---|
| API o exportación de la nube del fabricante (vendedor) | Instrumentación contratada a una empresa de monitoreo | Lectura periódica (cada 10-60 min) o webhook, si existe | La API puede no existir o costar extra; preguntar antes de prometer |
| Datalogger al gateway por RS-485 / **Modbus RTU** o **4-20 mA** | Sensores industriales en la obra | El gateway lee registros Modbus o la corriente y publica en MQTT (Sparkplug B) | Escalar bien la señal: 4 mA = cero de escala, 20 mA = fondo; < 3,6 mA suele indicar cable cortado [I] |
| Nodo **LoRaWAN AU915** o MQTT nativo | Sensores propios de bajo costo (MEMS, temperatura, PM) | Directo al gateway LoRaWAN de la obra | Calibración propia; validez solo interna |

Ejemplos de vendedor leídos: Geokon ofrece dataloggers para sus piezómetros de cuerda vibrante con salida **LoRa (serie 8910), celular (8921), Wi-Fi (8930), local (8940), satelital (8951)** y multicanal Campbell CR6 (8600) [V vendedor, geokon.com/4500-Series, 27-nov-2026]. Worldsensing Loadsensing lee sensores de cuerda vibrante (1, 2 y 6 canales), analógicos y digitales (**RS-485, SDI-12**, TDR, contador de pulsos) e inclinómetros propios, con alcance de radio **hasta 15 km** y batería **hasta 25 años** (vendedor); su página no menciona API ni MQTT [V vendedor, worldsensing.com/product/loadsensing, 27-nov-2026].

**Propuesta de dominio para el bus [I, propuesta para equipo de hardware/desarrollo web, no decidida]:** hoy ARQUITECTURA-AGENTE §1.3 tiene `sismo`; los demás instrumentos caben en un dominio `monitoreo` con cuerpo mínimo `instrumento_id, tipo` (vibracion, inclinometro, piezometro, extensometro, fisurometro, celda_carga, prisma, madurez, pm, ruido, humedad), `magnitud`, `valor`, `unidad`, `linea_base`, `nivel` (verde/amarillo/rojo según umbral del proyecto), `umbral_ref` (documento y versión que fija el umbral) y `responsable_rol`. Quien confirma: el especialista del instrumento. Así `fuente` sumaría `datalogger_geotecnico` y `sensor_ambiental`.

### 2. Tabla por instrumento
Rangos y precisiones de vendedor cuando están leídos; si no, [I] de práctica. Costos [I], orden de magnitud sin IVA ni instalación, **sin cotización hoy**.

| Instrumento | Qué mide | Rango y precisión típicos | Salida típica | Costo [I] | Umbral típico (fuente) | Quién decide |
|---|---|---|---|---|---|---|
| **Sismógrafo de vibraciones / geófono triaxial** (monitor de obra) | PPV en 3 ejes (mm/s) y frecuencia dominante | Geófonos hasta ~250 mm/s, resolución del orden de 0,01-0,1 mm/s [I] | Nube del fabricante (vendedor), celular; algunos exportan CSV | USD 3.000-8.000 por equipo, o arriendo mensual [I] | DIN 4150-3 / BS 7385-2 / Caltrans, el que fije el proyecto (§3) | Ingeniero estructural del proyecto + jefe de obra (detener o cambiar el equipo vibrante) |
| **Acelerómetro MEMS** (bajo costo) | Aceleración triaxial (g) | ±2 a ±8 g, ruido de decenas de µg/√Hz en los buenos (ADXL355) [I, hoja de datos no leída hoy] | SPI/I²C a un ESP32 → MQTT | USD 5-60 [I, research/02 §4] | Para sismo: el del protocolo de la obra; para vibración: solo indicativo | Jefe de obra (activa protocolo post-sismo); el calculista decide la inspección |
| **Acelerógrafo de movimiento fuerte** (edificio terminado) | Aceleración en base y pisos, PGA, deriva estimada, frecuencias propias | Rango ±2 a ±4 g, 24 bits [I] | Formatos sísmicos (miniSEED), FDSN | USD 1.000-6.000 por punto [I]; Raspberry Shake RS3D USD 955-1.405 (vendedor, research/02) | No hay umbral legal; el calculista define qué cambio de frecuencia o deriva gatilla inspección (ver `lit-sismica-edificios-chile` §Coquimbo) | Calculista / dueño del edificio |
| **Inclinómetro de sondeo** (tubería ranurada en pila o terreno, lectura con sonda) | Perfil de desplazamiento horizontal en profundidad | Lecturas cada 0,5-1 m; precisión del sistema del orden de ±1-2 mm en 30 m [I] | Manual (sonda + lector), se sube como archivo | Sonda y lector USD 15.000-25.000; tubería por metro [I] | Desplazamiento del proyecto de entibación (alerta y alarma, mm) | Ingeniero de entibación / mecánico de suelos |
| **Inclinómetro in situ** (cadena de MEMS fija en la tubería) | Mismo perfil, continuo | ±10° a ±30° de rango, resolución de segundos de arco [I] | Digital RS-485 / datalogger / LoRa (vendedor) | USD 1.500-3.000 por sensor de la cadena [I] | Ídem, más velocidad (mm/día) | Ídem |
| **Inclinómetro de pared (tiltmeter)** | Giro de un muro vecino, pila o viga (°, mm/m) | ±10-15°, resolución del orden de 0,001° [I] | Inalámbrico LoRa o propietario (vendedor) | USD 500-1.500 [I] | Giro admisible del proyecto; distorsión angular típica de daño en edificios del orden de 1/300-1/500 [I, literatura clásica de asentamientos no releída hoy] | Ingeniero de entibación / calculista del vecino si interviene |
| **Piezómetro** (Casagrande abierto o de cuerda vibrante) | Nivel o presión de agua (kPa) | Cuerda vibrante: rangos 70 kPa a 20 MPa, exactitud **±0,1 % F.S.**, resolución 0,025 % F.S., termistor incluido (vendedor) [V, Geokon 4500] | Datalogger (LoRa, celular, Wi-Fi) o lector manual (vendedor) | USD 300-800 por sensor + datalogger [I] | Cota objetivo del plan de agotamiento (ver `napa-freatica-agotamiento-obra`) | Mecánico de suelos; apagado de bombas con acta del calculista |
| **Extensómetro** (de varillas en sondaje, o de cuerda vibrante en superficie) | Asentamiento o deformación entre puntos (mm, µε) | Resoluciones de 0,01-0,1 mm [I] | Cuerda vibrante / datalogger | USD 500-3.000 [I] | Asentamiento del proyecto | Mecánico de suelos / calculista |
| **Fisurómetro** (placas con retícula o digital con potenciómetro/LVDT) | Apertura y corrimiento de una fisura (mm) | Placa: lectura visual ~0,5 mm; digital: 0,01-0,1 mm [I] | Visual con foto / analógico o digital a datalogger | Placa USD 10-40; digital USD 200-600 [I] | Que crezca en el tiempo (BRE; ver `relacion-vecinos`) | Calculista; perito si hay reclamo |
| **Celda de carga en anclaje** (anular, de cuerda vibrante o hidráulica) | Carga del tendón (kN) en el tiempo | Rango según anclaje (Santiago 1.000-1.800 kN según `socalzado`), exactitud del orden de ±0,5-1 % F.S. [I] | Cuerda vibrante a datalogger | USD 2.000-5.000 por celda [I] | Pérdida de carga respecto del bloqueo, fijada por el proyecto [I] | Ingeniero de entibación / calculista |
| **Estación total robótica + prismas** | Coordenadas 3D de prismas en pilas, vigas, vecinos y vereda | Puntería de medio segundo de arco (vendedor), ATR hasta 3.000 m (vendedor) [V, Leica Nova TM60, 27-nov-2026]; exactitud práctica en obra urbana del orden de 1-2 mm [I] | Software del fabricante (Leica GeoMoS) y equipo de comunicación (ComBox60) (vendedor) | USD 40.000-80.000 la estación; o servicio de topografía [I] | Desplazamiento y asentamiento del proyecto de entibación | Ingeniero de entibación / mecánico de suelos |
| **Sensor de madurez** (termistor o termocupla embebido en la losa) | Temperatura del hormigón en el tiempo → madurez → resistencia estimada | Exactitud del registrador **±1 °C**, verificada a 3 temperaturas (por ejemplo 5, 25 y 45 °C) antes del proyecto y al menos una vez al año [V, TxDOT Tex-426-A §2.1.1] | Bluetooth a una app o LoRa/celular a nube (vendedor) [I] | USD 50-150 por sensor desechable [I] | Resistencia para descimbre o tensado que fija el calculista | Calculista (descimbre, postensado); oficina técnica registra |
| **Humedad** (ambiente, o relativa dentro de la losa) | % HR ambiente para curado; HR en losa antes de pavimentos | ±2-3 % HR [I] | MQTT / LoRaWAN | USD 20-300 [I] | Del proveedor del pavimento o del ITO; método común ASTM F2170 [I, no leído] | ITO / jefe de terminaciones |
| **Material particulado** (sensor láser de bajo costo) | MP10 y MP2,5 (µg/m³) | Indicativo; no es método de referencia (§5) | MQTT / LoRaWAN / nube | Módulo USD 20-60; estación USD 300-2.000 [I] | Alerta interna; normas MP10 y MP2,5 como contexto (§5) | Prevencionista / administrador de obra (medidas OGUC 5.8.3) |
| **Sonómetro / sensor de ruido** | Nivel de presión sonora | Ver `ds38-ruido-construccion` | — | — | DS 38 | Administrador de obra; mediciones legales por ETFA/SMA |

### 3. Vibraciones: los umbrales extranjeros que se usan
Lo leído hoy está en `relacion-vecinos-danos-obra` (Caltrans 2020, Tabla 19: por ejemplo, residencial antiguo 12,7 mm/s transitorio y 7,6 mm/s continuo; edificios frágiles 5,1 y 2,5 mm/s) [V allí]. Lo que suele aparecer en las especificaciones de proyectos y en las empresas de monitoreo es DIN 4150-3. Sus valores de referencia más citados, **no leídos en la norma hoy (es de pago, edición vigente 2016 [I])**, son [I, de uso corriente; confirmar con el ejemplar del proyecto]:

| DIN 4150-3, vibración de corta duración, en la fundación | < 10 Hz | 10-50 Hz | 50-100 Hz | Último piso, horizontal |
|---|---|---|---|---|
| Línea 1: comerciales, industriales | 20 mm/s | 20-40 | 40-50 | 40 |
| Línea 2: viviendas y similares | 5 | 5-15 | 15-20 | 15 |
| Línea 3: sensibles o patrimoniales | 3 | 3-8 | 8-10 | 8 |

Vibración de larga duración (hinca, compactador, rodillo vibratorio), último piso horizontal: del orden de 10 / 5 / 2,5 mm/s para las líneas 1 / 2 / 3 [I]. BS 7385-2 usa otra curva: para estructuras livianas o de albañilería sin armar, del orden de 15 mm/s a 4 Hz subiendo a 20 mm/s a 15 Hz y 50 mm/s desde 40 Hz; 50 mm/s para estructuras armadas o industriales; valores para daño «cosmético» [I]. La DIN es más conservadora en baja frecuencia y su uso crece fuera de Alemania; hay un trabajo que discute justamente esa expansión en Australia (Miller, Duschlbauer y Spagnol 2024, *Acoustics Australia* 52:279-288, [V metadatos Crossref; resumen no disponible]).

Reglas para Alertín [I]: (a) leer siempre **PPV y frecuencia**, nunca solo PPV; (b) el umbral del vecino más frágil manda para toda la faena; (c) la molestia aparece muy por debajo del daño (claramente perceptible ≈ 1 mm/s, Caltrans Tabla 20, V en `relacion-vecinos`), así que una superación de molestia es un aviso de relación con vecinos, no de daño; (d) el criterio de daño lo elige y firma el ingeniero del proyecto.

### 4. Geotecnia: niveles, frecuencia y lectura
- **Niveles**: el proyecto de entibación o socalzado define para cada instrumento una alerta (revisar, aumentar frecuencia, informar) y una alarma (detener la excavación en ese sector, ejecutar medidas de contingencia) [I; método observacional, Peck 1969]. La guía MINVU 2025 pide que el desplazamiento de la cabeza de anclaje no supere el de diseño en más de 50 mm y piezómetros coherentes con la napa del diseño [V, citado en `socalzado-pilas-anclajes`].
- **Frecuencia** [I, práctica]: línea base con al menos dos o tres lecturas antes de excavar; durante excavación y anclaje, diaria a semanal en topografía e inclinómetros; continua (cada 10-60 min) en instrumentos automatizados; se intensifica al acercarse a la alerta, con lluvias o al bajar bajo las fundaciones del vecino.
- **Calidad del dato**: un salto aislado puede ser golpe de máquina sobre el prisma, cambio de sonda, temperatura del sol sobre el instrumento o un datalogger que se reinicia. Alertín marca el salto como «por confirmar» y pide repetir la lectura antes de escalar como tendencia [I].

### 5. Polvo (MP10 y MP2,5): qué norma es y qué no
| Norma | Valor | Superación | Episodios | Fuente |
|---|---|---|---|---|
| MP10, DS 12/2022 MMA (promulgado 18-mar-2021, publicado 4-jun-2022) | **130 µg/m³N** en 24 h; **50 µg/m³N** anual | 24 h: percentil 98 anual ≥ 130, o más de 7 días sobre 130 antes de terminar el año; anual: promedio de 3 años ≥ 50 | Tabla N.º 2 de niveles de emergencia (no leída: viene como tabla, art. 7) | [V, LeyChile idNorma 1176988, arts. 3-5 y 7, 27-nov-2026] |
| MP2,5, DS 12/2011 MMA (publicado 9-may-2011) | **50 µg/m³** en 24 h; **20 µg/m³** anual | 24 h: percentil 98 > 50; anual: promedio trianual > 20 | Alerta 80-109, Preemergencia 110-169, Emergencia ≥ 170 µg/m³ (24 h) | [V, LeyChile idNorma 1025202, arts. 3-5, 27-nov-2026] |

El DS 12/2022 reemplazó el valor histórico de 150 µg/m³N (DS 59/1998) por 130 [V, considerandos 12-14 y art. 3]. El DS 12/2011 exige instrumentos de la lista de métodos de referencia o equivalentes de la USEPA o certificados [V, art. 6]. Consecuencias para Alertín [I]: un sensor en el cierre que marca 200 µg/m³ un minuto **no es una superación de norma** (la norma es un promedio de 24 h en estación oficial); sí es motivo para revisar riego, lavado de ruedas, corte en húmedo y malla (OGUC 5.8.3, en `ds38-ruido-construccion` §F). En episodios de preemergencia o emergencia en Santiago aplican las medidas del PPDA RM (tema pendiente `ppda-rm-polvo-construccion`). La exposición del trabajador (sílice respirable 0,08 mg/m³) es otra norma, con muestreo personal: ver DS 594.

### 6. Madurez del hormigón (ASTM C1074)
- **Qué es**: el hormigón gana resistencia según el producto de temperatura y tiempo. Con sensores embebidos se calcula la madurez y, con una curva resistencia-madurez hecha para esa dosificación, se estima la resistencia en sitio [V, TxDOT Tex-426-A §1.1 y §2.1]. Las dos funciones de ASTM C1074 son el **factor temperatura-tiempo** (Nurse-Saul, con una temperatura de referencia o *datum*) y la **edad equivalente** (Arrhenius, con una energía de activación) [I, ASTM C1074 no leído: página 403; base teórica en Carino y Lew 2001, «The Maturity Method: From Theory to Application», ASCE, 10.1061/40558(2001)17, V metadatos].
- **Requisitos que TxDOT agrega a ASTM C1074** [V, Tex-426-A, vigente dic-2023]: registrador verificado en baño de agua a 3 temperaturas con exactitud ±1 °C; amasadas de calibración de ~3 m³; curva con **R² ≥ 0,90**; curva nueva si cambia tipo, fuente o proporción de cemento, cenizas, áridos o aditivos, o si la razón agua/material cementicio cambia más de 0,05.
- **En Chile**: NCh 170:2016 incorporó el concepto de madurez [V en `moldajes-y-hormigon`]; no se encontró una norma chilena de procedimiento equivalente a C1074 [I].
- **Trampas**: el sensor mide un punto (el borde de la losa se enfría antes que el centro); la madurez no detecta errores de dosificación en un camión puntual; por eso se usa junto con probetas o testigos, no en vez de ellos [I].

### 7. Sismo y salud estructural del edificio terminado
No se encontró en el texto del DS 61 ni de la OGUC una exigencia de instalar acelerógrafos en edificios [V, búsqueda de «acelerógrafo» e «instrument» en los textos descargados de LeyChile y del corpus OGUC, 27-nov-2026; partes del DS 61 vienen como imagen, así que la ausencia es [I]]. El SHM en edificios chilenos es voluntario o de investigación. Lo que Alertín sabe hacer con un acelerógrafo y por qué una caída de frecuencia sola no prueba daño está en `lit-sismica-edificios-chile` §10 y §«Cómo lo usa Alertín». Aquí solo se agrega la regla de obra: en construcción, el evento sísmico dispara el protocolo de la obra (izajes detenidos, revisión de grúa, andamios, alzaprimas y moldajes) con el dato oficial del CSN o USGS (research/02 §4); el MEMS de obra aporta el registro local.

### 8. Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| La norma de MP10 en 24 h es 130 µg/m³N | Mucha documentación de obra y del PPDA RM habla de 150 µg/m³N | 150 era el DS 59/1998; el DS 12/2022 (publicado 4-jun-2022) fijó 130 [V]. Usar 130 desde 2022 |
| DIN 4150-3 vivienda < 10 Hz = 5 mm/s | No leído en la norma (pago) | Se mantiene como [I]; antes de configurar un umbral se usa el número escrito en el proyecto o en el informe de la empresa de monitoreo |
| «El sensor de madurez dice que la losa llegó a 70 %, se puede descimbrar» | Tex-426-A: la curva vale solo para esa mezcla; probetas de obra como respaldo (ficha moldajes) | Alertín informa el estimado y la curva usada; el descimbre lo autoriza el calculista |
| Un sensor de polvo barato prueba que la obra contamina | DS 12/2011 art. 6: solo métodos de referencia/equivalentes; norma evaluada en EMRP | Solo alerta interna |
| No hay norma chilena de vibraciones de construcción | Podría existir guía SEA o municipal | Ninguna encontrada en LeyChile ni MINVU (ver `relacion-vecinos`); se mantiene [I] |

## Cómo lo usa Alertín en obra
Preguntas que podrá responder:
- «¿Qué instrumentación debería tener esta excavación de 3 subterráneos con vecino de albañilería?» → Lista: prismas en pilas, viga y vecino; inclinómetros en pilas críticas; celdas en anclajes representativos; piezómetros si hay napa; monitor de vibraciones en el vecino más frágil; fisurómetros en fisuras del catastro previo. Aclara que el diseño lo hace el ingeniero de entibación.
- «El monitor del vecino marcó 6 mm/s, ¿es grave?» → Pide frecuencia, criterio del proyecto y tipo de estructura; con DIN línea 2 < 10 Hz [I] estaría sobre 5 mm/s; con Caltrans residencial antiguo continuo, bajo 7,6 [V en relacion-vecinos]. Respuesta: «supera / no supera el umbral X del proyecto» y a quién avisó.
- «¿Ya podemos descimbrar el piso 7?» → Madurez actual, resistencia estimada con la curva de la mezcla (versión y R²), probetas de obra, umbral del calculista; deja la decisión al calculista.
- «¿Estamos sobre norma de polvo?» → Explica que la norma es MP10 130 µg/m³N en 24 h en estación oficial; muestra el promedio móvil de 24 h del sensor propio como indicador y la estación SINCA más cercana como contexto.
- «¿Qué pasó con los instrumentos después del sismo de anoche?» → Cruza el evento oficial con lecturas antes y después de inclinómetros, prismas, celdas y fisurómetros, y marca los que cambiaron.

Alertas que podrá dar (todas con umbral del proyecto citado):
- Instrumento en amarillo o rojo, o con velocidad de cambio que lo llevaría a amarillo en menos de N días.
- Instrumento sin lectura (datalogger caído, 4-20 mA bajo 3,6 mA, batería) durante una faena crítica: la falta de dato es una alerta en sí misma.
- Celda de anclaje que pierde carga después del bloqueo.
- Piezómetro que sube con bombas encendidas (falla de agotamiento) o con orden de apagarlas sin acta.
- Faena vibrante (hinca, compactación, demolición) programada sin monitor instalado en el vecino frágil.
- Promedio móvil de MP10 propio en alza con episodio de preemergencia declarado.
- Curva de madurez usada con una dosificación distinta a la de su calibración.

## Errores comunes y trampas
1. **Instalar después de empezar.** Sin línea base, una lectura no dice nada y el vecino atribuirá todo a la obra.
2. **Umbral de catálogo en vez de umbral del proyecto.** El número de la tabla DIN o Caltrans no reemplaza el criterio del ingeniero para esa estructura.
3. **Leer PPV sin frecuencia** o comparar mm/s con VdB (molestia).
4. **Confundir la norma de calidad del aire con un límite de emisión de la obra**, o usar el antiguo 150 µg/m³N de MP10.
5. **Usar la curva de madurez de otra mezcla** (otro cemento o aditivo) o un sensor sin verificar a ±1 °C.
6. **Fiarse del 4-20 mA sin diagnóstico**: 0 mA o menos de 3,6 mA no es «cero», es cable cortado o sensor muerto [I].
7. **Prometer integración «con cualquier sensor».** Muchos fabricantes solo entregan su nube; la API hay que confirmarla caso a caso (vendedor).
8. **Que Alertín diga «estable» o «sin daño».** Alertín dice «bajo el umbral X del documento Y a las HH:MM»; el juicio estructural es del especialista.
9. **Sensores de bajo costo como prueba en un reclamo.** Para un peritaje se necesita instrumento calibrado y trazable.

## Fuentes (URL, fecha de consulta)
1. Decreto 12/2022 MMA, «Establece norma primaria de calidad ambiental para material particulado respirable MP10», arts. 3-7, LeyChile idNorma 1176988: https://www.bcn.cl/leychile/navegar?idNorma=1176988 (texto vía nuevo.leychile.cl/servicios/Navegar/get_norma_json, 27-nov-2026) [V, T1]
2. Decreto 12/2011 MMA, «Establece norma primaria de calidad ambiental para material particulado fino respirable MP2,5», arts. 3-6, LeyChile idNorma 1025202: https://www.bcn.cl/leychile/Navegar/index_html?idNorma=1025202 (27-nov-2026) [V, T1]
3. SINCA, MMA, página de normas (identifica DS 12/2022 para MP10 y DS 12/2010-2011 para MP2,5): https://sinca.mma.gob.cl/index.php/pagina/index/id/norma (27-nov-2026) [V, T1]
4. TxDOT, Tex-426-A «Estimating Concrete Strength by the Maturity Method», dic-2023: https://ftp.dot.state.tx.us/pub/txdot-info/cst/TMS/400-A_series/pdfs/cnn426.pdf (27-nov-2026) [V, T1]
5. ASTM C1074, Standard Practice for Estimating Concrete Strength by the Maturity Method: https://www.astm.org/c1074-19e01.html (403 el 27-nov-2026; no leída) [I]
6. Carino, N. J. y Lew, H. S. (2001), «The Maturity Method: From Theory to Application», ASCE Structures Congress, DOI 10.1061/40558(2001)17 [V metadatos Crossref, 27-nov-2026]
7. Peck, R. B. (1969), «Advantages and Limitations of the Observational Method in Applied Soil Mechanics», *Géotechnique* 19(2), DOI 10.1680/geot.1969.19.2.171 [V metadatos Crossref, 27-nov-2026]
8. Miller, A., Duschlbauer, D. y Spagnol, J. (2024), «The Increasing Application of DIN 4150-3 for the Assessment of Potential Damage to Buildings from Construction Vibration and its Implications in Australia», *Acoustics Australia* 52:279-288, DOI 10.1007/s40857-024-00324-0 [V metadatos Crossref; texto no accesible]
9. Geokon, Model 4500 Series Vibrating Wire Piezometers: https://www.geokon.com/4500-Series (27-nov-2026) [V vendedor]
10. Worldsensing, Loadsensing: https://www.worldsensing.com/product/loadsensing/ (27-nov-2026) [V vendedor]
11. Leica Geosystems, Leica Nova TM60: https://leica-geosystems.com/products/total-stations/robotic-total-stations/leica-nova-tm60 (27-nov-2026) [V vendedor]
12. Caltrans (2020), *Transportation and Construction Vibration Guidance Manual*, Tablas 19-20 (leído y citado en `fichas/proyectos/relacion-vecinos-danos-obra.md`)
13. MINVU-Ditec (2025), guía geotécnica de técnicas particulares, §9.5 (leída y citada en `fichas/oficio/socalzado-pilas-anclajes.md`)
14. Repo Alertín: `research/02-vision-sensores-maquinas.md` §4 (MEMS, Raspberry Shake, LoRaWAN AU915) y `arquitectura/ARQUITECTURA-AGENTE.md` §1.1-1.3 (gateway, Sparkplug B, CloudEvents)
- No accesibles hoy: norma DIN 4150-3 y BS 7385-2 (pago), hoja de datos ADXL355 (timeout), Instantel (403), Giatec (sin texto), búsqueda web agotada en la sesión.

## Temas nuevos que abrió esta ficha (para el backlog)
- `din-4150-bs-7385-criterios-vibracion` (normativa): conseguir el texto o una fuente pública fiel de DIN 4150-3:2016 y BS 7385-2, y guías SEA de vibraciones, para pasar los umbrales de [I] a [V].
- `plan-instrumentacion-excavacion-plantilla` (oficio): plantilla de plan de monitoreo (instrumento, ubicación, frecuencia, niveles verde/amarillo/rojo, responsable, acción) que Alertín pueda leer como catálogo de umbrales.
- `integracion-nubes-instrumentacion-geotecnica` (ciencia): qué fabricantes (Geokon, Worldsensing, Campbell, Sisgeo, RST, Senceive, Leica GeoMoS, Trimble) exponen API, MQTT o exportación, y con qué condiciones.
- `ppda-rm-polvo-construccion` (ya en backlog): episodios críticos MP10/MP2,5 y medidas obligatorias de obra; tabla N.º 2 del DS 12/2022.
- `sensores-madurez-hormigon` (ya en backlog): cerrar con NCh 170:2016 (metadatos), proveedores en Chile y una curva calibrada de ejemplo.
