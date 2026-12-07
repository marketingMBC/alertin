# Mástil de cámara de Bicho · P70 + P71 + P72

Lleva la Pi Camera Rev 1.3 a **310 mm del suelo**, con inclinación de **-20° a +40° en pasos de 10°** (bisagra dentada).
Diseño de ORBI (agente de IA de MBC), 28-nov-2026: lo revisa una persona del equipo antes de imprimir. Razones y cotas en
`../../DISENO-BICHO-PIEZAS.md` §1.

## Piezas

| Archivo | Material | Orientación (ya viene así en el STL) | Soportes | Perfil |
|---|---|---|---|---|
| `P70-zocalo-mastil` | PETG (o PLA) | brida de 50 × 50 sobre la cama | no | 0,2 mm · 4 paredes · 40 % giroide |
| `P71-columna-mastil` | PETG (o PLA) | **acostada**, 225 mm a lo largo de la cama, con el cachete dentado abajo | no | 0,2 mm · 4 paredes · 30 % giroide · brim 4 mm |
| `P72-cuna-camara` | PETG (o PLA) | placa frontal (la de la ventana del lente) sobre la cama | **sí, mínimos**: árbol solo desde la cama, bajo la punta del disco de la bisagra | 0,16 mm · 4 paredes · 40 % giroide |

**La columna va acostada, siempre.** De pie, las capas quedan horizontales y se cortan en un vuelco (pasó con el mástil
anterior). Acostada, las capas siguen el largo. Cama mínima: 230 mm (A1, A2L, P1S, X1 y MK4 sirven; una Ender 3 de 220, no).

Los dientes de la bisagra miden 0,8 mm: no uses alisado («ironing») ni compensación XY negativa en esa cara.

## Compras

| Qué | Cant. |
|---|---|
| Tornillo M3 × 12 + tuerca M3 (zócalo a la rejilla) | 4 |
| Tornillo M3 × 30 + tuerca autoblocante (perno que traba la columna en el zócalo) | 1 |
| Tornillo M3 × 25 + **tuerca mariposa M3** + golilla (bisagra, se aprieta con los dedos) | 1 |
| Tornillo autorroscante M2 × 6 (cámara a la cuna) | 4 |
| **Cable plano de cámara de 15 pines, paso 1,0 mm, 50 cm** (y uno de 1 m de respaldo) | 1 + 1 |

## Armado

1. Saca la cámara del soporte frontal P41 actual (queda libre).
2. Zócalo P70 en la placa de arriba, con 4 M3 × 12 en **x = 70 y 100, y = 0 y 30** (justo detrás del pasacables delantero).
3. Columna P71 dentro del zócalo, canal del cable hacia adelante. Perno M3 × 30 transversal con tuerca autoblocante.
4. Cámara en la cuna P72 con 4 M2 × 6. Los ojales son alargados: la cámara entra **derecha** (conector abajo, el cable baja
   recto por el canal: hay que quitar el giro de 180° en `bicho/camara.py`, lo decide el equipo) o **cabeza abajo** (como hoy,
   sin tocar el software: el cable da una vuelta por arriba).
5. Cuna entre los cachetes de la columna, con los dientes enfrentados. M3 × 25 + golilla + mariposa.
6. Cable plano: de la cámara baja por el canal frontal (lo sujetan 4 labios alternados), pasa por delante del zócalo, gira
   90° y entra por el pasacables delantero (40 × 14 mm) hacia la Pi.

**Ajustar la inclinación:** suelta la mariposa, separa 1 mm, gira, aprieta. Cada diente son 10°. A 0,5 m de la maqueta:
**-10° o 0° = repisa B1 (25 cm)**, +20° = B2, +30/+40° = B3 (la B2 y la B3 se ven desde abajo: ver DISENO §1).
