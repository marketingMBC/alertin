# BIMY · mini-grúa torre · cómo imprimirla y armarla

Grúa torre para la maqueta de losa de la demo «un avance, tres ojos». **Alto 1,28 m**; la lente de la C920 queda a
**1,05 m sobre la losa** [M] (1,10 m sobre la mesa). Mástil y pluma **híbridos**: un tubo cuadrado de aluminio
20 × 20 × 1,5 mm da la rigidez y la celosía impresa (tramos que se encastran) da la forma de grúa. Carro deslizable sobre
los rieles de la pluma (alcance 110-520 mm) con la BIMY Cam colgada de un perno 1/4". Base con lastre y contrapeso.
Diseño de ORBI (agente de IA de MBC), 28-nov-2026: lo revisa una persona antes de imprimir. Cálculo de estabilidad y
razones en `../../DISENO-CAM.md` §5.

## Piezas (todas sin soportes, todas caben en 220 × 220)

| Archivo | Cant. | Material | Color | Orientación (ya viene así) | Capa | Relleno | Masa [I] |
|---|---|---|---|---|---|---|---|
| `mg-mastil-tramo` | **6** | PETG | naranja pastel | de pie, como va en la torre (pernos de encastre arriba) | 0,2 mm | 15 % (casi todo es perímetro) | ≈ 127 g c/u |
| `mg-cabeza` | 1 | PETG | naranja pastel | de pie; el agujero del tubo tiene techo a dos aguas | 0,2 mm | 10 % giroide | ≈ 130-200 g |
| `mg-pluma-tramo` | **3** | PETG | naranja pastel | de pie (eje de la pluma vertical) | 0,2 mm | 15 % | ≈ 79 g c/u |
| `mg-contrapluma-tramo` | 1 | PETG | naranja pastel | de pie | 0,2 mm | 15 % | ≈ 74 g |
| `mg-base` | 1 | PETG | arena | **cara superior (con BIMY) sobre la cama**; la cavidad del lastre queda abierta hacia arriba | 0,28 mm | 15 % | ≈ 185 g |
| `mg-base-fondo` | 1 | PETG | negro | plano | 0,28 mm | 20 % | ≈ 130 g |
| `mg-contrapeso` | 1 | PETG | arena | cara interior sobre la cama, boca del lastre hacia arriba | 0,28 mm | 15 % | ≈ 87 g |
| `mg-contrapeso-tapa` | 1 | PETG | negro | plano | 0,2 mm | 30 % | ≈ 20 g |
| `mg-punta` | 1 | PETG | negro | placa sobre la cama, tapón arriba | 0,2 mm | 30 % | ≈ 19 g |
| `mg-carro` | 1 | PETG | negro | perfil sobre la cama (los labios que montan el riel salen sin soportes) | 0,16 mm | 100 % | ≈ 37 g |

Perfil: boquilla 0,4 (o 0,6 para tramos y base) · 3-4 perímetros · PETG 235-245 °C / cama 80 °C. Puentes interiores
≤ 20 mm (diafragmas de los tramos y techo del encaje del núcleo). **Total ≈ 1,7-1,9 kg de PETG y ≈ 90-140 h de
impresora con boquilla 0,4 (≈ 45-70 h con 0,6 y capa 0,3) [I]. No cabe en el 12-13 dic con una impresora: hay que
empezar apenas Rodrigo apruebe el gasto (5-dic) o repartir en dos impresoras.** Orden de impresión por camino crítico:
carro → punta → base + fondo → cabeza → 3 tramos de pluma → contrapluma + contrapeso → 6 tramos de mástil.

## Compras

| # | Qué | Cant. | Nota |
|---|---|---|---|
| 1 | Tubo cuadrado de aluminio 20 × 20 × 1,5 mm | 2 m (o 3 m) | Se corta: núcleo **1.154 mm** + pluma **780 mm**. Interior 17 mm (el tapón de la punta mide 16,5). [I] disponibilidad en ferretería |
| 2 | Insertos térmicos M3 × 5,7 (Ø ext. 4,6-5,0) | 20 | Agujero modelado Ø 4,2: 4 base, 2 cabeza, 3+1 contrapeso, 1 carro |
| 3 | Tornillos M3 × 8 cabeza cilíndrica | 7 | Fondo (4) y tapa del contrapeso (3) |
| 4 | Tornillos M3 × 12 con perilla (o M3 × 12 + perilla impresa a mano) | 4 | Aprietes: tubo y núcleo en la cabeza, tubo en el contrapeso, bloqueo del carro |
| 5 | Perno 1/4"-20 × 3/4" cabeza hexagonal + tuerca mariposa 1/4"-20 + golilla | 1 + 1 + 1 | El perno va embutido en el carro (cabeza en el hexágono); la mariposa fija el giro de la cámara. La punta no debe pasar la tuerca de la cámara más de 1 mm: ajustar con golillas |
| 6 | Lastre: tuercas o golillas de acero (M8-M10) en bolsas zip | ≈ 6,6 kg | 1,4 L en la base + 0,22 L en el contrapeso. Mínimo aceptable: arena seca en la base (≈ 2,3 kg) + acero en el contrapeso |
| 7 | Prensas tipo sargento 10-15 cm | 2 | Fijan el borde de la base a la mesa del escenario: con eso no se vuelca |
| 8 | Patas de goma adhesivas | 4 | Bajo el fondo |
| 9 | Filamento PETG | 2 × 1 kg naranja pastel, 0,5 kg arena, 0,5 kg negro | Color exacto lo deciden `disenador` y Sol |

## Armado

1. Insertos M3: 4 en las torres de la base (desde abajo), 2 en la cabeza (cara −Y), 4 en el contrapeso, 1 en el carro.
2. Base: meter el núcleo de aluminio en el encaje central hasta que apoye en el fondo. Llenar los 4 compartimentos con el
   lastre (en bolsas) y cerrar con el fondo y 4 M3 × 8.
3. Enhebrar los 6 tramos de mástil por el núcleo (pernos hacia arriba; cada tramo encastra en el de abajo). La canaleta
   del cable queda en la misma esquina en todos.
4. Cabeza arriba del último tramo: el núcleo entra 40 mm y queda 1 mm bajo el techo del encaje. Apretar el M3 del núcleo.
5. Pluma: pasar el tubo de 780 mm por la cabeza; de un lado los 3 tramos de pluma (rieles abajo), del otro el tramo de
   contrapluma y el contrapeso. Apretar el M3 de la cabeza y el del contrapeso.
6. Perno 1/4" en el carro desde arriba (cabeza en el hexágono) y **deslizar el carro por la punta** sobre los rieles.
   Recién ahí, tapón de la punta (entra a presión en el tubo; aprieta los tramos contra la cabeza).
7. Contrapeso: lastre de acero en bolsa por la boca de atrás y tapa con 3 M3 × 8.
8. Cámara: enroscar la BIMY Cam en el perno (gira la cámara entera), orientar el lado largo **perpendicular a la pluma**
   y fijar con la mariposa. Así el lado corto del cuadro (43,3°) queda hacia el mástil y el mástil no entra en la imagen
   salvo su base, en el borde.
9. Cable USB: a presión por la canaleta del carro, la de la cúspide de la pluma y la de la esquina del mástil; dejar un
   seno de 40 cm para que el carro corra. La extensión USB activa se conecta a media altura del mástil.
10. Mover el carro hasta que la losa quede centrada y apretar el M3 de bloqueo del carro.

## Antes de imprimir (con las compras en mano)

- Medir el tubo comprado: **exterior 20,0 y pared 1,5** (agujeros modelados a 20,5, tapón a 16,5). Si es 3/4" (19,05) o
  pared distinta, cambiar `NUC`, `NUC_E` en `mini_grua.py` y regenerar.
- Imprimir primero el **carro** y un **tramo de pluma**: comprobar que el carro corre sin juego (holgura 0,3 en el riel
  [M]) antes de imprimir los otros dos.

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| mini-grua | mg-base-fondo | 1680 | 0 | 0 | 0 | 1 | 131.5 | 210.0 × 210.0 × 3.0 | millimeter | OK |
| mini-grua | mg-base | 3702 | 0 | 0 | 0 | 1 | 323.4 | 210.0 × 210.0 × 40.0 | millimeter | OK |
| mini-grua | mg-cabeza | 1168 | 0 | 0 | 0 | 1 | 344.5 | 70.2 × 70.2 × 165.0 | millimeter | OK |
| mini-grua | mg-carro | 648 | 0 | 0 | 0 | 1 | 34.2 | 86.9 × 13.6 × 50.0 | millimeter | OK |
| mini-grua | mg-contrapeso-tapa | 1642 | 0 | 0 | 0 | 1 | 19.3 | 102.0 × 64.0 × 3.0 | millimeter | OK |
| mini-grua | mg-contrapeso | 2104 | 0 | 0 | 0 | 1 | 137.4 | 102.0 × 64.0 × 60.0 | millimeter | OK |
| mini-grua | mg-contrapluma-tramo | 888 | 0 | 0 | 0 | 1 | 68.3 | 72.0 × 66.9 × 150.0 | millimeter | OK |
| mini-grua | mg-mastil-tramo | 2178 | 0 | 0 | 0 | 1 | 117.3 | 70.2 × 70.2 × 184.0 | millimeter | OK |
| mini-grua | mg-pluma-tramo | 952 | 0 | 0 | 0 | 1 | 73.2 | 72.0 × 66.9 × 170.0 | millimeter | OK |
| mini-grua | mg-punta | 32 | 0 | 0 | 0 | 1 | 17.8 | 78.0 × 75.0 × 19.0 | millimeter | OK |
<!-- /TABLA -->
