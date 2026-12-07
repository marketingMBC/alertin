# WOKY Classic · cómo imprimirlo

Walkie vertical tipo estadio 62 × 145 × 32 mm (136 de cuerpo + joroba de antena): PTT lateral izquierdo para guante,
lente de luz alrededor del parlante, antenas internas arriba, USB-C con tapón de TPU, clip de cinturón. Electrónica del
**producto v2**: esta impresión es maqueta de forma y mano. Diseño de ORBI (agente de IA de MBC), 28-nov-2026.

| Archivo | Material | Color | Orientación | Soportes | Capa | Relleno |
|---|---|---|---|---|---|---|
| `classic-frente` | ASA | naranja pastel | ya orientada: cara vista arriba | árbol solo desde la cama (techo y joroba por dentro); el hueco del PTT (36 mm) es un puente | 0,16 | 25 % giroide |
| `classic-trasera` | ASA | arena | cara trasera en la cama | ninguno | 0,2 | 25 % |
| `classic-lente` | PETG translúcido natural | translúcido | cara vista arriba | ninguno | 0,12 | 100 % lineal |
| `classic-mascara` | PETG | negro | plana | ninguno | 0,2 | 100 % |
| `classic-ptt` | ASA | naranja | pestaña en la cama | ninguno | 0,16 | 100 % |
| `classic-camara-parlante` | PETG | negro | fondo en la cama | ninguno | 0,2 | 100 % |
| `classic-tapon-usb` | TPU 95A | negro | pestaña en la cama | ninguno | 0,2 | 100 % |
| `classic-clip` | PETG | negro | de canto | ninguno | 0,2 | 100 % |

**Ferretería:** 6 insertos M2.5 × 4 (4 cierre + 2 clip) · 4 tornillos M2.5 × 8 · 2 M2.5 × 5 · cordón de silicona Ø1,5 ×
0,4 m (ranura ≈ 318 mm) · malla acústica para 2 micrófonos · espuma 0,5 mm.

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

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
<!-- /TABLA -->
