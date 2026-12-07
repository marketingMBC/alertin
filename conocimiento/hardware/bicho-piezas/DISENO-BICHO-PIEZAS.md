# Bicho · piezas para hacer de «ojo extra» de Alertín (Hack CChC, 18-20 dic 2026)

Diseño asistido por IA · 28-nov-2026 · **Estado: diseño listo para revisión, sin imprimir.**
Lo revisa una persona del equipo de Bicho (team-39) antes de imprimir: el robot es de ellos y lleva su marca
(`marca/MARCA.md`, «Cristal claro»; piezas nuevas en menta `#8FDCC4`, parachoques en salmón `#F4996F`).
Bicho es **ojo extra, no camino crítico** (`CATALOGO-DISPOSITIVOS.md` §4).

**En corto:** 7 piezas (8 archivos con el inserto bicolor) que se atornillan a la rejilla M3 de 10 mm del Bicho real, sin
tocar sus placas. Mástil con la cámara a 310 mm e inclinación de -20° a +40° en pasos de 10°; ArUco 48 de 80 mm arriba;
bandeja desmontable para la radio WOKY Hack v0; parachoques flexible; bandeja + tapa antipolvo para la Pi 3.
Mallas cerradas en las dos verificaciones (Blender y verificador independiente), sin choques entre piezas en el armado,
GLB de 4,9 MB.

![Bicho con las piezas](renders/bicho-piezas-hero.png)

Otras vistas: `renders/bicho-piezas-explotada.png`, `renders/bicho-piezas-lado.png`, `renders/bicho-piezas-atras.png`.

---

## 0. De qué Bicho se parte (verificado en el repo, no en el robot)

| Hecho | Fuente |
|---|---|
| El Bicho armado es de **2 placas** de 320 × 200 (no 3) con separadores de latón, **sin brazo**. Placa de abajo a 45 mm del suelo (cara de arriba a 49), placa de arriba a 89 (cara de arriba a **93**), nervios de 6 mm por debajo | `docs/robot/terminado-*.jpg`, README «Cuerpo», bitácora 22-nov 02:31, `generar_bicho_v3.py` (`ZB`, `ZT`, `T`, `RIB`) |
| Rejilla Ø3,4 cada 10 mm en x = -150…150, y = -90…90, **sin agujeros en x = ±40** (nervios). Pasacables de 40 × 14 en x = ±130, y = 0 | `grid_pts()`, `pc_placa_completa()` |
| Arriba: parlante en P43 y ReSpeaker en P42 hacia atrás, cámara en el soporte frontal P41 (12° hacia arriba, ~110 mm del suelo) | README, `IMPRIMIR_SOPORTES.md`, foto `terminado-frente.jpg` |
| Cámara Pi Rev 1.3, 640 × 480, 6 fps, montada cabeza abajo (giro de 180° por software), **cable corto** | DEMO-BODEGA §0, bitácora 22-nov 05:50, `estado.md` (reunión 4:04) |
| Front = +X (pasacables delantero, parachoques P05 en x = 140, y = ±60 de la placa de abajo) | `IMPRIMIR.md` tornillería |
| Paneles laterales P60-P65 en las filas y = ±90 y x = ±150, entre placas | `IMPRIMIR_PANELES.md` |

Las posiciones del parlante, el ReSpeaker, la UPS y la Pi dentro del robot se leyeron de las fotos y son **referenciales**:
hay que confirmarlas con el robot en mano (§7). Ninguna pieza nueva depende de ellas salvo la bandeja de la Pi.

### Distribución de la placa de arriba (x adelante, y a la izquierda, mm)

| Qué | Dónde | Por qué ahí |
|---|---|---|
| Mástil P70-P72 | zócalo x 60-110, y -10-40; columna en (85, 15) | Justo detrás del pasacables delantero: el cable plano baja por el frente de la columna y entra al tiro |
| Porta-marcador P73 | 100 × 100 centrado en (6, 48) | Zona libre más grande; lejos del mástil y de la radio para que desde arriba no lo tapen |
| Bandeja de radio P74 | x -57-150, y -99 a -11 | La radio mide 200: solo cabe a lo largo; el costado derecho estaba libre |
| ReSpeaker y parlante (del equipo) | atrás, sin cambios | Se respetan |

---

## 1. Mástil de cámara · P70 zócalo + P71 columna + P72 cuna

**Decisión: lente a 310 mm del suelo, bisagra dentada de 36 dientes (10° por diente), rango -20° a +40°.**

- **Altura.** La maqueta tiene repisas a 25, 50 y 75 cm (DEMO-BODEGA §1.3). A 0,5 m y con 41,4° de campo vertical:

  | Inclinación | Ve (altura a 0,5 m) | Repisa |
  |---|---|---|
  | -10° | 13-404 mm | B1 |
  | **0°** | **121-499 mm** | **B1 entera, mirándola 7° desde arriba** |
  | +10° | 216-607 mm | B1 y B2 |
  | +20° | 304-740 mm | B2 |
  | +30° / +40° | 392-921 / 485-1.201 mm | B2 y B3 |

  **Recomendación: que Bicho mire la B1.** Desde 310 mm, la B2 y la B3 se ven desde abajo: el canto de la repisa tapa la base
  de lo que está atrás (un saco a 100 mm del borde de la B2 pierde ~38 mm de abajo, casi todo su alto de 25-55). Para mirar la
  B2 de frente haría falta el lente a ~550 mm: un mástil así sobre un robot de 1,5-2 kg es una palanca en un vuelco y no se
  justifica para el ojo extra. Si se quiere la B2, mejor subir Bicho a un cajón de 25 cm que alargar el mástil.
- **Campo horizontal a 0,5 m: 504 mm**, la mitad de la repisa de 100 cm. El ArUco de 80 mm se ve de ~100 px (sobra para
  detectar). Como los marcadores 44-46 van en el **borde izquierdo** de cada repisa, Bicho tiene que pararse frente a la mitad
  izquierda (o se agrega un segundo marcador por repisa: lo decide quien es dueño de DEMO-BODEGA, no esta pieza).
- **Bisagra con dientes (no rótula).** Una rótula se corre con las vibraciones de los motores y cada vez queda distinta; con
  dientes de 10° la posición se repite exacta («posición 0 = B1»), que es lo que necesita una calibración de visión. Se
  aprieta con una mariposa M3, sin herramientas. Juego entre dientes 0,4 mm: con 0,2 las caras de los dientes chocaban
  (lo detectó la verificación con BVH; §6). El cachete -Y flexa ~0,6 mm al apretar.
- **Impresa acostada** (hallazgo del 22-nov: el mástil de pie se corta si el robot se vuelca). La columna va en dos piezas
  con el zócalo: si se rompe en un golpe, se cambia la columna (54 g, ~1,5 h [I]) sin tocar la placa. Un perno M3 × 30
  transversal la traba.
- **Cable.** Canal frontal de 17,5 × 1,8 mm con 4 labios alternados; el cable plano de 16 mm entra torciéndolo. La cuna tiene
  **ojales alargados**: acepta la cámara derecha (el cable baja recto; hay que sacar el giro de 180° de `bicho/camara.py`,
  decisión del equipo) o cabeza abajo como hoy (sin tocar software; el cable hace una vuelta por arriba).
- **Cable más largo (comprar).** El cable que trae la Pi Camera mide 15 cm [I, estándar del módulo]. Recorrido nuevo: Pi →
  pasacables delantero (~90 mm) → sube a la placa (~45) → columna (~200) → vuelta de la bisagra (~60) ≈ **40-45 cm**.
  **Cable plano de 15 pines, paso 1,0 mm, de 50 cm** como principal y uno de **1 m** de respaldo (el diseño v3 ya suponía 1 m
  hasta la muñeca del brazo). A 640 × 480 un FFC de 1 m funciona [I]; más largo que eso, kit CSI a HDMI.

## 2. Porta-marcador ArUco · P73 (+ P73N bicolor)

- **ID 48 de DICT_4X4_50**, 80 mm de negro + 10 mm de borde blanco. La bodega usa 40-47 y el plan openBIM reservó 40-49 (DEMO-BODEGA
  §1.4): 48 queda dentro del rango reservado y libre. Hay que anotarlo en `marcadores.json` cuando exista.
- Horizontal, a 108 mm del suelo, sobre 4 patas con tuerca atrapada (los tornillos entran desde abajo: la cara queda limpia).
  Arriba de la imagen = frente de Bicho (+X), así la pose del ArUco da también el rumbo del robot.
- Bicolor (AMS) o lisa + vinilo mate. Se imprime con la cara del marcador sobre la cama: sale plana y mate.
- **Comprobado:** el patrón coincide con `cv2.aruco` (OpenCV 4.x) y el PNG de 600 ppp se detecta como ID 48 reducido a 100 px.
  Un render cenital del modelo armado se pasó por el detector (§6).
- **Límite que hay que saber:** sirve para una cámara **que mira desde arriba** (la de la mini-grúa sobre la maqueta de
  losas, o una cenital). La cámara fija de la **bodega** está al frente, a 1,1 m y 5-10° sobre la repisa: ve este marcador
  casi de canto y no lo va a detectar. Si en la bodega se quiere identificar a Bicho, hace falta un marcador vertical (se
  puede derivar de esta pieza con una escuadra); queda como decisión abierta.

## 3. Bandeja de la radio · P74

- La WOKY Hack v0 (82 × 200 × 46; `woky/medidas/hack.json` y el `.blend`) va **acostada de espalda**: pantalla, PTT y anillo
  a la vista, que es lo que se quiere mostrar («Bicho trae la radio de Alertín»). De pie sería una vela de 200 mm.
- Dos rieles dejan el canal para el clip de cinturón (8,6 mm), paredes de 16 mm, correa de velcro de 20 mm por dos ranuras
  ubicadas **entre** el PTT y la pantalla y entre la pantalla y el NFC: la correa no aprieta el botón.
- Desmontable: la radio sale con la correa; la bandeja con 4 M3. Pesa ~105 g estimados [I] (el piso es grande).
- La radio queda 55 mm a la derecha del eje: ~8 mm de corrimiento del centro de masa [I]; sin efecto a ≤ 40 % de motor.

## 4. Parachoques flexible · P75 · y bandeja + tapa de la Pi 3 · P76 + P77

- **Parachoques:** banda de 2,4 mm sobre 7 zigzags de 1,6 mm, en TPU 95A (la impresora debe tener extrusor directo). Cede
  ~6 mm [I] y protege el canto de la placa de abajo y la maqueta. Usa los agujeros del P05 (x = 140, y = ±60) por debajo de la
  placa: no choca con el panel frontal (x = 150) ni con las ruedas (verificado). PETG como respaldo.
- **Bandeja de la Pi:** 4 postes M2,5 en el patrón 58 × 49 de la Pi y 4 M3 a la rejilla. Resuelve la nota de `IMPRIMIR.md`
  («los agujeros de la Pi no calzan con la rejilla»).
- **Tapa antipolvo:** alto total 31 mm sobre la placa (hay 34 bajo los nervios), techo con 8 ranuras sobre el procesador y
  rejillas en dos costados, pasos para USB/Ethernet, HDMI, micro-USB, audio, cinta GPIO y cinta CSI. No es estanca (Bicho
  «no está listo para obra», CATALOGO §4): evita polvo y que se caiga algo sobre la placa en el escenario.

## 5. Lo de POR-DESARROLLAR.md: por qué no hay piezas extra

Se revisaron las 7 líneas. Ninguna necesita una pieza nueva para la demo:

| Feature | ¿Pieza impresa útil para el Hack CChC? |
|---|---|
| Brazo de 4 servos | No: descartado el 21-nov; archivos ya listos en `brazo_v4/`; no es parte de la demo de bodega |
| LiDAR 2D | El soporte P40 ya existe; falta software (`bicho/lidar.py`), no pieza |
| Señas con la mano | **Lo cubre el mástil**: a +30°/+40° la cámara ve una mano a 0,5-1 m sobre la mesa. Falta la prueba con el robot real |
| Manejar con las manos, gemelo, simulador, botón «Preguntar» | Software |

Fuera de esa lista, lo que sí suma a la demo es una **seta de emergencia de 22 mm** cableada en serie con el interruptor actual
(la línea roja del acta: parada física). Se compra (~CLP 3.000-5.000 [I]); no conviene imprimirla.

---

## 6. Verificación

| Prueba | Resultado | Fuente |
|---|---|---|
| Malla 1 (Blender): aristas no manifold, bordes abiertos, cuerpos | 9/9 en 0 · 0 · 1 | `medidas/bicho-piezas.json` |
| Malla 2 (verificador independiente sin Blender: soldado 1e-4 mm, cada arista en 2 triángulos opuestos, volumen > 0, z mín = 0, 3MF en mm con el mismo n.º de triángulos) | **9 piezas, 0 con falla** | `python3 scripts/verificar_stl.py imprimir` |
| Choques en el armado (BVH): cuna y cámara contra la columna en las 7 inclinaciones; zócalo, marcador y bandeja entre sí y contra P42/P43; radio contra bandeja y mástil; parachoques contra placas y 4 ruedas; tapa contra placas; bandeja contra tapa | 31 pruebas, **0 choques** | `medidas/bicho-piezas.json` → `choques` |
| ArUco: patrón contra OpenCV; detección del PNG a 100 px; render cenital ortográfico del modelo armado pasado por `cv2.aruco` | ID 48 en los tres; en el render la esquina 0 queda arriba a la izquierda con +X arriba: no está espejado | `scripts/marcador_aruco.py`, `scripts/verificar_marcador_render.py` |
| GLB | armado 4,9 MB, explotada 4,9 MB (< 8); reimportado en Blender: 0,33 m de alto (metros, Y arriba bien convertido), 65 mallas, 37 materiales PBR con color | `glb/` |
| Renders | revisados abriéndolos | `renders/` |

Lo que **no** se verificó: nada se imprimió ni se probó en el robot. Tiempos y gramos son estimados [I]: el slicer da los reales.

## 7. Qué medir con el robot en mano (antes de imprimir)

1. **Que Bicho siga armado como en las fotos del 22-nov** y dónde están de verdad la Pi, la UPS, el parlante y el ReSpeaker
   (la bandeja de la Pi y la bandeja de la radio dependen de que esa zona esté libre).
2. **Agujeros libres** de la placa de arriba en x = 70/100, y = 0/30 (mástil); x = -30/50, y = 10/90 (marcador);
   x = 130/-30, y = -50/-60 (radio). Si alguno tiene un tornillo del equipo, se corre la pieza 10 mm.
3. **Largo del cable plano actual** de la cámara y el **tipo de contactos** (mismo lado o lados opuestos) para comprar el de
   50 cm igual.
4. **Medidas de la Pi Camera** del robot (25 × 24, agujeros 21 × 12,5): hay clones con agujeros corridos.
5. **Prueba B00 de tolerancia** del equipo en la impresora que se use (Ø3,4 para M3): los dientes de 0,8 mm dependen de que
   la impresora no engorde paredes.
6. **Dientes de la bisagra:** imprimir primero solo la cuna y la columna (o un recorte de la bisagra) y probar que engranan.
7. **Radio WOKY real:** posición del clip y alto final (los 46 mm son del modelo, no de la radio impresa).
8. **Que el parachoques no roce** el suelo en una rampa o un desnivel del escenario (30 mm de luz).
9. Peso total con todo montado (estimado: piezas ~260 g + radio ~250-300 g [I]) y que los motores a ≤ 40 % lo muevan.

## 8. Compras

| Qué | Cant. | Para |
|---|---|---|
| Cable plano cámara Pi, 15 pines, paso 1,0 mm, **50 cm** | 1 | Mástil |
| Ídem **1 m** (respaldo) | 1 | Mástil |
| Tornillo M3 × 10 | 8 | Radio, bandeja Pi |
| Tornillo M3 × 12 | 8 | Zócalo, marcador |
| Tornillo M3 × 20 | 2 | Parachoques |
| Tornillo M3 × 25 + tuerca mariposa M3 + golilla | 1 | Bisagra |
| Tornillo M3 × 30 | 5 | Perno del zócalo (1) + tapa Pi (4) |
| Tuercas M3 (8) + autoblocantes M3 (3) | 11 | Varios |
| Autorroscante M2 × 6 | 4 | Cámara |
| Autorroscante M2,5 × 6 | 4 | Pi |
| Correa de velcro 20 mm × 30 cm | 2 | Radio |
| Filamento: PETG menta ~180 g, PLA ~40 g, PLA mate blanco ~25 g + negro ~5 g, TPU 95A salmón ~35 g [I] | | Todo |
| Vinilo adhesivo mate imprimible (si no hay AMS) | 1 hoja | Marcador |
| Seta de emergencia 22 mm NC (opcional, §5) | 1 | Parada física |

Tiempo de impresión estimado [I]: ~8-10 h en una Bambu A1, todo junto; el mástil es lo primero (cuna + columna, ~3 h).

## 9. Cómo regenerar

```bash
B=/Applications/Blender.app/Contents/MacOS/Blender                    # Blender 4.2 LTS
cd conocimiento/hardware/bicho-piezas/scripts
$B -b -P generar_bicho_piezas.py -- /tmp/bicho_v3 .. [--sin-render]   # STL, 3MF, GLB, medidas, renders y .blend (~10 s sin render)
python3 verificar_stl.py ../imprimir                                  # 2.ª verificación, sin Blender
python3 -I marcador_aruco.py ../imprimir/porta-marcador               # PNG y SVG del ArUco (OpenCV opcional)
```

Las cotas están arriba en `generar_bicho_piezas.py` (`LENTE_Z`, `MX/MY`, `MK_C`, `RT_*`, `PX/PY`, `TILTS`). El script **lee**
`generar_bicho_v3.py` del repo del equipo de Bicho (commit `cb79dcd`, rama `dev`; ruta en la variable `GEN_V3`) y el `.blend` de la
WOKY Hack; no escribe en ese repo. Ejemplo: `GEN_V3=<ruta>/diseno/blender/generar_bicho_v3.py $B -b -P generar_bicho_piezas.py -- /tmp/bicho_v3 ..`

## Cierre

- **Fuentes:** `conocimiento/PLAN.md`; `CATALOGO-DISPOSITIVOS.md` §4; `hack-prep/DEMO-BODEGA.md` §0, §1.3, §1.4; repo team-39 (`contexto/estado.md`,
  `decisiones.md`, bitácoras 21-22 nov, README, `docs/POR-DESARROLLAR.md`, `diseno/imprimir/{IMPRIMIR,soportes,paneles}`,
  `docs/robot/*.jpg`, `marca/MARCA.md`, `generar_bicho_v3.py` y `generar_soportes_*.py`); `woky/medidas/hack.json` y `woky-hack.blend`.
- **No verificado:** estado físico de Bicho desde el 22-nov; posiciones internas (§7); largo del cable actual; pesos y tiempos [I].
- **Espera decisión:** (1) el equipo team-39 decide si monta las piezas en su robot y si la cámara va derecha (cambio de una línea
  en su software) o cabeza abajo; (2) quien es dueño de DEMO-BODEGA decide si agrega un marcador por repisa a la derecha y si
  Bicho necesita un marcador vertical para la cámara frontal de la bodega.
- **Siguiente paso:** prueba con el robot en mano (lista §7) en la misma prueba del 12-dic, imprimiendo primero el mástil.
