# WOKY Hack v0 · cómo imprimirlo y armarlo (12-13 dic)

Carcasa que envuelve una **ESP32-S3-BOX-3 real** y le suma botón PTT industrial de 22 mm, lector NFC PN532, anillo de
16 LED, batería con cargador USB-C e interruptor. Estadio de 82 × 200 × 46 mm. Diseño de ORBI (agente de IA de MBC),
28-nov-2026: lo revisa una persona antes de imprimir. Cotas y razones en `../../DISENO-WOKY.md`.

## Piezas

| Archivo | Material | Color | Orientación en la cama | Soportes | Capa | Relleno |
|---|---|---|---|---|---|---|
| `hack-frente` | ASA (o PETG) | naranja pastel | ya viene orientada: cara con BIMY **hacia arriba**, borde de cierre sobre la cama | árbol, **solo desde la cama** (sostienen el techo interior); bloquear soportes sobre la cara superior | 0,16 mm | 25 % giroide |
| `hack-trasera` | ASA (o PETG) | arena | ya orientada: cara trasera **sobre la cama** (por eso el canto es chaflán 45°) | ninguno | 0,2 mm | 25 % giroide |
| `hack-lente` | PETG **translúcido natural** | translúcido | cara vista hacia arriba, pestaña sobre la cama | ninguno | 0,12 mm | 100 % lineal (más luz pareja) |
| `hack-clip` | PETG | negro | de canto: el perfil en U sobre la cama (capas siguen la flexión) | ninguno | 0,2 mm | 100 % |

Perfil común: boquilla 0,4 mm · 4 perímetros (≥ 1,6 mm) · 6 capas arriba y abajo · planchado (ironing) en la cara superior
de `hack-frente` · ASA con cámara cerrada, 255-260 °C / cama 100 °C, sin ventilador las primeras 3 capas.
**PLA no**: se deforma al sol de la obra (≈ 55-60 °C de transición vítrea [I]).

## Compras (lista de materiales)

| # | Qué | Cant. | Para qué | Nota |
|---|---|---|---|---|
| 1 | **ESP32-S3-BOX-3 (kit completo, no la «3B»)** | 1 | Cerebro, pantalla, 2 micrófonos, parlante | Solo el kit completo trae el adaptador **BREAD** (pines 2,54 mm); la 3B trae solo el DOCK [V, guía de usuario Espressif] |
| 2 | Lector NFC PN532 V3 (o V4, misma forma) + tarjetas NTAG215 | 1 + 5 | Tarjeta del turno | 42,7 × 40,4 × 4 mm [V snippet] |
| 3 | Botón pulsador 22 mm, momentáneo, normalmente abierto, IP65, cuerpo corto | 1 | PTT con guante | Profundidad detrás del panel ≤ 36 mm; panel 1-6 mm [I] |
| 4 | Anillo 16 LED WS2812B, Ø exterior 44,5 / interior 31,5 mm | 1 | Anillo de luz | Ø interior ≥ 31 mm para pasar la tuerca del botón [I] |
| 5 | Batería LiPo 1S 3,7 V ≈ 2.500 mAh, 8 × 40 × 60 mm, con protección y conector JST | 1 | Energía | Caben hasta 40 × 60 × 8 [I] |
| 6 | Módulo cargador + elevador 5 V 2 A con USB-C (tipo IP5306) | 1 | Cargar y alimentar la BOX-3 por el BREAD | Placa ≤ 12,5 × 23 mm + USB-C en el canto [I] |
| 7 | Interruptor deslizante SPDT de panel | 1 | Apagado total | [I] |
| 8 | Insertos térmicos de latón M2.5 × 4 (Ø ext. ≈ 3,5-4,0) | 6 | 4 para cerrar, 2 para el clip | Agujero modelado Ø 3,8; si el inserto es Ø 3,5, bajar `inserto_d` en `woky_build.py` |
| 9 | Tornillos M2.5 × 8 cabeza cilíndrica (DIN 912) | 4 | Cerrar | |
| 10 | Tornillos M2.5 × 5 cabeza cilíndrica | 2 | Clip | |
| 11 | Cordón de silicona macizo Ø 1,5 mm | 0,6 m | Junta IP54 (va en la ranura del frente) | Perímetro de la ranura ≈ 469 mm |
| 12 | Espuma adhesiva 0,5 mm (EVA) | 1 hoja | Asiento de la BOX-3 y de los postes | |
| 13 | Lámina de ferrita flexible para NFC ≥ 44 × 42 mm | 1 | Detrás del PN532 | |
| 14 | Malla acústica adhesiva Ø 6 mm | 2 | Agujeros de micrófono | |

## Armado (orden)

1. Insertos: con el cautín a ≈ 245 °C, 4 en los jefes de `hack-frente` y 2 en las torres del clip de `hack-trasera` (desde afuera).
2. Cordón de silicona en la ranura del borde de `hack-frente` (sin estirar; cortar a tope).
3. `hack-lente` desde adentro. El botón de 22 mm pasa por el agujero de la lente y se aprieta con su tuerca **por detrás de la lente**; el anillo LED queda alrededor de la tuerca, con los LED mirando hacia la lente.
4. PN532 en su marco (arriba), con la **antena hacia la cara frontal**, y la ferrita detrás (entre el PN532 y todo lo demás). Fijar con 2 puntos de silicona.
5. BOX-3 en su marco con la pantalla hacia la ventana y el BREAD enchufado abajo. Espuma de 0,5 mm entre la cara y el marco.
6. Batería detrás de la BOX-3 (zona central), cargador con el USB-C en la ventana lateral derecha, interruptor en su ranura.
7. Cablear: PTT, anillo LED y PN532 (I2C) a los pines del BREAD; 5 V del cargador a 5 V del BREAD **pasando por el interruptor**.
8. Cerrar con la tapa (los 4 postes empujan la BOX-3 contra el marco con 0,4 mm de espuma) y 4 tornillos M2.5 × 8. Clip con 2 M2.5 × 5.

## Antes de imprimir las dos (verificar con la placa en mano)

- [I] Radio de esquina de la BOX-3 (modelado 8 mm) y posición exacta de sus **micrófonos**: el marco tapa 2 mm del borde
  (`VENTANA_MARGEN`). Si tapa los agujeros, bajar a 1,0 y regenerar. Los 2 agujeros de micrófono modelados (Ø 1,5 a ±9 mm,
  justo sobre la ventana) son una estimación.
- [I] Medidas del BREAD (reservado 61 × 17,6 × 11,4 mm bajo la BOX-3) y largo del cuerpo del botón.
- Imprimir primero **solo un trozo de prueba**: el marco de la BOX-3 con 3 mm de frente (cortar en el laminador) ≈ 40 min.

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| hack | hack-clip | 1532 | 0 | 0 | 0 | 1 | 11.4 | 99.8 × 8.6 × 22.0 | millimeter | OK |
| hack | hack-frente | 14870 | 0 | 0 | 0 | 1 | 69.9 | 82.0 × 200.0 × 39.5 | millimeter | OK |
| hack | hack-lente | 1536 | 0 | 0 | 0 | 1 | 5.3 | 53.0 × 53.0 × 3.4 | millimeter | OK |
| hack | hack-trasera | 5340 | 0 | 0 | 0 | 1 | 47.7 | 82.0 × 200.0 × 26.6 | millimeter | OK |
<!-- /TABLA -->
