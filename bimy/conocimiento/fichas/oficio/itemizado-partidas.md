# Itemizado de partidas de un presupuesto de edificación en Chile (y cómo se mapea a Metabuild BIM e IFC)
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

### 1. Estructura jerárquica típica de un itemizado de edificación en altura (privado) [I, práctica de obra; los títulos coinciden con el ITC MINVU y con las especialidades A-J de Metabuild BIM]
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

### 5. Cómo modela partidas Metabuild BIM (leído en el repo `metabuild-bim`, 27-nov-2026)
| Concepto de obra | Tabla / pieza | Detalle |
|---|---|---|
| Título › partida › subpartida | `public.partidas` (migración 0008, **no aplicada**, requiere OK de Rodrigo) | `code` ('2.1.03'), `name`, `uom` (texto: m2, m3, ml, un, kg), `qty_total` = **cubicación de contrato**, `parent_id` (árbol, misma obra por FK compuesta) |
| Precio unitario e importe | `public.partida_presupuesto` | `unit_price` (APU) y `budget` = qty × PU congelado; tabla aparte para que `field` y `contractor` vean la partida pero **no el precio** (RLS `cost.read`) |
| Presupuesto total | no se guarda | Es la suma de `budget`; evita que diverja |
| Zonas (piso, depto, sector) | `public.units` | `kind`: vivienda, sector, nivel, departamento, obra; columnas de la matriz partida × unidad |
| Avance | `progress_lines` (0009) | `pct` acumulado 0-100 y `qty` ejecutada opcional por partida × unidad |
| Estado de pago | `payment_state_lines` (0010) | `budget` snapshot, `pct_prev`, `pct_current`, `pct_delta`, `amount = budget × delta/100` |
| Itemizado del catálogo del modelo | `PARTIDAS` en `app/src/catalogo-clasificador.js` | Lista **cerrada** de 32 cuentas (B.01 Fundaciones m³, C.01-C.05 hormigón por elemento m³, C.06 estructura metálica ml, C.07 enfierradura kg, D.01 cubierta m², E.01 ventanas un, F.01 tabiquería m², F.03 pavimentos m², G.05 cañerías ml, G.11 ascensores un, H.01 exteriores m², X.00 sin partida…). La letra = especialidad A-J (`estructura-obra.js`: A preliminares, B movimiento de tierra, C obra gruesa, D cubierta, E fachada, F terminaciones, G instalaciones, H exteriores, I entregas y aseo, J gastos generales). «No es el itemizado de un cliente»: se reemplaza cuando el cliente entregue el suyo |
| Fuentes de avance | `fuentes-avance.js` (contrato de evento) | `zona · unidad · partida · pct acumulado · fuente · confianza · evidencia`; WhatsApp, foto con IA, Excel, plataforma; sensores solo como contrato |

### 6. Mapeo itemizado chileno → clase IFC → cantidad (Qto) → partida del catálogo
Conjuntos de cantidades base verificados en el repositorio oficial de buildingSMART IFC 4.3 (`reference_schemas/psd`, leído 27-nov-2026): **Qto_WallBaseQuantities** (Length, Width, Height, Gross/NetFootprintArea, Gross/NetSideArea, Gross/NetVolume, Gross/NetWeight) · **Qto_SlabBaseQuantities** (Width, Length, Depth, Perimeter, Gross/NetArea, Gross/NetVolume, peso) · **Qto_BeamBaseQuantities** y **Qto_ColumnBaseQuantities** (Length, CrossSectionArea, superficies, Gross/NetVolume, peso) · **Qto_ReinforcingElementBaseQuantities** (Count, Length, Weight) · **Qto_WindowBaseQuantities / Qto_DoorBaseQuantities** (Width, Height, Perimeter, Area) · **Qto_CoveringBaseQuantities** (Width, Gross/NetArea) [V].

| Partida del itemizado | Clase IFC | Cantidad que alimenta | Cuenta catálogo | Ojo |
|---|---|---|---|---|
| Hormigón en muros (m³) | IfcWall / IfcWallStandardCase (modelados por EST o de hormigón) | NetVolume | C.01 | Muros de tabique/albañilería van a F.01 en m² (NetSideArea) |
| Moldaje de muros (m²) | IfcWall | NetSideArea × 2 caras (I) | **no existe en el catálogo** | Partida clásica chilena ausente: brecha |
| Hormigón en losas (m³) | IfcSlab | NetVolume | C.02 | Sobrelosa/pavimento → F.03 en m²; losa de techo → D.01 |
| Moldaje de losa (m²) | IfcSlab | NetArea (fondo) (I) | no existe | Brecha |
| Hormigón en vigas / pilares (m³) | IfcBeam / IfcColumn | NetVolume | C.03 / C.04 | Acero → C.06 en ml |
| Escaleras (m³) | IfcStair / IfcStairFlight / IfcRamp | volumen | C.05 | |
| Enfierradura (kg) | IfcReinforcingBar / IfcReinforcingMesh | Weight | C.07 | Rara vez modelada: en la práctica sale de la planilla de fierro o de cuantías |
| Fundaciones (m³) | IfcFooting / IfcPile | volumen | B.01 | Excavación (m³ en banco) no es un elemento IFC: se cubica aparte |
| Ventanas / puertas (un) | IfcWindow / IfcDoor | conteo | E.01 / F.02 | Algunos itemizados cobran ventanas por m² (Area) |
| Pavimentos, revestimientos (m²) | IfcCovering | NetArea | F.03 | |
| Cañerías (ml por diámetro) | IfcPipeSegment / IfcFlowSegment (IFC2x3) | Length | G.05 / G.12 | En IFC2x3 todo es IfcFlowSegment: sin el nombre de tipo cae en G.12 «otras» |
| Ascensores (un) | IfcTransportElement | conteo | G.11 | |
| Instalación de faena, GG, aseo (gl) | sin elemento IFC | — | A, J, I sin partidas en el catálogo | Su avance se declara (WhatsApp, plataforma), no se mide en el modelo |

**Cómo se mide el avance de una partida con el modelo** [I, diseño coherente con el código leído]: avance de C.02 en la zona P5 = Σ NetVolume de las losas de P5 marcadas como ejecutadas ÷ Σ NetVolume de las losas de P5. Eso entra como evento `{zona:'P5', partida:'C.02', pct, fuente, confianza, evidencia}` y queda en `progress_lines`; el estado de pago cobra `budget × (pct_current − pct_prev)`. Para que cuadre con el contrato, la **cuenta del catálogo debe apuntar al `code` de la partida del itemizado del cliente** (hoy el catálogo y la tabla `partidas` son listas separadas). En IFC el vínculo estándar es **IfcClassificationReference** asociado al tipo vía IfcRelAssociatesClassification [I, conocimiento del esquema IFC; no verificado en esta sesión].

**Estructura del dataset de prueba** (`tools/harness/datos/dc-riverside.json`, DC Riverside, LOD200, DURAARK, CC0): `{fuente, columnas, dicc, modelos[]}`; 4 modelos IFC2X3 (ARQ, EST1, EST2, CLI); cada elemento es una fila `[dbId, clase, nombre, objectType, tipo, piso, materiales, cantidades, caja, globalId]` con textos en un diccionario. Las clases más frecuentes son IfcFlowSegment, IfcFlowFitting, IfcBeam, IfcColumn, IfcWallStandardCase, IfcMember, IfcWindow, IfcSlab [V, leído en el archivo 27-nov-2026]. Muchas `cantidades` vienen vacías: por eso el catálogo marca `estimada: true` (caja envolvente, **no es cubicación**).

## Cómo lo usa Bimy en obra
- «¿En qué unidad va el moldaje, la enfierradura, la cerámica?» → m², kg, m² (con regla de vanos).
- «¿Por qué el volumen del modelo no calza con la cubicación de la oficina técnica?» → revisa duplicados entre disciplinas (ARQ y EST con la misma losa), orden de intersecciones de NCh 353 (el modelo puede contar el nudo dos veces), descuento de vanos (IFC NetVolume descuenta todo vano; NCh 353 solo sobre ~0,05 m²), y si la cantidad es `estimada`.
- «Armame el itemizado base para una obra de 15 pisos» → propone los títulos de §1 y las cuentas del catálogo, y advierte que el del cliente manda.
- Alertas: partida sin unidad o con «gl» en algo cubicable; % de avance declarado mayor que la cantidad medida en el modelo; partida del modelo en X.00 (sin clasificar); suma de EP que supera el presupuesto de la partida; obra extraordinaria sin convenio (MOP: tope 30 %).
- Traducción a gerente: «la losa del 5 está al 100 % en volumen, pero la partida C.02 del contrato incluye moldaje: no la cobres al 100 % si el contrato no separa moldaje».

## Errores comunes y trampas
- **Confundir itemizado técnico MINVU con presupuesto**: el ITC fija requisitos mínimos; los precios los pone la entidad patrocinante en UF.
- **Meter pérdidas en la cubicación**: van en el APU. Si el cubicador ya sumó 5 % y el APU también, se duplica.
- **Usar «gl» para todo**: un global no se puede medir ni cobrar por avance; NCh 353 lo trata como restringido.
- **Un solo precio para todo el hormigón**: NCh 353 pide separar por grado (H-25, H-30), elemento y moldaje; el catálogo de Metabuild BIM agrupa solo por elemento.
- **Creer que el modelo cubica**: Revit/IFC entrega volúmenes geométricos que siguen las reglas del modelador, no las de NCh 353; la enfierradura casi nunca viene; lo `estimada` es una caja.
- **Traslapo «40 diámetros»** del resumen Mineduc es convención de cubicación de ese texto, no regla de diseño: el largo de empalme lo fija el calculista (DS 60) [I].
- **Cobrar en el EP por % del modelo sin mirar el contrato**: a suma alzada las cantidades no se reajustan; a serie de precios se paga lo ejecutado verificado (DS 75 art. 4).
- **0008 no está aplicada**: hoy las partidas del catálogo viven en el navegador; no prometer a un cliente que el itemizado ya está en la base.

## Fuentes (URL, fecha de consulta)
1. MINVU, Res. Ex. 6.624 (V. y U.) 2016, «Aprueba Itemizado Técnico de Construcción para proyectos del Programa Fondo Solidario de Elección de Vivienda», versión LeyChile al 29-abr-2025 (Res. Ex. 557): https://www.minvu.gob.cl/wp-content/uploads/2026/08/Res.-Ex.-6.624-de-2016-Itemizado-Tecnico.pdf · https://bcn.cl/ahHotB (T1, 27-nov-2026)
2. DS 75 MOP 2004, Reglamento para Contratos de Obras Públicas, arts. 2, 4 (n.º 23, 24, 30-34), 76, 105; versión LeyChile 27-feb-2026: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=233103 (T1, 27-nov-2026)
3. Mineduc, Currículum Nacional, «Cubicación de materiales e insumos» (especialidad Construcción), con resumen de NCh 353 Of2000: https://www.curriculumnacional.cl/614/articles-228610_recurso_6.docx (T2, 27-nov-2026)
4. NCh 1156/1:1999, metadatos vía https://studylib.es/doc/5194243/ (T3 para metadatos; página con 429 al abrirla, se usó el resumen del buscador, 27-nov-2026)
5. buildingSMART, IFC 4.3 property/quantity set definitions: https://github.com/buildingSMART/IFC4.3.x-development/tree/master/reference_schemas/psd (T1, 27-nov-2026)
6. Repo `metabuild-bim`: `supabase/migrations/0008_bim_obra_partidas.sql`, `0009_bim_avance.sql`, `0010_bim_estados_pago.sql`, `docs/CATALOGO-MODELO.md`, `docs/FUENTES-AVANCE.md`, `app/src/catalogo-clasificador.js`, `app/src/estructura-obra.js`, `tools/harness/datos/dc-riverside.json` (leído 27-nov-2026)
7. MINVU, ITC DS 27 capítulo 3 (existencia): https://www.minvu.gob.cl/wp-content/uploads/2026/07/ITC_CAP_3_DS27_V18_27_01_2021.pdf (27-nov-2026, no leído)

## Temas nuevos que abrió esta ficha (para el backlog)
- `nch353-cubicacion-reglas` — reglas de cubicación partida a partida contra el texto INN (comprado o en biblioteca), para reemplazar la paráfrasis secundaria.
- `apu-analisis-precios-unitarios` — cómo se arma un APU chileno (materiales, mano de obra con leyes sociales, equipos, pérdidas) y de dónde salen los precios.
- `itc-minvu-itemizados-programas` — ITC de DS 49, DS 19, DS 27 e itemizados regionales SERVIU, versión vigente y diferencias.
- `gastos-generales-utilidades-desglose` — qué entra en GG, cómo se calculan (fijos vs variables por mes) y cómo los exige el MOP.
- `bim-5d-cubicacion-ifc-qto` — cubicación desde modelos IFC (Qto, IfcClassificationReference, duplicados entre disciplinas, LOD) y su brecha con NCh 353.
- `clasificacion-partidas-bim` — sistemas de clasificación (Uniclass, OmniClass, GuBIMclass, lo que pida Planbim) para amarrar el código de partida al tipo IFC; complementa `moldajes-y-hormigon` (moldaje como partida m²).
