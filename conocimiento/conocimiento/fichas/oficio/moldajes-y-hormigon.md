# Moldajes y hormigón en obra: técnica fina (Chile)
Área: oficio · Fecha: 2026-11-27 · Confianza: media (lo de ensayos, probetas, ajuste de cono y grados G está verificado en el Manual de Buenas Prácticas de Ensayos de Hormigón del MINVU 2025 y en el DS 60; los plazos de descimbre, días de curado, criterios numéricos de aceptación de NCh 1998 y rendimientos de moldaje no se pudieron leer en fuente primaria y van [I])

Convención: [V] leído en la fuente citada, con fecha · [I] inferido, práctica de obra o conocimiento técnico sin fuente escrita verificada hoy. «(vendedor)» = cifra de proveedor. Normas NCh: solo metadatos y lo que repiten fuentes públicas; no se copia texto del INN. La secuencia general del edificio y el ciclo de piso están en `fichas/oficio/secuencia-edificio-hormigon.md` y no se repiten acá.

## En una frase
El hormigón que queda en la estructura depende de cuatro cosas que se controlan en obra: un moldaje estanco, aplomado y bien alzaprimado; un hormigón premezclado recibido sin agua de más; una colocación y un vibrado que no dejen nidos; y un curado que no deje secar la superficie, con probetas bien hechas y bien curadas como única prueba de que el hormigón cumplió.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
- **Marco normativo** [V, LeyChile DS 60 idNorma 1034100, leído 27-nov-2026]: el DS 60 (V. y U.) de 2011 obliga a diseñar **y construir** el hormigón armado según el **ACI 318S-08** con las adecuaciones de su art. 3.º, y lista como normas de referencia NCh 170 (Hormigón, requisitos generales), NCh 1934 (Hormigón preparado en central hormigonera), NCh 2182 (Aditivos) y NCh 1498 (agua de amasado), entre otras.
- **NCh 170:2016 «Hormigón - Requisitos generales»** [V metadatos, notificación OTC de Chile vía ALADI, 27-nov-2026]: 43 páginas; fija requisitos mínimos para especificar, confeccionar, transportar, colocar, compactar, curar, proteger, desmoldar y descimbrar hormigones de densidad 2.000 a 2.800 kg/m³; clasifica por resistencia a compresión o a tracción por flexión y define grados de exposición para durabilidad.
- **Grados G** [V, MINVU Manual de Ensayos 2025, pp. 15-16]: desde NCh 170:2016 el hormigón se clasifica solo por la resistencia especificada a compresión a 28 días (f'c) en **probeta cilíndrica de 150 × 300 mm** (NCh 1017 y NCh 1037). G20 = f'c 20 MPa, G25 = 25 MPa, G30 = 30 MPa, y así [V, modulor.cl, secundaria, 27-nov-2026]. La denominación vieja H20, H25, H30 venía de NCh 170:1985, que aceptaba probetas cúbicas; **no son equivalentes uno a uno** porque el cubo da más resistencia que el cilindro [I; el manual MINVU dice que el sistema viejo generaba «conversiones inconsecuentes» con el ACI 318].
- **El agua en el camión** [V, MINVU 2025, sección docilidad NCh 1019, cita textual de NCh 1934 y referencia a ASTM C94 y NCh 170]: el proveedor responde por el asentamiento pactado durante **30 minutos** desde la llegada del camión a obra (o desde el ajuste de docilidad); si el cono llega bajo, se puede ajustar con agua **una sola vez, antes de iniciar la descarga**, dentro de los límites del diseño, en un plazo máximo de **15 minutos**, girando el tambor lo necesario para homogeneizar. Cualquier agua después de iniciada la descarga, o puesta por la cuadrilla «para que corra», está fuera de norma [I, consecuencia directa de lo anterior; Polpaico (vendedor) dice que un segundo ajuste está «estrictamente prohibido» salvo autorización del responsable del resultado final del hormigón].
- **Probetas: el ensayo vale lo que vale su curado** [V, MINVU 2025 pp. 56-65]: muestra ≥ 30 L; traslado al lugar de curado inicial en ≤ 15 min; curado inicial en obra entre **16 y 27 °C** sin evaporación (lo más simple: sumergidas en agua saturada con cal en recipiente tapado); desmolde después de **20 h**; curado en laboratorio sumergidas a **23 ± 2 °C**. Curar mal las primeras 24 h puede bajar ~**15 %** la resistencia a 28 días; un 3 % menos de densidad por mala compactación de la probeta baja ~**20 %**. Una probeta mal hecha condena un hormigón bueno.
- **El descimbre lo decide la resistencia, no el calendario** [I]: los laterales de muros y pilares salen a las 24-48 h si no soportan carga [V comercial, modulor.cl]; los fondos de losa y vigas, cuando el hormigón alcanza la resistencia que fija el calculista o las EETT, verificada con probetas de obra curadas junto al elemento o con sensores de madurez. NCh 170:2016 tiene una sección 15 «Desmolde y descimbre» con plazos [V índice, studylib.es] e incorporó el concepto de **madurez** [V, presentación ICH vía extracto indexado de ucentral.cl, 27-nov-2026]; los plazos de su tabla no se leyeron.
- **Tiempo frío y caluroso** [V secundaria, ver §6]: con NCh 170:2016 el tiempo frío se define por los **3 días previos** al hormigonado (media diaria < 5 °C y ambiente ≤ 10 °C por más de 12 h); el hormigón se coloca a > 5 °C. La versión 1985 usaba los 7 días previos. Muchas EETT antiguas siguen citando la regla vieja.

## Detalle técnico

### 1. Sistemas de moldaje
| Sistema | Qué es | Dónde se usa | Ventaja / riesgo | Marca |
|---|---|---|---|---|
| Moldaje tradicional (carpintería) | Placa fenólica o terciado + pino (cuartones, vigas) + alzaprimas; se arma en obra | Elementos singulares, fundaciones, obras chicas, remates | Flexible y barato en compra; lento, mucha merma de placa, depende del carpintero | [I] |
| Paneles industrializados de muro | Paneles con marco metálico (acero o aluminio) y forro fenólico o plástico, unidos con grapas/cuñas; amarrados con barras (pasadores) y tuercas | Muros y pilares de edificios en altura | Rápido y repetible; exige trazado exacto y pasadores bien tapados | [I] |
| Paneles livianos de aluminio o plástico | Paneles manuportables sin grúa | Vivienda en extensión y baja altura | Arma la cuadrilla sin grúa; menos rígido | [I]; mercado de paneles plásticos en Chile estudiado en tesis UChile 2024 [V existencia, repositorio.uchile.cl/handle/2250/204115] |
| Losa con vigas y tableros | Alzaprimas + horquillas + vigas (madera H20 o metálicas) + tablero fenólico | Losas de edificación | Muy adaptable; mucha mano de obra | [I] |
| Losa con descimbre anticipado | Paneles de losa sobre puntales con «cabezal de caída»: se retiran paneles y vigas a los pocos días y quedan los puntales tocando la losa | Losas repetitivas de edificios | Libera material temprano sin desapuntalar la losa; necesita resistencia mínima que fija el calculista | [I] |
| Mesas (flying tables) | Plataformas completas de losa que la grúa traslada de piso en piso | Plantas regulares sin vigas descolgadas, con borde libre para sacarlas | Ciclo corto; depende de la grúa y de una planta sin obstáculos | [I] |
| Moldaje túnel (monolítico) | Medios túneles metálicos que moldean muro y losa de una pasada | Plantas muy repetitivas (vivienda social, hoteles) | Ciclo de 1 día por módulo; inversión alta, poca flexibilidad | [I]; Outinord estudiado en tesis UNAB 2006 [V existencia, ficha `secuencia-edificio-hormigon`] |
| Trepante y autotrepante | Moldaje de muro montado en consolas ancladas al hormigón ya endurecido; el autotrepante sube con hidráulica propia | Núcleos de ascensores y escaleras, pilas de puentes, torres | Núcleo adelantado sin depender de la grúa (autotrepante); anclajes de trepado son críticos de seguridad | [I] |
| Moldaje a una cara | Muro contra terreno o pila de socalzado; el empuje lo toman puntales o caballetes inclinados | Muros perimetrales de subterráneo | Sin amarras pasantes; los puntales deben anclarse bien a la losa | [I] |

**Proveedores en Chile** [V existencia en directorio Mercantil y Portal Minero, 27-nov-2026]: **Doka Chile**, **PERI Chile**, **ULMA Chile Andamios y Moldajes** (Pudahuel), **Unispan Chile** (UNIS.P.A.N.), **EFCO de Chile**, **Moldajes Alsina**. «**Cimbra**» como empresa de moldajes en Chile **no se pudo confirmar** (búsqueda 27-nov-2026); «cimbra» es además sinónimo técnico de moldaje de soporte en México y España [I]. Nombres de productos (Framax, Trio, Orma, Skydeck, etc.) no se verificaron uno a uno: se tratan como catálogo de vendedor.

**Arriendo vs. compra** [I, práctica de obra; tesis UChile sobre una empresa de arriendo de moldajes confirma que el modelo de negocio es arriendo y venta en tres líneas: moldaje, soporte y andamios, repositorio.uchile.cl/handle/2250/116300]:
- Se **arrienda** cuando la obra dura menos que la vida útil del equipo, cuando la geometría es especial (proveedor diseña la solución y entrega planos de montaje) y cuando la constructora no tiene bodega ni mantención. El costo se mide en $/m² de moldaje por mes y se multiplica por el **juego** de moldaje (cuánto material está en obra a la vez), no por el total del edificio.
- Se **compra** cuando la constructora tiene obras repetitivas y continuas que amortizan el equipo (típico en vivienda en extensión con paneles livianos).
- Lo que se cobra aparte y suele olvidarse: flete, pérdida y daño de piezas (pasadores, cuñas, placas), limpieza y reparación al devolver, y el asesor técnico en obra [I].
- Dimensionar el juego mínimo es la decisión económica: un juego para 1 piso de losa más 2-3 niveles de alzaprimas de reapuntalamiento es una configuración común [I].

### 2. Alzaprimado y reapuntalamiento
- **Alzaprima**: puntal (normalmente metálico telescópico, con pasador y rosca de ajuste fino) que soporta el moldaje de losa o viga. Su capacidad depende de la extensión (a más largo, menos carga por pandeo): se usa la tabla del fabricante, nunca una cifra genérica [I].
- **Apoyo**: la alzaprima apoya sobre losa endurecida o sobre tablón/durmiente en terreno compactado; nunca sobre terreno blando, relleno suelto o ladrillos [I].
- **Arriostramiento**: alzaprimas altas o en doble altura se arriostran (trípodes, crucetas, torres) [I].
- **Reapuntalamiento** [I]: al descimbrar una losa joven se dejan o reinstalan alzaprimas para que las cargas del piso que se está hormigonando arriba se repartan en varias losas. Lo usual en edificios con ciclo de una semana es mantener 2 a 3 niveles reapuntalados; la cantidad y el plazo lo define el calculista o el proveedor del sistema según la resistencia alcanzada. Retirar todo bajo una losa joven y hormigonar encima es la causa típica de deformaciones excesivas y fisuras de losa.
- **Contraflecha**: en luces grandes el calculista puede pedir contraflecha en el moldaje [I].

### 3. Plazos de desmolde y descimbre: de qué dependen
| Elemento | Plazo de referencia | Fuente |
|---|---|---|
| Laterales de muros, pilares y vigas (no soportan carga) | 24-48 h | [V comercial, modulor.cl/materiales/hormigon, 27-nov-2026] |
| Fondos de losa y vigas | Cuando se alcanza la resistencia que fija el calculista o las EETT (a menudo expresada como fracción de f'c); plazo de tabla en NCh 170:2016 §15 no leído | [I]; [V existencia de §15, índice studylib.es] |
| Losa con sistema de descimbre anticipado | Paneles a los pocos días; puntales hasta resistencia de diseño | [I] (vendedor) |
| Reapuntalamiento | Hasta que la losa resiste sola su peso más la carga de construcción de arriba | [I] |

Variables que alargan o acortan el plazo [I]: **temperatura** (el hormigón gana resistencia más lento con frío; a ~5-10 °C el plazo puede duplicarse respecto a ~20 °C), tipo de cemento (alta resistencia inicial acelera; con adiciones, como los cementos puzolánicos, más lento), aditivos aceleradores o retardadores, razón agua/cemento, espesor del elemento, luz y carga de construcción que va a recibir. Por eso se decide con **probetas de obra curadas en las mismas condiciones del elemento** (no las de laboratorio, que miden el potencial) o con **sensores de madurez** embebidos (método de madurez, ASTM C1074 [I]), calibrados con la dosificación real.

### 4. Hormigón premezclado
- **Especificación**: grado G (f'c a 28 días), nivel de confianza o fracción defectuosa, tamaño máximo del árido, asentamiento de cono (docilidad), grado de exposición (durabilidad) y, si aplica, aditivos o requisitos especiales [I; la fracción defectuosa y la frecuencia de muestreo deben venir del proyecto: V Melón «Evaluación de la resistencia del hormigón», extracto indexado, 27-nov-2026].
- **Dosificación**: la hace la planta para lograr una **resistencia media** mayor que f'c (margen según su desviación estándar y la fracción defectuosa); la obra no la cambia [I].
- **Asentamiento de cono** (NCh 1019, cono de Abrams; llenado en 3 capas de 25 golpes, llenado del cono dentro de los 5 min de tomada la muestra) [V, MINVU 2025, sección NCh 1019]. Rangos usuales: 6-10 cm para losas y fundaciones con vibrado, 10-14 cm para muros con bomba [I].
- **Aditivos** (clasificación NCh 2182, referida en DS 60) [V metadatos]: plastificantes y superplastificantes (más docilidad sin agua), retardadores (tiempo caluroso, juntas, viajes largos), aceleradores (frío, descimbre temprano), incorporadores de aire (heladas), impermeabilizantes [I tipos].
- **Hormigón autocompactante (HAC)**: fluye y se consolida por su propio peso sin vibrado, sin segregar. Producto de referencia (vendedor): escurrimiento **70 cm** en cono de Abrams invertido según **NCh 3113**, árido máx. 13 mm, desde G20; pide **moldaje industrial estanco** y bien afianzado abajo porque empuja como un líquido, y **no adicionar agua** [V, ficha Cbb FluiCret 2025, cbb.cl, 27-nov-2026 (vendedor)]. Sika introdujo la tecnología en Chile a inicios de 2000 [V secundaria, resultado indexado de revista UChile, sin leer completo].

### 5. Recepción del camión, colocación, vibrado y juntas
**Recepción del camión** (checklist que Alertín puede pedir) [I salvo lo marcado]:
1. **Guía de despacho**: obra, elemento, grado G, árido, cono, aditivos, m³, hora de carga en planta, n.º de camión. Se compara contra lo pedido **antes** de descargar.
2. **Tiempo desde la carga**: la regla de referencia de ASTM C94 (bibliografía de NCh 1934) es descargar dentro de ~90 min desde el contacto agua-cemento [I, no leído en la norma]; despachos de larga distancia con aditivo se pactan aparte (Cbb tiene un producto con 2 h desde la carga hasta el fin de descarga, V extracto indexado cbb.cl, vendedor).
3. **Cono a la llegada**: responsabilidad del proveedor por 30 min; un único ajuste con agua antes de descargar, en ≤ 15 min [V, MINVU 2025, sección docilidad NCh 1019].
4. **Temperatura del hormigón fresco**: termómetro ±0,5 °C, sensor sumergido ≥ 75 mm, lectura dentro de 5 min de tomada la muestra [V, MINVU 2025, sección temperatura].
5. **Muestreo** según NCh 171: de la porción central de la descarga, muestra ≥ 30 L y ≥ 1,5 veces lo necesario [V, MINVU 2025, sección NCh 171].

**Colocación** [I, práctica y ACI 304/309 como referencia general]: no dejar caer el hormigón desde más de ~1,5-2 m sin tubo o manga (segrega); colocar en capas horizontales de 30-50 cm; no correr el hormigón con el vibrador; en muros altos, ventanas o tubo tremie; no hormigonar con lluvia sin protección.

**Vibrado** [I]: vibrador de inmersión vertical, inserciones a una distancia de ~1,5 veces su radio de acción, penetrando 10-15 cm en la capa anterior aún fresca; se retira lento cuando deja de salir burbujas y aparece lechada brillante en la superficie (el manual MINVU usa el mismo criterio para probetas: retirar lentamente la sonda cuando disminuyen las burbujas, V, sección compactación de probetas). Ni poco (nidos) ni de más (segregación, exudación); no tocar la armadura ni el moldaje con la sonda.

**Juntas de hormigonado** [I]: su ubicación la define el calculista (en losas, típicamente en zonas de bajo corte); se ejecutan con tapa (malla nervada o tablero) perpendicular al elemento; antes de continuar se pica o se trata la superficie hasta árido expuesto, se limpia, se humedece (saturada superficialmente seca) y, si las EETT lo piden, puente de adherencia. Junta fría no planificada = no conformidad que se informa al calculista.

### 6. Curado y clima
- **Curado** [I salvo marca]: mantener húmeda y a temperatura moderada la superficie desde que termina el platachado. Métodos: riego o aspersión continua, arpilleras o geotextil húmedos, polietileno, **membrana de curado** (compuesto que forma película; se aplica apenas desaparece el agua superficial), encharcamiento en losas, moldaje que se deja puesto. Duración: el estándar de referencia de la práctica ACI (ACI 308) es **mínimo 7 días** para cemento corriente o hasta ~70 % de f'c, más con cementos con adiciones o clima seco y ventoso [I, no se leyó NCh 170:2016 en este punto; Cbb recomienda curado para evitar fisuras por retracción plástica «ver NCh 170 2016», V vendedor].
- **Tiempo frío** [V extracto indexado de Melón «Recomendaciones hormigonado en tiempo frío» ago-2023, 27-nov-2026]: NCh 170:2016 lo define cuando en los 3 días previos hay media diaria < 5 °C y el ambiente está ≤ 10 °C por más de 12 h; el hormigón al colocarse debe estar > 5 °C; Melón sugiere cubrir con poliestireno expandido de ≥ 5 cm. NCh 170 versión antigua: 7 días previos con un día de media < 5 °C [V, Gómez y Vidal 2006, Revista de la Construcción UC vol. 5 n.º 1]. Medidas [I]: aceleradores, agua o áridos calentados (lo hace la planta), no hormigonar sobre superficie congelada, mantas térmicas, carpas con calefacción, registrar temperatura máx./mín. Caso real del manual MINVU: probetas dejadas en obra un fin de semana con −2 °C y −1 °C no alcanzaron la resistencia a 3 días por congelamiento [V, MINVU 2025, sección curado inicial].
- **Tiempo caluroso** [V secundaria]: NCh 170 versión 1985 pedía hormigón fresco < 30 °C en elementos normales y < 16 °C en elementos de más de 0,80 m (masivos) [V, Gómez y Vidal 2006]; la definición por **tasa de evaporación ≥ 1 kg/m²/h** aparece en extractos indexados atribuida a NCh 170 sin poder fijar la edición [I]. Medidas [I]: hormigonar temprano o de noche, retardador, enfriar con hielo o agua fría (planta), humedecer moldaje y base, barreras de viento, curado inmediato, nebulizar sobre losas.

### 7. Probetas, ensayos y aceptación (metadatos; detalle normativo pendiente del tema `control-hormigon-ensayos-nch`)
| Norma | Qué regula | Estado |
|---|---|---|
| NCh 171 | Extracción de muestras del hormigón fresco | [V existencia y contenido resumido, MINVU 2025] |
| NCh 1019 | Docilidad, asentamiento del cono de Abrams | [V, MINVU 2025] |
| NCh 1017 | Confección y curado en obra de probetas | [V, MINVU 2025] |
| NCh 1037 | Ensayo de compresión de probetas cilíndricas | [V, MINVU 2025] |
| NCh 1998 | «Hormigón - Evaluación estadística de la resistencia mecánica»: aceptación por fracción defectuosa, con tablas de constantes k según fracción defectuosa (5 %, 10 %, 20 %) y grado, evaluación de todo el lote o por grupos de muestras consecutivas | [V título, repositorio UNAB; V estructura por extracto indexado de Melón]; año 1989 [I]; valores numéricos no leídos |
| NCh 1934 | Hormigón preparado en central hormigonera | [V, DS 60 art. 2.º y MINVU 2025] |
| NCh 3113 | Escurrimiento de HAC con cono invertido | [V cita en ficha Cbb, vendedor] |

- **Edades**: 28 días es la edad de f'c [V, MINVU 2025]. La práctica chilena es moldear 3 probetas por muestra: 1 a 7 días (alerta temprana) y 2 a 28 días (aceptación), como en el estudio de Gómez y Vidal 2006 [V como práctica de ese estudio; I como regla general]. El ensayo a 7 días **no acepta ni rechaza**: avisa. Probetas a 3 o 5 días se agregan para descimbre o postensado.
- **Frecuencia**: la fija el proyecto; si no está especificada, NCh 1998 trae un mínimo [V que existe, extracto Melón; valor no leído]. Como referencia, ACI 318-08 §5.6.2.1 (adoptado por DS 60) pide no menos de una muestra por día por clase de hormigón, una por cada ~110 m³ y una por cada ~460 m² de losa o muro [I, cifras vistas en fuente secundaria UCR, no leídas en ACI].
- **Aceptación** [I, ACI 318-08 §5.6.3.3 de memoria técnica, reverificar]: el promedio de 3 resultados consecutivos ≥ f'c y ningún resultado individual por debajo de f'c − 3,5 MPa (si f'c ≤ 35 MPa) o de 0,9 f'c (si f'c > 35 MPa). NCh 1998 usa además el enfoque de fracción defectuosa. Cuál criterio rige se fija en las EETT. Ante incumplimiento: revisar primero el procedimiento de la probeta (curado inicial, transporte, refrentado), luego extraer **testigos** del elemento (NCh 1171 [I número]) y consultar al calculista. Una revista UC señala que NCh 1998 trae criterio claro para el incumplimiento individual pero no para la media móvil de 3 [V extracto indexado, Revista Ingeniería de Construcción UC, sin leer completo].

### 8. Patologías y cómo detectarlas con cámara
| Patología | Qué es | Causa típica | Señal visible en foto | Momento de captura | Marca |
|---|---|---|---|---|---|
| **Nido de piedra / cangrejera** (también «nido de abeja») | Zona con árido grueso sin pasta, huecos | Vibrado insuficiente, armadura densa, fuga de lechada por juntas del moldaje, caída libre alta | Textura áspera con piedras a la vista y oquedades, típicamente al pie de muros, bajo pasadas y en encuentros muro-losa | Al desmoldar (24-48 h) | [I] |
| **Segregación** | Separación de árido y pasta | Caída libre, sobrevibrado, cono alto, agua agregada | Zonas de piedra suelta junto a zonas de pasta pura; capas con color distinto | Desmolde | [I] |
| **Exudación / lechada superficial** | Agua y finos suben a la superficie | Exceso de agua, sobrevibrado | Superficie de losa con agua brillante; después, capa polvorienta | Durante y tras hormigonado | [I] |
| **Fisuras por retracción plástica** | Fisuras cortas, paralelas o en malla, en losas recién hormigonadas | Evaporación alta (viento, sol, calor) sin curado | Fisuras de pocos cm a ~1 m en las primeras horas | Primeras 1-6 h | [I]; Cbb asocia el curado a evitar retracción plástica [V vendedor] |
| **Fisuras por retracción de secado** | Fisuras más largas y rectas, días a semanas después | Curado corto, losas sin juntas, restricción | Fisuras transversales regulares | Días a meses | [I] |
| **Fisuras por asentamiento plástico** | Fisuras que siguen la línea de las barras superiores | Hormigón que se asienta sobre la armadura | Fisura recta sobre cada barra | Primeras horas | [I] |
| **Junta fría** | Plano de discontinuidad entre dos hormigonados | Demora entre camiones, falta de vibrado entre capas | Línea marcada con cambio de color o textura | Desmolde | [I] |
| **Desaplome, panza o deformación del moldaje** | Muro fuera de plomo o con abultamiento | Moldaje mal amarrado, velocidad de llenado alta | Línea curva en el borde, marcas de paneles corridas | Desmolde (medible con nube de puntos) | [I] |
| **Recubrimiento insuficiente** | Barra a la vista o cerca de la cara | Calugas faltantes o desplazadas | Óxido o barra expuesta; antes de hormigonar, barras tocando el moldaje | Pre-hormigonado y desmolde | [I] |
| **Lechada perdida / «chorreo»** | Pasta escurrida por juntas del moldaje | Paneles mal unidos o placas dañadas | Manchas de lechada en la cara inferior o lateral | Durante hormigonado | [I] |

**Protocolo de captura para Alertín** [I, propuesta]: foto o 360° de cada cara de muro y del fondo de losa **al desmoldar**, con hora y ubicación (eje y nivel) para que la patología quede asociada al camión y la hora del hormigonado; foto de la enfierradura con calugas antes de cerrar el moldaje; time-lapse durante el hormigonado para detectar caídas libres altas, vibrado ausente o pausas largas (junta fría). La detección automática de nidos, fisuras y desaplomes desde imágenes es área de investigación activa (ver tema `deteccion-defectos-hormigon-vision`); hasta tener modelo validado, Alertín marca **candidatos** y un humano clasifica.

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «Llegó el camión y el cono está bajo, ¿le ponemos agua?»: solo el proveedor, una vez, antes de descargar, dentro de 15 min y del agua de diseño; si ya se empezó a descargar, no. Pedir que se anote en la guía.
- «¿Podemos descimbrar la losa del 7?»: pregunta resistencia de las probetas de obra o lectura de madurez contra el umbral del calculista, temperatura de los últimos días y si quedan alzaprimas de reapuntalamiento.
- «Las probetas a 7 días dieron bajo»: revisa primero curado inicial (¿quedaron al sol o a la helada?), traslado y ensayo; recuerda que 7 días es alerta, la aceptación es a 28.
- «¿Qué es un G25?»: f'c = 25 MPa a 28 días en cilindro de 150 × 300 mm.
- Alertas: guía de despacho con grado distinto al pedido; camión con más de ~90 min desde la carga [I]; agua agregada durante la descarga (visible en video); hormigonado con pronóstico bajo 5 °C sin plan de tiempo frío; losa sin curado visible 2 h después del platachado en día caluroso o ventoso; probetas sin protección en obra; nido de piedra al desmoldar en muro sísmico (avisar al calculista antes de rellenar).

## Errores comunes y trampas
- **«Echarle agua al mixer»** para que corra en la bomba: baja la resistencia y la durabilidad; el remedio correcto es pedir un cono mayor con aditivo desde la planta.
- **Confundir H y G**: un plano antiguo que dice H30 no es automáticamente G30; lo resuelve el calculista.
- **Probetas abandonadas** junto al acceso de camiones, al sol o a la helada, durante el fin de semana: el MINVU documenta caídas de ~15 % por curado inicial no normalizado.
- **Descimbrar por calendario** en invierno; o desapuntalar dos losas jóvenes a la vez.
- **Tapar un nido con mortero** antes de que el calculista lo vea: en elementos estructurales, la reparación (picar hasta hormigón sano, puente de adherencia, mortero de reparación o grout) se define con el calculista.
- **Curado de palabra**: una membrana aplicada tarde, o arpilleras que se secan al mediodía, no curan.
- **Creer que el HAC «no necesita nada»**: necesita moldaje estanco y resistente a presión hidrostática completa.
- **Citar como norma lo que es práctica**: los 7 días de curado, los 90 min del camión y el criterio de 3,5 MPa son referencias ACI/ASTM [I] en esta ficha; para un reclamo formal, leer NCh 170, NCh 1934, NCh 1998 y las EETT del proyecto.

## Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| «El agua agregada en obra está prohibida» (encargo original) | MINVU 2025 y NCh 1934: se permite un ajuste con agua antes de la descarga | Se matiza: prohibida después de iniciar la descarga o por fuera del proveedor; un ajuste único y controlado es normativo |
| Ajuste con agua «una sola vez» (MINVU) | Polpaico (vendedor): ajuste «tantas veces como sea necesario» al iniciar la descarga, luego prohibido | Se informa MINVU (fuente pública que cita la norma); Polpaico describe un mismo evento de ajuste con varias adiciones antes de descargar |
| Tiempo frío = 7 días previos con media < 5 °C | Melón 2023 sobre NCh 170:2016: 3 días previos + ≤ 10 °C por más de 12 h | Rige la 2016; la regla de 7 días es de la edición 1985 |
| H30 = G30 | MINVU 2025: la 1985 admitía cubos con conversiones inconsecuentes | No asumir equivalencia; consultar al calculista |
| Cimbra como proveedor chileno | Búsqueda sin resultado | Queda sin verificar |

## Incertidumbres / no verificado
- Tabla de plazos de descimbre y requisitos de curado de NCh 170:2016 §§ (no leída: norma pagada).
- Valores numéricos de NCh 1998 (frecuencia mínima, k1/k2) y las adecuaciones del DS 60 al capítulo 5 del ACI 318S-08 (en LeyChile están como imágenes).
- Tiempo máximo de descarga en NCh 1934 (solo se leyó la cláusula de 30 min citada por MINVU).
- Rangos de cono por elemento, número de niveles de reapuntalamiento, rendimientos y costos de arriendo: práctica [I].

## Fuentes (URL, fecha de consulta)
1. MINVU-ICH, «Manual de Buenas Prácticas de Ensayos de Hormigón», Serie Estándares Técnicos de Construcción n.º 5, enero 2025: https://www.minvu.gob.cl/wp-content/uploads/2025/03/MANUAL-ENSAYOS-DE-HORMIGON-2025.pdf (27-nov-2026, leído pp. 15-65)
2. DS 60 (V. y U.) 2011, texto en LeyChile: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=1034100 · ficha MINVU https://www.minvu.gob.cl/elementos-tecnicos/decretos/d-s-n-60-v-y-u-2011/ (27-nov-2026, leídos considerandos y arts. 1-2 y 4)
3. Notificación OTC de NCh 170:2016 vía ALADI: https://www2.aladi.org/nsfaladi/normasTecnicas.nsf/ccc11adff39a6a9403257cf600683dc4/1147ae44f6d6e082032585b90058c000/$FILE/Not%20170.pdf (27-nov-2026)
4. NCh 170:2016 índice: https://www.studylib.es/doc/9509038/nch-170.-of-16--hormigon-requisitos-general- (27-nov-2026, solo índice)
5. Modulor, especificación hormigón armado (grados G) y hormigón (desmolde laterales): https://modulor.cl/especificaciones/hormigon-armado/ · https://modulor.cl/materiales/hormigon/ (27-nov-2026, secundaria comercial)
6. Polpaico, «Ajuste de cono con agua en obra» (vendedor): https://polpaico2023.azurewebsites.net/wp-content/uploads/2023/05/AJUSTE-DE-CONO-CON-AGUA-EN-OBRA.pdf (27-nov-2026)
7. Cbb ReadyMix, ficha FluiCret 2025 (vendedor): https://cbb.cl/wp-content/uploads/2025/05/FluiCret-2025.pdf (27-nov-2026)
8. Melón, «Recomendaciones hormigonado tiempo frío» ago-2023 (vendedor, solo extracto indexado; descarga 404): https://asesoria.melon.cl/recomendaciones/download/16/RECOMENDACIONES_HORMIGONADO_TIEMPO_FRIO_%28ago23%29.pdf (27-nov-2026)
9. Melón, «Evaluación de la resistencia del hormigón» (vendedor, solo extracto indexado; descarga 404): https://www.melon.cl/wp-content/uploads/2016/12/4.evaluaciondelaresistenciadelhormigon.pdf (27-nov-2026)
10. Gómez L., M. S. y Vidal A., S. (2006). «Influencia en la resistencia a compresión de hormigones por efecto de la temperatura ambiente». Revista de la Construcción UC, 5(1), 56-61: https://www.redalyc.org/articulo.oa?id=127619408007 (27-nov-2026)
11. Tesis UNAB, «Influencia del laboratorio en control y evaluación de hormigones» (título NCh 1998): https://repositorio.unab.cl/items/90ca8481-be9c-405e-927e-690977c4a0ea/full (27-nov-2026, solo ficha)
12. Directorio de moldajes Chile: https://mercantil.com/moldajes-para-la-construccion/944 · ULMA Chile https://www.portalminero.com/proveedor/ulma-chile-andamios-y-moldajes-s-a (27-nov-2026)
13. Tesis UChile, planificación de una empresa de arriendo de moldajes: https://repositorio.uchile.cl/handle/2250/116300 · tesis UChile 2024 paneles plásticos: https://repositorio.uchile.cl/handle/2250/204115 (27-nov-2026, solo ficha)
14. Presentación ICH sobre NCh 170:2016 (madurez, clasificación) en ucentral.cl, solo extracto indexado (descarga 404): https://www.ucentral.cl/ucentral/site/docs/20181002/20181002134603/10_los_pavimentos_de_hormig__n_dentro_del_marco_de_la_norma_nch170_2016.pdf (27-nov-2026)
15. Revista de Materiales UCR (frecuencias tipo ACI 110 m³ / 460 m², secundaria): https://revistas.ucr.ac.cr/index.php/materiales/article/download/8390/7924/11756 (27-nov-2026, solo extracto)

## Temas nuevos que abrió esta ficha (para el backlog)
- `sensores-madurez-hormigon` — método de madurez (ASTM C1074, concepto en NCh 170:2016), sensores embebidos, calibración y uso para descimbre y postensado; proveedores en Chile.
- `presion-hormigon-fresco-moldajes` — presión lateral según velocidad de llenado, temperatura y HAC; diseño de amarras y fallas de moldaje (caídas y reventones) en Chile.
- `deteccion-defectos-hormigon-vision` — literatura de visión por computador para nidos, fisuras y desaplomes en superficies de hormigón; datasets y precisión.
- `reparacion-nidos-y-fisuras` — procedimientos de reparación de cangrejeras, inyección de fisuras y morteros de reparación; quién autoriza.
- `aditivos-hormigon-nch2182` — tipos de aditivos, clasificación NCh 2182, cuándo se usan en obra chilena y efecto en plazos.
- `arriendo-moldajes-costos` — modelos de arriendo, juego mínimo, pérdidas y costos $/m²/mes con datos citados de licitaciones o tesis.
