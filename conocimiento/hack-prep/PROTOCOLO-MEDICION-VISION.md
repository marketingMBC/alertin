# Protocolo de medición del conteo por visión (demo bodega · Hack CChC 2026)

El equipo de hardware · 27-nov-2026 · Estado: **criterio, sin código.** Complementa `DEMO-BODEGA.md` (§3 y §5) y responde al tema P1 `protocolo-medicion-demo-vision` de la ficha `conocimiento/conocimiento/fichas/ciencia/vision-conteo-materiales.md` (investigación, 27-nov).

**Regla de fondo:** el número que se diga en el escenario es el que **medimos nosotros en nuestra maqueta**, con fecha, cantidad de ensayos e intervalo. Ninguna cifra de un paper se presenta como nuestra (ficha, lección 10).

---

## 0. Cuándo se mide qué (y una contradicción a resolver)

El código de la demo se escribe en el hack (desde el 18-dic, `DEMO-BODEGA.md` encabezado). Por eso **antes del 15-dic no existe un contador que medir**: lo que se mide antes es el montaje y se prepara el set de prueba con su verdad.

| Fase | Fecha | Qué se mide | Con qué | Se declara el 15-dic |
|---|---|---|---|---|
| **F0 · Montaje** | 12-14 dic | Que la maqueta, la luz, los colores y los marcadores permiten contar | Script de verificación del montaje (§2), no el contador | Sí: resultados del montaje |
| **F0b · Set de prueba con verdad** | 13-14 dic | Nada todavía: se graban los videos de los ensayos con la verdad anotada en la planilla | Webcam del camino crítico, configuraciones pre-sorteadas (§4) | Sí: videos, planilla de verdad y su hash |
| **F1 · Campaña** | 18-19 dic (hack) | Conteo real: ≥ 100 ensayos por condición | El contador del hack corriendo en **modo repetición** sobre F0b + ensayos en vivo nuevos | No (es trabajo del hack) |
| **F2 · Escenario** | día del pitch, antes de subir | Que el resultado de F1 sobrevive a la luz y la mesa reales | 20 corridas del guion en el lugar | No |

**Contradicción a resolver (Rodrigo + auditor del hack, antes del 5-dic):** si la grabación de F0b con verdad anotada cuenta como «preparación permitida». Si sí, F1 sale en horas (el modo repetición procesa 500 ensayos sin tocar la maqueta). Si no, F1 se hace 100 % en vivo durante el hack (≈ 6-8 h de dos personas, §4.3) y F0b se graba igual pero el 18-dic.

---

## 1. Condiciones de prueba

Cada condición se prueba con **≥ 100 ensayos**; cada ensayo mide las **3 zonas** (B1, B2, B3), así que son ≥ 300 observaciones por condición y ≥ 1.500 en total.

| Cód. | Condición | Cómo se reproduce (igual en cada ensayo) | Qué ataca |
|---|---|---|---|
| **C1** | Luz propia | Maqueta cerrada, LED 5.600 K encendida, luz de sala apagada o normal de oficina | Línea base: si falla acá, no hay demo |
| **C2** | Luz de auditorio simulada | C1 + en rotación por ensayo: (a) foco halógeno o LED cálido 3.000 K a 1,5 m desde un costado, (b) proyector encendido detrás apuntando a la sala, (c) flash de celular desde el público, (d) apagar y prender la luz de sala durante la lectura | Luz que entra por el frente abierto |
| **C3** | Mano en cuadro | C1 + una mano entra a la zona y queda 1-3 s; 3 personas con tonos de piel distintos, mangas de colores variados (incluido azul, verde y magenta) | Pieza fantasma; conteo con la mano todavía adentro |
| **C4** | Piezas tocándose | C1 + 2 o 3 piezas del mismo material en contacto (lado con lado, en fila, una montada parcialmente) | Fusión de contornos; prueba el watershed |
| **C5** | Pieza volcada | C1 + 1 pieza acostada o girada 90° (barril acostado, saco de canto, caja de pie) | Forma fuera de la regla; área distinta de `A1` |

Además, una prueba aparte que no es condición sino el **momento clave**:

| Cód. | Prueba | Ensayos | Qué pasa |
|---|---|---|---|
| **G** | Guion | 100 | Estado inicial del guion (5 sacos en B1), una persona saca 1 saco con la mano, se va; se mide si el sistema llega a 4 en ≤ 3 s y si emite el evento una sola vez |
| **Q** | Maqueta quieta | 30 min continuos | Nadie toca; gente pasa por delante (C2 encendida a ratos). Se cuentan eventos de «diferencia» falsos |

---

## 2. F0: medición del montaje (12-14 dic, antes de la declaración)

Pasa o no pasa; se anota el resultado en la pestaña `montaje` de la planilla.

| # | Prueba | Criterio de paso | Si no pasa |
|---|---|---|---|
| M1 | ArUco de esquina detectados con la cámara a 1,1 m | 4 de 4 en 300 de 300 cuadros, en C1 y en cada variante de C2 | Marcador más grande, papel más mate, revisar foco |
| M2 | Separación de color (bandeja de prueba) | ≥ 15 unidades de tono H entre rangos de los 3 materiales; ningún rango toca el de la piel medida en las 3 manos | Cambiar color de filamento ese mismo día |
| M3 | Iluminación | ≥ 500 lux en las 3 zonas (luxómetro de celular vale como referencia [I]); diferencia ≤ 20 % entre la zona más clara y la más oscura | Mover o difuminar la LED |
| M4 | Estabilidad de la cámara | Exposición, balance de blancos y foco iguales tras desenchufar y volver a enchufar 3 veces | Script de ajuste al arranque |
| M5 | Brillo con C2 | Brillo medio de la zona vacía se mueve ≤ 15 % con cada variante (a)-(d) | Cerrar más el frente (visera), bajar la exposición |
| M6 | Reflejos | Ninguna pieza muestra mancha saturada (V > 245) mayor a 5 % de su área bajo la LED | Lijar, cambiar a PLA mate, más difusor |

---

## 3. Métricas

Unidad de observación: **zona × ensayo**. Para cada una se anota la verdad (piezas reales por material) y lo que reporta el sistema: un número o **«revisar»**.

| Métrica | Definición | Por qué |
|---|---|---|
| **Exactitud de conteo exacto por zona** | Zonas con número reportado y **igual** a la verdad (en los 3 materiales) ÷ zonas con número reportado | Lo que el jurado ve: el número es correcto o no. Un AP alto no lo garantiza (Chen 2024: AP 91,41 % con MAE 4,07, en su set) |
| **Error silencioso** | Zonas con número reportado y **distinto** de la verdad ÷ todas las zonas | La falla que no se perdona: un número inventado con confianza. Es 1 − exactitud, medido sobre el total |
| **MAE** | Media de \|reportado − verdad\| sobre zonas con número, por material | Cuánto se equivoca cuando se equivoca |
| **Tasa de «revisar»** | Zonas con «revisar» ÷ todas las zonas | El costo de ser honesto: si es muy alta, la demo no muestra nada |
| **«Revisar» justificado** | Zonas con «revisar» donde un número habría sido incorrecto (se ve en el registro de depuración) ÷ zonas con «revisar» | Distingue prudencia útil de miedo inútil (informativa, sin umbral) |
| **Latencia al número estable** | Segundos desde que la mano sale de la zona hasta el número final (solo C3 y G) | El guion deja 1-3 s de silencio |
| **Eventos falsos** | Eventos de «diferencia» emitidos sin cambio real (prueba Q y C2) | Un WhatsApp falso en escenario es peor que ninguno |
| **Narración contradictoria** | Narraciones del VLM que mencionan un número distinto del del pipeline ÷ narraciones | El VLM solo narra; nunca pone el número (ver §6) |

**Intervalo:** toda proporción se reporta con su **intervalo de Wilson al 95 %**. Referencia rápida: 100 de 100 aciertos da límite inferior ~96,3 %; 300 de 300 da ~98,7 %; 0 errores en 300 deja el error posible hasta ~1 % (regla del tres) [cálculo estándar; verificar con la fórmula al reportar].

---

## 4. Planilla de registro

### 4.1 Archivo

`conocimiento/hack-prep/medicion/ensayos.csv` (una fila por **zona × ensayo**) + `montaje.csv` + `configuraciones.csv` (el sorteo). UTF-8, coma, sin fórmulas; el resumen se calcula aparte, nunca se edita a mano una fila ya registrada (si hay error, fila nueva con `corrige=<id>`).

| Columna | Ejemplo | Nota |
|---|---|---|
| `ensayo_id` | `C3-047` | Condición + correlativo |
| `fecha_hora` | `2026-12-18T16:42:10-03:00` | |
| `fase` | `F1-vivo` / `F1-repeticion` / `F2` | |
| `condicion` | `C3` | `C1`-`C5`, `G`, `Q` |
| `variante` | `mano-persona-2-manga-azul` | En C2: `a`/`b`/`c`/`d` |
| `config_id` | `cfg-0412` | Fila de `configuraciones.csv` |
| `zona` | `B1` | |
| `verdad_saco` · `verdad_barril` · `verdad_caja` | `5` · `0` · `0` | La anota quien **puso** las piezas, antes de mirar la pantalla |
| `rep_saco` · `rep_barril` · `rep_caja` | `4` o `REVISAR` | Lo que mostró el sistema al estabilizarse |
| `confianza` | `alta` / `baja` | |
| `latencia_s` | `1,4` | Solo C3 y G |
| `evento` | `ninguno` / `diferencia` / `reposicion` | |
| `narracion_ok` | `si` / `no` / `na` | ¿La narración repite el número del pipeline sin cambiarlo? |
| `commit` | `a1b2c3d` | Versión del contador |
| `calibracion_hash` | primeros 8 del SHA-256 de `calibracion.json` | Si cambia la calibración, se nota |
| `registro` | rol (`operador-1`) | Nunca nombres en el CSV |
| `video` | `f0b/C3-047.mp4` | Evidencia |
| `nota` | libre | |

### 4.2 Reglas para que la medición no se engañe sola

- **Sorteo previo:** `configuraciones.csv` se genera antes de empezar, con semilla anotada: cuántas piezas por material en cada zona (0 a 5), posición y, en C4/C5, cuáles se tocan o se vuelcan. No se eligen «las que salen bien».
- **Dos roles:** quien pone las piezas anota la verdad sin ver la pantalla; quien lee la pantalla anota lo reportado sin ver la maqueta.
- **Nada se descarta** salvo falla de instrumento documentada (cámara desconectada, maqueta caída) y se cuenta aparte.
- **Calibración congelada** durante una condición completa; si se recalibra, la condición se reinicia desde 0.
- **Ningún dato personal:** las manos aparecen en los videos; no se filman caras (cámara encuadrada a la maqueta) y los videos no salen del equipo.

### 4.3 Esfuerzo

En vivo, un ensayo toma ~30-45 s (poner, esperar, leer, anotar): 100 ensayos ≈ 1 h por condición con dos personas; las 5 condiciones + G + Q ≈ 7-8 h. En modo repetición sobre F0b: minutos.

---

## 5. Umbral go/no-go para usar la demo en vivo

Se evalúa al final de F1 (19-dic noche) y se reconfirma en F2. **Todas** las condiciones de la columna «GO» tienen que cumplirse.

| Prueba | GO en vivo | Por qué este número |
|---|---|---|
| **C1** luz propia | Exactitud ≥ 99 % con **límite inferior Wilson ≥ 97 %**; MAE ≤ 0,02; «revisar» ≤ 5 % | En condiciones propias no hay excusa: es la base |
| **G** guion | **100 de 100** llegan al número correcto en ≤ 3 s; 0 piezas fantasma; 0 eventos duplicados | Es el único minuto que ve el jurado. Un solo fallo en 100 deja el riesgo en hasta ~5 % por pitch |
| **Q** maqueta quieta | 0 eventos falsos en 30 min | Un WhatsApp falso desarma el argumento |
| **C2** luz de auditorio | Error silencioso ≤ 2 % (límite superior Wilson ≤ 4 %); «revisar» ≤ 20 % | Se acepta que pida revisar; no que invente |
| **C3** mano en cuadro | 0 conteos con la mano dentro; error silencioso ≤ 1 % tras salir la mano | Es lo que pasa en el guion |
| **C4** piezas tocándose | Error silencioso ≤ 5 %; «revisar» puede llegar a 50 % | El guion las evita; si ocurren, la demo debe decir «revisar», no un número malo |
| **C5** pieza volcada | Error silencioso ≤ 5 %; «revisar» puede llegar a 50 % | Igual que C4 |
| **Narración** | 0 narraciones contradictorias | El número no puede cambiar entre el recuadro y el WhatsApp |
| **F2** escenario | **20 de 20** corridas del guion en el lugar, con la luz real y después de calibrar | Lo medido en la oficina no viaja solo al auditorio |

**Decisión:**

| Resultado | Qué se hace |
|---|---|
| Todo GO | Demo en vivo; plan B grabado listo igual |
| C1, G, Q y F2 pasan, pero falla C2 | GO condicionado: maqueta con visera cerrada y sin foco de escenario sobre ella; lo decide Rodrigo en el lugar |
| Falla C4 o C5 por **error silencioso** (no por «revisar») | NO-GO hasta corregir: es exactamente la falla que la demo dice no tener |
| Falla C1, G, Q o F2 | **NO-GO en vivo:** se usa el plan B grabado (modo repetición, `DEMO-BODEGA.md` §3.6) y se dice en voz alta que es grabado |

La decisión final de subir en vivo es de Rodrigo (L1, compromete el pitch); el equipo de hardware entrega la planilla y el veredicto.

---

## 6. Modelos fuera del camino crítico (cómo se miden)

- **VLM:** solo narra la foto ya anotada y recibe el número del pipeline como dato. Se mide «narración contradictoria» (§3). Si en F1 aparece una sola contradicción, el mensaje pasa a plantilla fija con el número insertado y el VLM sale. Base: BlindTest, VLM aciertan casi 100 % con formas separadas y fallan cuando se tocan (arXiv 2407.06581, en su set).
- **RF-DETR** (si se entrena): solo `pip install rfdetr`, tallas Nano/Small o Seg-Nano (Apache 2.0); **nunca** `rfdetr[plus]` (Platform Model License 1.0) ni Ultralytics (AGPL-3.0). Se mide aparte, como segunda opinión, en las mismas filas (`rep_*_rfdetr`); no entra al go/no-go salvo que su uso **empeore** el error silencioso del pipeline principal.
- **Bicho:** misma regla: si su conteo discrepa, gana la cámara fija; no entra al go/no-go.

---

## 7. Qué se declara en el pitch y qué no

**Se puede decir (si pasó el umbral), con esta forma:**

> «En nuestra maqueta, en N ensayos por condición entre el 18 y el 19 de diciembre, el conteo por ubicación fue exacto en X % (intervalo 95 %: A-B). Cuando la cámara no está segura, no inventa: en Y % de los casos pidió revisar.»

- Las cifras salen **solo** del resumen de `ensayos.csv`, con N, fechas e intervalo.
- Se dice «maqueta», nunca «obra» ni «bodega real».
- Se muestra la tasa de «revisar» junto a la exactitud: es el argumento de confianza, no una debilidad.
- Sobre lo que no se ve: «la cámara cuenta lo que ve; lo de atrás se cruza con el ingreso y el consumo esperado» (ficha, lección 9).

**No se dice:**

- «99,7 %», «F1 0,99», «91 % de AP» ni ninguna cifra de paper como si fuera de Alertín. Si se cita literatura, con autor, año y «en su propio set», y en la lámina de contexto, no en la de resultados.
- «mAP» o «AP»: en la demo medimos conteo exacto y MAE, no detección.
- «Precisión de 100 %» aunque el resultado sea 100/100: se dice «100 de 100 en nuestra maqueta» con su intervalo.
- Ninguna cifra del equipo fuera de la lista de cifras verificadas del equipo. Las cifras de esta campaña son de una maqueta de hack: para usarlas después del hack (deck, web, propuesta) Rodrigo tiene que llevarlas a la lista de cifras verificadas primero.

---

## 8. Propuesta al especialista openBIM: cómo representar la bodega en el IFC

*(Propuesta del equipo de hardware; la decisión de modelado es del especialista openBIM. No edité `MAPEO-MARCADORES.md`.)*

**Hallazgo (medido 27-nov con IfcOpenShell 0.9.0 sobre `ifc/schependomlaan-ifc2x3/design-model.ifc`, SHA-256 `2c3565ca1904f2aa…`):** el modelo ya trae **100 `IfcSpace`**, dos de ellos con `LongName = 'berging'` (bodega) en `00 begane grond`:

| GlobalId | Name | Piso | NetFloorArea | Altura |
|---|---|---|---|---|
| `3ZMk1e17XESP$vROePi38_` | A0.02 | 00 begane grond | 3,70 m² | 2.620 mm |
| `12AHbNFjr4FRJYlF1r7pMB` | 2.10 | 00 begane grond | 5,67 m² | 2.620 mm |

No hay `IfcElementAssembly` ni `IfcZone` en el archivo.

**Opciones:**

| Opción | Qué es | Honestidad | Costo | Recomendación |
|---|---|---|---|---|
| **A. Apuntar a un `IfcSpace` existente** y dejar el stock fuera del IFC | `marcadores.json` amarra la maqueta de bodega al GUID `12AHbNFjr4FRJYlF1r7pMB` (la berging más grande); B1/B2/B3 son subzonas de la maqueta en el JSON, no del IFC; el stock vive en el inventario de prueba (JSON / bitácora de Alertín) | Alta, si se dice: «la bodega de la maqueta se amarra a un recinto de bodega del modelo de diseño; en una obra real la bodega de faena es temporal y casi nunca está en el modelo» | Cero cambios al IFC; hash intacto | **Recomendada** |
| B. Crear un `IfcSpace` nuevo «bodega de faena» | Agregar un espacio con `ObjectType`/`LongName` de bodega de obra en una copia del IFC | Media: es un recinto inventado dentro de un modelo de terceros (CC BY 4.0 permite adaptar, con atribución y declarando el cambio) | Copia del IFC con otro hash; algo más que explicar | Solo si el jurado debe ver la bodega de faena en el visor |
| C. Stock como `IfcElementAssembly`/`IfcBuildingElementProxy` con cantidades | Representar los sacos como elementos dentro del `IfcSpace` | Baja: un saco en bodega no es un elemento construido; mezclar inventario (dato que cambia cada minuto) con el modelo (dato de diseño) confunde y obliga a reescribir el IFC por cada saco | Alto | **No** |

**Recomendación en una línea:** opción A: el IFC solo da la **ubicación** (GUID del `IfcSpace` `12AHbNFjr4FRJYlF1r7pMB`, berging 2.10), y el **stock vive fuera del IFC**; el vínculo con BIM es la partida que consume ese material (la losa del mapeo del especialista openBIM), no el saco como objeto.

**Dos consecuencias para `DEMO-BODEGA.md` que ya apliqué en mi archivo:**
1. El modelo tiene 4 pisos más techo: el guion decía «bodega del piso 8» y «losa del piso 8». Pasa a «la bodega de la planta baja» y a la losa del primer piso (`0QMRbnWY93Av6dpvLwMXTd`, 74,542 m³, IDs 10-13 del mapeo del especialista openBIM).
2. **Choque de IDs ArUco:** el especialista openBIM usa 0-3 (anclas) y 10-21 (elementos, más reserva); la bodega usaba 0-3, 10-12 y 20. Propuesta: la bodega pasa a **40-47** (esquinas 40-43, repisas 44-46, puerta 47), dentro de `DICT_4X4_50`. Pido al especialista openBIM reservar 40-49 para la bodega en `mapeo.csv`.

---

## Cierre

- **Fuentes consultadas:** ficha `vision-conteo-materiales.md` (investigación, 27-nov: lecciones 2, 6, 7, 8, 9, 10; BlindTest arXiv 2407.06581; Chen 2024 doi 10.3390/buildings14061661; README de rf-detr) · `MAPEO-MARCADORES.md` (el especialista openBIM, 27-nov) · `DEMO-BODEGA.md` (el equipo de hardware, 27-nov) · IFC Schependomlaan leído con IfcOpenShell 0.9.0 el 27-nov (`IfcSpace`, `BaseQuantities`).
- **No verificado:** que el reglamento del hack acepte F0b (videos con verdad) como preparación; los valores de Wilson se recalculan con la fórmula al reportar; luxómetro de celular como instrumento (referencia, no medición calibrada).
- **Espera aprobación de Rodrigo (por separado):** (1) si F0b se graba antes del 15-dic (con el auditor del hack); (2) decisión en vivo o plan B según el umbral, el día del pitch.
- **Paral especialista openBIM:** opción A del §8 y reserva de IDs 40-49.
- **Siguiente paso:** el especialista openBIM confirma §8 antes del 12-dic para que `marcadores.json` se arme con el GUID correcto en F0.
