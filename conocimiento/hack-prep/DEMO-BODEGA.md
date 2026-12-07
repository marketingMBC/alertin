# Demo bodega de Alertín · criterio y preparación (Hack CChC 2026, 18-20 dic)

El equipo de hardware · 27-nov-2026 · Estado: **criterio, no código.** El código de la demo se escribe en el hack (desde el 18-dic, en repo con historial); lo que se prepara antes (piezas, maqueta, marcadores, hardware) se declara el 15-dic.

**Veredicto:** viable hoy con cámara fija USB + notebook + visión clásica (OpenCV), dentro de una maqueta con luz propia. Bicho entra como sensor extra, nunca como camino crítico.
(fuente: decisión del equipo del 27-nov condición 1; `conocimiento/arquitectura/AGENTE-COMO-INSTINCT.md` §6; estado de Bicho al 22-nov)

> Recordatorio del acta: la apuesta elegida 7/7 es **avance contra BIM → borrador de estado de pago**. La bodega es el **segundo dispositivo en vivo**, el que demuestra «Alertín se conecta a lo que haya». Si hay que elegir una sola para el escenario, la decide Rodrigo (§7 de AGENTE-COMO-INSTINCT). Este documento sirve para las dos: el pipeline de cámara + ArUco + validación es el mismo que mide avance en una maqueta de losas.

---

## 0. Qué quedó andando de Bicho (verificado en el repo, no en el dispositivo)

| Pieza | Estado al cierre de Platanus (22-nov 08:16, `git log`) | Fuente | Para el hack CChC |
|---|---|---|---|
| Raspberry Pi 3 (`team39`) | Andando con `bichod` como servicio; **subalimentada** (pide 5 V 2,5 A); no ve 5 GHz, va por hotspot 2,4 GHz | `contexto/estado.md` | Fuente oficial antes de cualquier prueba |
| Cámara | Pi Camera Rev 1.3 (CSI), 640 × 480, **6 fps** por defecto (máx. 15), montada cabeza abajo (imagen girada 180° por software) | `bicho/camara.py` l.35-41; bitácora 22-nov 05:50; commit `68ab5e2` v0.37.0 | Sirve como segunda vista a ≤ 0,6 m; baja resolución para contar a 1 m |
| Motores | 4 motores TT por PCA9685 + TB6612, andando desde v0.32. **v0.33 quitó los topes** (100 % y sin límite de tiempo); con `"seg":0` corre hasta que se le mande parar; si se cae el WiFi no hay cómo detenerlo salvo apagarlo; 9 V sobre motores de 3-6 V (se calientan) | bitácora 22-nov 01:05 y 01:12 | **Choca con la línea roja del acta** (tope de velocidad, lista cerrada, parada física). Para el hack: volver a topes de v0.32 o más bajos, o dejarlo quieto |
| Parlante, anillo LED, ReSpeaker, relé | Andando (v0.24 en adelante; transcripción con ElevenLabs Scribe) | `estado.md`, commit `edc57f0` | Útil para que Bicho «hable» la alerta; opcional |
| Interruptor físico y UPS | Presentes en el armado final | `proceso-fotos-y-videos.md` (IMG_8091) | Es la parada física: probarla |

**Sin verificar:** que Bicho siga armado y encendiendo después del 22-nov, qué versión quedó instalada en el Pi (la 0.33 estaba «publicada, no instalada») y lo que el Cerebro aprendió solo después (vive solo en el Pi). Se verifica en la prueba del 12-dic (§5).

---

## 1. Lista de impresión 3D (fin de semana 12-13 dic)

### 1.1 Colores: cambio respecto de la propuesta original

La propuesta era rojo = cemento, verde = aditivo, azul = cerámica. **Recomiendo no usar rojo**:
- El rojo cae en el mismo rango de tono que la piel. En el momento clave, la mano del jurado entra a la repisa y se puede contar como un barril más.
- En HSV de OpenCV el rojo queda partido en los dos extremos (0-10 y 170-180): son dos rangos que calibrar en vez de uno.

**Combinación recomendada:** color y forma distintos para cada material. Si falla el color, la forma desempata, y al revés.

| Material (rol en la demo) | Forma | Color PLA mate | Tono HSV OpenCV aprox. | Por qué |
|---|---|---|---|---|
| **Cemento** (el que falta en el guion) | Saco: bloque con cantos redondeados | **Azul** | ~100-125 | El más lejano a la piel y a la luz cálida; es el protagonista |
| **Aditivo** | Barril: cilindro con dos aros | **Verde** | ~45-80 | Fácil de separar del azul |
| **Cerámica** | Caja: prisma plano | **Magenta** | ~140-165 | Lejos de la piel, de la madera y del amarillo de la luz cálida |

Evitar también: amarillo y naranja (se confunden con la luz cálida y con la piel), blanco y negro (se pierden contra el fondo y las sombras), y PLA brillante o «silk» (los reflejos lavan el color).

### 1.2 Piezas, medidas y cantidad

Escala aprox. 1:10, pensada para que a 1 m de la cámara (1080p) cada pieza mida ≥ 40 px de ancho.

| Pieza | Medidas | Cantidad (demo + repuesto) | Impresión sugerida | Tiempo c/u [I] | Filamento c/u [I] |
|---|---|---|---|---|---|
| Saco de cemento (azul) | 60 × 40 × 25 mm, radio de canto 6 mm | 8 + 2 = **10** | Capa 0,2 mm, 2 paredes, relleno 10 %, plano sobre la cama | ~30 min | ~10 g |
| Barril de aditivo (verde) | Ø 40 × 55 mm, 2 aros en relieve de 1 mm | 8 + 2 = **10** | Capa 0,2 mm, 2 paredes, relleno 10 %, de pie | ~40 min | ~12 g |
| Caja de cerámica (magenta) | 60 × 45 × 30 mm | 6 + 2 = **8** | Capa 0,2 mm, 2 paredes, relleno 10 % | ~35 min | ~12 g |
| Soportes de marcador ArUco (gris o blanco) | Escuadra de 70 × 70 × 15 mm con ranura para cartón pluma de 5 mm | 6 + 2 = **8** | Capa 0,28 mm | ~20 min | ~8 g |

**Total:** 36 piezas, ~1 kg de filamento entre los 4 colores (~350 g de color), **~20 h de impresora** en una sola máquina o **~7 h** repartidas en 3, con bandejas llenas (8-10 piezas por bandeja de 256 × 256 mm). Las cifras de tiempo y gramos son estimadas [I]: el slicer da la real en la primera bandeja.

- **Filamento:** PLA mate de una marca (Bambu PLA Matte, eSUN PLA Matte o similar), 1 rollo por color. Las tres piezas de un mismo material salen de un mismo rollo, para que el color no varíe.
- **Impresora:** por confirmar cuál. En Platanus se usaron Bambu A1 del evento (bitácora 21-nov 17:30); hay que confirmar si el equipo o Renate tiene acceso a una el 12-13 dic.
- **Primera bandeja = prueba:** 1 pieza de cada color. Antes de imprimir el resto, se fotografían bajo la luz de la maqueta y se miden los rangos HSV (§3.3). Si dos colores se pisan, se cambia el color en esa etapa, no el 17-dic.
- **Peso:** con 10 % de relleno el barril pesa ~12 g y se puede volcar con el aire de un ventilador. Si molesta, se le pone una golilla M8 adentro (pausa de impresión al 20 %).

### 1.3 Maqueta de bodega

| Elemento | Especificación | Por qué |
|---|---|---|
| Estructura | Caja abierta adelante de **100 cm ancho × 90 cm alto × 30 cm fondo**, en cartón pluma de 5 mm o MDF de 5 mm | Cabe en una mesa de auditorio; los costados y el techo la aíslan de la luz de la sala |
| Repisas | **3 repisas** de 100 × 25 cm, a 25, 50 y 75 cm del piso de la caja. Cada repisa con una sola zona por material (las 3 repisas = 3 «ubicaciones de bodega») | 3 ubicaciones bastan para mostrar ArUco sin enredar el conteo |
| Fondo y repisas | **Gris medio mate** (pintura látex mate o cartón gris); nada de madera a la vista, blanco brillante ni negro | El gris neutro no comparte tono con ninguna pieza y no se quema con la luz |
| Iluminación | **2 tiras o paneles LED de 5.000-5.600 K, IRC ≥ 90**, con difusor (papel de mantequilla o acrílico opal), montados en el techo interior de la caja, adelante, en ángulo de ~45° hacia las repisas. Meta: ≥ 500 lux parejos y sin sombra dura detrás de las piezas | La luz es propia y constante: la del auditorio deja de importar |
| Cámara fija | En trípode o brazo con pinza, a **~1,1 m de distancia de la repisa del medio**, centrada, ligeramente por arriba (5-10°) | Ve las 3 repisas y los 4 marcadores de esquina en un cuadro |
| Etiquetas humanas | Letreros «Cemento · Aditivo · Cerámica» y «Bodega planta baja · Ubicación B1/B2/B3» en tipografía de marca (Montserrat) | El jurado entiende qué mira sin la pantalla |

### 1.4 Marcadores ArUco

- **Diccionario:** `DICT_4X4_50` de OpenCV (`cv2.aruco`). Celdas grandes, 50 ID y la mejor tolerancia a la distancia de los diccionarios de OpenCV para este uso. AprilTag 36h11 sería igual de válido; ArUco sale nativo en OpenCV y evita otra dependencia.
- **Tamaño:** **60 mm** de lado (solo la parte negra) + **10 mm de borde blanco** alrededor. Para la cámara de Bicho (640 × 480, ~0,5 m): **80 mm**.
  - Cuenta: una cámara 1080p con ~70° de campo horizontal ve ~1,5 m de ancho a 1,1 m → ~1,3 px/mm → un marcador de 60 mm = ~75 px = ~12 px por celda (el mínimo práctico es ~5 px por celda).
- **IDs:**

| ID | Dónde | Uso |
|---|---|---|
| 40, 41, 42, 43 | Esquinas exteriores de la maqueta | Homografía: endereza la vista aunque se mueva un poco la cámara |
| 44, 45, 46 | Borde izquierdo de cada repisa (B1, B2, B3) | «Qué ubicación estoy mirando» (sobre todo para Bicho) |
| 47 | En la puerta de la bodega | Punto de partida de Bicho |

*Cambio 27-nov:* antes eran 0-3, 10-12 y 20, que chocan con el mapeo del especialista openBIM (`MAPEO-MARCADORES.md`: 0-3 anclas de la maqueta de losas, 10-21 elementos). La bodega usa 40-47 del mismo `DICT_4X4_50`; se pide al especialista openBIM reservar 40-49.

- **Impresión:** láser en papel mate (no fotográfico), pegado a cartón pluma, sin plastificar (el plástico refleja). Se imprime 1 juego de repuesto.
- **Mapeo a BIM (condición 2 del acta):** cada ID de ubicación queda en un `marcadores.json` amarrado al GUID del `IfcSpace` de bodega del IFC público que preparal especialista openBIM, y al código de la partida de cada material. Se declara el 15-dic como estado inicial. El IFC Schependomlaan **ya trae** dos `IfcSpace` «berging» en planta baja; propuesta (decidel especialista openBIM): apuntar a `12AHbNFjr4FRJYlF1r7pMB` (berging 2.10, 5,67 m²) y dejar el stock **fuera del IFC** (`PROTOCOLO-MEDICION-VISION.md` §8). Ese modelo tiene 4 pisos: no existe «piso 8».

---

## 2. Presupuesto de hardware

### 2.1 Recomendación

**Camino crítico:** notebook del equipo + **webcam USB 1080p con foco, exposición y balance de blancos manuales** (Logitech C920/C920s/C920e o similar) + una segunda webcam idéntica de repuesto. **Nada de cámara IP**: depende de la red y suma latencia; la USB no.

**Bicho:** segunda vista y voz de la alerta, por el hotspot propio. Si falla, la demo sigue igual.

**¿Jetson, Pi 5 o notebook?**

| Opción | Precio aprox. | Ventaja | Por qué no (o sí) |
|---|---|---|---|
| **Notebook del equipo** | CLP 0 (ya existe) | OpenCV con color + contorno a 1080p corre a más de 30 fps en cualquier CPU moderna [I]; maneja la pantalla, WhatsApp Web y el plan B en el mismo equipo | **Recomendado** |
| Raspberry Pi 5 8 GB | CLP 308.990 la placa [V snippet, Falabella/MCI, 27-nov] (4 GB: CLP 195.990) | Pequeña, «se ve hardware» | No hace falta para color + contorno; suma un equipo más que alimentar y conectar. Solo tendría sentido si el jurado debe ver un «gateway de obra», y eso se puede decir con el notebook |
| Jetson Orin Nano Super | USD 249 precio oficial NVIDIA [V snippet, nvidia.com, 27-nov]; no encontré stock en Chile; con envío e impuestos ~USD 350-450 [I] | Corre un detector entrenado (RF-DETR, YOLO) en el borde | Llega justo o no llega antes del 12-dic, JetPack tiene curva propia y el detector entrenado no es camino crítico. **No comprar para el hack** |

### 2.2 Lista de compra

| Ítem | Cant. | Precio aprox. (CLP) | Estado del precio |
|---|---|---|---|
| Webcam Logitech C920s / C920e | 2 (1 de repuesto) | 73.000-76.000 c/u → ~150.000 | [V snippet] Paris.cl, 27-nov |
| Trípode de mesa o brazo articulado con pinza (rosca 1/4") | 1 | 15.000-25.000 | [I] |
| Paneles o tiras LED 5.600 K, IRC ≥ 90, USB, con difusor | 2 | 30.000-50.000 | [I] |
| PLA mate, 1 kg (azul, verde, magenta, gris) | 4 | 15.000-20.000 c/u → ~70.000 | [I] |
| Cartón pluma 5 mm (o MDF) + pintura gris mate + adhesivo | 1 juego | 25.000-35.000 | [I] |
| Router de viaje 2,4 GHz (o un teléfono como hotspot) | 1 | 25.000-40.000 (0 si se usa teléfono) | [I] |
| Fuente oficial micro-USB 5,1 V 2,5 A para el Pi 3 de Bicho | 1 | ~10.000 | [I] |
| Impresión de marcadores (láser, papel mate) | 2 juegos | ~5.000 | [I] |
| **Total** | | **~CLP 330.000-385.000** (sin router: ~CLP 305.000-345.000) | Pide OK de Rodrigo (L1, gasto) |

Con plan de datos móviles para el hotspot de dos operadores distintos (dos teléfonos del equipo).

---

## 3. Pipeline técnico a construir en el hack (solo diseño)

### 3.1 Flujo

```
Webcam USB 1080p (exposición/WB/foco fijos)
  → detectar ArUco (DICT_4X4_50) → homografía con IDs 40-43 → vista frontal enderezada (en mm)
  → recortar 3 zonas (B1, B2, B3) definidas en coordenadas de la maqueta, no de la imagen
  → por zona: HSV → umbral por material → abrir/cerrar morfológico → contornos
  → contornos de 1,6-2,6 × A1: transformada de distancia + watershed para separar
  → filtrar por área y forma → contar o marcar «REVISAR» → filtro temporal (estable 1 s)
  → validación cruzada con stock esperado → evento a Alertín (con foto anotada y el número del pipeline)
  → Alertín: mensaje por WhatsApp (VLM solo narra; el número viene del pipeline) + borrador de solicitud de compra + bitácora
Bicho (Pi 3, 640×480, 6 fps) → mismo detector sobre sus cuadros → ID 44-46 dice qué repisa ve → segunda opinión
```

**Cambio 27-nov (ficha `vision-conteo-materiales.md`, investigación):** la ficha confirma que este caso (pocas piezas, colores elegidos, luz propia) es donde la visión clásica rinde, y cambia cuatro cosas: (1) piezas que se tocan se separan con **watershed**, el método canónico (tutorial OpenCV); (2) cuando no se puede separar, la zona dice **«revisar»**, nunca un número estimado; (3) el **VLM solo narra**: los VLM fallan al contar justo cuando las piezas se tocan (BlindTest, arXiv 2407.06581); (4) si se entrena un detector, **RF-DETR base Apache 2.0**, nunca `rfdetr[plus]` ni Ultralytics (§3.7). Cómo se mide que funciona: `PROTOCOLO-MEDICION-VISION.md`.

### 3.2 Reglas de conteo

| Paso | Regla | Umbral inicial (se calibra en la maqueta) |
|---|---|---|
| Área de una pieza | Se mide en la calibración: `A1` = área media de 1 pieza de cada material en la vista enderezada, **en mm²** (no en píxeles: así sobrevive a que se mueva el trípode) | — |
| Descartar ruido | Contorno con área < 0,5 × `A1` | se ignora |
| Una pieza | 0,5-1,6 × `A1` | cuenta 1 |
| Piezas pegadas | 1,6-2,6 × `A1` → transformada de distancia + **watershed**; si quedan sub-contornos que cumplen «una pieza» cada uno, cuenta esos con confianza baja | Si el watershed no separa limpio → la zona dice **«revisar»**, sin número |
| Bloque grande | > 2,6 × `A1` | **«revisar»**, sin número (antes: `round(área / A1)`; se elimina: es un número inventado) |
| Forma | Saco y caja: solidez > 0,9 y razón de aspecto según la pieza; barril: aspecto vertical 1,2-1,6; pieza volcada (barril acostado, saco de canto) se calibra como segunda forma válida o va a «revisar» | Si color y forma no calzan → no cuenta y avisa |
| Regla de oro | Una zona muestra un número **solo** si todos sus contornos se clasificaron como «una pieza»; si no, «revisar» | Medido con «error silencioso» y «tasa de revisar» en el protocolo |
| Mano en cuadro | Diferencia entre cuadros > 3 % del área de la zona, o mancha de piel > 0,8 × `A1` | La zona queda «ocupada»: no se cuenta hasta 2 s después de que se va la mano |
| Estabilidad | Mediana de los últimos 15 cuadros (0,5 s a 30 fps) y el mismo número durante 1 s | Recién ahí se reporta un cambio |

### 3.3 Calibración en el lugar (5 minutos, script aparte)

1. Fijar la cámara por `v4l2-ctl` (Linux) o la app de Logitech / `uvc-util` (macOS): exposición manual, balance de blancos en 5.600 K, autofoco apagado. Guardar los valores.
2. Con la maqueta vacía: capturar el fondo de cada zona.
3. Con 1 pieza de cada material: clic en la pieza → el script guarda el rango HSV (media ± 2 desviaciones en H; S y V con margen) y `A1`, todo en `calibracion.json`.
4. Probar con el conteo completo y una mano entrando. Si hay un error, se recalibra solo ese material.

### 3.4 Validación cruzada con el stock esperado

- **Stock esperado** = último ingreso registrado − consumo esperado según el avance (dato de prueba en un JSON, del mismo IFC público: la losa del primer piso, `0QMRbnWY93Av6dpvLwMXTd`, consume X sacos por día). El stock vive en ese JSON, **fuera del IFC**. Nada de datos de clientes reales.
- **«Revisar»:** si una zona está en «revisar», no hay evento de diferencia ni de reposición; Alertín pregunta («en B1 hay piezas juntas que no puedo separar, ¿las mueves?»).
- **Regla:** si `contado ≠ esperado` durante 3 s estables → evento «diferencia» con foto anotada. Si además `contado ≤ punto de reposición` → Alertín deja **borrador** de solicitud de compra; la aprueba el supervisor con un «sí».
- **Confianza:** alta si color, forma y estabilidad calzan; baja si hubo piezas pegadas o mano en cuadro. Con confianza baja, Alertín **pregunta** en vez de afirmar («veo 4, ¿alguien sacó uno?»).
- Bicho, si está: cuando su conteo de la repisa que ve coincide con el de la cámara fija, la confianza sube; si no coincide, gana la cámara fija y queda anotado.

### 3.5 Cómo falla y cómo se recupera

| Falla | Síntoma | Detección | Recuperación |
|---|---|---|---|
| Cambia la luz (puerta, proyector, foco del escenario) | Colores corridos, cuenta mal | Brillo medio de la zona vacía se mueve > 15 % de la calibración | Maqueta cerrada con LED propia (prevención); recalibración en 1 clic |
| Reflejo en una pieza | Una mancha blanca la parte en dos | Dos contornos chicos del mismo color pegados | PLA mate; difusor; unir contornos cercanos del mismo material |
| Sombra de la mano o del cuerpo | Cae el valor V | Diferencia entre cuadros | Estado «ocupado» hasta que se va |
| Cámara movida (alguien choca el trípode) | Zonas desplazadas | ArUco 0-3 cambian de posición | La homografía se recalcula sola cada cuadro; si faltan 2 o más esquinas → aviso «cámara movida» |
| Se cae la webcam o el USB | Sin cuadros | Timeout de 2 s | Segunda webcam ya conectada; cambio de índice por tecla |
| Se cae internet | WhatsApp no llega | Error del envío | La visión es local y sigue; hotspot de otro operador; la misma conversación en la pantalla «La obra en vivo» |
| Bicho no conecta o no se mueve | Sin su vista | Timeout del WebSocket | Se sigue sin él; no se menciona en el guion como requisito |
| Todo lo anterior | Demo en vivo no responde en 20 s | Operador | **Plan B grabado** (abajo) |

### 3.6 Plan B grabado

- **Video de la demo completa** (1080p, 2:30), grabado **durante el hack (sábado 19-dic en la noche)** en la maqueta real, con el software escrito en el hack y la mano de una persona sacando el saco [corregido 27-nov: el software no existe antes del 18-dic]. El 14-dic solo se graba el montaje (sin conteo) para la declaración del 15-dic. Se graba con la pantalla dividida igual que en vivo.
- **Modo repetición:** el pipeline acepta un archivo de video como entrada en vez de la webcam. Si la cámara falla en vivo, el overlay que se ve sigue siendo el del software real sobre un video real, y se dice en voz alta: «esto es lo que grabamos ayer en la misma maqueta».
- **Plan C:** 4 capturas fijas en el deck (antes, mano, después, aprobación).

### 3.7 Modelos de IA: dónde entran y dónde no

| Modelo | Rol | Regla |
|---|---|---|
| OpenCV (HSV, contornos, watershed, ArUco) | **Camino crítico**: pone el número | Apache 2.0 |
| VLM (el de Alertín) | **Solo narra** la foto ya anotada; recibe el número del pipeline como dato | Nunca cuenta. Si en la medición aparece una narración con un número distinto, el mensaje pasa a plantilla fija y el VLM sale del guion |
| RF-DETR (opcional) | Segunda opinión, sobre todo en la vista de Bicho (640 × 480, el color se lava) | Solo `pip install rfdetr`, tallas Nano/Small o Seg-Nano (Apache 2.0). **Nunca `rfdetr[plus]`** (Atto, Femto, Pico, XL, 2XL bajo Platform Model License 1.0) **ni Ultralytics** (AGPL-3.0). Fuera del camino crítico |

---

## 4. Guion minuto a minuto (2:30)

**Roles:** **Presentador** (habla, mira al jurado) · **Operador** (notebook y teléfono; no habla salvo el plan B) · **Jurado** (saca el saco).
**Pantalla dividida:** izquierda, la cámara de la bodega con recuadros por pieza y el conteo por ubicación (B1, B2, B3); derecha, el chat de WhatsApp de Alertín (teléfono espejado) y abajo la tarjeta de aprobación. Esquina: vista de Bicho si está conectado.

| Tiempo | Qué pasa en el escenario | Qué se ve en pantalla | Quién habla y qué dice |
|---|---|---|---|
| 0:00-0:15 | Presentador junto a la maqueta | Cámara en vivo, conteo estable en verde | Presentador: «Esta es la bodega de la obra. Alertín la mira con una cámara de 70 mil pesos y sabe qué material hay en cada ubicación.» |
| 0:15-0:35 | Operador escribe en WhatsApp | Mensaje: «Alertín, ¿cuánto cemento queda?» → respuesta con foto anotada | Presentador lee la respuesta: «Hay 5 sacos en B1. Según el último ingreso y el avance de la losa, alcanzan para 2 días.» |
| 0:35-0:50 | Presentador invita a un jurado | Conteo sigue estable | Presentador: «¿Nos ayuda? Saque un saco azul, el que quiera, y guárdelo.» |
| 0:50-1:05 | **Jurado saca un saco** | Zona B1 pasa a «ocupado» (gris) mientras está la mano; al salir, 1 s después, el conteo baja a 4 y el recuadro faltante parpadea | Silencio. Que se vea solo. |
| 1:05-1:25 | — | Llega el aviso por WhatsApp: «Faltan sacos de cemento en B1: hay 4, deberían ser 5. Con el ritmo de la losa del primer piso alcanza para 1 día. Dejé una solicitud de compra en borrador. ¿La apruebas?» con la foto | Presentador: «Nadie le preguntó. Lo vio, lo cruzó con el avance y propuso.» |
| 1:25-1:40 | Operador responde «sí» | Tarjeta de aprobación pasa a «Aprobada por el supervisor» con hora y foto; entra a la bitácora | Presentador: «Alertín propone; el jefe de obra decide. Si no contesta, no se compra nada.» |
| 1:40-1:55 | Presentador aprieta «Pausar Alertín» o lo muestra | Banner «Alertín en pausa: solo observa» | Presentador: «Y se pausa con un botón. Todo queda registrado: quién, qué, cuándo y con qué foto.» |
| 1:55-2:15 | (Si Bicho está) Bicho mira la repisa | Vista de Bicho con el mismo conteo | Presentador: «La cámara es un dispositivo; este robot es otro. Alertín usa lo que haya en la obra.» (Si Bicho no está, este tramo se salta.) |
| 2:15-2:30 | Cierre | Lámina de las 5 preguntas | Presentador: «No reemplazamos el sistema de bodega: lo alimentamos con lo que pasa de verdad en la repisa.» |

**Frases que no se dicen:** «gemelo digital» (el 3D no se actualiza con datos medidos), «conecta cualquier máquina», «reemplaza al bodeguero», cifras del equipo fuera de la lista de cifras verificadas del equipo.

### 4.1 Las 5 preguntas del webinar, respondidas en el pitch

| Pregunta CChC | Respuesta en una línea | Dónde se ve en la demo |
|---|---|---|
| ¿Quién es el dueño del agente? | El jefe de obra: su nombre y foto están arriba de la obra; sin supervisor asignado, Alertín solo observa | Tarjeta de aprobación con su nombre (0:25-1:40) |
| ¿Cuándo actúa? | La cámara de bodega revisa en continuo y avisa cuando el conteo cambia y se mantiene 1 s, o cuando baja del punto de reposición | Aviso que llega solo después del saco (1:05) |
| ¿Hasta dónde llega y qué requiere aprobación? | Bodega en nivel «Sugiere / Actúa con tu aprobación»: cuenta y propone la compra, nunca la emite sola | «¿La apruebas?» y el «sí» (1:05-1:40) |
| ¿Cómo se corrige, detiene y registra? | Corregir = responderle en el chat («no, el saco está en B2»); detener = «Pausar Alertín» y la parada física en Bicho; registrar = bitácora con foto | 1:40-1:55 |
| ¿Qué necesita para funcionar? | Una cámara mirando la bodega, los marcadores de ubicación, el inventario de ingresos y el programa de la obra (consumo esperado) | Lámina final y checklist de la obra |

---

## 5. Pruebas antes del 15-dic y riesgos

### 5.1 Calendario

| Fecha | Qué | Quién (propuesta) |
|---|---|---|
| Hasta 5-dic | OK de Rodrigo al gasto (§2.2) y compra; confirmar impresora | Rodrigo |
| 6-11 dic | Llegan webcams, LED y filamento; se arma la caja de la maqueta | Renate + el equipo de hardware (criterio) |
| **12-dic** | Bandeja de prueba (1 pieza por color) → foto bajo la luz de la maqueta → medir HSV → resto de las piezas. Prueba de Bicho: enciende con fuente nueva, versión instalada, cámara, parada física | Renate · equipo de Bicho |
| **13-dic** | Termina la impresión; marcadores pegados; prueba de cámara + ArUco con un script de 20 líneas (solo verificación del montaje, no el código de la demo); pruebas M1-M6 del protocolo | Renate |
| 13-14 dic | Grabación del set de prueba con verdad (F0b del protocolo), si el auditor lo acepta como preparación | Equipo (dos roles) |
| 14-dic | Foto y video del montaje (sin software de conteo) para la declaración del 15-dic. El plan B se graba el 19-dic en el hack | Equipo |
| **15-dic** | Declaración de estado inicial: piezas STL, maqueta, marcadores, `marcadores.json`, hardware comprado, versión de Bicho | Auditor + Rodrigo |

### 5.2 Checklist (todo con resultado anotado)

El montaje (M1-M6), las condiciones C1-C5, la prueba del guion y el umbral go/no-go para subir en vivo están en `PROTOCOLO-MEDICION-VISION.md`; esta lista queda para lo que no es conteo.


- [ ] Webcam: exposición, balance de blancos y foco fijos se mantienen después de desenchufar y volver a enchufar.
- [ ] Los 4 ArUco de esquina se detectan en el 100 % de 300 cuadros con la cámara a 1,1 m.
- [ ] Bandeja de prueba: los 3 colores separados en HSV con ≥ 15 unidades de tono entre rangos.
- [ ] Mano de 3 personas distintas (tonos de piel distintos) entrando a cada zona: 0 piezas fantasma.
- [ ] Iluminación: el conteo se mantiene con (a) luz de oficina, (b) luz cálida de lámpara apuntando a la maqueta, (c) foco directo desde un costado, (d) pantalla o proyector encendido detrás del público, (e) celular con flash apuntando.
- [ ] Reflejos: ninguna pieza se parte en dos contornos bajo la LED de la maqueta.
- [ ] Hotspot propio 2,4 GHz: notebook, teléfono y Bicho conectados sin ninguna otra red; probado con el WiFi del lugar apagado.
- [ ] Dos hotspots de operadores distintos; WhatsApp llega en < 5 s.
- [ ] Bicho: fuente 5 V 2,5 A, sin aviso de bajo voltaje; versión con topes (≤ 40 % y ≤ 2 s por orden) o motores desconectados; interruptor físico probado.
- [ ] Batería: notebook, teléfono y LED aguantan 30 min sin enchufe.
- [ ] Plan B: video y modo repetición probados en el notebook de la presentación.
- [ ] Guion cronometrado 3 veces bajo 2:30.

### 5.3 Riesgos

| Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|
| **Luz del auditorio** (focos de escenario, proyector, cambios de luz durante el streaming) | Alta | Cuenta mal en el momento clave | Maqueta cerrada con luz propia; exposición y balance fijos; calibración en 1 clic en el lugar; prueba (a)-(e) |
| **Red del evento** (WiFi solo 5 GHz como en Platanus, saturado) | Alta | No llega el WhatsApp | La visión es local; hotspot propio 2,4 GHz + segundo operador; la conversación también se ve en «La obra en vivo» |
| **Bicho** (Pi 3 subalimentado, motores sin topes en v0.33, estado físico sin verificar desde 22-nov) | Media | Se cae o se mueve sin control en escenario | Fuera del camino crítico; topes de vuelta o motores apagados; parada física; si falla el 12-dic, no va |
| Mano del jurado contada como pieza | Media | Falso conteo en el momento clave | Sin rojo; estado «ocupado» con diferencia entre cuadros |
| Sombras y reflejos | Media | Piezas partidas o perdidas | PLA mate, difusor, LED en ángulo, fondo gris |
| Cámara chocada durante el pitch | Baja | Zonas corridas | Homografía por ArUco cada cuadro |
| Impresora no disponible el 12-13 dic | Media | Sin piezas | Confirmar antes del 5-dic; plan alternativo: servicio de impresión local o cubos de madera pintados con spray mate |

---

## Cierre

- **Fuentes consultadas:** `conocimiento/arquitectura/AGENTE-COMO-INSTINCT.md` §3, §6, §7 · decisión del equipo del 27-nov · `platanus-hack-26/.../contexto/estado.md`, bitácoras del 21-22 nov, `bicho/camara.py`, `git log` (último commit 22-nov 08:16) · precios: Paris.cl C920s/C920e, Falabella (MCI) Raspberry Pi 5, nvidia.com Jetson Orin Nano Super (búsqueda del 27-nov, snippets).
- **No verificado:** estado físico de Bicho después del 22-nov y versión instalada en el Pi; precios marcados [I]; tiempos y gramos de impresión (los da el slicer); disponibilidad de impresora.
- **Espera aprobación de Rodrigo (por separado):** (1) gasto de ~CLP 330.000-385.000 en hardware y materiales; (2) bodega como segundo dispositivo o como demo principal; (3) si Bicho se mueve en escenario o queda quieto.
- **Delegaciones:** ninguna en este encargo. Siguiente: Renate (impresión y maqueta), el especialista openBIM (`IfcSpace` de bodega en el IFC público para `marcadores.json`), equipo de Bicho (topes y fuente).
- **Siguiente paso:** OK de compra antes del 5-dic para que las webcams y la LED lleguen antes del 12-dic.
- **Cambios 27-nov (tarde), tras la ficha de investigación y el mapeo del especialista openBIM:** watershed para piezas que se tocan y «revisar» en vez de número (§3.2); VLM solo narra y RF-DETR base Apache, nunca `rfdetr[plus]` (§3.7); IDs ArUco de la bodega pasan a 40-47 por choque con el mapeo del especialista openBIM (§1.4); «piso 8» corregido (el IFC tiene 4 pisos); medición y go/no-go en `PROTOCOLO-MEDICION-VISION.md`.
