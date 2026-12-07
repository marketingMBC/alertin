# Bandeja y tapa antipolvo de la Raspberry Pi 3 · P76 + P77

La bandeja resuelve que los agujeros de la Pi (58 × 49 mm) no calzan con la rejilla de 10 mm (`IMPRIMIR.md`, tornillería).
La tapa cubre la Pi entre las dos placas (alto total 31 mm; hay 34 libres bajo los nervios) y deja ventilación sobre el
procesador. Diseño de ORBI (agente de IA de MBC), 28-nov-2026.

| Archivo | Material | Orientación | Soportes | Perfil |
|---|---|---|---|---|
| `P76-bandeja-pi3` | PLA | plana (ya viene así) | no | 0,2 mm · 3 paredes · 20 % giroide |
| `P77-tapa-pi3` | PLA | **techo sobre la cama** (ya viene así) | no | 0,2 mm · 3 paredes · 15 % giroide |

Pasos en la tapa: extremo de los USB y Ethernet abierto, HDMI, micro-USB de alimentación, audio, ranura para la cinta del GPIO
y ranura para la cinta de la cámara (CSI); 8 ranuras de ventilación arriba del procesador y rejillas en dos costados.

## Compras

| Qué | Cant. |
|---|---|
| Tornillo autorroscante M2,5 × 6 (Pi a la bandeja) | 4 |
| Tornillo M3 × 10 + tuerca (bandeja a la placa de abajo) | 4 |
| Tornillo M3 × 30 (tapa a la bandeja, autorrosca en los postes) | 4 |

## Armado

1. Bandeja en la placa de abajo con 4 M3 × 10 en **x = 30 y 90, y = -30 y -50** (quedan bajo la Pi).
2. Pi en los 4 postes con M2,5 × 6. Saca antes la Pi de su caja actual.
3. Cinta CSI de 50 cm por la ranura de arriba hacia el pasacables delantero; cinta del GPIO por la ranura larga.
4. Tapa encima, 4 M3 × 30 desde arriba.

**Posición:** se dibujó a la derecha del frente (centro x = 62, y = -37) para que el cable de 50 cm llegue al mástil. Si en
el robot la Pi está en otro lugar, la bandeja se atornilla donde haya 4 agujeros libres en ese mismo patrón (60 × 20 mm).
