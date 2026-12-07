# WOKY Clip · cómo imprimirlo

Compacto de pecho 54 × 108 × 24 mm: PTT frontal grande (Ø30) con la bobina NFC alrededor (se toca la tarjeta sobre el
botón), punto de luz de estado, imán al chaleco con una placa por dentro de la tela, USB-C con tapón. Electrónica del
**producto v2**; esta impresión es maqueta. Diseño de ORBI (agente de IA de MBC), 28-nov-2026.

| Archivo | Material | Color | Orientación | Soportes | Capa | Relleno |
|---|---|---|---|---|---|---|
| `clip-frente` | ASA | naranja pastel | ya orientada: cara vista arriba | árbol solo desde la cama (techo interior) | 0,16 | 25 % giroide |
| `clip-trasera` | ASA | arena | cara trasera en la cama | ninguno | 0,2 | 30 % |
| `clip-ptt` | ASA | naranja | cara vista arriba, pestaña en la cama | ninguno | 0,16 | 100 % |
| `clip-punto-luz` | PETG translúcido | translúcido | cabeza arriba | ninguno | 0,12 | 100 % |
| `clip-camara-parlante` | PETG | negro | fondo en la cama | ninguno | 0,2 | 100 % |
| `clip-tapon-usb` | TPU 95A | negro | pestaña en la cama | ninguno | 0,2 | 100 % |
| `clip-placa-iman` | PETG | negro | cara lisa en la cama | ninguno | 0,2 | 100 % |

**Ferretería:** 2 insertos M2.5 × 4 · 2 tornillos M2.5 × 6 · 4 imanes de neodimio N52 Ø10 × 3 mm (2 en la tapa, 2 en la
placa; **respetar la polaridad**) · pegamento de cianoacrilato para los imanes · cordón de silicona Ø1,5 × 0,3 m
(ranura ≈ 272 mm) · malla acústica para 2 micrófonos.

**Ojo:** solo 2 tornillos laterales (los de abajo quedarían dentro del lazo de la bobina NFC). La estanqueidad de la
tapa con 2 tornillos está **sin verificar**: probar con el cordón y, si abre por abajo, agregar un gancho en la tapa.

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| clip | clip-camara-parlante | 768 | 0 | 0 | 0 | 1 | 1.6 | 30.8 × 30.8 × 8.6 | millimeter | OK |
| clip | clip-frente | 15952 | 0 | 0 | 0 | 1 | 25.7 | 54.0 × 108.0 × 19.4 | millimeter | OK |
| clip | clip-placa-iman | 836 | 0 | 0 | 0 | 1 | 3.9 | 46.0 × 24.0 × 4.4 | millimeter | OK |
| clip | clip-ptt | 2450 | 0 | 0 | 0 | 1 | 3.2 | 36.0 × 36.0 × 4.4 | millimeter | OK |
| clip | clip-punto-luz | 256 | 0 | 0 | 0 | 1 | 0.0 | 6.4 × 6.4 × 2.8 | millimeter | OK |
| clip | clip-tapon-usb | 1320 | 0 | 0 | 0 | 1 | 0.2 | 13.0 × 6.5 × 4.9 | millimeter | OK |
| clip | clip-trasera | 3996 | 0 | 0 | 0 | 1 | 16.6 | 54.0 × 108.0 × 5.8 | millimeter | OK |
<!-- /TABLA -->
