# WOKY · la radio de Alertín en 3D: diseño, distribución de placas y cómo regenerarlo

**Diseño asistido por IA · 28-nov-2026 · v0.1 · borrador para el equipo.** Texto de la carcasa cambiado a ALERTÍN el 7-dic-2026.
«WOKY» es el nombre de trabajo (de *walkie-talkie*). En la carcasa dice **ALERTÍN**. Se apoya en
`../RADIO-INTELIGENTE.md` (producto v2 §2.3, hack §3) y `../CATALOGO-DISPOSITIVOS.md`. Nada de esto se promete a un
cliente: qué se promete lo decide el equipo.

**Convención.** [V] leído en la fuente el 28-nov-2026 · [V snippet] visto solo en el resumen del buscador o de una tienda ·
[I] estimado o inferido · [M] medido en el modelo con `scripts/` (distancia mínima superficie a superficie).

---

## 0. En diez líneas

1. **Cuatro formatos**, todos paramétricos y regenerables con un comando: **Pebble** (disco Ø108 × 30), **Classic**
   (estadio 62 × 145 × 32), **Clip** (54 × 108 × 24) y **Hack v0** (82 × 200 × 46, envuelve una ESP32-S3-BOX-3 real).
2. **Lenguaje:** cuerpo naranja pastel mate con cantos muy redondos, tapa arena, una «lente» de PETG translúcido
   esmerilado con el **anillo de luz** (el círculo de estado), PTT naranja como único acento, ALERTÍN en bajo
   relieve en Montserrat Bold, ícono NFC en relieve donde se toca la tarjeta. Sin tornillos a la vista por delante.
3. **NFC lejos de todo lo metálico:** bobina justo detrás de 1,2-2,2 mm de plástico, ferrita detrás, ≥ 10 mm de parlante,
   batería y LED [M], y ≥ 17 mm de cualquier antena de radio [M] (meta 15 mm, la holgura que Espressif pide alrededor de
   una antena [V]).
4. **Antenas arriba**, en FPC pegadas al plástico, con la PCB recortada para dejar ≥ 15 mm sin cobre [M] en Pebble y
   Classic. Ningún inserto de latón ni pintura metálica cerca.
5. **Hack v0:** la BOX-3 (61 × 66 × 16,6 mm [V]) entra con 0,3 mm por lado y 0,2 mm de espuma adelante [M]; el PN532 queda
   a 12,8 mm de la BOX-3 [M].
6. **Mecánica:** pared 2,2 mm, holgura 0,15-0,3 mm, junta de cordón de silicona Ø1,5 comprimido 20 % (meta IP54 [I]),
   insertos térmicos M2.5, ASA o PETG (PLA no), cada pieza impresa sin soportes en caras vistas.
7. **Mallas:** 26 piezas en STL y 3MF, todas cerradas y manifold, verificadas dos veces: en Blender y con un verificador
   independiente (§8).
8. **Imprimir el 12-13 dic:** solo `imprimir/hack/` (4 piezas). Pebble, Classic y Clip son maquetas de forma del producto v2,
   que necesita una PCB que no existe todavía.
9. **Comprar el kit completo ESP32-S3-BOX-3, no la «3B»:** solo el completo trae el adaptador BREAD [V, guía de usuario].
10. **Lo que falta medir con la placa en mano** está en §9; lo que decide Rodrigo, en §10.

---

## 1. Qué hay y cómo regenerarlo

```
woky/
  scripts/            modelo paramétrico (bpy, Blender 4.2.2 LTS)
    woky_lib.py         geometría procedural (anillos + tapas), booleanos, chequeo, STL/3MF, render
    woky_build.py       piezas comunes (cuerpo con junta, clip, cámara, lente) y cierre de cada variante
    variante_{hack,pebble,classic,clip}.py   una por formato: parámetros arriba, electrónica abajo
    comparativa.py      render de las 3 variantes de producto
    verificar_stl.py    verificador sin Blender (python3 del sistema)
    generar_todo.sh     todo, en serie
    fuentes/            Montserrat (licencia OFL incluida) e ícono de Alertín (`alertin-512.png`)
  blend/woky-*.blend   colecciones Carcasa · Electrónica · Vista explotada · Render
  imprimir/<variante>/ STL + 3MF por pieza (mm, orientadas para imprimir) + LEEME-IMPRESION.md
  renders/             hero y explotada por variante + comparativa
  medidas/<variante>.json   chequeo de cada malla, distancias y choques medidos
```

```bash
cd conocimiento/hardware/woky/scripts
./generar_todo.sh            # todo con renders (≈ 15 min)
./generar_todo.sh --rapido   # modelos, STL/3MF y medidas sin renders (≈ 3 min)
/Applications/Blender.app/Contents/MacOS/Blender -b -P variante_hack.py -- --sin-render   # una sola
python3 verificar_stl.py ../imprimir                                                    # revisar mallas
```

**Cambiar una cota:** se edita la constante al principio de la variante (p. ej. `BOX3`, `HOLG`, `VENTANA_MARGEN` en
`variante_hack.py`) o en `MEC` de `woky_build.py` (pared, inserto, junta) y se vuelve a correr. Todo sale de ahí: no hay
nada modelado a mano. Cada corrida reescribe `medidas/` y avisa si algo choca o si una malla no cierra.

**Cómo está hecho (para el hack):** cada carcasa es una malla procedural de anillos de contorno conectados vértice a
vértice (sale cerrada por construcción). Reborde, ranura de la junta y lengua van dentro del perfil, sin booleanos,
porque los booleanos con caras coplanares fueron la fuente de los errores de malla. Agujeros, ventanas, texto y jefes son
booleanos EXACT seguidos de una soldadura de vértices a 0,2 µm.

---

## 2. Los formatos

| | **Pebble** | **Classic** | **Clip** | **Hack v0** |
|---|---|---|---|---|
| Para qué | Chaleco de capataz; el más «objeto» | Mano, cinturón; el más walkie | Solapa o pecho; el más chico | Demo del Hack CChC 18-20 dic |
| Medidas (mm) | Ø108 × 30 | 62 × 145 × 32 | 54 × 108 × 24 | 82 × 200 × 46 |
| PTT | Arco de 42 mm en el canto izquierdo | Lateral izquierdo 36 × 12 | Frontal Ø30 | Botón industrial 22 mm al frente |
| Luz | Anillo de 14 LED alrededor de toda la cara (abierto abajo, §3.1) | Anillo de 12 LED alrededor del parlante | Punto de estado | Anillo de 16 LED alrededor del PTT |
| NFC | Bobina 26 × 14 bajo el ícono, abajo de la cara | Bobina 30 × 18 al centro | Bobina Ø46 **alrededor del PTT**: se toca la tarjeta sobre el botón | PN532 V3 arriba |
| Parlante | 40 mm, cámara sellada ≈ 11 cm³ [M] | 40 mm, cámara ≈ 11 cm³ [M] | 28 mm [I], cámara ≈ 4,8 cm³ [M] | El de la BOX-3 |
| Antenas | LTE, WiFi/BT, LoRa en FPC sobre el canto superior | LTE (adelante) y LoRa (atrás) en la joroba; WiFi arriba | LTE arriba, WiFi lateral; sin LoRa | Las de la BOX-3 (WiFi) |
| Batería [I] | 38 × 28 × 7 ≈ 1.000 mAh | 42 × 50 × 7 ≈ 2.200 mAh | 36 × 20 × 5 ≈ 450 mAh | 40 × 60 × 8 ≈ 2.500 mAh |
| Carga | Pines pogo (sin USB: más estanco) | USB-C con tapón TPU | USB-C con tapón TPU | USB-C del cargador |
| Sujeción | Clip de chaleco | Clip de cinturón | Imán + placa por dentro de la tela | Clip de chaleco |
| Tornillos | 3 | 4 | 2 (§9) | 4 |
| Piezas impresas | 7 | 8 | 7 | 4 |

**Lectura honesta de las baterías:** son lo que cabe sin violar las distancias de abajo, no lo que pide el turno. Con la
meta de ≥ 10 h de RADIO-INTELIGENTE §2.3, solo el Classic y el Hack se acercan [I, sin medir consumo]. El Clip es un
formato de prueba corta o de WiFi solamente; el Pebble, de jornada media.

---

## 3. Lógica de sistema (con razones)

### 3.1 NFC

| Regla | Por qué | Cómo quedó |
|---|---|---|
| Bobina detrás de una ventana **sin metal** y lo más cerca posible de la cara | El NFC es campo magnético a 13,56 MHz: el metal cerca amortigua y desintoniza la antena y baja el alcance [V, TI SLOA241C §1.2] | Bobina a 4,3 mm (Pebble), 2,3 mm (Classic), 2,4 mm (Clip) de la superficie [M]; Hack: PN532 apoyado en la cara interior (2,2 mm de pared) |
| **Ferrita** entre la bobina y la PCB, batería o plano de tierra | Una lámina de ferrita entre el metal y la bobina recupera la distancia de operación y obliga a sintonizar la antena **con la ferrita puesta** [V snippet, NXP AN11564; V, TI SLOA241C §1.2] | Lámina 0,3 mm detrás de cada bobina; en el Clip, disco con agujero para el pulsador |
| **≥ 10 mm** entre bobina y superficies metálicas si se puede | «Recommended spacing … between metal surfaces and the NFC/HF RFID antenna coil is 10 mm» y ≈ 10 mm al plano de tierra [V, TI SLOA241C §1.2] | Parlante 10,0 / 15,1 / 10,0 mm; LED 15,7 / 11,3 mm; batería 12,1 / 17,7 mm (Pebble / Classic / Clip) [M]. Excepciones en §5 |
| **≥ 15 mm** a las antenas de radio | No hay cifra de NXP para esto en lo que se pudo abrir; se usa la holgura de 15 mm que Espressif pide alrededor de una antena dentro de una carcasa [V, guía de hardware ESP32-S3] como piso [I] | 17-73 mm [M] en las 3 variantes |
| **Nunca un lazo de cobre cerrado alrededor de la bobina** | Un anillo conductor cerrado alrededor de una bobina se comporta como una espira en corto y le roba el campo [I, física básica de inducción] | El flex de LED del Pebble es una «C» abierta abajo (300°), con el hueco justo donde está la bobina |
| Zona marcada | El usuario tiene que saber dónde tocar | Ícono NFC en relieve 0,5 mm sobre la bobina; en el Clip, aro en relieve + ícono en el botón |
| Sintonía final | La ferrita, la carcasa y el metal cercano cambian la inductancia | Medir y resintonizar con la carcasa armada (§9) |

### 3.2 Antenas

- **Arriba**, lejos de la mano (que agarra el medio o aprieta el PTT) y de la batería: LTE ↔ batería ≥ 45 mm [M] en Pebble y Classic.
- **Sin cobre alrededor:** Espressif recomienda ≥ 15 mm libres en todas las direcciones alrededor de la antena dentro
  de la carcasa [V]. Por eso la PCB del Pebble se corta en z = 10 mm y la del Classic termina 15 mm bajo la antena
  WiFi: LTE ↔ PCB 38 / 32 / 48 mm, WiFi ↔ PCB 15,6 / 19,1 / 23,0 mm [M].
- **Módulo con conector, antena aparte:** se usa ESP32-S3-MINI-1**U** (versión con conector para antena externa) para
  poder llevar la antena WiFi al canto en FPC [V snippet, existe en la ficha MINI-1/MINI-1U]; el módem y el LoRa también
  van con FPC.
- **Sobre plástico:** las FPC tipo Taoglas FXUB63 se pegan directo a una tapa de plástico o vidrio [V snippet]. No hay
  insertos de latón a menos de 15 mm de una antena: por eso los tornillos están en los lados y abajo.
- **Sin pintura metálica, sin cromados ni insertos** en la joroba ni en el canto superior.
- **Aislación entre antenas:** LTE ↔ WiFi 17,8 / 10,3 / 16,8 mm y LTE ↔ LoRa 17,8 / 14,5 mm [M]. Es lo que más
  preocupa: hay que medir el acoplamiento con un analizador de red (§9).

### 3.3 Micrófonos, parlante, batería y PTT

| Tema | Regla | Cómo quedó [M] |
|---|---|---|
| Micrófonos | 2 MEMS a 2-4 cm, con puerto, malla y espuma, lejos del parlante | Centros a 25 / 24 / 22 mm; agujeros Ø1,0 mm con malla acústica; Pebble en el canto superior (hacia la boca, si va en el pecho), Classic y Clip al frente arriba. Parlante a 23 / 40 / 10 mm |
| Parlante | Cámara acústica sellada | Pieza aparte en PETG pegada con espuma: ≈ 11 / 11 / 4,8 cm³ brutos |
| Batería | Aislada del calor del módem | Módem ↔ batería 6,2 (con la PCB entre medio) / 10,1 / 9,1 mm |
| PTT | Que se apriete con guante | Pebble 42 mm de arco × 10 mm; Classic 36 × 12 mm sobresaliendo 1 mm; Clip Ø30; Hack 22 mm industrial. Todos con pestaña interior que no deja salir el botón |

### 3.4 Mecánica

| Regla | Cómo quedó |
|---|---|
| Junta para IP54 [I] | Cordón de silicona Ø1,5 en una ranura de 1,8 × 2,0 mm; la tapa trae una lengua de 1,2 × 0,8 mm que lo aprieta un 20 % (dentro del 15-30 % típico de una junta tórica [I]). Tapón de TPU en el USB-C. Malla acústica en los micrófonos |
| Insertos | M2.5 térmicos, agujero Ø3,8 × 5,5 en los jefes (cierre) y Ø3,8 × 4,6 ciego en la tapa (clip). Ajustar al inserto comprado |
| Pared y holguras | Pared 2,2 mm; holgura 0,15 mm en lentes, 0,3 mm en PTT y BOX-3 |
| Material | ASA para carcasas y PTT (sol de obra), PETG translúcido para lentes, PETG para máscara, cámara y clips, TPU 95A para tapones. **PLA no** |
| Impresión sin soportes en caras vistas | Frente con la cara vista arriba (los cantos redondos son domo); tapa con la cara trasera en la cama, con **chaflán 45°** en vez de redondeo para no colgar; los soportes que hacen falta (techo interior del frente) quedan adentro |
| Caída de 1,5 m [I] | Meta, sin ensayo. A favor: cantos redondos de 4-6 mm, junta que amortigua, PTT protegido por su pestaña. Pendiente: bumper de TPU (no modelado) |

---

## 4. Distribución de placas por variante (cotas en mm, centro de la cara = origen salvo indicación)

**Pebble** (z hacia arriba desde el centro del disco; la cara mira hacia −y)

| Bloque | Dónde | Por qué ahí |
|---|---|---|
| Antenas LTE / WiFi / LoRa | Canto superior a 70-110° / 130-150° / 30-50°, FPC sobre el plástico | Lo más alto y lejos de la mano y la batería; 18° entre cada una |
| Micrófonos | Canto superior a ±12,5 mm, puerto radial | Apuntan a la boca con la radio en el pecho |
| Parlante 40 mm + cámara | Centro, 6 mm arriba del centro | Detrás de la rejilla de la cara |
| Bobina NFC + ferrita | 31 mm abajo del centro, bajo el ícono | Lejos de las antenas (60-73 mm) y a 10 mm del imán del parlante |
| PCB | Disco Ø92 cortado en z = 10, con muescas en los jefes | Zona de antenas sin cobre |
| Módem / ESP32 / LoRa | Cara trasera de la PCB, a la derecha / izquierda / centro, cerca de sus antenas | Coaxial corto |
| Batería | Abajo, detrás de la PCB | Lejos de antenas y módem |
| PTT | Canto izquierdo (167-213°) | El pulgar de la mano derecha cae ahí con la radio en el chaleco |
| Carga | 2 pines pogo atrás, abajo | Sin agujero en el canto |

**Classic** (z desde la base): parlante y anillo de luz z = 40 · bobina NFC z = 84 · micrófonos z = 100 · WiFi z = 110-116 ·
joroba con LTE (adelante) y LoRa (atrás, 14,5 mm detrás) z = 126-136 · batería detrás, z = 18-68 · módem y ESP32 atrás
de la bobina (con ferrita entre medio), z = 78-94 · PTT z = 62-98 a la izquierda · USB-C abajo.

**Clip** (z desde la base): PTT con bobina alrededor z = 30 · ALERTÍN z = 60 · parlante 28 mm z = 77 · micrófonos y punto de luz
z = 100 · LTE en el techo interior z = 104 · WiFi en el lateral derecho z = 78-91 · batería abajo, detrás de la ferrita ·
módem y ESP32 en z = 38-54 · imanes atrás en z = 76.

**Hack v0** (z desde la base): PTT 22 mm con anillo de 16 LED z = 30 · BREAD z = 48-66 · BOX-3 z = 66-132 · ALERTÍN z = 139 ·
PN532 z = 145-185 · batería detrás de la BOX-3 · cargador con USB-C al costado derecho z = 95-118 · interruptor derecho z = 128.

---

## 5. Distancias medidas en el modelo [M]

Distancia mínima entre superficies, calculada con BVH sobre las mallas en `medidas/<variante>.json`.

| Par | Meta | Pebble | Classic | Clip |
|---|---|---|---|---|
| NFC ↔ antena LTE | ≥ 15 | 72,7 | 33,1 | 51,0 |
| NFC ↔ antena WiFi/BT | ≥ 15 | 60,0 | 17,0 | 31,0 |
| NFC ↔ antena LoRa | ≥ 15 | 60,0 | 37,4 | n/a |
| NFC ↔ parlante (imán) | ≥ 10 | 10,0 | 15,1 | 10,0 |
| NFC ↔ batería | ≥ 10 o ferrita | 12,1 | 17,7 | 8,8 (detrás de la ferrita) |
| NFC ↔ LED más cercano | ≥ 10 | 15,7 | 11,3 | LED fuera del lazo |
| NFC ↔ metal dentro del lazo | ≥ 10 | n/a | n/a | pulsador 17,0 · USB-C **3,2** (detrás de la ferrita) |
| Micrófono ↔ micrófono (centros) | 20-40 | 25 | 24 | 22 |
| Micrófono ↔ parlante | máximo | 23,2 | 39,6 | **9,7** |
| Módem ↔ batería | ≥ 10 | **6,2** (PCB entre medio) | 10,1 | **9,1** |
| Antena LTE ↔ PCB | ≥ 15 | 38,2 | 32,3 | 48,0 |
| Antena WiFi ↔ PCB | ≥ 15 | 15,6 | 19,1 | 23,0 |
| Antena LoRa ↔ PCB | ≥ 15 | 15,6 | 31,3 | n/a |
| LTE ↔ WiFi | máximo | 17,8 | **10,3** | 16,8 |
| LTE ↔ LoRa | máximo | 17,8 | 14,5 | n/a |

| Hack v0 | Meta | Medido |
|---|---|---|
| PN532 ↔ BOX-3 (su antena WiFi está adentro) | ≥ 10 (TI) / 15 (Espressif) | **12,8** |
| PN532 ↔ batería / cargador / interruptor / anillo LED | ≥ 10 | 28,7 / 38,0 / 22,0 / 92,6 |
| BOX-3 ↔ marco frontal | 0,2-0,3 | 0,2 (espuma) |
| BOX-3 ↔ postes de la tapa | 0,4 | 0,4 (espuma) |
| BOX-3 ↔ batería | ≥ 5 | 11,0 |
| Cuerpo del PTT ↔ tapa / BREAD | ≥ 2 | 3,8 / 5,0 |

**Choques:** 0 en las 4 variantes (electrónica contra carcasa y entre componentes), descontando los contactos buscados
(lente en su asiento, tapa contra frente, botón en su lente).

**En negrita, lo que no cumple la meta y por qué se aceptó:** en el Clip no cabe todo a 10 mm en 54 mm de ancho; el
USB-C queda detrás del disco de ferrita y hay que medir la sintonía. En el Pebble, el módem y la batería quedan a 6,2 mm
con la PCB entre medio: el módem Cat-1 transmite a ráfagas [I]; si se calienta, se pasa a una almohadilla térmica hacia
el frente. Classic LTE ↔ WiFi 10,3 mm: medir aislación. Hack: el PN532 a 12,8 mm de la BOX-3 cumple TI pero no los 15 de
Espressif; no se sabe dónde está la antena WiFi dentro de la BOX-3 [I], así que se prueba la lectura con el WiFi
transmitiendo.

---

## 6. Hack v0: cotas de compra

| Pieza | Cota usada | Fuente |
|---|---|---|
| ESP32-S3-BOX-3 | 61 × 66 × 16,6 mm | [V] Tabla de especificaciones de Espressif, `docs/_static/box_3_hardware_overview/specs_for_box_3.png` en github.com/espressif/esp-box |
| Radio de esquina de la BOX-3 | 8 mm | [I] Hay STEP oficial en el mismo repositorio (`hardware/esp32_s3_box_3_shell/`); Blender no lo abre sin complemento: medirlo en FreeCAD o con la placa |
| BOX-3 kit completo con BREAD | sí | [V] Guía de usuario Espressif: el kit BOX-3 trae DOCK, SENSOR, BRACKET y BREAD; el BOX-3B solo DOCK |
| BREAD | 61 × 17,6 × 11,4 mm reservados | [I] holgura: medir |
| PN532 V3 | 42,7 × 40,4 × 4 mm | [V snippet] Robu, Easyelecmodule, Newegg (1,68 × 1,59 in); Elechouse dice que la V4 tiene la misma forma, agujeros e interfaz que la V3 [V snippet] |
| Botón 22 mm | agujero Ø22,3; cuerpo Ø26 × 36 mm detrás del panel | [I] verificar el modelo comprado |
| Anillo 16 LED | Ø44,5 / Ø31,5 | [I] |

Holguras medidas en el modelo: 0,3 mm por lado alrededor de la BOX-3 en un marco de 5 mm; la cara de la BOX-3 queda
0,2 mm detrás de la pared y el marco la cubre 2 mm por lado (`VENTANA_MARGEN`). Cuatro postes desde la tapa la empujan
con 0,4 mm de espuma.

---

## 7. Walkies estudiados (referencia, no copia)

| Equipo | Qué se tomó | Medidas | Fuente |
|---|---|---|---|
| Motorola CLP446 | Formato de pecho/solapa → Clip | 88 × 50 × 19 mm (batería BT60), 24 mm con BT90; 68-85 g | [V snippet] ficha CLP446 de Motorola Solutions |
| Hytera PNC370 | Radio PoC 4G vertical → proporción del Classic | 121 × 55,5 × 24 mm, 185 g | [V snippet] Hytera y revendedores |
| Inrico T320 | PoC 4G con pantalla → la BOX-3 del hack hace ese papel | (sin cota encontrada) | [V snippet] RADIO-INTELIGENTE §2.4 |
| Zello Work | La lógica de PTT por internet con identidad por usuario | USD 8/usuario/mes | [V snippet] zello.com |
| Micrófonos-parlante de radio (genérico) | PTT grande en el canto, parlante al frente, se lleva en el chaleco → Pebble | | [I] |

Ninguna forma, logo ni detalle de esas marcas está en el modelo.

---

## 8. Verificación de mallas

Cada pieza pasó dos chequeos: (1) en Blender con bmesh (aristas no manifold, bordes abiertos, normales incoherentes,
volumen positivo, componentes), y (2) con `scripts/verificar_stl.py`, sin Blender, que relee los STL, suelda vértices y
exige que cada arista la compartan exactamente 2 triángulos con orientación opuesta, un solo cuerpo, volumen positivo,
3MF en milímetros con el mismo número de triángulos y la pieza apoyada en z = 0.

<!-- TABLA -->
| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| classic | classic-camara-parlante | 768 | 0 | 0 | 0 | 1 | 3.3 | 43.2 × 43.2 × 9.8 | millimeter | OK |
| classic | classic-clip | 1548 | 0 | 0 | 0 | 1 | 9.4 | 83.8 × 8.6 × 22.0 | millimeter | OK |
| classic | classic-frente | 19676 | 0 | 0 | 0 | 1 | 38.8 | 62.0 × 145.0 × 26.5 | millimeter | OK |
| classic | classic-lente | 9792 | 0 | 0 | 0 | 1 | 5.5 | 50.0 × 50.0 × 3.4 | millimeter | OK |
| classic | classic-mascara | 9552 | 0 | 0 | 0 | 1 | 0.8 | 41.0 × 41.0 × 0.8 | millimeter | OK |
| classic | classic-ptt | 1300 | 0 | 0 | 0 | 1 | 2.1 | 39.4 × 13.4 × 5.0 | millimeter | OK |
| classic | classic-tapon-usb | 1320 | 0 | 0 | 0 | 1 | 0.2 | 13.0 × 6.5 × 4.9 | millimeter | OK |
| classic | classic-trasera | 4940 | 0 | 0 | 0 | 1 | 23.6 | 62.0 × 136.0 × 6.8 | millimeter | OK |
| clip | clip-camara-parlante | 768 | 0 | 0 | 0 | 1 | 1.6 | 30.8 × 30.8 × 8.6 | millimeter | OK |
| clip | clip-frente | 15952 | 0 | 0 | 0 | 1 | 25.7 | 54.0 × 108.0 × 19.4 | millimeter | OK |
| clip | clip-placa-iman | 836 | 0 | 0 | 0 | 1 | 3.9 | 46.0 × 24.0 × 4.4 | millimeter | OK |
| clip | clip-ptt | 2450 | 0 | 0 | 0 | 1 | 3.2 | 36.0 × 36.0 × 4.4 | millimeter | OK |
| clip | clip-punto-luz | 256 | 0 | 0 | 0 | 1 | 0.0 | 6.4 × 6.4 × 2.8 | millimeter | OK |
| clip | clip-tapon-usb | 1320 | 0 | 0 | 0 | 1 | 0.2 | 13.0 × 6.5 × 4.9 | millimeter | OK |
| clip | clip-trasera | 3996 | 0 | 0 | 0 | 1 | 16.6 | 54.0 × 108.0 × 5.8 | millimeter | OK |
| hack | hack-clip | 1532 | 0 | 0 | 0 | 1 | 11.4 | 99.8 × 8.6 × 22.0 | millimeter | OK |
| hack | hack-frente | 14870 | 0 | 0 | 0 | 1 | 69.9 | 82.0 × 200.0 × 39.5 | millimeter | OK |
| hack | hack-lente | 1536 | 0 | 0 | 0 | 1 | 5.3 | 53.0 × 53.0 × 3.4 | millimeter | OK |
| hack | hack-trasera | 5340 | 0 | 0 | 0 | 1 | 47.7 | 82.0 × 200.0 × 26.6 | millimeter | OK |
| pebble | pebble-camara-parlante | 768 | 0 | 0 | 0 | 1 | 3.3 | 43.2 × 43.2 × 9.8 | millimeter | OK |
| pebble | pebble-cara | 9800 | 0 | 0 | 0 | 1 | 24.0 | 97.4 × 97.4 × 3.9 | millimeter | OK |
| pebble | pebble-clip | 1588 | 0 | 0 | 0 | 1 | 7.5 | 69.8 × 8.6 × 22.0 | millimeter | OK |
| pebble | pebble-frente | 9822 | 0 | 0 | 0 | 1 | 24.5 | 108.0 × 108.0 × 24.0 | millimeter | OK |
| pebble | pebble-mascara | 8248 | 0 | 0 | 0 | 1 | 4.6 | 88.0 × 88.0 × 0.8 | millimeter | OK |
| pebble | pebble-ptt | 1380 | 0 | 0 | 0 | 1 | 2.1 | 14.9 × 44.4 × 10.0 | millimeter | OK |
| pebble | pebble-trasera | 4960 | 0 | 0 | 0 | 1 | 26.8 | 108.0 × 108.0 × 6.8 | millimeter | OK |

26 piezas, 0 con falla
<!-- /TABLA -->

---

## 9. Lo que falta verificar (con la placa en mano o en banco)

1. **Hack, antes de imprimir las dos:** radio de esquina y micrófonos de la BOX-3 (`VENTANA_MARGEN`), medidas del BREAD,
   largo del botón de 22 mm. Imprimir un trozo de prueba del marco (≈ 40 min).
2. **NFC:** lectura de la tarjeta a través de la carcasa armada con el WiFi transmitiendo (Hack) y resintonía con la
   ferrita y la carcasa finales (producto), como pide TI SLOA241C.
3. **Antenas (producto):** VSWR y aislación LTE ↔ WiFi ↔ LoRa con analizador de red, con la mano en el PTT.
4. **Junta IP54 [I]:** chorro de agua y talco en el prototipo; en el Clip, si la tapa abre abajo con 2 tornillos, agregar gancho.
5. **Calor:** módem Cat-1 transmitiendo al sol de Santiago en verano (Pebble, módem ↔ batería 6,2 mm).
6. **Caída de 1,5 m [I]** sobre hormigón, 6 caras, y decidir si va bumper de TPU.
7. Cotas de los componentes del producto v2 (módulos, parlante 28 mm del Clip, baterías): todas [I] hasta elegir número de parte.

## 10. Lo que decide Rodrigo

1. **Qué formato sigue** para el producto (Pebble, Classic o Clip) y si el Clip vale la pena con su batería chica.
2. **Comprar** el kit ESP32-S3-BOX-3 completo (no la 3B) y la lista de `imprimir/hack/LEEME-IMPRESION.md`. Este
   documento no compra nada.
3. **Colores:** naranja pastel y arena (provisorios); el choque con el «Cristal claro» de Bicho (RADIO-INTELIGENTE
   §9) lo cierra el equipo con la identidad de Alertín (`sitio/`).
4. **Nombre:** «WOKY» es de trabajo; en la carcasa dice ALERTÍN.
