# Alertín · plan de impresión para el Laboratorio COLLAB (ECCUC) · Hack CChC 2026

Equipo Alertín · 12-dic-2026 · v1 (borrador para el equipo). Tres dispositivos con cerebro XIAO ESP32-S3 Sense
conectados al agente Alertín: **módulo walkie** (camino crítico), **cámara de obra** y **lentes**. Todo se genera
con scripts paramétricos de Blender: si cambia una pieza comprada se corrige su `specs.json` y se regenera en
segundos (`scripts/generar.sh --rapido walkie`).

**Convención.** [V] leído en la ficha del fabricante · [I] inferido o estimado: medir con pie de metro antes de imprimir ·
[M] medido en el modelo (`medidas.json` de cada dispositivo).

---

## 0. En ocho líneas

1. **Se imprime primero la probeta de encaje** (≈ 35 min): valida XIAO, los 3 botones, tuerca 1/4", imán, inserto M3
   y piloto M2 con las piezas compradas en la mano. Si algo no calza, se corrige el `specs.json` y se regenera.
2. **Walkie** (72 × 160 × 40 mm, de cinturón): XIAO con **cámara al frente** (bisel hundido, visor de acrílico
   reemplazable y tapa de lente impresa), **CONSULTA 22 mm** al frente con anillo LED tras un difusor translúcido,
   **CAPTURA 16 mm arriba** con collar de 3 nervios (se distinguen al tacto con guante: lugar, tamaño y collar),
   bolsillo NFC universal (RC522 o PN532), parlante Ø36, LiPo 2.000 mAh, USB-C, interruptor, 2 pasacables (radio y
   micrófono de solapa, Kenwood 2 pines por fuera), clip de cinturón atornillado.
3. **Cámara de obra** (42 × 52 × 30 mm): XIAO + LiPo 603035 + botón 12 mm; **tuerca 1/4"-20** abajo (trípode),
   **2 imanes Ø10×3** atrás, **clip de ala de casco** con repisa e imanes, y **base para la maqueta** (cabezal a 35°).
4. **Lentes** (cápsula 56 × 25,6 × 20 mm): XIAO + LiPo 602030 sobre la patilla; **tapa-clip en 3 grosores**
   (4, 5 y 6 mm). Peso estimado **≈ 28 g** con la LiPo de 400 mAh, ≈ 25 g con una de 250 mAh [M + I]: bajo los 30 g.
5. Las 15 mallas están **cerradas, manifold, con normales hacia afuera, 1 cuerpo, apoyadas en z = 0 y dentro de
   220 × 220**: verificadas dos veces (Blender y `scripts/verificar_stl.py`, sin dependencias).
6. **Ninguna pieza necesita soportes** con la orientación indicada. Tolerancias: 0,25 mm de holgura por lado.
7. Horas y gramos son **estimación [I]** (fórmula en `verificar_stl.py`); el laminador del lab manda. Ver §2.
8. Nada lleva marca de terceros: grabado «Alertín», «CONSULTA» y «CAPTURA» en Montserrat (OFL, licencia en `scripts/fuentes/`).

---

## 1. Qué hay en esta carpeta

| Carpeta | Contenido |
|---|---|
| `probeta/` · `walkie/` · `camara/` · `lentes/` | `specs.json` (parámetros), `<dispositivo>.blend`, `stl/`, `3mf/`, `render/*.png`, `medidas.json` (mallas, holguras, choques) |
| `scripts/` | `alertin_lib.py` (geometría procedural), `alertin_kit.py` (cierre: verificar, exportar, medir, renderizar), `gen_<dispositivo>.py`, `generar.sh`, `verificar_stl.py`, `tabla_plan.py`, `fuentes/` |
| `piezas.json` | Resultado de la verificación y la estimación, pieza por pieza |

Regenerar todo con renders: `scripts/generar.sh` (≈ 6-8 min). Sin renders: `scripts/generar.sh --rapido` (≈ 2 min).
Un Blender a la vez.

---

## 2. Tabla de piezas

| # | Dispositivo | Pieza (STL/3MF) | Material | Orientación en la cama | Relleno | Caja mm | g c/u | h c/u | Cant. + rep. | Total g | Total h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | probeta | `probeta-encaje` | PETG | PETG blanco · plana sobre la cama | 25 % | 120 × 46 × 10 | 16 | 1.3 | 1 + 0 | 16 | 1.3 |
| 2 | walkie | `walkie-clip` | PETG | PETG negro · de canto (perfil en U sobre la cama) | 100 % | 96 × 12 × 34 | 25 | 1.9 | 1 + 1 | 50 | 3.8 |
| 3 | walkie | `walkie-difusor` | PETG translúcido | PETG translúcido natural · cara a la vista sobre la cama | 100 % | 53 × 53 × 3 | 7 | 0.6 | 1 + 1 | 14 | 1.1 |
| 4 | walkie | `walkie-frente` | PETG | PETG blanco · cara a la vista sobre la cama (sin soportes) | 20 % | 72 × 164 × 28 | 61 | 4.5 | 1 + 0 | 61 | 4.5 |
| 5 | walkie | `walkie-tapa-lente` | PETG | PETG negro · cabeza sobre la cama | 100 % | 20 × 24 × 2 | 1 | 0.1 | 1 + 2 | 2 | 0.4 |
| 6 | walkie | `walkie-trasera` | PETG | PETG gris claro · cara trasera sobre la cama | 20 % | 72 × 160 × 33 | 48 | 3.6 | 1 + 0 | 48 | 3.6 |
| 7 | camara | `camara-base-maqueta` | PLA | PETG o PLA blanco · base sobre la cama (cabezal a 35°, sin soportes) | 15 % | 80 × 70 × 112 | 30 | 2.3 | 1 + 0 | 30 | 2.3 |
| 8 | camara | `camara-clip-casco` | PETG | PETG negro · de canto (perfil en U sobre la cama) | 100 % | 57 × 19 × 34 | 18 | 1.4 | 1 + 1 | 35 | 2.7 |
| 9 | camara | `camara-frente` | PETG | PETG blanco · cara a la vista sobre la cama | 25 % | 42 × 52 × 20 | 17 | 1.3 | 1 + 0 | 17 | 1.3 |
| 10 | camara | `camara-tapa-lente` | PETG | PETG negro · cabeza sobre la cama | 100 % | 20 × 24 × 3 | 1 | 0.1 | 1 + 2 | 3 | 0.4 |
| 11 | camara | `camara-trasera` | PETG | PETG gris claro · cara trasera sobre la cama | 25 % | 42 × 52 × 11 | 12 | 0.9 | 1 + 0 | 12 | 0.9 |
| 12 | lentes | `lentes-capsula` | PETG | PETG o PLA blanco · cara exterior sobre la cama | 30 % | 56 × 26 × 20 | 8 | 0.7 | 1 + 0 | 8 | 0.7 |
| 13 | lentes | `lentes-tapa-clip-p4` | PETG | PETG negro · cara de la patilla hacia arriba (labios verticales, sin soportes) | 100 % | 56 × 25 × 8 | 5 | 0.4 | 1 + 0 | 5 | 0.4 |
| 14 | lentes | `lentes-tapa-clip-p5` | PETG | PETG negro · cara de la patilla hacia arriba (labios verticales, sin soportes) | 100 % | 56 × 25 × 9 | 5 | 0.4 | 1 + 0 | 5 | 0.4 |
| 15 | lentes | `lentes-tapa-clip-p6` | PETG | PETG negro · cara de la patilla hacia arriba (labios verticales, sin soportes) | 100 % | 56 × 25 × 10 | 5 | 0.4 | 1 + 0 | 5 | 0.4 |

**Total con repuestos: 313 g · 24.3 h** (impresora tipo Prusa MK3S/Ender 3). Sin repuestos: 260 g · 20.0 h. En Bambu P1S/X1 ≈ 10.9 h.

**Cómo se estimó [I].** Cáscara = área × 0,9 mm (2 perímetros + 4 capas arriba/abajo) + interior × relleno;
gramos = volumen × densidad (PETG 1,27 · PLA 1,24); tiempo a 3 mm³/s efectivos (Prusa MK3S/Ender 3, capa 0,2,
velocidad estándar) + 4 min por pieza. En una Bambu P1S/X1 el tiempo baja a ≈ 45 %. Las piezas chicas se pueden
juntar en una misma cama (ver §3) y bajan el total.

---

## 3. Orden de impresión (walkie primero: es el camino crítico)

| Tanda | Qué | Por qué |
|---|---|---|
| 0 | `probeta-encaje` | 35 min que evitan reimprimir 6 h. Probar con las piezas en la mano (§5) antes de seguir |
| 1 | `walkie-frente` | ≈ 4,5 h: la única sobre 4 h (en Bambu ≈ 2 h). La pieza más larga y la que más se prueba (cámara, NFC, botones). Si la cama da, sumar en la misma cama `walkie-difusor` + `walkie-tapa-lente` |
| 2 | `walkie-trasera` + `walkie-clip` | Cierra el walkie; el clip en PETG por la flexión |
| 3 | `camara-frente` + `camara-trasera` + `camara-tapa-lente` | Una sola cama |
| 4 | `camara-clip-casco` + `lentes-capsula` + `lentes-tapa-clip-p4/p5/p6` | Una sola cama de piezas chicas |
| 5 | Repuestos: `walkie-difusor`, `walkie-clip`, tapas de lente | Si hay tiempo de máquina |
| 6 | `camara-base-maqueta` | Solo para la demo; se puede imprimir en PLA al final o reemplazar por un trípode |
| 7 | Segundo walkie (respaldo en la mesa, DECISIONES §e) | Repite tandas 1-2 si el primero encajó |

Con **dos impresoras**: una hace walkie (tandas 1, 2, 7) y la otra lo demás.

---

## 4. Qué llevar al lab

- **Pendrive** (FAT32/exFAT) con la carpeta completa: `stl/` y `3mf/` de cada dispositivo + este plan. Copia en
  Drive: carpeta del hack, subcarpeta «Alertín · Piezas para imprimir» (cuenta marketing@).
- **Filamento** (si el lab no pone): PETG blanco 1 kg, PETG negro (clips y tapas), PETG translúcido natural (difusor;
  sirve un resto). PLA blanco para la base de maqueta. TPU no es necesario: los clips son de PETG.
- **Para armar**: insertos a calor M3 × 4-5,7 (≥ 12) y punta de soldador para insertos; tornillos M3 × 8 cabeza
  cilíndrica (≥ 10); M2 × 6 autorroscantes (4) para los lentes; tuerca 1/4"-20 (2); imanes de neodimio Ø10 × 3 (≥ 6);
  pegamento CA; espuma EVA 1 mm o cinta doble faz; amarras plásticas 2,5 mm; disco de acrílico transparente Ø15 × 1 mm
  (cortadora láser del lab, 2-4 unidades) para el visor de cámara del walkie y de la cámara; pie de metro; lija 400.
- Las piezas compradas para probar encaje: XIAO ESP32-S3 Sense, botón 22 mm, botón 16 mm, botón 12 mm, lector NFC,
  parlante, LiPos, anillo LED, interruptor deslizante.

---

## 5. Prueba de encaje (con la probeta y después con cada carcasa)

| # | Prueba | Pasa si | Si falla, cambiar en `specs.json` |
|---|---|---|---|
| 1 | XIAO Sense en su bolsillo | Entra con presión suave, sin juego; la cámara queda centrada en la ventana | `xiao.placa`, `mec.holgura`, `xiao.lente_offset` |
| 2 | USB-C del XIAO | El cable enchufa sin tocar el marco | `xiao.usb_desde_frente` |
| 3 | Botones 22 / 16 / 12 mm | Entran y su tuerca aprieta. Con difusor + pared, el panel del CONSULTA es 3,4 mm | `consulta.boton_agujero_d`, `captura.boton_agujero_d`, `boton.agujero_d` |
| 4 | Tuerca 1/4"-20 | Entra a presión; un tornillo de trípode rosca derecho | `tripode.tuerca_af` |
| 5 | Imán Ø10 × 3 | Entra a presión (o con una gota de CA) | `imanes.holgura` |
| 6 | Inserto M3 a calor (220-230 °C) | Queda recto y a ras | `mec.fijacion.inserto_agujero_d` |
| 7 | M2 autorroscante | Agarra sin partir el jefe | `fijacion.autorroscante_piloto_d` (lentes) |
| 8 | Frente + trasera del walkie | Cierran con lengua y ranura sin forzar, 4 tornillos M3 | `mec.holgura` |
| 9 | NFC | La tarjeta se lee a través del frente (2,2 mm) con la mano enguantada | — (si no lee: bajar `mec.pared` a 1,6 solo frente al NFC) |
| 10 | Clip de cinturón | Entra en un cinturón de 5 mm y se saca tirando hacia arriba | `clip.abertura` |
| 11 | Tapa-clip de lentes | Abraza la patilla sin que la cápsula gire | elegir p4/p5/p6; `patilla.alto` |

---

## 6. Decisiones de diseño (y por qué)

- **Cámara del walkie** (pedido de Rodrigo, 12-dic): ventana al frente con **bisel hundido** de 2,6 mm que protege
  el lente, **visor reemplazable** (disco de acrílico Ø15 × 1 mm pegado al fondo del bisel) y **tapa de lente impresa**
  que calza encima. Parámetros `camara.tipo` (`sense_directa` o `fpc`) y `camara.angulo_deg` (12° hacia arriba por
  defecto: el asiento del XIAO se inclina solo). **En el cinturón el walkie mira hacia adelante a la altura de la
  cintura, no al suelo, pero muy bajo para fotografiar avance**: la propuesta es **sacarlo del clip** (se desliza
  hacia arriba) y apuntar con la mano; con el walkie en la mano, el pulgar cae en **CAPTURA arriba** y el frente
  apunta a lo que se fotografía. Si el equipo prefiere dejarlo en el chaleco a la altura del pecho, el mismo clip sirve
  en la tira del chaleco (abertura 6 mm).
- **CONSULTA vs CAPTURA al tacto**: CONSULTA es grande (22 mm), al frente y rodeado de luz; CAPTURA es menor (16 mm),
  arriba y dentro de un collar alto con 3 nervios. Con guante no se confunden.
- **NFC lejos del metal**: batería a 62,8 mm y anillo LED a 8,8 mm del lector [M]. Bahía libre de 44 × 24 × 16 mm
  detrás del NFC para la placa de Martín (códec + relé de paso), a 14 mm del lector [M].
- **Cables en la línea de cierre**: el conector Kenwood no tiene que pasar por un agujero; el cable queda apretado
  entre frente y tapa y se amarra a un puente interno (alivio de tensión).
- **Cámara de obra**: 1/4"-20 sirve para trípode, monopié o pinza; los imanes para andamio, viga o la base de
  maqueta; el clip de casco se engancha en el ala y lleva repisa para que la cámara no se deslice.
- **Lentes**: la placa del XIAO queda perpendicular a la patilla (la cámara mira adelante sin doblar el flex);
  tapa-clip intercambiable por grosor de patilla, atornillada con 2 M2 por el lado de la cabeza.

---

## 7. Lo que no está verificado (medir antes de imprimir)

- Posición exacta del lente y del micrófono en la placa Sense (la wiki de Seeed no la publica; hay STEP en su sitio).
  La ventana Ø9 tolera ±2 mm; la probeta lo confirma.
- Profundidad de los botones detrás del panel (22 mm: 30 mm supuestos; 16 mm: 18 mm; 12 mm: 15 mm) y el diámetro
  de su tuerca (r 15 mm supuesto para el de 22).
- Medidas del anillo LED (16 LEDs Ø44,5/31,8 supuesto), del parlante (Ø36 × 6) y de las LiPo.
- La antena externa del XIAO (FPC): pegarla en la pared lateral interior, lejos de la batería y del NFC.
- El investigador está cerrando el BOM: si cambia el lector NFC o la batería, se cambia `nfc.modelo` o `bateria.dims`
  y se regenera.

---

## 8. Dudas para el lab (confirmar antes del día)

1. ¿Qué impresoras hay y cuántas libres (marca, cama, boquilla 0,4)? ¿Bambu, Prusa, Creality?
2. ¿Tienen PETG (blanco, negro, translúcido) o solo PLA? ¿Cobran por gramo o hay que llevar filamento?
3. ¿Laminador del lab y formato que prefieren (3MF o STL)? ¿Se puede dejar imprimiendo de noche?
4. ¿Cortadora láser disponible para los visores de acrílico Ø15 × 1 mm?
5. ¿Tienen soldador con punta para insertos a calor e insertos M3?
6. ¿Cama texturizada PEI (el frente se imprime con la cara a la vista sobre la cama)?
