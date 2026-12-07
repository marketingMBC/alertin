# Glosario · Monitoreo con sensores en obra y en edificios
Fecha: 2026-11-27 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/ciencia/monitoreo-salud-estructural-sensores-obra.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso de obra o técnico sin fuente escrita verificada hoy. No repite: testigo de yeso, catastro previo, PPV y sonómetro (ver glosarios de `relacion-vecinos-danos-obra` y `ds38-ruido-construccion`), ni períodos y SHM sísmico (ver `lit-sismica-edificios-chile`).

## Instrumentos
- **Acelerógrafo**: instrumento que registra la aceleración del suelo o de un piso durante un sismo; da PGA y permite calcular frecuencias propias y derivas. En Chile no se encontró obligación de instalarlo en edificios (DS 61, OGUC) [I].
- **Acelerómetro MEMS**: chip de bajo costo que mide aceleración en 3 ejes; sirve para detectar eventos y vibraciones de forma indicativa, no como medición de referencia [I].
- **Sismógrafo de vibraciones (monitor de vibraciones)**: equipo con geófono triaxial que registra velocidad de partícula y frecuencia en una estructura vecina; es el que se usa para comparar contra DIN 4150-3 o Caltrans [I].
- **Inclinómetro de sondeo**: tubería ranurada instalada en una pila o perforación por la que se baja una sonda para medir el perfil de desplazamiento horizontal en profundidad [I].
- **Inclinómetro in situ (en cadena)**: varios sensores MEMS fijos dentro de la tubería que leen continuo sin bajar sonda [I].
- **Inclinómetro de pared / tiltmeter / clinómetro**: sensor que mide el giro de un muro, pila o viga en grados o mm/m [I].
- **Piezómetro de cuerda vibrante**: sensor de presión de agua cuya cuerda tensa cambia de frecuencia con la presión; trae termistor para corregir temperatura. Geokon declara ±0,1 % F.S. (vendedor) [V, geokon.com, 27-nov-2026].
- **Piezómetro Casagrande (abierto)**: tubo con bulbo filtrante donde el nivel de agua se mide con sonda eléctrica (pozo de observación) [I].
- **Extensómetro**: instrumento que mide el cambio de distancia entre dos puntos (asentamiento en profundidad, deformación de un elemento) [I].
- **Fisurómetro**: placas superpuestas con retícula, o sensor digital, fijados sobre una fisura para leer apertura y corrimiento en mm [I].
- **Celda de carga de anclaje**: anillo instrumentado bajo la placa de apoyo del anclaje que registra la carga del tendón en kN a lo largo del tiempo [I].
- **Estación total robótica**: equipo topográfico motorizado que apunta solo a prismas y mide sus coordenadas a intervalos; con software de monitoreo (ej. Leica GeoMoS, vendedor) da desplazamientos automáticos [V vendedor, leica-geosystems.com, 27-nov-2026].
- **Prisma de monitoreo**: reflector fijado en pila, viga, fachada vecina o vereda que la estación total mide repetidamente [I].
- **Sensor de madurez**: sensor de temperatura embebido en el hormigón que registra la historia térmica para estimar resistencia con la curva de la mezcla [V, TxDOT Tex-426-A].
- **Datalogger**: registrador que alimenta y lee los sensores (cuerda vibrante, analógicos, digitales) y transmite a la nube del fabricante o a un gateway [I].

## Conceptos y umbrales
- **Línea base**: lecturas iniciales tomadas antes de excavar, demoler o bombear, contra las que se comparan todas las siguientes [I].
- **Nivel de alerta / nivel de alarma (verde, amarillo, rojo)**: umbrales escalonados del plan de monitoreo; alerta = revisar y aumentar frecuencia; alarma = detener y aplicar contingencia. Los fija el especialista [I].
- **Método observacional**: diseñar con las condiciones más probables, instrumentar y tener acciones preparadas por nivel; formulado por Peck (1969, *Géotechnique*) [V metadatos].
- **DIN 4150-3**: norma alemana «Erschütterungen im Bauwesen, Teil 3», con valores de referencia de velocidad de vibración para evitar daño a edificios según tipo y frecuencia; edición vigente 2016 [I, norma de pago no leída].
- **BS 7385-2**: norma británica con valores de vibración transitoria para daño cosmético de edificios [I].
- **Frecuencia dominante**: frecuencia principal de la vibración medida; a igual PPV, la baja frecuencia es más dañina [I].
- **Madurez (factor temperatura-tiempo, Nurse-Saul)**: suma de (temperatura del hormigón menos temperatura de referencia) por el tiempo; se usa con una curva de calibración para estimar resistencia (ASTM C1074) [I].
- **Edad equivalente**: forma alternativa de madurez de ASTM C1074 que expresa la historia térmica como días a una temperatura de referencia, con función de Arrhenius [I].
- **Curva resistencia-madurez**: relación obtenida en laboratorio con la mezcla del proyecto; TxDOT exige R² ≥ 0,90 y curva nueva si cambia un material o la razón a/c en más de 0,05 [V, Tex-426-A, dic-2023].
- **MP10 / MP2,5**: material particulado de diámetro ≤ 10 µm y ≤ 2,5 µm. Normas primarias: MP10 130 µg/m³N (24 h) y 50 (anual), DS 12/2022 MMA; MP2,5 50 µg/m³ (24 h) y 20 (anual), DS 12/2011 MMA [V, LeyChile, 27-nov-2026].
- **EMRP**: estación monitora con representatividad poblacional; donde se evalúa el cumplimiento de las normas de calidad del aire [V, DS 12/2022 y DS 12/2011].
- **Episodio crítico (alerta, preemergencia, emergencia)**: niveles de 24 h que activan medidas de los planes de descontaminación; para MP2,5: 80-109, 110-169 y ≥ 170 µg/m³ [V, DS 12/2011 art. 5].

## Protocolos
- **4-20 mA**: señal analógica de corriente; 4 mA = cero de escala, 20 mA = fondo de escala; bajo ~3,6 mA suele indicar falla del lazo [I].
- **Modbus RTU (RS-485)**: protocolo industrial de registros sobre bus serial; el gateway lo lee y lo pasa a MQTT [I].
- **SDI-12**: protocolo serial de baja energía común en sensores ambientales y geotécnicos [V vendedor, Worldsensing lo lista].
- **LoRaWAN AU915**: red de radio de largo alcance y bajo consumo; en Chile se usa el plan AU915 [V, research/02 §4, LoRa Alliance RP002].
- **Sparkplug B**: especificación sobre MQTT que estandariza tópicos y estado de nacimiento/muerte de dispositivos industriales; adoptada en la arquitectura de Alertín [I, ARQUITECTURA-AGENTE §1.2].
