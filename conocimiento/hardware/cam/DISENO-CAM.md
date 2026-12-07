# Alertín Cam · kit de cámara para la demo del Hack CChC: carcasa, mini-grúa, cálculo y cómo regenerarlo

**Diseño asistido por IA · 28-nov-2026 · v0.1 · borrador para Rodrigo.**
Se apoya en `../../PLAN.md` §3 (demo «un avance, tres ojos», la cámara bajo la pluma es el **camino crítico**),
`../CATALOGO-DISPOSITIVOS.md` §2-§3, `../../hack-prep/DEMO-BODEGA.md` (webcam USB C920 con foco manual, cámara a ≈ 1,1 m)
y copia el método de `../woky/` (misma biblioteca, mismo verificador, mismo lenguaje visual). Nada de esto se promete a
un cliente: es un **prototipo de demo sobre una maqueta**, no un equipo para grúa real.

**Convención.** [V] leído en la fuente el 28-nov-2026 · [V snippet] visto solo en el resumen del buscador · [I] estimado
o inferido · [M] medido en el modelo con `scripts/` (distancia mínima superficie a superficie, rayos o volumen de malla).

---

## 0. En diez líneas

1. **Alertín Cam Pluma (C920):** carcasa de 4 piezas (frente naranja pastel, tapa arena, anillo de PETG translúcido, visera
   negra) que envuelve una **Logitech C920 real** (94 × 29 × 24 mm [V]) con la pinza plegada. Caja 113 × 52 mm, 53 mm de
   alto con visera.
2. **Ventana óptica limpia:** nada de plástico delante del lente. La visera se abre según el campo de la C920
   (70,4° × 43,3° [V]) + 4° de margen: **0 de 150 rayos** del borde y del interior del cuadro tocan la carcasa [M].
3. **Cuelga de una tuerca 1/4"-20 cautiva** en la tapa: va al perno del carro de la grúa o a cualquier trípode o pinza
   de cámara. Por eso no hay un soporte de bodega impreso: se compra uno de 1/4" (§7).
4. **Cable USB** sale por una ranura lateral que se cierra con la tapa (el conector no tiene que pasar por un agujero) y se
   amarra a un puente impreso: alivio de tensión con amarra plástica. La carcasa tapa los micrófonos (privacidad).
5. **Variante Raspberry Pi Camera v2/v3** con el mismo código y otros parámetros (44 × 44 × 37 mm). Opcional.
6. **Mini-grúa torre de 1,28 m:** la lente queda a **1,05 m sobre la losa** [M]. **Decisión: mástil y pluma híbridos**:
   núcleo de tubo de aluminio 20 × 20 × 1,5 (comprado) + celosía impresa en tramos que encastran (6 de mástil, 3 de pluma,
   1 de contrapluma). Todas las piezas sin soportes y dentro de 220 × 220.
7. **Carro** que monta los rieles de la pluma como un carro real (holgura 0,3 mm [M]), alcance 110-520 mm, perno 1/4"
   embutido para la cámara y tornillo de bloqueo.
8. **Estabilidad:** sin lastre el centro de masa queda dentro de la base, pero con 13,8 mm de margen y un empujón de
   **0,3 N** la vuelca. **Configuración obligatoria:** contrapeso lleno de acero + base llena (acero: 9,1 kg, aguanta
   ≥ 7,8 N a la altura de la pluma; mínimo con arena en la base: 5,7 kg, ≥ 4,7 N) **y 2 sargentos a la mesa** (§5).
9. **Mallas:** 18 piezas en STL y 3MF, cerradas y manifold, verificadas dos veces (Blender + verificador independiente).
   6 GLB en metros con Y arriba, 1,2-2,6 MB cada uno.
10. **Alerta de plazo:** la grúa son ≈ 1,7-1,9 kg de PETG y ≈ 90-140 h de impresora [I]: **no cabe en el 12-13 dic con
    una impresora.** Empezar al aprobar el gasto (5-dic) o repartir en dos impresoras. La carcasa sola son ≈ 6-8 h.

---

## 1. Qué hay y cómo regenerarlo

```
cam/
  scripts/            modelo paramétrico (bpy, Blender 4.2.2 LTS)
    woky_lib.py, woky_build.py   copiados de ../woky (solo cambia el texto de la cabecera STL/3MF)
    cam_lib.py          prismas de polígono libre, celosía de rombos sin soportes, carcasa de cámara, visera,
                        chequeo de viñeteo por rayos, kit (verificar, exportar, medir), GLB en metros, render
    cam_pluma.py        Alertín Cam Pluma: variante c920 o pi (parámetros arriba, equipo comprado abajo)
    mini_grua.py        grúa, montaje con la cámara, maqueta de referencia y cálculo de estabilidad
    verificar_stl.py    verificador de mallas sin Blender (copia del de WOKY)
    verificar_glb.py    revisa tamaño, metros, Y arriba y materiales de cada GLB, sin Blender
    tablas_doc.py       pega la tabla de verificación en este documento y en cada LEEME
    generar_todo.sh     todo, en serie (una sola instancia de Blender a la vez)
    fuentes/            Montserrat (OFL) e ícono de Alertín
  blend/               cam-pluma-c920.blend · cam-pluma-pi.blend · mini-grua.blend
  imprimir/<conjunto>/ STL + 3MF por pieza (mm, ya orientadas para imprimir) + LEEME-IMPRESION.md
  glb/                 cam-pluma(.|-explotada).glb · cam-pluma-pi(.|-explotada).glb · mini-grua(.|-explotada).glb
  renders/             hero y explotada de cada conjunto + detalle del carro
  medidas/<conjunto>.json   chequeo de cada malla, distancias, choques, viñeteo y estabilidad
```

```bash
cd conocimiento/hardware/cam/scripts
./generar_todo.sh            # todo con renders (≈ 8 min)
./generar_todo.sh --rapido   # modelos, STL/3MF, GLB y medidas sin renders (≈ 2 min)
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P cam_pluma.py -- c920 --sin-render
python3 verificar_stl.py ../imprimir && python3 verificar_glb.py ../glb
```

**Cambiar una cota:** constantes al principio de cada script (`C920`, `PICAM`, `HOLG` en `cam_pluma.py`; `NUC`,
`HT`, `Z_LOSA`, `X_CARRO` en `mini_grua.py`; pared e insertos M2.5 en `MEC` de `woky_build.py`; insertos M3 y tuerca 1/4"
en `cam_lib.py`). Nada está modelado a mano. Cada corrida reescribe `medidas/` y avisa si algo choca o una malla no cierra.

---

## 2. Alertín Cam Pluma (C920)

### 2.1 Cotas de compra

| Cota | Valor | Fuente |
|---|---|---|
| Cuerpo (ancho × alto × fondo) | 94 × 29 × 24 mm | [V] soporte Logitech, fichas C920 y C920e |
| Alto con la pinza plegada | 43,3 mm | [V] ficha Logitech C920e («incluye pinza») |
| Campo visual diagonal / horizontal / vertical | 78° / 70,42° / 43,3° | [V] soporte Logitech |
| Peso con pinza y cable · largo del cable | 162 g · 5 pies (1,52 m) | [V] soporte Logitech |
| Rosca de trípode en la pinza | 1/4"-20 | [V] ficha C920e (para la C920 no lo dice) |
| Pinza: se saca con 5 tornillos | sí | [V] guía iFixit «How to Open Your Logitech C920» |
| Radio de esquina del cuerpo | 12 mm | [I] |
| Centro del lente | centro del cuerpo | [I] |
| Pupila | 1,5 mm detrás de la cara | [I] |
| Pinza plegada (bloque reservado) | 64 × 17 × 14,3 mm bajo el cuerpo | [I] (14,3 = 43,3 − 29) |
| Salida del cable y Ø | atrás, Ø ≈ 4 mm | [I] |

### 2.2 Cómo está hecha

- **Frente** (naranja pastel): copa con canto redondeado de 5 mm y la junta de cordón de WOKY en el borde (sirve de
  laberinto contra polvo; el cordón es opcional en interior). Cuatro jefes con inserto M2.5 en los extremos, fuera del
  cuerpo de la cámara (por eso la caja mide 113 y no 99: a los costados de la C920 no cabía un jefe). Topes laterales que
  dejan 0,3 mm por lado [M]. ALERTÍN en bajo relieve Montserrat Bold de 4,2 mm, pintado negro en el render.
- **Anillo** (PETG translúcido): rodea la visera, como la lente de WOKY rodea el PTT. Su pestaña queda detrás de la cara.
  Si las LED de actividad de la C920 caen debajo, el anillo brilla cuando la cámara transmite: un aviso visible de que
  está grabando [I, depende de dónde estén las LED].
- **Visera** (PETG negro mate): parasol hueco. Apertura de 18 × 18 mm en la cámara (no toca el vidrio), constante hasta la
  cara y luego se abre hasta 37,6 × 23,8 mm a 14 mm de la cara. Su pestaña (Ø 30) queda presa entre la pestaña del
  anillo y la cámara: **sin tornillos**, todo lo aprieta la tapa. Interior negro para cortar reflejos de los focos.
- **Tapa** (arena): dos postes empujan la cámara con 0,4 mm para espuma [M]; jefe central con **tuerca 1/4"-20
  cautiva** (entra desde adentro y la carga la toma la pared de 3,2 mm de la tapa); se imprime con la cara trasera en la
  cama (chaflán 45°).
- **Cable:** ranura de 4,6 × 6 mm en el costado derecho, abierta hacia el borde: el cable se apoya y la tapa la cierra.
  Al lado, un **puente para amarra** (túnel de 2 × 4 mm): el tirón queda en la amarra, no en el cable de la cámara.

### 2.3 Ventana óptica (cálculo)

Semiapertura necesaria a una distancia *d* de la pupila: `a = r_pupila + d · tan(campo/2 + 4°)`. En la boca de la visera
(*d* = 20,6 mm): horizontal 2 + 20,6 · tan 39,2° = **18,8 mm**, vertical 2 + 20,6 · tan 25,65° = **11,9 mm**; esquina
(diagonal 39° + 4°) 21,2 mm, cubierta con radio de esquina 2,5 mm. Entre la cara y la boca la apertura crece linealmente,
igual que lo necesario, así que si cumple en los extremos cumple en todo el largo. Comprobado con 150 rayos desde la
pupila (bordes, cruz central y diagonales del cuadro) contra frente, tapa, anillo y visera: **0 bloqueados** [M]. La
visera se imprime sin soportes: la pared más inclinada va a 28° de la vertical.

### 2.4 Medidas en el modelo [M]

| Par | Medido | Meta |
|---|---|---|
| Cuerpo C920 ↔ frente (holgura mínima) | 0,30 mm | 0,2-0,3 |
| Cuerpo C920 ↔ postes de la tapa (espuma) | 0,40 mm | 0,4 |
| Cuerpo C920 ↔ pestaña de la visera (espuma) | 0,50 mm | 0,5 |
| Pestaña de la visera ↔ pestaña del anillo | 0 (apoyo) | contacto |
| Tubo de la visera ↔ agujero del anillo | 1,4 mm por lado (12,0 − 10,6) | ≥ 1 |
| Rayos del campo visual bloqueados | 0 / 150 | 0 |
| Choques entre piezas y equipo | ninguno | ninguno |

---

## 3. Variante Raspberry Pi Camera (v2 / v3 estándar)

Placa 25 × 24 mm [V] (v2: 9 mm de alto; v3: 11,5 mm [V]), agujeros M2 a 21 × 12,5 mm [V snippet], lente a 9,46 mm del
borde superior [I]. La placa va atornillada a **cuatro separadores de la tapa** (M2 autorroscante en Ø 1,7), no al
frente: así los tornillos no chocan con el anillo. La cinta FFC sale por una ranura abierta al borde inferior. Visera
calculada para el peor caso entre v2 (62,2° × 48,8°) y v3 (66° × 41°) [V]: 0 de 150 rayos bloqueados [M]. La v3 Wide
(102°) no cabe. Medidas [M]: placa ↔ separadores 0,1 · módulo óptico ↔ pestaña de la visera 0,8 · placa ↔ frente 0,7.
No es el camino crítico (el hack usa USB): queda lista por si se quiere una cámara chica sobre una Raspberry Pi.

---

## 4. Mini-grúa torre

### 4.1 Decisión: híbrida (aluminio + celosía impresa)

| | Solo impresa | **Híbrida (elegida)** | Solo tubo comprado + uniones impresas |
|---|---|---|---|
| Rigidez a flexión del mástil | EI ≈ 3 × 10⁸ N·mm² [I: 4 cordones 7 × 7 a 28,5 mm, PETG 2 GPa] | núcleo EI = 4,4 × 10⁸ (Al 69 GPa, I = 6.373 mm⁴) + celosía | igual que el núcleo |
| Uniones cada 179 mm | 5 juntas que solo aprietan por peso y pernos de Ø 5 en PETG | el núcleo continuo pasa por todas: las juntas no trabajan a flexión | — |
| Fluencia bajo carga sostenida | PETG fluye (pluma cargada 3 días de hack) | la carga la toma el aluminio | aluminio |
| Se ve como grúa torre | sí | **sí** | no (un poste) |
| Costo extra | 0 | 2 m de tubo [I ≈ CLP 10.000-15.000] | igual |

La rigidez de la celosía sola es comparable a la del tubo: el problema son las **juntas** y la fluencia. Con el núcleo,
los tramos solo dan forma y canaleta para el cable, y el tubo cuadrado además impide que giren. Cálculo con el peor
momento (contrapeso vacío, carro a 520 mm): M ≈ 2,3 N·m en la cabeza → el núcleo se inclina 0,35° y la cámara baja
≈ 3 mm [M de masas, fórmula de viga en voladizo]; con el contrapeso lleno, M ≈ 0,5 N·m y < 1 mm. La pluma (voladizo de
488 mm con 2,9 N) flecta 0,3 mm. Son corrimientos estáticos: la homografía por ArUco de la maqueta los absorbe.

**Holgura que hay que quitar a mano:** el núcleo entra con 0,25 mm por lado en un encaje de 40 mm en la base y en la
cabeza: sin nada, la torre podría cabecear ±0,36° (≈ ±7 mm arriba) [M de geometría]. Envolver los 40 mm de cada extremo
del núcleo con una vuelta de cinta (aislante o de aluminio) hasta que entre apretado, y apretar el M3 de la cabeza.

### 4.2 Alturas y alcances

| Cota | Valor |
|---|---|
| Tope de la losa de la maqueta sobre la mesa | 47 mm [I] (base MDF 30 + losa 20 − 3 de las patas): parámetro `Z_LOSA` |
| Base (210 × 210 × 40 + fondo 3) | z = −3 a 40 |
| Mástil: 6 tramos de 179 mm (sección 64 × 64) | z = 40 a 1.114 |
| Cabeza (64 × 64 × 80) + cúspide | z = 1.114 a 1.279 (alto total **1,28 m**) |
| Eje del tubo de la pluma · riel | z = 1.168 · 1.149 |
| Lente de la C920 | **1.101 mm sobre la mesa, 1.054 mm sobre la losa** [M] |
| Pluma (3 × 170) + punta · contrapluma (150) + contrapeso (60) | +32 a +546 mm · −32 a −245 mm |
| Alcance del carro | 110-520 mm (render a 410: centro de una losa de 600 × 600 junto a la base) |
| Núcleo · tubo de la pluma (cortes) | 1.154 mm · 780 mm |

**Encuadre:** con el lado largo de la cámara perpendicular a la pluma, el lado corto (43,3°) cubre ±418 mm en la losa
alrededor del carro: con el carro a 410 mm se ve la losa entera y el borde de la base de la grúa entra en el extremo del
cuadro. El mástil arriba queda fuera (ángulo de 75°). Si molesta, carro a 430 mm.

### 4.3 Piezas y encastres

- **Tramo de mástil (×6):** sección 64 × 64, cordones de 7 mm, paredes de 2 mm con 9 ventanas en rombo por cara
  (celosía en X a 45°). Imprimible de pie **sin soportes**: los rombos que tocarían el diafragma de arriba se omiten (no
  hay techos planos); los de abajo y los de los costados se recortan contra piso y cordón. Vaina central de 20,5 mm para
  el núcleo, diafragmas de 3 mm arriba y abajo (puentes ≤ 18 mm). **Encastre:** 4 pernos Ø 5 × 5 arriba y 4 agujeros
  Ø 5,6 × 6 abajo; la vaina cuadrada sobre el núcleo cuadrado impide el giro. Canaleta en C en una esquina.
- **Tramo de pluma (×3) y contrapluma (×1):** sección triangular 64 × 60 con **rieles** (alas de ±36 × 2,5 mm) en los
  cordones de abajo, como el carro de una grúa real. El tubo va en el incentro. Canaleta para el cable en la cúspide.
- **Cabeza:** une el núcleo (encaje de 41 mm desde abajo) y el tubo de la pluma (agujero con techo a dos aguas: se
  imprime de pie sin puente sobre el tubo). Dos insertos M3 para apretar núcleo y tubo. Cúspide con agujero de Ø 3,2 para
  tirantes decorativos (opcional).
- **Base:** 210 × 210 × 40, cuatro compartimentos de lastre (1,42 L en total [M]) entre nervios, cerrados por un fondo
  atornillado (4 M3). Se imprime boca arriba con la cara de ALERTÍN en la cama.
- **Contrapeso:** caja de 60 × 64 × 102 al final de la contrapluma, cavidad de 0,22 L [M] con tapa atornillada; ALERTÍN en
  bajo relieve en las dos caras, como el contrapeso de una grúa real.
- **Carro:** perfil en C que monta los rieles (0,3 mm de holgura [M]); hexágono embutido para la cabeza del perno 1/4"
  (queda entre el carro y la pluma: por eso el perno se pone antes de montar el carro); inserto M3 de bloqueo; canaleta.
- **Punta:** tapón que entra a presión en el tubo y aprieta los tramos de pluma contra la cabeza; su placa es el tope del
  carro.

### 4.4 Medidas del montaje [M]

| Par | Medido | Meta |
|---|---|---|
| Carro ↔ tramo de pluma (deslizamiento) | 0,30 mm | 0,3-0,4 |
| Tubo de la pluma ↔ vaina del tramo | 0,20 mm (0,25 nominal, el contorno redondeado lo baja) | 0,25 |
| Núcleo ↔ vaina del tramo de mástil · ↔ encaje de la cabeza | 0,20 mm · 0,20 mm lateral, 1,0 mm arriba | 0,25 |
| Tapa de la cámara ↔ carro | 6,0 mm (mariposa 1/4") | ≥ 5 |
| Visera ↔ losa (aire bajo la cámara) | 1.035 mm | ≈ 1.000 |
| Choques (aluminio contra impresas, carro contra pluma, cámara contra carro, pluma y tubo) | ninguno | ninguno |

---

## 5. Estabilidad (centro de masa dentro de la base)

**Método.** Masa de cada pieza impresa = volumen de su malla × 1,27 g/cm³ (PETG) × factor de llenado [I] (0,85 en
piezas de celosía, que son casi todo perímetro; 0,45-0,5 en base, cabeza y contrapeso; 0,8 en placas). Centro de masa
de cada malla por descomposición en tetraedros, en su posición de montaje. Aluminio con su malla (2,70 g/cm³): núcleo
346 g, pluma 234 g. C920 162 g [V]. Tornillería 30 g [I]. Estructura sin lastre: **2,59 kg**. Lastre: arena seca
1,6 kg/L [I] o acero en tuercas/golillas ≈ 4,0 kg/L [I]. Empujón que la vuelca = peso × (distancia del centro de masa al
borde de la base) / altura del empujón, con el empujón **a la altura de la pluma (1,15 m)**, el peor caso razonable
(alguien que roza la pluma). La base mide 210 mm: borde a 105 mm del eje.

| Carro | Base | Contrapeso | Masa | Centro de masa x | Margen al borde | Empujón que la vuelca (+x / −x / lateral) |
|---|---|---|---|---|---|---|
| 410 | vacía | vacío | 2,59 kg | 78,7 mm | 26,3 mm | 0,58 / 4,06 / 2,31 N |
| 520 | vacía | vacío | 2,59 kg | 91,2 mm | **13,8 mm** | **0,30** / 4,34 / 2,31 N |
| 520 | vacía | acero | 3,47 kg | 13,7 mm | 91,3 mm | 2,71 / 3,52 / 3,10 N |
| 520 | arena | vacío | 4,85 kg | 48,7 mm | 56,3 mm | 2,33 / 6,37 / 4,34 N |
| 520 | **arena** | **acero** | **5,74 kg** | 8,3 mm | 96,7 mm | **4,74** / 5,55 / 5,13 N |
| 410 | **acero** | **acero** | **9,13 kg** | 1,6 mm | 103,4 mm | **8,06** / 8,32 / 8,18 N |
| 520 | acero | acero | 9,13 kg | 5,2 mm | 99,8 mm | 7,78 / 8,59 / 8,18 N |

(Los 18 escenarios completos, con carro a 150, 410 y 520 mm, están en `medidas/mini-grua.json`.)

**Lectura.** En todos los casos el centro de masa cae dentro de la base, pero vacía la grúa se vuelca con 0,3 N
(≈ 30 g de fuerza) en la pluma. El contrapeso lleno es lo que más ayuda, porque lleva el centro de masa al eje; la base
llena multiplica la masa. **Decisión:** se opera siempre con contrapeso lleno de acero (≈ 0,9 kg) y base llena (acero
≈ 5,7 kg recomendado; arena ≈ 2,3 kg como mínimo), y en el escenario **la base va prensada a la mesa con 2 sargentos**:
con eso el vuelco deja de depender del lastre. La maqueta y la grúa van en la misma mesa para que un golpe a la mesa no
mueva una respecto de la otra.

---

## 6. GLB y renders (para el visor three.js)

Cada GLB copia las mallas aplicando la transformación y escalando a **metros** (sin escalas ni rotaciones en los nodos),
lo exporta con **Y arriba** y materiales PBR con color (el anillo con transmisión). `verificar_glb.py` lo comprueba.

| GLB | MB | Mallas | Triángulos | Caja X × Y(alto) × Z m |
|---|---|---|---|---|
| `glb/cam-pluma.glb` | 1,16 | 7 | 21.440 | 0,118 × 0,052 × 0,053 |
| `glb/cam-pluma-explotada.glb` | 1,20 | 7 | 21.440 | 0,118 × 0,052 × 0,194 |
| `glb/mini-grua.glb` (con la cámara montada y la maqueta de referencia) | 2,59 | 32 | 50.032 | 0,955 × 1,282 × 0,600 |
| `glb/mini-grua-explotada.glb` | 2,60 | 28 | 49.684 | 1,111 × 1,771 × 0,210 |
| `glb/cam-pluma-pi.glb` · `-explotada.glb` | 1,17 · 1,20 | 8 | 21.986 | 0,044 × 0,044 × 0,037 · 0,117 |

Renders (Cycles, 48-64 muestras con eliminación de ruido, fondo difuso como WOKY): `renders/cam-pluma-hero.png`,
`cam-pluma-explotada.png`, `cam-pluma-pi-hero.png`, `cam-pluma-pi-explotada.png`, `mini-grua-hero.png`,
`mini-grua-explotada.png`, `mini-grua-detalle-carro.png`.

---

## 7. Soporte fijo de bodega (opcional del encargo): no se imprime

La tuerca 1/4"-20 de la tapa hace que la misma Alertín Cam vaya en el trípode de mesa o en el brazo con pinza que
`DEMO-BODEGA.md` §4 ya tiene en la lista de compras (CLP 15.000-25.000 [I]). Una pinza de mesa impresa sería menos rígida
que la comprada y suma horas de impresora a una semana que ya está llena (§0.10).

---

## 8. Verificación de mallas

Cada pieza se triangula una vez y se revisa dos veces. **En Blender** (`chequear` de woky_lib: aristas no manifold,
bordes abiertos, normales, volumen con signo, cuerpos) y **con `verificar_stl.py`**, que no usa Blender: suelda vértices
a 0,1 µm, exige que cada arista la compartan exactamente 2 triángulos con orientación opuesta, un solo cuerpo, volumen
positivo, el 3MF en milímetros con los mismos triángulos y la pieza apoyada en z = 0. Dos errores reales que salieron y
se corrigieron: jefes tangentes a la pared interior (50,8 + 3,5 = 54,3 en la C920; 16,5 + 3,5 = 20 en la Pi) daban
aristas compartidas por 4 caras; se movieron 0,2 mm para que se fundan con la pared.

<!-- TABLA -->
| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| cam-pi | cam-pi-anillo | 1536 | 0 | 0 | 0 | 1 | 1.0 | 28.0 × 28.0 × 3.4 | millimeter | OK |
| cam-pi | cam-pi-frente | 10891 | 7 | 0 | 7 | 1 | 11.3 | 44.4 × 44.4 × 19.1 | millimeter | FALLA |
| cam-pi | cam-pi-trasera | 7424 | 0 | 0 | 0 | 1 | 10.6 | 44.4 × 44.4 × 12.6 | millimeter | OK |
| cam-pi | cam-pi-visera | 1600 | 0 | 0 | 0 | 1 | 1.3 | 27.5 × 21.4 × 12.6 | millimeter | OK |
| cam-pluma | cam-pluma-anillo | 1536 | 0 | 0 | 0 | 1 | 1.5 | 37.0 × 37.0 × 3.4 | millimeter | OK |
| cam-pluma | cam-pluma-frente | 11996 | 0 | 0 | 0 | 1 | 35.8 | 117.5 × 52.3 × 32.1 | millimeter | OK |
| cam-pluma | cam-pluma-trasera | 5754 | 0 | 0 | 0 | 1 | 21.7 | 113.0 × 52.3 × 9.8 | millimeter | OK |
| cam-pluma | cam-pluma-visera | 1600 | 0 | 0 | 0 | 1 | 2.9 | 40.8 × 30.0 × 18.6 | millimeter | OK |
| mini-grua | mg-base-fondo | 1680 | 0 | 0 | 0 | 1 | 131.5 | 210.0 × 210.0 × 3.0 | millimeter | OK |
| mini-grua | mg-base | 3748 | 0 | 0 | 0 | 1 | 323.4 | 210.0 × 210.0 × 40.0 | millimeter | OK |
| mini-grua | mg-cabeza | 1168 | 0 | 0 | 0 | 1 | 344.5 | 70.2 × 70.2 × 165.0 | millimeter | OK |
| mini-grua | mg-carro | 648 | 0 | 0 | 0 | 1 | 34.2 | 86.9 × 13.6 × 50.0 | millimeter | OK |
| mini-grua | mg-contrapeso-tapa | 1642 | 0 | 0 | 0 | 1 | 19.3 | 102.0 × 64.0 × 3.0 | millimeter | OK |
| mini-grua | mg-contrapeso | 2200 | 0 | 0 | 0 | 1 | 137.4 | 102.0 × 64.0 × 60.0 | millimeter | OK |
| mini-grua | mg-contrapluma-tramo | 888 | 0 | 0 | 0 | 1 | 68.3 | 72.0 × 66.9 × 150.0 | millimeter | OK |
| mini-grua | mg-mastil-tramo | 2178 | 0 | 0 | 0 | 1 | 117.3 | 70.2 × 70.2 × 184.0 | millimeter | OK |
| mini-grua | mg-pluma-tramo | 952 | 0 | 0 | 0 | 1 | 73.2 | 72.0 × 66.9 × 170.0 | millimeter | OK |
| mini-grua | mg-punta | 32 | 0 | 0 | 0 | 1 | 17.8 | 78.0 × 75.0 × 19.0 | millimeter | OK |

18 piezas, 1 con falla
<!-- /TABLA -->

---

## 9. Lo que falta medir con la pieza en mano

| Qué | Por qué importa | Cómo |
|---|---|---|
| C920: radio de esquina, centro del lente, dónde salen la pinza plegada y el cable, Ø del cable | Topes, visera y ranura dependen de eso [I] | Pie de metro; corregir `C920` y regenerar (1 min) |
| C920: posición de las 2 LED de actividad | Si caen bajo el anillo, el anillo avisa que está grabando | Encender la cámara y mirar |
| Tubo de aluminio: exterior y pared reales | Holguras de 0,25 mm; el tapón de la punta mide 16,5 | Medir el tubo comprado antes de imprimir |
| Insertos M3 y M2.5 comprados (Ø exterior) | Agujeros modelados Ø 4,2 y Ø 3,8 | Si el inserto es más chico, bajar `M3_INSERTO_D` o `MEC['inserto_d']` |
| Tuerca y perno 1/4" comprados | Hexágonos modelados a 11,4 entre caras | Probar en el trozo de prueba |
| Alto real de la maqueta de losa | La lente a 1,05 m depende de `Z_LOSA` = 47 mm [I] | Medir la maqueta; si cambia, regenerar: los tramos se recalculan |
| Masa real impresa y densidad del lastre | El cálculo de vuelco usa factores [I] | Pesar cada pieza y una bolsa de lastre; repetir el empujón con un dinamómetro (meta ≥ 5 N a la altura de la pluma) |
| Deslizamiento del carro | Holgura de 0,3 mm en el riel [M] depende de la impresora | Imprimir carro + 1 tramo de pluma primero |
| Encuadre real | La base de la grúa entra en el borde del cuadro | Primera foto con la C920 montada; mover el carro |

## 10. Qué comprar (resumen; detalle en cada LEEME)

| Para | Qué | Cant. |
|---|---|---|
| Cámara | Logitech C920 / C920s / C920e (ya en DEMO-BODEGA) · tuerca 1/4"-20 · insertos M2.5 × 4 · M2.5 × 8 · espuma EVA 0,5 mm · amarras · **extensión USB 2.0 activa 5 m** | 2 · 2 · 8 · 8 · 1 · 10 · 1 |
| Grúa | **Tubo cuadrado de aluminio 20 × 20 × 1,5 (2 m o 3 m)** · insertos M3 × 5,7 · M3 × 8 · M3 × 12 con perilla · perno 1/4"-20 × 3/4" + mariposa + golilla · patas de goma | 1 · 20 · 7 · 4 · 1 · 4 |
| Estabilidad | Lastre de acero (tuercas/golillas) ≈ 6,6 kg o arena seca ≈ 2,3 kg + acero 0,9 kg · **2 sargentos 10-15 cm** | 1 · 2 |
| Filamento | PETG naranja pastel 2 kg · arena 0,5 kg · negro 0,5 kg · translúcido natural (el de WOKY sirve) | — |
| Opcional | Raspberry Pi Camera Module 3 + tornillos M2 × 5 autorroscantes | 1 |

## 11. Lo que decide Rodrigo

1. **Gasto** de la lista §10 dentro de la aprobación del 5-dic (PLAN §5).
2. **Plazo de impresión:** ≈ 90-140 h de impresora para la grúa [I]: imprimir en casa desde el 5-dic, repartir en dos
   impresoras o encargar los 6 tramos de mástil afuera. La carcasa C920 (≈ 6-8 h) va primero: es el camino crítico.
3. **Grúa híbrida** (recomendada) o solo impresa (no recomendada a 1,1 m por juntas y fluencia, §4.1).
4. **Colores** finales (los decide el equipo): hoy naranja pastel, arena y negro como WOKY.
5. **Variante Pi**: imprimirla o no (no está en el camino crítico).

## 12. Fuentes y límites

- Logitech, «C920 Technical Specifications» y «Specification C920e Business Webcam» (support.logi.com, leídas el
  28-nov): 94 × 29 × 24 mm, 162 g, cable 5 pies, campo 78° / 70,42° / 43,3°, rosca 1/4"-20 (C920e). La ficha de producto
  C920e (logitech.com): 43,3 × 94 × 71 mm «incluida la pinza».
- iFixit, «How to Open Your Logitech C920 Webcam»: la pinza sale quitando 5 tornillos de las bisagras.
- Raspberry Pi, documentación de Camera Module (raspberrypi.com): 25 × 24 × 9 / 11,5 / 12,4 mm, campos v2, v3 y v3 Wide,
  «mismas dimensiones de placa y agujeros que la v2». Separación de agujeros 21 × 12,5 mm: [V snippet] de planos de
  terceros; verificar con el plano oficial del portal de producto.
- Precedente de método: `../woky/` (biblioteca, verificador, lenguaje visual), copiado a `scripts/`.
- **No verificado:** todo lo marcado [I], en particular la geometría de la pinza plegada, la salida del cable, la
  disponibilidad y precio del tubo de aluminio, los factores de llenado y las densidades del lastre. **No se probó nada
  impreso**: ninguna pieza existe todavía.
