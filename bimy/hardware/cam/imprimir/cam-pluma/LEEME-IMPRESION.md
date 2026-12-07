# BIMY Cam Pluma (C920) · cómo imprimirla y armarla

Carcasa que envuelve una **Logitech C920 / C920s / C920e real** (94 × 29 × 24 mm [V], con la pinza plegada: 43,3 mm de
alto [V]) y la cuelga de una **tuerca 1/4"-20 cautiva** (carro de la mini-grúa o cualquier trípode). Visera negra con
**ventana óptica limpia**: nada de plástico delante del lente (0 de 150 rayos del campo 70,4° × 43,3° tocan la carcasa
[M]). Caja 113 × 52 × 53 mm con visera. Diseño de ORBI (agente de IA de MBC), 28-nov-2026: lo revisa una persona antes de
imprimir. Cotas y razones en `../../DISENO-CAM.md`.

## Piezas

| Archivo | Material | Color | Orientación (ya viene así) | Soportes | Capa | Relleno |
|---|---|---|---|---|---|---|
| `cam-pluma-frente` | PETG (o ASA) | naranja pastel mate | cara con BIMY **hacia arriba**, borde de cierre sobre la cama | árbol **solo desde la cama** para el techo interior; bloquear soportes sobre la cara y la visera | 0,16 mm | 25 % giroide |
| `cam-pluma-trasera` | PETG (o ASA) | arena | cara trasera sobre la cama (canto en chaflán 45°) | ninguno | 0,2 mm | 30 % (la tuerca 1/4" trabaja acá) |
| `cam-pluma-anillo` | PETG **translúcido natural** | translúcido | cara vista hacia arriba, pestaña sobre la cama | ninguno | 0,12 mm | 100 % |
| `cam-pluma-visera` | PETG | **negro mate** (corta reflejos dentro del parasol) | pestaña sobre la cama, boca hacia arriba (paredes a ≤ 28° de la vertical) | ninguno | 0,16 mm | 100 % |

Perfil común: boquilla 0,4 · 4 perímetros · 5 capas arriba y abajo · PETG 235-245 °C, cama 80 °C. PLA no (se ablanda bajo
focos de escenario y al sol). Tiempo total ≈ 6-8 h [I], ≈ 70 g.

## Compras

| # | Qué | Cant. | Nota |
|---|---|---|---|
| 1 | Logitech C920 / C920s / C920e (con foco manual por software) | 2 (1 repuesto) | La del DEMO-BODEGA; misma cámara |
| 2 | Tuerca hexagonal 1/4"-20 UNC (7/16" entre caras, 7/32" de alto) | 2 | Va cautiva dentro de la trasera |
| 3 | Insertos térmicos M2.5 × 4 (Ø ext. 3,5-4,0) | 4 | Agujero modelado Ø 3,8 (`MEC` en `woky_build.py`) |
| 4 | Tornillos M2.5 × 8 cabeza cilíndrica (DIN 912) | 4 | Cierran la tapa |
| 5 | Espuma EVA adhesiva 0,5 mm | 1 hoja | Cara de la cámara contra la pestaña de la visera y en los 2 postes |
| 6 | Amarras plásticas ≤ 3,6 × 1,2 mm | 10 | Alivio de tensión del cable en el puente lateral |
| 7 | Extensión USB 2.0 **activa** (con repetidor) 5 m | 1 | El cable de la C920 mide 1,5 m [V]; no llega de la pluma al notebook |

## Armado

1. Insertos M2.5 en los 4 jefes del frente (cautín ≈ 230 °C).
2. Anillo translúcido desde adentro, con la pestaña contra la cara interior.
3. Visera desde adentro: el tubo sale por el agujero del anillo y su pestaña queda detrás de la del anillo.
4. Espuma de 0,5 mm en la cara de la C920 alrededor del lente (sin tapar el lente ni las 2 LED de actividad).
5. C920 con la **pinza plegada** hacia abajo (el bolsillo de abajo es para la pinza), lente centrado en la visera; los
   topes laterales la ubican. El cable sale por la ranura del costado derecho (mirando de frente).
6. Tuerca 1/4" en el hexágono de la trasera (entra desde adentro; queda presa por la cámara).
7. Cerrar con 4 M2.5 × 8. Amarrar el cable al puente lateral con una amarra, con 1 cm de seno antes de la ranura.
8. **Privacidad (regla del PLAN §7):** la carcasa tapa los micrófonos de la C920; además, desactivar el audio en el
   sistema operativo. La cámara mide zonas de la maqueta, no personas.

## Antes de imprimir las dos (con la cámara en mano)

- [I] Radio de esquina del cuerpo (modelado 12 mm) y posición del lente (modelado al centro). Si el lente está corrido,
  cambiar `LENTE_Z` en `cam_pluma.py` y regenerar: la visera y el anillo se mueven solos.
- [I] Pinza plegada: modelada como bloque de 64 × 17 × 14,3 mm bajo el cuerpo. Si no cabe, agrandar el contorno o sacar
  la pinza (guía iFixit: 5 tornillos).
- [I] Dónde sale el cable del cuerpo: el interior deja 8 mm detrás de la cámara para llevarlo a la ranura.
- Trozo de prueba: imprimir solo los primeros 8 mm del frente (cortar en el laminador) ≈ 40 min y probar la cámara.

<!-- TABLA -->
## Verificación de mallas (verificar_stl.py)

| Variante | Pieza | Triángulos | Aristas abiertas | No manifold | Mal orientadas | Cuerpos | Volumen cm³ | Caja de impresión mm | 3MF | Resultado |
|---|---|---|---|---|---|---|---|---|---|---|
| cam-pluma | cam-pluma-anillo | 1536 | 0 | 0 | 0 | 1 | 1.5 | 37.0 × 37.0 × 3.4 | millimeter | OK |
| cam-pluma | cam-pluma-frente | 11942 | 0 | 0 | 0 | 1 | 35.8 | 117.5 × 52.3 × 32.1 | millimeter | OK |
| cam-pluma | cam-pluma-trasera | 5754 | 0 | 0 | 0 | 1 | 21.7 | 113.0 × 52.3 × 9.8 | millimeter | OK |
| cam-pluma | cam-pluma-visera | 1600 | 0 | 0 | 0 | 1 | 2.9 | 40.8 × 30.0 × 18.6 | millimeter | OK |
<!-- /TABLA -->
