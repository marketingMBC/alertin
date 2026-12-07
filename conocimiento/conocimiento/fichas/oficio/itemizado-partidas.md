# Itemizado de partidas de un presupuesto de edificación en Chile (y cómo se mapea a la plataforma BIM de la obra e IFC)
Área: oficio · Fecha: 2026-11-27 · Confianza: media (DS 75 MOP, ITC MINVU Res. Ex. 6.624 y los conjuntos de cantidades IFC están verificados en fuente primaria; las reglas de NCh 353 se leyeron en un resumen secundario de Mineduc, no en el texto INN; la estructura «típica» de un itemizado privado es práctica de obra [I])

Convención: [V] leído en fuente, con fecha · [I] inferido o práctica de obra sin fuente escrita verificada. Las normas NCh se citan por metadatos y paráfrasis breve, sin copiar texto del INN.

## En una frase
El itemizado es la lista numerada y jerárquica de **partidas** (título › partida › subpartida), cada una con **unidad, cantidad cubicada, precio unitario (del APU) e importe**, que suma el **costo directo** y luego agrega **gastos generales, utilidades e IVA**; se numera igual que las **especificaciones técnicas (EETT)**, se cubica con reglas de **NCh 353**, y es la columna vertebral del presupuesto, del control de avance y de los **estados de pago**.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
- **EETT dicen cómo y con qué calidad; el itemizado dice cuánto y cuánto cuesta.** Comparten numeración: la cubicación se ordena según el índice de las EETT o según un itemizado oficial entregado como documento de obra, y lo que falte en EETT o planos se agrega al final como «partidas faltantes u omitidas» o «no consultadas» [V secundaria, Mineduc, «Cubicación de materiales e insumos», curriculumnacional.cl, leído 27-nov-2026].
- **La norma de orden de las EETT es NCh 1156** (edición 1999, en partes: /1 general y partes para gastos generales y obras provisionales, obras de construcción, instalaciones y obras complementarias) y la de **cubicación es NCh 353 Of2000 «Construcción - Cubicación de obras de edificación - Requisitos»**, que reemplazó la de 1963 «Mensuras en obras de edificación» [V metadatos vía studylib (resumen de búsqueda) y Mineduc, 27-nov-2026; vigencia en el catálogo INN no confirmada, [I]].
- **Columnas de un itemizado** [V secundaria, Mineduc]: Ítem (número de EETT) · Actividad/partida · Unidad · Cantidad · Precio unitario · Importe (cantidad × PU) · Precio parcial (suma por título). Totalización: **costo directo + gastos generales + utilidades = neto; + IVA = total**.
- **La cubicación no lleva pérdidas.** Cantidades geométricas netas; pérdidas y rendimientos van al APU [V secundaria, Mineduc paráfrasis NCh 353].
- **Público vs privado.** En obra pública MOP, el **presupuesto oficial** es el estudio de cantidades, PU y precio total del Ministerio sin IVA (DS 75 art. 4 n.º 24); el oferente entrega análisis de costos con **gastos generales desglosados y utilidades por separado** (art. 76). En vivienda social DS 49, el ITC MINVU exige listado detallado de partidas por especialidad **con precio unitario en UF**, cantidades y total, y totalización Costo Directo, GG, Utilidades, Subtotal, IVA si aplica, Total (Res. Ex. 6.624/2016, Parte 1, A.6) [V, ambos en LeyChile, leído 27-nov-2026].
- **Modalidad de contrato cambia el sentido de la cantidad**: a **suma alzada** las cantidades son inamovibles salvo partidas declaradas a serie de precios; a **serie de precios unitarios** las cubicaciones son provisionales y se pagan las ejecutadas (DS 75 art. 4 n.º 30-31) [V].

## Detalle técnico

### 1. Estructura jerárquica típica de un itemizado de edificación en altura (privado) [I, práctica de obra; los títulos coinciden con el ITC MINVU y con las especialidades A-J del itemizado de referencia propuesto en §5]
| Nivel 1 (título) | Partidas típicas (nivel 2-3) | Unidad usual |
|---|---|---|
| 0. Gastos generales (a veces fuera del CD, como %) | Profesionales y administración de obra, prevención, garantías y seguros, ensayos de laboratorio, consumos, aseo permanente | gl / mes / % |
| 1. Obras preliminares e instalación de faena | Instalación de faena (oficinas, bodegas, pañol, comedores, SS.HH. DS 594), cierros provisorios, empalmes provisorios, letrero, trazado y niveles, demoliciones | gl, ml (cierro), un (letrero), m² (trazado) |
| 2. Movimiento de tierras y contención | Excavación masiva y de fundaciones, socalzado/pilas, anclajes, rellenos compactados, retiro de excedentes, agotamiento de napa | m³ (en banco), m³ esponjado (retiro), un (anclajes), m³ o un (pilas), gl (agotamiento) |
| 3. Obra gruesa | Emplantillado; hormigón por **grado y elemento** (fundaciones, muros, pilares, vigas, losas, escaleras); **moldajes**; **enfierradura**; albañilerías; estructura metálica | m² (emplantillado, radier con espesor), m³ (hormigón), m² (moldaje), kg (fierro), m² (albañilería), kg o ml (acero) |
| 4. Cubierta e impermeabilización | Losa o estructura de techumbre, cubierta, hojalatería, impermeabilización, aislación | m², ml (canales, forros) |
| 5. Terminaciones | Estucos, enlucidos de yeso, sobrelosas, tabiques, cielos, pavimentos, cerámicos, guardapolvos, puertas, ventanas, quincallería, muebles, pinturas | m², ml (guardapolvo, molduras), un (puertas, ventanas, artefactos) |
| 6. Instalaciones | Agua potable y alcantarillado, artefactos, aguas lluvias, electricidad y corrientes débiles, gas, clima/ventilación, extracción de basura, red húmeda/seca, ascensores | ml (cañerías por diámetro), un (artefactos, equipos, ascensores), gl (proyectos y certificaciones) |
| 7. Obras exteriores y urbanización | Pavimentos exteriores, áreas verdes, cierros definitivos, evacuación de aguas lluvias, empalmes definitivos | m², ml, gl |
| 8. Aseo y entrega | Aseo final, retiro de instalación de faena | gl |
| Resumen | Costo directo · GG · Utilidades · Neto · IVA · Total | $ / UF |

El **ITC MINVU nacional** (DS 49) usa esta misma lógica de títulos: 1 Obras preliminares · 2 Obra gruesa (fundaciones, sobrecimientos, radieres, albañilería, hormigón armado, entramados, tabiques, losas, techumbre) · 3 Terminaciones · 4 Instalaciones · 5 Obras exteriores · 6 Urbanización · 7 Viviendas inclusivas [V, Res. Ex. 6.624/2016, última versión 29-abr-2025 por Res. Ex. 557, LeyChile, leído 27-nov-2026]. Ojo: el ITC es un **itemizado técnico** (requisitos mínimos por partida), no un presupuesto con precios.

### 2. Unidades de medida
NCh 353 privilegia unidades que permitan analizar el precio de cada partida de forma unívoca: m (longitud), m² (superficie), m³ (volumen), kg (peso); además un/pza (unidad), h/día/mes (tiempo), **gl (global, «hoy restringida»)** y % (GG, utilidades) [V secundaria, Mineduc paráfrasis NCh 353, 27-nov-2026]. En Chile se escribe **ml** para metro lineal (jerga, equivale a m) [I].

### 3. Cómo se cubica cada familia (paráfrasis del resumen Mineduc de NCh 353; reverificar con el texto INN antes de usar en contrato)
| Partida | Regla de cubicación | Marca |
|---|---|---|
| Excavación | Volumen **en banco** (terreno natural sin remover) según planos; partidas separadas por precio distinto; talud según mecánica de suelos; sobreexcavación para retirar moldajes; últimos ~0,30 m a mano en fundaciones | [V sec.] |
| Retiro de excedentes | Volumen en banco × **esponjamiento** (tabla de 10 % a 50 % según terreno) | [V sec.] |
| Rellenos | Volumen geométrico neto a rellenar; compactación con tabla de 8 % a 45 %; separados de rellenos de piso | [V sec.] |
| Hormigón armado | **m³**, sin descontar armaduras ni tuberías chicas; se descuentan vanos y aberturas sobre ~0,05 m²; radieres y sobrelosas por **m²** con espesor; **partida separada por tipo de hormigón, elemento, moldaje o equipo** | [V sec.] |
| Intersecciones | Se miden una sola vez, en el orden **1.º pilares y muros, 2.º vigas, 3.º losas** | [V sec.] |
| Muros de HA | Altura entre caras superiores de losa (o hasta fondo de viga); longitud entre paramentos de pilares | [V sec.] |
| Enfierradura | **kg** = masa nominal (kg/m) × longitud con repartición, suples y estribos; trabas y patas +5 % si no se detallan; amarre en el APU; barras >12 m aparte | [V sec.] |
| Albañilería | m² efectivo, descuento de vanos por tabla (porcentaje según tamaño y si tiene pilar) | [V sec.] |
| Tabiques | ml indicando altura o m²; no se descuentan vanos < 3 m² si el dintel es del mismo material; separar seco/seco, seco/húmedo, húmedo/húmedo | [V sec.] |
| Estucos | m², sin descontar molduras ≤ 20 cm; vanos descontados con remate de rasgos en el PU | [V sec.] |
| Cubierta | m² de vertientes sin traslapos; canales, limahoyas y forros por ml con desarrollo | [V sec.] |
| Impermeabilización | Por superficie sin traslapos, con retornos (≥ 20 cm si no se indica); no se descuentan vanos < 1 m² | [V sec.; el resumen dice «longitud», se interpreta superficie, I] |
| Pavimentos, cielos | m² efectivo entre paramentos terminados (pavimentos incluyen umbrales) | [V sec.] |
| Guardapolvos, molduras | ml sin descontar vanos < 1 m | [V sec.] |
| Cerámicos | m² real, se descuentan vanos > 0,5 m² | [V sec.] |
| Pinturas | m² por clase de pintura; vanos < 1 m² descuentan 50 %, > 1 m² el total | [V sec.] |
| Puertas, ventanas | **un** (incluye marco y quincallería si no hay partida aparte) | [V sec.] |
| Artefactos sanitarios | **un**, con llaves, sifones y conexiones en el PU | [V sec.] |
| Cañerías y ductos | **ml por diámetro**, con piezas especiales en el PU | [V sec.] |

### 4. Itemizados y formatos de referencia públicos
| Referencia | Qué es | Estado |
|---|---|---|
| **ITC MINVU DS 49** (Res. Ex. 6.624/2016) | Itemizado técnico de construcción del Fondo Solidario de Elección de Vivienda; los SERVIU pueden pedir **itemizados técnicos regionales** con el mismo formato y correlación, con informe técnico y presupuestario que demuestre que no aumentan costos | [V] LeyChile, última modificación Res. Ex. 557 de 29-abr-2025 |
| ITC DS 27 (PPPF) y otros programas | MINVU publica itemizados por capítulo para otros programas (ej. «ITC CAP 3 DS27») | [V existencia, minvu.gob.cl, búsqueda 27-nov-2026]; contenido no leído |
| **DS 75 MOP (RCOP)** | Define presupuesto oficial, estimativo, compensado, suma alzada, serie de precios unitarios, aumento/disminución y obras extraordinarias; exige GG desglosados y utilidades aparte; obras extraordinarias sin acuerdo: gastos directos + 30 % por GG y utilidad, con tope de 30 % del contrato (art. 105) | [V] LeyChile idNorma 233103, versión 27-feb-2026 |
| **Mercado Público** (Ley 19.886) | Las licitaciones de obra traen EETT, planos y un formulario de oferta económica con el itemizado del mandante para que el oferente ponga PU | [I], no se revisó una licitación concreta |
| **CChC / CDT** | No se encontró un itemizado tipo público de CChC o CDT; Ondac y similares son catálogos privados de APU | [I], búsqueda sin resultado 27-nov-2026 |

### 5. Cómo conviene modelar partidas en la plataforma BIM de la obra (propuesta [I])
| Concepto de obra | Estructura recomendada | Detalle |
|---|---|---|
| Título › partida › subpartida | Árbol de partidas por obra | código ('2.1.03'), nombre, unidad (m2, m3, ml, un, kg), **cubicación de contrato** y partida padre |
| Precio unitario e importe | Separado de la partida | PU (APU) e importe = cantidad × PU congelado; separado para que terreno y subcontratos vean la partida pero **no el precio** |
| Presupuesto total | No se guarda | Es la suma de los importes; evita que diverja |
| Zonas (piso, depto, sector) | Unidades de la obra | vivienda, sector, nivel, departamento; columnas de la matriz partida × unidad |
| Avance | Líneas de avance | % acumulado 0-100 y cantidad ejecutada opcional por partida × unidad |
| Estado de pago | Líneas de EP | importe congelado, % anterior, % actual, % del período, monto = importe × delta/100 |
| Itemizado de referencia | Lista cerrada de cuentas por especialidad | La letra = especialidad A-J (A preliminares, B movimiento de tierra, C obra gruesa, D cubierta, E fachada, F terminaciones, G instalaciones, H exteriores, I entregas y aseo, J gastos generales), con una cuenta «X.00 sin partida (revisar)». No es el itemizado de un cliente: se reemplaza cuando la obra entregue el suyo |
| Fuentes de avance | Contrato de evento | zona · unidad · partida · % acumulado · fuente · confianza · evidencia; WhatsApp, foto con IA, Excel, plataforma |
- Alertín lee estas estructuras por el conector MCP de solo lectura de la plataforma; no prometer que el itemizado está cargado hasta verificarlo en la plataforma de cada obra.

## Fuentes (URL, fecha de consulta)
1. MINVU, Res. Ex. 6.624 (V. y U.) 2016, «Aprueba Itemizado Técnico de Construcción para proyectos del Programa Fondo Solidario de Elección de Vivienda», versión LeyChile al 29-abr-2025 (Res. Ex. 557): https://www.minvu.gob.cl/wp-content/uploads/2026/08/Res.-Ex.-6.624-de-2016-Itemizado-Tecnico.pdf · https://bcn.cl/ahHotB (T1, 27-nov-2026)
2. DS 75 MOP 2004, Reglamento para Contratos de Obras Públicas, arts. 2, 4 (n.º 23, 24, 30-34), 76, 105; versión LeyChile 27-feb-2026: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=233103 (T1, 27-nov-2026)
3. Mineduc, Currículum Nacional, «Cubicación de materiales e insumos» (especialidad Construcción), con resumen de NCh 353 Of2000: https://www.curriculumnacional.cl/614/articles-228610_recurso_6.docx (T2, 27-nov-2026)
4. NCh 1156/1:1999, metadatos vía https://studylib.es/doc/5194243/ (T3 para metadatos; página con 429 al abrirla, se usó el resumen del buscador, 27-nov-2026)
5. buildingSMART, IFC 4.3 property/quantity set definitions: https://github.com/buildingSMART/IFC4.3.x-development/tree/master/reference_schemas/psd (T1, 27-nov-2026)
6. MINVU, ITC DS 27 capítulo 3 (existencia): https://www.minvu.gob.cl/wp-content/uploads/2026/07/ITC_CAP_3_DS27_V18_27_01_2021.pdf (27-nov-2026, no leído)

## Temas nuevos que abrió esta ficha (para el backlog)
- `nch353-cubicacion-reglas` — reglas de cubicación partida a partida contra el texto INN (comprado o en biblioteca), para reemplazar la paráfrasis secundaria.
- `apu-analisis-precios-unitarios` — cómo se arma un APU chileno (materiales, mano de obra con leyes sociales, equipos, pérdidas) y de dónde salen los precios.
- `itc-minvu-itemizados-programas` — ITC de DS 49, DS 19, DS 27 e itemizados regionales SERVIU, versión vigente y diferencias.
- `gastos-generales-utilidades-desglose` — qué entra en GG, cómo se calculan (fijos vs variables por mes) y cómo los exige el MOP.
- `bim-5d-cubicacion-ifc-qto` — cubicación desde modelos IFC (Qto, IfcClassificationReference, duplicados entre disciplinas, LOD) y su brecha con NCh 353.
- `clasificacion-partidas-bim` — sistemas de clasificación (Uniclass, OmniClass, GuBIMclass, lo que pida Planbim) para amarrar el código de partida al tipo IFC; complementa `moldajes-y-hormigon` (moldaje como partida m²).
