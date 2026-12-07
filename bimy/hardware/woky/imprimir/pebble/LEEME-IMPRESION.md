# WOKY Pebble · cómo imprimirlo

Disco Ø108 × 30 mm para el chaleco: cara de cristal translúcido con anillo de luz, PTT en arco sobre el canto
izquierdo, clip de chaleco, carga por pines pogo. Electrónica del **producto v2** (PCB propia, todavía no existe): esta
impresión sirve como **maqueta de forma, peso y mano**, y para probar el clip, el PTT y la junta. Diseño de ORBI
(agente de IA de MBC), 28-nov-2026. Razones y distancias en `../../DISENO-WOKY.md`.

| Archivo | Material | Color | Orientación | Soportes | Capa | Relleno |
|---|---|---|---|---|---|---|
| `pebble-frente` | ASA | naranja pastel | ya orientada: cara vista arriba, borde de cierre en la cama | árbol solo desde la cama (techo interior); bloquear sobre la cara superior. El hueco del PTT es un puente en arco de 42 mm: si cuelga, soporte solo en ese hueco por dentro | 0,16 | 25 % giroide |
| `pebble-trasera` | ASA | arena | cara trasera en la cama (chaflán 45°) | ninguno | 0,2 | 25 % |
| `pebble-cara` | PETG translúcido natural | translúcido | cara vista arriba | ninguno | 0,12 | 100 % lineal, planchado arriba |
| `pebble-mascara` | PETG | negro | plana | ninguno | 0,2 | 100 % |
| `pebble-ptt` | ASA | naranja | acostada en su cara plana | ninguno | 0,16 | 100 % |
| `pebble-camara-parlante` | PETG | negro | fondo en la cama | ninguno | 0,2 | 100 % (estanca) |
| `pebble-clip` | PETG | negro | de canto (U sobre la cama) | ninguno | 0,2 | 100 % |

Perfil: boquilla 0,4 · 4 perímetros · 6 capas arriba/abajo · ASA en cámara cerrada. PLA no (sol de obra).

**Ferretería:** 5 insertos M2.5 × 4 (3 cierre + 2 clip) · 3 tornillos M2.5 × 8 DIN 912 · 2 M2.5 × 5 (clip) · cordón de
silicona Ø1,5 mm × 0,35 m (ranura ≈ 315 mm) · 2 pines pogo Ø2 · malla acústica para 2 agujeros de micrófono ·
espuma 0,5 mm entre cara, máscara y cámara del parlante · adhesivo de silicona para la cara.

**Orden de armado:** insertos → cordón en la ranura → cara (desde adentro) → máscara → anillo LED → bobina + ferrita →
parlante + cámara → PCB → batería → tapa (3 tornillos) → clip.

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| pebble | pebble-camara-parlante | 768 | 0 | 0 | 0 | 1 | 3.3 | 43.2 × 43.2 × 9.8 | millimeter | OK |
| pebble | pebble-cara | 9800 | 0 | 0 | 0 | 1 | 24.0 | 97.4 × 97.4 × 3.9 | millimeter | OK |
| pebble | pebble-clip | 1588 | 0 | 0 | 0 | 1 | 7.5 | 69.8 × 8.6 × 22.0 | millimeter | OK |
| pebble | pebble-frente | 9822 | 0 | 0 | 0 | 1 | 24.5 | 108.0 × 108.0 × 24.0 | millimeter | OK |
| pebble | pebble-mascara | 8248 | 0 | 0 | 0 | 1 | 4.6 | 88.0 × 88.0 × 0.8 | millimeter | OK |
| pebble | pebble-ptt | 1380 | 0 | 0 | 0 | 1 | 2.1 | 14.9 × 44.4 × 10.0 | millimeter | OK |
| pebble | pebble-trasera | 4960 | 0 | 0 | 0 | 1 | 26.8 | 108.0 × 108.0 × 6.8 | millimeter | OK |
<!-- /TABLA -->
