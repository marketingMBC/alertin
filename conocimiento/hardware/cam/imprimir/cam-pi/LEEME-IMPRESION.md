# Alertín Cam Pluma · variante Raspberry Pi Camera (v2 o v3 estándar)

Misma carcasa paramétrica que la C920 (mismo código, otros parámetros), para una **Raspberry Pi Camera Module 2 o 3**
(placa 25 × 24 mm [V], agujeros M2 a 21 × 12,5 mm [V snippet]). Caja 44 × 44 × 37 mm con visera. Cuelga de la misma
tuerca 1/4"-20. **No es el camino crítico**: el hack usa la C920 por USB (`DEMO-BODEGA.md` §2). Sirve si se quiere una
cámara más chica conectada a una Raspberry Pi. La v3 **Wide** (102° × 67°) no cabe en esta visera.

## Piezas

| Archivo | Material | Color | Orientación | Soportes | Capa | Relleno |
|---|---|---|---|---|---|---|
| `cam-pi-frente` | PETG | naranja pastel | cara hacia arriba | árbol solo desde la cama (techo interior) | 0,12 mm | 30 % |
| `cam-pi-trasera` | PETG | arena | cara trasera sobre la cama | ninguno | 0,16 mm | 40 % |
| `cam-pi-anillo` | PETG translúcido | translúcido | cara vista arriba | ninguno | 0,12 mm | 100 % |
| `cam-pi-visera` | PETG | negro mate | pestaña sobre la cama | ninguno | 0,12 mm | 100 % |

## Compras

Raspberry Pi Camera Module 3 (o 2) + cinta FFC del largo que haga falta (la de 15 cm no llega de la pluma a la mesa:
la Pi va arriba, en el carro, o se usa una cinta larga / extensor CSI) · 4 tornillos M2 × 5 autorroscantes para plástico
(agujeros modelados Ø 1,7) · 4 insertos M2.5 × 4 + 4 tornillos M2.5 × 8 para cerrar · 1 tuerca 1/4"-20.

## Armado

La placa se atornilla a los **4 separadores de la trasera** con el lente hacia la visera; la cinta FFC sale por la ranura
del borde inferior (se apoya al cerrar, no hay que pasar el conector por un agujero). Cerrar con 4 M2.5.

## Antes de imprimir (con la placa en mano)

- [I] Posición del lente respecto de los agujeros (modelado: 9,46 mm bajo el borde superior) y alto del módulo (v3:
  10,5 mm sobre la placa). Si cambia, ajustar `PICAM` en `cam_pluma.py`: la placa debe quedar con el lente a 0,5-1 mm de
  la pestaña de la visera (medido hoy: 0,8 mm [M]).

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| cam-pi | cam-pi-anillo | 1536 | 0 | 0 | 0 | 1 | 1.0 | 28.0 × 28.0 × 3.4 | millimeter | OK |
| cam-pi | cam-pi-frente | 10891 | 7 | 0 | 7 | 1 | 11.3 | 44.4 × 44.4 × 19.1 | millimeter | FALLA |
| cam-pi | cam-pi-trasera | 7424 | 0 | 0 | 0 | 1 | 10.6 | 44.4 × 44.4 × 12.6 | millimeter | OK |
| cam-pi | cam-pi-visera | 1600 | 0 | 0 | 0 | 1 | 1.3 | 27.5 × 21.4 × 12.6 | millimeter | OK |
<!-- /TABLA -->
