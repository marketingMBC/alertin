# Mapeo marcador ArUco → GUID → partida → cantidad (Hack CChC 2026)

El especialista openBIM · 27-nov-2026 · preparación previa permitida, **se declara el 15-dic** · sin código de la demo.
Base: decisión del equipo del 27-nov (condiciones 2 y 4).

## 1. Modelo base

| Campo | Valor |
|---|---|
| Modelo | Schependomlaan, modelo de diseño (edificio residencial de 4 pisos + fundación + techo, Nijmegen, Países Bajos) |
| Archivo | `hack-prep/ifc/schependomlaan-ifc2x3/design-model.ifc` (49,3 MB, IFC2X3, ArchiCAD, vista CoordinationView 2.0 + QuantityTakeOffAddOnView) |
| Fuente | github.com/openBIMstandards/Archive-DataSetSchependomlaan, ruta `Design model IFC/IFC Schependomlaan.ifc` (leído 27-nov) |
| Licencia | **CC BY 4.0**, «(C) original owners» (`LICENSE.MD` del repo, copia en `LICENSE.txt` junto al IFC) |
| Atribución obligatoria en lámina y repo | «Modelo: DataSet Schependomlaan, openBIMstandards, CC BY 4.0» |
| Pisos (IfcBuildingStorey) | -1 fundering · 00 begane grond · 01 eerste verdieping · 02 tweede verdieping · 03 derde verdieping · 04 dak |
| Clasificación | NL/SfB (4 cifras) en los 1.410 elementos estructurales y de obra gruesa medidos |
| Unidades | longitud mm, área m², volumen m³ |

Materialidad: losas de hormigón armado (in situ y prefabricadas) y muros de albañilería sílico-calcárea y ladrillo. No es un edificio 100 % de hormigón: en la demo se dice «obra gruesa» y las partidas de hormigón son las losas.

## 2. Partidas de la maqueta (propuesta)

Traducción NL/SfB → partida del itemizado de demo. El precio unitario lo fijal equipo como **ficticio de demo** y se rotula así en pantalla; no es cifra de la lista de cifras verificadas del equipo ni de un cliente.

| Código NL/SfB | Partida del itemizado de demo | Unidad | Cantidad desde el IFC | Precio unitario **FICTICIO** de demo |
|---|---|---|---|---|
| 23.21 Vrijdragende vloeren | 3.1 Losa de hormigón armado | m³ | `BaseQuantities.NetVolume` | CLP 180.000 / m³ (FICTICIO) |
| 22.21 / 22.11 Massieve wanden | 2.1 Muro de albañilería portante | m² | `BaseQuantities.NetSideArea` | CLP 25.000 / m² (FICTICIO) |
| 21.22 / 21.12 Spouwwanden | 2.2 Muro doble (cámara) | m² | `BaseQuantities.NetSideArea` | CLP 38.000 / m² (FICTICIO) |

Los precios son números redondos inventados para que la demo calcule un subtotal. No vienen de un presupuesto, de un cliente ni de la lista de cifras verificadas del equipo, y en pantalla llevan siempre el rótulo «precio ficticio de demo».

## 2b. Reglas de cantidad (v2, 27-nov, a partir de `conocimiento/fichas/oficio/nch353-cubicacion-reglas.md`)

- **Albañilería en m²** («sin importar el espesor», NCh 353 según la fuente secundaria de la ficha). Se usa `BaseQuantities.NetSideArea`, que descuenta los vanos completos. NCh 353 los descuenta por tramos, así que el neto IFC queda **bajo** la cubicación chilena (muro doble: 24,88 m² neto contra 31,45 m² bruto). En la demo se dice «área neta del modelo; la oficina técnica ajusta los vanos según NCh 353».
- **Losa en m³ con `NetVolume`.** Verificado con IfcOpenShell 0.9.0 (27-nov): en la losa 01 el volumen de la geometría es **74,542 m³ = NetVolume**; en las losas 02 y 03 también coinciden.
- **Prohibido pagar losas con `BaseQuantities.NetArea`/`GrossArea`.** En la losa 01, NetArea = 4,24 m² y la cara superior de la geometría mide **323,29 m²**. Lo medí: 4,24 m² es exactamente la cara inferior más baja de la losa (la zona de 0,29 m de espesor). El exportador tomó una cara y no la planta. Lo mismo pasa en las losas 02 (3,85 contra 219,85 m²) y 03 (3,38 contra 217,65 m²). Si una partida de losa va en m² (moldaje, terminación), el área se **calcula de la geometría** (cara superior) y se declara así.
- **La diferencia de 19 m³ entre ArchiCAD y el IFC no viene de muros que atraviesan la losa** (se refuta la hipótesis [I] de la ficha). Por la geometría, la losa tiene espesor **variable**: 318,37 m² con fondo a z = 2,68 (0,23 m) y 4,24 m² con fondo a z = 2,62 (0,29 m). La cuenta da 318,37 × 0,23 + 4,24 × 0,29 ≈ 74,5 m³. El «Gross Volume with Holes» de ArchiCAD (93,687 m³ = 323,06 × 0,29) multiplica toda la planta por el espesor **máximo**. Los muros que cruzan la franja de la losa suman ≈ 1,3 m³ (estimado por caja envolvente), del orden del 2 %, no del 20 %.
- **Alerta de cantidad:** si el `NetArea` de una losa es menor que 0,5 × el área en planta de su geometría, o si `GrossVolume − NetVolume` > 10 %, Alertín marca la línea «cantidad a revisar con oficina técnica» antes del EP. IDS 1.0 **no puede** comparar dos valores entre sí ni con la geometría, así que esta regla vive en Alertín y no en el IDS (queda anotada en la descripción de A4b).

## 3. Tabla de mapeo (borrador, 12 marcadores)

Diccionario sugerido: OpenCV `DICT_4X4_50` (IDs 0-49, robusto a baja resolución en celular). Tamaño impreso ≥ 4 cm con borde blanco.

- **ID 0-3: anclas de la maqueta** (esquinas de la base). No mapean a GUID; dan pose y escala para saber qué piso se está mirando.
- **ID 10-49: elementos.** Un marcador = un paño de un elemento. Un GUID puede tener varios paños (losa grande dividida en 4); avance del elemento = paños detectados como ejecutados / paños totales.

| ArUco | Piso | Clase IFC | GlobalId | NL/SfB | Partida | Paños | Cantidad modelo |
|---|---|---|---|---|---|---|---|
| 10-13 | 01 eerste verdieping | IfcSlab | `0QMRbnWY93Av6dpvLwMXTd` | 23.21 | 3.1 Losa HA | 4 | 74,542 m³ |
| 14-17 | 02 tweede verdieping | IfcSlab | `2WhALKJ6HDCBIy$zrtx8Xo` | 23.21 | 3.1 Losa HA | 4 | 50,797 m³ |
| 18 | 00 begane grond | IfcWallStandardCase | `0sp70S3SL34xgjHRQAVzCH` | 22.21 | 2.1 Muro albañilería | 1 | 29,382 m² |
| 19 | 01 eerste verdieping | IfcWallStandardCase | `0CqTK2cer2YubDT0sUqCjK` | 22.21 | 2.1 Muro albañilería | 1 | 29,382 m² |
| 20 | 01 eerste verdieping | IfcWall | `3xcd5VqGn5fu$PUBghiK4$` | 21.22 | 2.2 Muro doble | 1 | 24,878 m² |
| 21 | 02 tweede verdieping | IfcWallStandardCase | `25xnmjtXDBEeYnceWKw7hY` | 22.21 | 2.1 Muro albañilería | 1 | 29,382 m² |

Reserva para el «momento en vivo» (el jurado coloca la pieza): **ID 4** losa 03 derde verdieping `1S4kav8FL1RQylSmEgz4YB` (50,262 m³) e **ID 5** muro `2akm4sEy18KhqU2hKpeBjG` (28,013 m²). IDs 6-9 y 22-39 libres.

Datos extraídos con IfcOpenShell 0.9.0 sobre el IFC descargado (27-nov). **Tabla congelada el 27-nov en `hack-prep/mapeo.csv`** (IDs 0-21 avance, 40-49 bodega), contra el IFC con SHA-256 `2c3565ca1904f2aa61adab92024cf3755b2c5b21a498144d3094d7cb58cebec7`. **Recongelado el 27-nov (v2)** con la albañilería en m²: SHA-256 de `mapeo.csv` = `9ce6e9080f84dcab1cb8f8d89abf345544ae20d883d4bf53e812452787e843c4`. Si cambia cualquiera de los dos hashes, el mapeo se rehace.

Cuidados con el GUID:
- Tiene 22 caracteres en base64 IFC e incluye `$` y `_`: guardarlo como texto entre comillas, nunca en una URL sin codificar ni en una celda que Excel pueda transformar.
- El marcador apunta al GUID **del modelo de diseño**. Los modelos 4D semanales del mismo dataset (exportados desde Synchro) **no conservan los GUID** (0 comunes de 1.552, medido 27-nov): no mezclar archivos.

## 3b. Bodega (demo del equipo de hardware, `PROTOCOLO-MEDICION-VISION.md` §8): opción A validada

El especialista openBIM valida la **opción A** del equipo de hardware (27-nov). El IFC da solo la **ubicación** y el stock vive **fuera del IFC**, en el inventario de prueba y la bitácora de Alertín.
- Ubicación: `IfcSpace` `12AHbNFjr4FRJYlF1r7pMB`, Name «2.10», LongName «berging», 00 begane grond, NetFloorArea 5,668 m² (verificado 27-nov con IfcOpenShell). Ojo: el `IfcSpace` cuelga del piso por **agregación** (`IfcRelAggregates`), no por contención. Si se consulta el piso, se usa `get_aggregate`, no `get_container`.
- Marcadores **40-47**: esquinas 40-43, repisas B1-B3 = 44-46, puerta 47. 48-49 quedan en reserva. Todos apuntan al mismo GUID de espacio, porque las repisas son subzonas de la maqueta y no del IFC.
- Se descarta la opción C (sacos como elementos IFC): el inventario cambia cada minuto y no es un elemento construido. La opción B solo se usa si el jurado necesita ver la bodega de faena en el visor; en ese caso se declara como modificación de un modelo CC BY 4.0.
- Vínculo con BIM: consumo esperado = partida que usa el material (losa 01, IDs 10-13, 74,542 m³), no el saco como objeto.
- Frase para la demo: «la bodega de la maqueta se amarra a un recinto de bodega del modelo; en obra real la bodega de faena es temporal y casi nunca está en el modelo».

## 4. De la observación al borrador de estado de pago

1. La cámara detecta los IDs visibles → la tabla los traduce a GUID y paño.
2. Estado por GUID: `NO_INICIADO` (0 paños) · `EN_EJECUCION` (algunos) · `EJECUTADO` (todos). `APROBADO` solo lo pone el jefe de obra.
3. Cantidad ejecutada del período = cantidad modelo × (fracción actual − fracción del estado de pago anterior).
4. Línea del borrador = partida · cantidad ejecutada · precio unitario de demo · subtotal. Sale como **borrador**: lo aprueba el jefe de obra y queda en la bitácora (condición 3 del acta).
5. Alertín escribe `Alertin_ControlAvance.EstadoAvance` en una copia del IFC y se corre `ids/avance.ids` en vivo: A6 pasa de 0 de M a N de M.

## 5. Desvío → topic BCF 3.0

Hay desvío cuando, a la fecha de corte: (a) un elemento programado como ejecutado no se detecta; (b) se detecta un paño de un elemento no programado para el período; (c) el estado observado contradice el aprobado anterior (paño que desaparece).

Un topic por GUID desviado (no uno por paño), con:

| Campo BCF 3.0 | Valor |
|---|---|
| `markup.bcf` › Topic `Guid` | UUID nuevo por topic |
| `TopicType` | `Desvío de avance` (declarado en `extensions.xml` de la raíz, obligatorio en 3.0) |
| `TopicStatus` | `Open` |
| `Title` | `Losa 01 eerste verdieping: 2 de 4 paños ejecutados, programado 4 de 4` |
| `Priority` | `Alta` si afecta una línea del estado de pago; si no, `Normal` |
| `Labels` | partida (`3.1 Losa HA`), piso, período (`EP-01`) |
| `AssignedTo` | rol «Jefe de obra» (sin nombres ni correos de personas) |
| `DueDate` | fecha de corte del estado de pago |
| `Description` | qué se esperaba, qué se observó, impacto en la línea del borrador |
| `CreationAuthor` | `alertin@agente` (agente de IA, lo dice explícito) |
| `Comments` | uno de Alertín con la evidencia; la respuesta del jefe de obra queda como segundo comentario |
| Viewpoint `.bcfv` | `Components/Selection/Component IfcGuid="<GlobalId>"`, cámara sobre el elemento |
| `snapshot.png` | foto de la maqueta con el recuadro del marcador (solo maqueta, nunca personas) |

Ojo técnico: `reporter.Bcf` de IfcTester 0.9.0 genera **BCF 2.1**. El ejemplo 3.0 se generó con `bcf.v3` de `bcf-client` 0.9.0.

**Ejemplo generado (27-nov):** `hack-prep/bcf/ejemplo-desvio-bcf3.bcfzip`. Es un topic «Desvío de avance» sobre la losa `0QMRbnWY93Av6dpvLwMXTd` con 1 comentario y 1 viewpoint. `bcf.version` = 3.0, y los 5 archivos (markup, bcfv, extensions, version, project) **validan contra los XSD oficiales** de buildingSMART/BCF-XML rama `release_3_0`. Todavía no tiene `snapshot.png` (se agrega con la foto de la maqueta) ni cámara: el visor tiene que hacer zoom a la selección.

**Cómo probarlo en un visor externo (pendiente, antes del 12-dic):**
1. Abrir `ifc/schependomlaan-ifc2x3/design-model.ifc` en un visor con BCF 3.0. Opciones: BIMcollab Zoom (gratuito) o Bonsai (Blender, panel BCF, que usa la misma librería; sirve para leer, pero no cuenta como visor independiente).
2. Importar `bcf/ejemplo-desvio-bcf3.bcfzip`.
3. Criterio de aprobado: aparece 1 topic con tipo «Desvío de avance», prioridad Alta, 3 etiquetas y 1 comentario, y al abrir el viewpoint queda seleccionada la losa del 01 eerste verdieping (GUID `0QMRbnWY93Av6dpvLwMXTd`).
4. Si el visor no lee 3.0, se anota cuál y en qué versión, y se cae a BCF 2.1 solo para ese visor. Se declara así; no se dice «compatible con todo».

## 6. Lo que esto no cubre

- IDS verifica la parte alfanumérica: no mide geometría, no detecta interferencias, no prueba que la pieza esté bien construida.
- La maqueta representa el modelo: el avance medido es de la maqueta, no de una obra real. No se dice «gemelo digital» (acta, disenso especialista openBIM y equipo de hardware).
- Ninguna frase de certificación: «implementa IDS y BCF, estándares abiertos de buildingSMART».
