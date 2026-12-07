# Porta-marcador ArUco 48 de Bicho · P73 (+ P73N)

Marcador **ArUco DICT_4X4_50, ID 48**: 80 mm de negro + 10 mm de borde blanco (100 × 100 mm), horizontal sobre la placa de
arriba, a 108 mm del suelo, para que una cámara que mira desde arriba ubique a Bicho. Arriba de la imagen = frente de Bicho (+X).
ID 48 porque la bodega usa 40-47 y VIKA reservó 40-49 (DEMO-BODEGA §1.4). Diseño de ORBI (agente de IA de MBC), 28-nov-2026.

## Dos formas de hacerlo (elige una)

| Forma | Archivos | Material | Cuándo |
|---|---|---|---|
| **A · Bicolor** (recomendada si hay AMS) | `porta-marcador-bicolor.3mf` (los dos cuerpos ya calzados) | PLA **mate** blanco + PLA **mate** negro | Sale de una pieza, no se despega |
| **B · Sticker** | `P73-porta-marcador-aruco48.stl` en blanco + `aruco-48-80mm.svg` impreso a escala 100 % en vinilo **mate** | PLA mate blanco | Sin AMS; el bolsillo de 0,6 mm queda bajo el vinilo y no se nota |

- Orientación: **la cara del marcador sobre la cama** (ya viene así). La cama lisa la deja plana y pareja. Sin soportes.
- Perfil: 0,2 mm · 3 paredes · 20 % giroide. Las 3 primeras capas son el marcador: primera capa lenta y sin alisado.
- **Nada brillante**: ni PLA «silk» ni vinilo brillante (el reflejo de la luz de la maqueta borra celdas).
- `aruco-48-80mm-600ppp.png`: el mismo marcador en mapa de bits (600 ppp, 100 mm de lado). Verificado con OpenCV: se detecta como ID 48.

## Compras

| Qué | Cant. |
|---|---|
| Tornillo M3 × 12 (desde abajo de la placa de arriba) + tuerca M3 (va atrapada en la pata) | 4 |

## Armado

1. Mete una tuerca M3 en la ranura lateral de cada pata (entra de lado, hacia el centro).
2. Apoya las patas en la rejilla en **x = -30 y 50, y = 10 y 90** y atornilla desde abajo de la placa de arriba.
3. Comprueba que el lado con la fila de celdas del ArUco que da al frente (ver SVG: «arriba = frente») apunta a +X.
