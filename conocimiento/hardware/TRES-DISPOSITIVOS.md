# Tres dispositivos, un cerebro · walkie con cámara, cámara y lentes para el Hack CChC

**Investigación asistida por IA · 12-dic-2026 · v0.2 · borrador para el equipo (Rodrigo, Vicente, Martín).**
Se apoya en `../../CONTEXTO-EQUIPO.md` (§Hardware, diseño de Martín), `../../DECISIONES-CONSEJO-2026-12-08.md` (§c y §e,
tabla de dispositivos), `RADIO-INTELIGENTE.md`, `CATALOGO-DISPOSITIVOS.md` y `../research/09-dispositivos-conectividad-presupuesto.md`.
Cambio del 12-dic (Rodrigo): **el walkie también lleva cámara y un botón CAPTURA** para registrar avance.

**Convención.** [V] leído hoy (12-dic) en la página de la tienda o en su API pública de catálogo · [V snippet] visto en el
resumen de un buscador, sin abrir la página · [I] estimado o inferido, sin fuente leída hoy. Precios en CLP con IVA, tal
como los publica la tienda el 12-dic-2026; **el stock cambia de un día a otro: confirmar por WhatsApp o teléfono antes de
pagar**. Nada de esto es promesa a un cliente ni asesoría legal.

---

## 0. En diez líneas

1. **La hipótesis se sostiene, con dos ajustes.** Una sola placa, **Seeed XIAO ESP32-S3 Sense** (cámara, micrófono PDM,
   8 MB de PSRAM, WiFi, cargador de LiPo), sirve para los tres aparatos: un solo firmware con tres perfiles y un solo
   protocolo hacia el servidor. Con la cámara en el walkie es la única placa barata en stock en Chile que trae todo junto.
2. **Ajuste 1: energía por power bank USB-C, no por LiPo soldada**, en walkie y cámara (y por cable a un power bank de
   bolsillo en los lentes). El cargador de la XIAO es lento [I], la LiPo junto a la cara o en el cinturón es el riesgo de
   calor que ya marcó Martín, y el power bank da 5 V para el relé y el amplificador. La LiPo queda como variante.
3. **Ajuste 2: el walkie no toca las líneas de micrófono ni PTT de la radio.** Pasan cableadas directo (paso directo
   físico). La pregunta se capta con el micrófono de la XIAO y la respuesta sale por el parlante del módulo. El relé
   solo se usa, si alcanza, para mandar la respuesta al parlante de solapa (§3.1, variante B). Así el módulo
   **no puede** transmitir por el canal, ni siquiera con el firmware roto.
4. **ESP32-S3-BOX-3 queda fuera para este hack:** no se encontró vendedor en Chile [V, búsqueda en 6 tiendas]; importado
   no llega al 18-dic, y no trae cámara. **ESP32-CAM** (CLP 14.000, Afel y MCI, en stock [V]) es el **plan B de la cámara**,
   no del walkie (sin micrófono, sin USB nativo, ESP32 clásico).
5. **El celular es el plan B de los tres**, como ya fijó el consejo: nota de voz y foto por WhatsApp al mismo backend.
6. **Riesgo de abastecimiento:** la XIAO Sense está **agotada en MCI** (CLP 19.990) [V] y **disponible en MechatronicStore**
   (CLP 22.990, Curicó, despacho 1-2 días) [V]. Se necesitan 4. Si no hay 4, ver §5.3.
7. **MAX98357A no está en el catálogo de MCI, Afel ni MechatronicStore** [V]; buscarlo en Mercado Libre con «llega mañana»
   [I] o usar el PAM8403 de Afel (CLP 1.000 [V]) con audio PWM (§3.1).
8. **Lector NFC: PN532 por I2C**, no RC522: comparte el bus con nada, deja libres los pines y lee tarjetas y NTAG igual.
   PN532 en stock en MechatronicStore a CLP 4.490 [V].
9. **Kit recomendado ≈ CLP 220-225 mil** (2 walkies con cámara + 1 cámara/lentes intercambiable + repuestos), por sobre los
   100-200 mil que puso Rodrigo; el mínimo para el camino crítico (2 walkies + 1 XIAO de repuesto) es **≈ CLP 165 mil** (§6).
10. **Preguntas a Martín** en §8: qué radio exacta (Motorola Talkabout usa jack de 2,5 mm, no Kenwood de 2 pines), patillaje
    medido con multímetro, si usa botón de 22 mm con bloque de contacto (40 mm de fondo) o pulsador corto.

---

## 1. Arquitectura común

```
 [walkie con cámara]  [cámara]  [lentes]          ← los tres: XIAO ESP32-S3 Sense, mismo firmware, perfil distinto
         │  WiFi 2,4 GHz (hotspot del celular en la demo; router 4G propio de respaldo)
         ▼
 WebSocket con TLS  ──►  servidor Alertín
   · hola {device_id, perfil, firmware} + token del emparejamiento (QR en el portal, §d «Dispositivos»)
   · turno {uid_tarjeta}          → el servidor valida tarjeta + obra + rol (la tarjeta prueba posesión, no persona)
   · audio {pcm16 16 kHz, clip}   → STT → agente Alertín (pasarela MCP por rol) → TTS
   · foto  {jpeg, ts, perfil}     → bitácora + propuesta de avance contra el modelo (§3.3)
   ◄── voz {pcm/opus corto}  al parlante del walkie · detalle, planos y lo sensible ──► WhatsApp de la persona
```

- **Un solo protocolo** para los tres: el perfil decide qué periféricos se inician. El firmware de la XIAO de repuesto
  sirve en cualquiera de los tres.
- **Clip entero, no streaming**, como dice `RADIO-INTELIGENTE.md` §5: se graba mientras CONSULTA está apretado y se sube
  al soltar; si no hay red, queda en PSRAM y se reintenta (tono de «en cola»).
- **WiFi solo 2,4 GHz** (ESP32-S3) [I, hoja de datos de Espressif, no releída hoy]: el hotspot del celular se fija en
  2,4 GHz antes de la demo. Lección de Bicho: la red del Platanus era solo de 5 GHz (`RADIO-INTELIGENTE.md` §3).
- **Acuse local < 1 s**: el tono de «recibido» lo genera el módulo, no el servidor (consejo §c).

---

## 2. Tablas comparativas por dispositivo

Puntaje 1-5 (5 = mejor). «Factible en 5 días» = llega a Santiago antes del 15-dic y un integrante lo arma y programa en
≤ 2 días con ejemplos públicos.

### 2.1 Walkie (módulo entre la radio y su micrófono de solapa, con cámara)

| Opción | Costo por unidad | Factible en 5 días | Audio (85 dB) | Cámara | Riesgo principal | Veredicto |
|---|---|---|---|---|---|---|
| **A. XIAO ESP32-S3 Sense + MAX98357A + PN532 + 2 botones + relé** | ≈ CLP 68 mil (§5.1) | 4 · placa en stock en 1 tienda, resto en stock | 3 · un micrófono PDM a 10-20 cm de la boca; sin AEC por hardware [I] | **Sí**, OV3660 incluida [V MCI/MechatronicStore] | Stock de la XIAO; pines justos (§4.1) | **Recomendada** |
| B. ESP32-S3-BOX-3 + botones + PN532 | USD 50-60 la placa [V snippet, RADIO-INTELIGENTE §6.1] + accesorios | 1 · sin vendedor en Chile; importado no llega | 5 · 2 micrófonos, códec, ESP-SR | **No** | Abastecimiento; 61 × 66 × 16,6 mm, voluminosa | Descartada para el hack (sí para v1, con la carcasa `woky/` Hack v0 ya diseñada) |
| C. ESP32-S3 SuperMini (Afel CLP 9.990 [V]) + INMP441 (CLP 5.890 [V]) + resto | ≈ CLP 55 mil | 4 | 3-4 · INMP441 en el cuello | **No** (sin conector de cámara) | Pierde la cámara que pidió Rodrigo; 2 MB de PSRAM [V Afel] | Plan B si no hay XIAO Sense |
| D. ESP32-CAM + micrófono I2S | ≈ CLP 45 mil | 2 · sin USB nativo, pines compartidos con la microSD y el flash [V MechatronicStore] | 2 | Sí, OV2640 | Pocos pines libres; 5 V; reinicios por caída de tensión con WiFi [I] | No para el walkie |
| E. Celular (app web o WhatsApp) | CLP 0 | 5 | 4 | Sí, la mejor | No es «la radio que ya usa la obra»; el relato del producto se debilita | **Plan B de la demo** (consejo §c) |

### 2.2 Cámara (foto o ráfaga de avance o incidencia)

| Opción | Costo | Factible | Imagen | Riesgo | Veredicto |
|---|---|---|---|---|---|
| **XIAO Sense sola + botón + power bank** | ≈ CLP 37 mil | 4 | OV3660 3 MP, 2048 × 1536 [V MCI] | Stock | **Recomendada**: mismo firmware que el walkie, perfil «cámara» |
| XIAO Sense + OV5640 con autofoco | + CLP 24.990 [V snippet, MechatronicStore] | 4 | 5 MP, autofoco [V snippet] | Más consumo y calor (trae disipadores [V snippet]) | Mejora opcional si hay presupuesto |
| ESP32-CAM (+ base MB) | CLP 14.000 + 2.500 (Afel) [V] · 15.990 con base (MCI) [V] | 3 | OV2640 2 MP, foco fijo [V Afel] | Programación por base MB; otro firmware | **Plan B de la cámara** |
| Celular | 0 | 5 | La mejor | WhatsApp borra el EXIF (research 09) | Plan B de la demo |

**«Clip» honesto:** el ESP32-S3 no graba video comprimido; un «clip» es una **ráfaga de JPEG** (p. ej. 8-10 cuadros en
2-3 s a 800 × 600) que el servidor puede armar como GIF o MP4 [I]. Para avance basta una foto buena.

### 2.3 Lentes (lentes de seguridad con cámara y micrófono)

| Opción | Costo | Factible | Riesgo | Veredicto |
|---|---|---|---|---|
| **XIAO Sense en clip sobre la patilla + cable USB-C a power bank en el bolsillo** | ≈ CLP 42 mil (o ≈ 20 mil si se reutiliza la XIAO de repuesto) | 4 | Cable que cuelga; ver §7 | **Recomendada para el hack**: sin batería junto a la cabeza |
| Igual, con LiPo en el clip (estilo OpenGlass) | + LiPo pequeña | 2 · la LiPo de 250 mAh (EEMB LP502030) no se encontró en Chile; la más chica en stock es 600 mAh, 43 × 25 × 8 mm, 16 g [V MechatronicStore] | Batería junto a la cara, calor | Solo si aparece una LiPo ≤ 400 mAh con protección |
| Lentes comerciales con cámara | [I] CLP 150 mil+ | — | Cerrados, sin SDK | No |
| Celular en el bolsillo del chaleco | 0 | 5 | — | Plan B |

**OpenGlass (BasedHardware):** licencia **MIT** [V, README del repo]; BOM = XIAO ESP32 S3 Sense + batería EEMB LP502030
3,7 V 250 mAh + carcasa impresa [V, README]. El repo dice que **se movió al proyecto Omi y ya no tiene soporte** [V]; su
sucesor omiGlass también es MIT y declara que batería y estabilidad «no están validadas» [V, docs.omi.me]. Se puede tomar
la idea y la carcasa con atribución MIT; el firmware no se reutiliza (otra app, otro backend). La estética y la marca de
Alertín son propias.

**Estado honesto** (consejo §e): cámara = «conectable», lentes = «próximamente». Si la cámara del walkie funciona, la
cámara sola y los lentes se muestran como **la misma placa con otro perfil**, sin prometer producto.

---

## 3. Recomendación por dispositivo

### 3.1 Walkie con cámara

**Qué hace en la demo:** acercar la tarjeta (tono + LED: «Hola, capataz») → apretar **CONSULTA**, hablar, soltar → acuse
local → Alertín responde por el parlante del módulo; lo largo o sensible va al WhatsApp. Apretar **CAPTURA** saca una
foto; si dentro de 30 s se aprieta CONSULTA, la voz se adjunta a esa foto («esto es el piso 8, eje B, moldaje listo»).

**Dos variantes de salida de voz:**

| | Variante A (recomendada para el 18-dic) | Variante B (si sobra tiempo) |
|---|---|---|
| Respuesta | Parlante de 40 mm del propio módulo | El parlante de solapa que la persona ya usa |
| Relé | No hace falta | 1 relé conmuta **solo el vivo del parlante de solapa**: reposo (NC) = radio → solapa; activado = módulo → solapa |
| Riesgo | Ninguno sobre la radio | El MAX98357A tiene salida en puente (BTL): **ninguna de sus salidas puede ir a masa**; el parlante de solapa comparte masa con la radio → hace falta transformador de audio 1:1 de aislación [I] o un amplificador de salida simple |
| Para el jurado | Se oye fuerte en la sala | Más «producto»: la respuesta sale por la solapa |

En ambas, **micrófono y PTT de la solapa van cableados directo a la radio** y el módulo no tiene ninguna conexión hacia
la entrada de micrófono ni al PTT de la radio. La regla del consejo («0 transmisiones al apretar CONSULTA») queda
garantizada por el cableado, no por el firmware.

**Cámara del walkie:**

| Sensor | Resolución | Útil para avance a 1-5 m | Comentario |
|---|---|---|---|
| **OV3660** (la que trae hoy la XIAO Sense) | 2048 × 1536 [V MCI/MechatronicStore] | **Sí**: a 3 m, con un campo de ≈ 65-70° [I], cubre ≈ 4 m de muro o losa; alcanza para ver moldaje, fierro, tabique sí/no | **Recomendada**, viene incluida |
| OV2640 | 1600 × 1200 [V Afel] | Justa a 5 m | Algunos lotes de XIAO aún la traen [V MechatronicStore: «OV3660 u OV2640 según el lote»] |
| OV5640 con autofoco | 2592 × 1944 [V snippet] | La mejor para leer detalles (etiquetas, rótulos) | + CLP 24.990, más consumo y calor; opcional |
| Gran angular 120-160° con cable FPC largo | — | Ve más, pero deforma y baja el detalle por metro | **Solo AliExpress [I]: no llega a tiempo.** No se diseña la carcasa para ella |

**Decisión de cámara:** OV3660 de fábrica, **mirando al frente desde la cara del módulo**, que va al pecho o en la
correa del hombro (como una cámara corporal). La XIAO va montada con la placa Sense hacia el frente, así no hace falta
alargar el cable FPC. Ventana de la carcasa con el lente a ras y una visera corta contra el sol.

**Cómo se dispara: botón CAPTURA separado**, no pulsación larga de CONSULTA. Razón: la pulsación larga choca con hablar
(una pregunta larga dispararía una foto) y con guantes no se siente la diferencia entre 0,5 y 1,5 s. CONSULTA y CAPTURA
son dos botones de 22 mm de **distinto color y distinta altura** (CONSULTA verde arriba, CAPTURA amarillo en la cara,
debajo del lente), con un anillo impreso de 3 mm alrededor de cada uno para no apretarlos sin querer. LED blanco breve =
«foto tomada» (también avisa a quien está enfrente que hubo una foto).

### 3.2 Cámara

XIAO Sense sola en una caja de ≈ 50 × 35 × 25 mm con tuerca 1/4"-20 cautiva (va a un trípode o a la pinza de la maqueta,
como `cam/` de Alertín Cam), un botón de 22 mm (o pulsador de 12 mm) y power bank por USB-C. Modos: foto al botón y
**foto cada N minutos** (time-lapse de la maqueta durante el hack). Para la grúa de la maqueta ya existe la carcasa de la
C920 en `cam/`; esta cámara es la versión inalámbrica y barata.

### 3.3 Flujo foto → servidor → modelo

```
 CAPTURA ─► JPEG 2048×1536 calidad 12 (≈ 200-400 KB [I]) en PSRAM ─► WebSocket {foto, device, turno, hora}
   └─ si en 30 s llega CONSULTA: audio adjunto a la misma foto
 servidor ─► STT del audio ─► Alertín extrae ubicación y partida («piso 8», «eje B», «moldaje»)
          ─► busca en el IFC: IfcBuildingStorey «Piso 8» + ejes de IfcGrid + elementos de la partida (GUID)
          ─► arma una PROPUESTA de avance: tema BCF con la foto como snapshot, GUID de los elementos y el texto
          ─► Aprobaciones y bitácora (portal §d.4): el jefe de terreno dice «sí» o corrige
 respuesta por voz: «Foto del piso 8, eje B, como moldaje. Queda para aprobar.»
```

- **Alertín propone, una persona decide**: la foto nunca marca avance sola.
- Sin audio, la foto entra como «sin ubicar» y Alertín pregunta por WhatsApp dónde fue.
- **Personas en la foto:** se difuminan rostros en el servidor antes de guardar (como Alertín Cam en el catálogo); la
  foto es del avance, no de las personas, y nunca se usa para evaluar o sancionar (research 10).

### 3.4 Lentes

Clip impreso que abraza la patilla de unos lentes de seguridad claros (los de ferretería, con patilla recta), XIAO Sense
con el lente mirando al frente junto a la bisagra, cable USB-C delgado por detrás de la oreja hasta un power bank en el
bolsillo del chaleco. Botón chico en el clip: foto; doble toque: nota de voz de 10 s. Peso en la patilla ≤ 15 g sin cable
[I, objetivo]. El micrófono PDM queda a ≈ 8 cm de la boca: mejor que el del walkie al pecho [I].

---

## 4. Diagramas de conexión

### 4.1 Pines de la XIAO ESP32-S3 Sense

La cámara (DVP), el micrófono PDM (GPIO 41/42) y la microSD (GPIO 21 + D8-D10) son internos de la placa Sense [I, wiki
de Seeed, no releída hoy: **verificar el mapa con la placa en mano**]. **No usamos la microSD** (la cola va en PSRAM), así
quedan libres los 11 pines del borde.

| Pin XIAO | GPIO | Walkie | Cámara | Lentes |
|---|---|---|---|---|
| D0 | 1 | CONSULTA (a GND, pull-up interno) | — | — |
| D1 | 2 | CAPTURA (a GND, pull-up interno) | Botón FOTO | Botón FOTO |
| D2 | 3 | LED WS2812 de estado (dato) ¹ | LED | — |
| D3 | 4 | IRQ del PN532 (opcional) | — | — |
| D4 | 5 | SDA del PN532 | — | — |
| D5 | 6 | SCL del PN532 | — | — |
| D6 | 43 | I2S BCLK → MAX98357A ² | — | — |
| D7 | 44 | I2S LRC (WS) → MAX98357A ² | — | — |
| D8 | 7 | I2S DIN → MAX98357A | — | — |
| D9 | 8 | libre | — | — |
| D10 | 9 | Relé (variante B) vía transistor del módulo | — | — |
| 5V | — | VIN del MAX98357A, VCC del relé (solo con alimentación USB) | — | — |
| 3V3 | — | VCC del PN532 | — | — |

¹ GPIO 3 es pin de arranque (strapping) [I]: se usa como salida de LED, que no molesta al arrancar. ² GPIO 43/44 son la
UART0; con «USB CDC On Boot» activado el log va por USB y quedan libres [I].

### 4.2 Walkie (variante A, recomendada)

```
                  ┌───────────────────────── MÓDULO ALERTÍN (al pecho o en la correa) ─────────────────────────┐
 power bank ─USB-C┤ XIAO ESP32-S3 Sense (cámara al frente, micrófono PDM)                                      │
                  │   D4/D5 ── I2C ── PN532 (switch en I2C: SEL0=1, SEL1=0 ³) · VCC 3V3 · GND                    │
                  │   D6/D7/D8 ─ I2S ─ MAX98357A · VIN 5V · GND · GAIN libre (9 dB) ── parlante 8 Ω 2-3 W (40 mm)  │
                  │   D0 ── CONSULTA 22 mm verde ── GND        D1 ── CAPTURA 22 mm amarillo ── GND                │
                  │   D2 ── LED WS2812 ── 5V/GND                                                               │
                  │                                                                                           │
 RADIO ── K1 macho│══════ cable de paso directo (todas las líneas de la solapa, sin cortes, sin derivaciones) ═════│── micrófono de solapa
 (Kenwood 2 pines)│        el módulo NO se conecta a ninguna de estas líneas                                   │
                  └───────────────────────────────────────────────────────────────────────────────────────────┘
```
³ Posición de los interruptores I2C del PN532 rojo «V3» [I]: confirmar en la serigrafía de la placa comprada.

**Cómo armar el paso directo sin conectores raros:** se corta el cable de un micrófono de solapa Kenwood y se empalman
sus hilos, uno a uno, dentro de la caja (soldadura + termorretráctil); la caja solo sirve de pasacables con alivio de
tensión. Así no hace falta conseguir jacks hembra de 2,5 mm.

### 4.3 Walkie (variante B, respuesta por la solapa)

```
 RADIO SPK+ ───────── NC ┐
                         ├── COM ── SPK+ del micrófono de solapa
 transformador 1:1 sec ─ NO ┘        (relé de señal, 1 contacto conmutado)
 MAX98357A OUT+ / OUT− ── primario del transformador   (salida BTL: nunca a GND)
 SPK− radio = SPK− solapa = masa común, cableada directo
 Relé: bobina 5 V del módulo con transistor/optoacoplador, IN ← D10.  Sin energía = NC = radio normal.
 Micrófono y PTT de la solapa: directo a la radio, como en la variante A.
```
Patillaje Kenwood K1 (típico, **medir antes**): 3,5 mm y 2,5 mm con parlante, micrófono y PTT repartidos según la
radio [I]. **Ningún pin se suelda sin medirlo con multímetro** en la radio que se va a usar (pregunta 2 a Martín).

### 4.4 Cámara

```
 power bank ─USB-C─ XIAO Sense (cámara al frente)   D1 ── botón FOTO ── GND   D2 ── LED ── GND (con 330 Ω) o WS2812
 caja con tuerca 1/4"-20 cautiva abajo
```

### 4.5 Lentes

```
 power bank (bolsillo) ── cable USB-C delgado 1-1,5 m con amarra a la patilla ── XIAO Sense en el clip
 D1 ── pulsador 6 × 6 mm ── GND (en el borde superior del clip, se siente con el dedo)
```

### 4.6 Advertencias

- **LiPo:** solo celdas **con circuito de protección**, nunca sin protección (la 18650 «sin circuito de protección» de
  MechatronicStore [V] no sirve). No cargar sin supervisión, no cargar a > 45 °C, no dejar al sol dentro de la carcasa,
  no perforar ni aplastar en el clip; polaridad del conector JST verificada antes de soldar a los pads BAT (los JST
  chinos vienen con polaridad invertida a veces) [I]. Con power bank USB-C se evita todo esto en el hack.
- **Power bank:** algunos se apagan solos si el consumo es bajo [I]; elegir uno con modo de baja corriente o probarlo
  30 min con la XIAO encendida antes del hack.
- **Paso directo:** con el módulo apagado, desconectado o sin batería, la radio y su solapa tienen que funcionar igual:
  ensayo 5 de 5 antes del 18-dic (consejo §e).
- **El módulo no transmite nunca:** no hay conexión física del módulo a la entrada de micrófono ni al PTT de la radio.
  La respuesta solo sale por el parlante local (o por la solapa, variante B). Ensayo: una segunda radio escucha el canal
  mientras se aprieta CONSULTA 20 veces → 0 transmisiones.
- **Subtel/FRS:** las radios de uso libre en Chile son FRS de 0,5 W con antena fija; PMR446 no es legal y las Baofeng de
  5 W con antena desmontable no cumplen (ficha de radio, `RADIO-INTELIGENTE.md` §1-2) [I, no es asesoría legal]. El módulo
  no modifica la radio ni su potencia. Para la demo, radios FRS con QR del importador.
- **Datos personales:** sin grabar el canal; audio borrado al transcribir; fotos con rostros difuminados; nada se usa
  como asistencia ni para evaluar personas (research 10).
- **Cámara a la vista:** LED blanco al tomar la foto; en la demo se avisa que hay cámara.

---

## 5. Lista de materiales por dispositivo (CLP, IVA incluido, 12-dic-2026)

Tiendas: **MechatronicStore** (Curicó, despacho a todo Chile, gratis sobre CLP 19.990, Chilexpress/Bluexpress) ·
**MCI Electronics** (Luis Thayer Ojeda 0115 of. 1104, Providencia, retiro 8:30-17:30, despacho RM CLP 4.600, 1-2 días
hábiles) · **Afel** (afel.cl) · **Mercado Libre** (filtrar «Llega mañana» y vendedor en Chile; **nunca** «Envío desde
China/USA»). **AliExpress: no llega a tiempo, no comprar.** «Electrocl» no apareció en las búsquedas: no se cotizó.

### 5.1 Walkie con cámara (por unidad, variante A)

| Pieza | Cant. | Precio | Dónde | Fuente |
|---|---|---|---|---|
| Seeed XIAO ESP32-S3 Sense (OV3660, micrófono, antena) | 1 | 22.990 | MechatronicStore | [V, 12-dic] · MCI 19.990 **agotado** [V] |
| Módulo NFC PN532 | 1 | 4.490 | MechatronicStore | [V, 12-dic] · Afel 7.000 sin stock [V] |
| Tarjetas RFID/NFC 13,56 MHz | 3 | 1.470 (490 c/u) | MechatronicStore | [V] · Afel pack 5 = 3.000 [V] |
| Botón pulsador 22 mm verde (CONSULTA) | 1 | 2.290 | MCI | [V] · MechatronicStore 1.790 [V] |
| Botón pulsador 22 mm amarillo (CAPTURA) | 1 | 2.290 | MCI | [V] |
| Amplificador I2S MAX98357A | 1 | ≈ 5.000 | Mercado Libre, «llega mañana» | [I] · no está en MCI, Afel ni MechatronicStore [V] |
| Parlante 8 Ω 2 W | 1 | 2.890 | MCI | [V] · Afel 3 W 3.000 [V] |
| LED WS2812 (o LED blanco + 330 Ω) | 1 | ≈ 500 | MechatronicStore / Afel | [I] |
| Micrófono de solapa Kenwood 2 pines (se corta para el paso directo) | 1 | ≈ 10.000 | Mercado Libre | [I] · no verificado |
| Power bank USB-C 5.000 mAh delgado | 1 | ≈ 12.000 | retail o Mercado Libre | [I] |
| Cable USB-C corto | 1 | 2.190 | MechatronicStore | [V] |
| Cables, termorretráctil, perfboard, tornillos M2.5 | — | ≈ 3.000 | cualquiera | [I] |
| Carcasa PETG impresa | — | 0 | universidad (Martín) | — |
| **Subtotal variante A** | | **≈ 69.100** | | 54 % [V] |
| + Variante B: relé 5 V 1 canal | 1 | 1.690 | MechatronicStore | [V] · Afel 1.300 [V] |
| + Variante B: transformador de audio 1:1 | 1 | ≈ 3.000 | Mercado Libre | [I] |
| Alternativa al MAX98357A: PAM8403 (audio PWM desde la XIAO + filtro RC) | 1 | 1.000 | Afel | [V] |

### 5.2 Cámara (por unidad)

| Pieza | Cant. | Precio | Dónde | Fuente |
|---|---|---|---|---|
| XIAO ESP32-S3 Sense | 1 | 22.990 | MechatronicStore | [V] |
| Botón 22 mm | 1 | 2.290 | MCI | [V] |
| Power bank (compartido con los lentes) | — | 0 | — | — |
| Tuerca 1/4"-20 + tornillería | — | ≈ 1.000 | ferretería | [I] |
| **Subtotal** | | **≈ 26.300** | | |
| Opcional: cámara OV5640 con autofoco | 1 | 24.990 | MechatronicStore | [V snippet] |
| Plan B: ESP32-CAM + base MB | 1 | 16.500 (Afel 14.000 + 2.500) · MCI 15.990 combo | Afel / MCI | [V] |

### 5.3 Lentes (por unidad)

| Pieza | Cant. | Precio | Dónde | Fuente |
|---|---|---|---|---|
| XIAO ESP32-S3 Sense (puede ser la misma de la cámara) | 1 | 22.990 o 0 | MechatronicStore | [V] |
| Lentes de seguridad claros, patilla recta | 1 | ≈ 3.000 | Sodimac, Easy o ferretería | [I] |
| Cable USB-C delgado 1,5 m | 1 | ≈ 4.000 | retail | [I] |
| Power bank 5.000 mAh | 1 | ≈ 12.000 | retail | [I] |
| Pulsador 6 × 6 mm | 1 | 290 | MechatronicStore | [V] |
| **Subtotal** (con XIAO propia) | | **≈ 42.300** | | |
| Variante LiPo: LiPo 852540 600 mAh con protección (43 × 25 × 8 mm, 16 g) | 1 | 12.990 | MechatronicStore | [V] |

**Si no hay 4 XIAO Sense** (MechatronicStore sin stock suficiente y MCI agotado): (1) preguntar a MCI cuándo repone;
(2) walkies con **ESP32-S3 SuperMini** (Afel 9.990 [V]) + **INMP441** (MechatronicStore 5.890 [V]) sin cámara; (3) la
cámara con **ESP32-CAM** (§5.2). La beststore.cl publica la XIAO a 52.900 con envío desde el exterior [V snippet]: no.

---

## 6. Totales

| Bloque | Cálculo | CLP |
|---|---|---|
| 2 walkies con cámara (variante A) | 2 × 69.100 | 138.200 |
| Variante B en uno de los dos (relé + transformador) | 1.690 + 3.000 | 4.690 |
| 1 XIAO Sense que sirve de **cámara o lentes** (se cambia de carcasa) | 22.990 + botón 2.290 + lentes 3.000 + cable 4.000 + pulsador 290 + tuerca 1.000 | 33.570 |
| Power bank para cámara/lentes | | 12.000 |
| Repuestos: 1 XIAO Sense + 1 PN532 + 1 MAX98357A | 22.990 + 4.490 + 5.000 | 32.480 |
| Despacho (MCI RM; MechatronicStore gratis sobre 19.990) | | 4.600 |
| **Total kit recomendado** | | **≈ 225.500** |
| Mínimo camino crítico (2 walkies + 1 XIAO de repuesto + despacho) | 138.200 + 22.990 + 4.600 | **≈ 165.800** |
| Opcional: OV5640 con autofoco | | + 24.990 |

**El plan B del consejo (segundo juego walkie + módulo emparejado) ya está dentro**: son los 2 walkies. Las radios FRS y
el chip de WhatsApp están en `PLAN.md` y no se suman acá. El 54 % del monto lleva [V]; el resto es [I] (MAX98357A,
solapa Kenwood, power banks, lentes) y se cierra al comprar.

---

## 7. Prompts para Blueprint

Cada prompt fija la placa, las piezas exactas, la envolvente y las restricciones. Pegar uno por dispositivo.

### 7.1 Walkie con cámara · English

```
Design a belt/chest-worn add-on module called "Alertín" for a licence-free FRS walkie-talkie used on construction sites.
It sits inline between the radio and its existing Kenwood 2-pin speaker-microphone. It must NEVER transmit on the radio:
the speaker-mic's mic, PTT and speaker lines pass straight through the enclosure as a soldered pass-through cable, and
the electronics have no electrical connection to them (variant A). Optional variant B: one signal relay switches only the
speaker-mic speaker hot line (NC = radio, NO = module audio through a 1:1 audio isolation transformer), so if the module
loses power the radio works exactly as before.
Fixed parts (do not substitute):
- Brain: Seeed Studio XIAO ESP32-S3 Sense (21 x 17.8 mm + Sense camera board), OV3660 camera facing FORWARD through a
  front window, onboard PDM microphone used for questions. No microSD.
- Audio out: MAX98357A I2S amplifier (BCLK D6/GPIO43, LRC D7/GPIO44, DIN D8/GPIO7, VIN 5V) + 40 mm 8-ohm 2-3 W speaker
  with grille. MAX98357A output is bridge-tied: never connect OUT- to ground.
- NFC: red PN532 V3 board (approx. 43 x 41 mm) in I2C mode (SDA D4/GPIO5, SCL D5/GPIO6, 3V3); its antenna directly
  behind a 1.5-2 mm plastic wall with an embossed NFC icon, at least 10 mm from speaker and metal.
- Two 22 mm momentary push buttons: CONSULT (green, top face, D0/GPIO1 to GND) and CAPTURE (yellow, front face below the
  camera, D1/GPIO2 to GND), different heights, each with a 3 mm raised guard ring so they can be pressed with work gloves
  but not by accident.
- One WS2812 status LED behind a frosted light pipe (D2/GPIO3), visible from the front.
- Power: external USB-C power bank in a pocket, USB-C cable with strain relief into the XIAO. No internal battery.
Envelope: max 110 x 70 x 40 mm, rounded corners, weight under 150 g without power bank. Belt clip on the back plus a
shoulder-strap loop. Cable glands for the radio cable and the speaker-mic cable on the bottom edge with zip-tie strain
relief.
Constraints: printable on an FDM printer (220 x 220 mm bed) in PETG or ASA without supports on visible faces, 2.2 mm
walls, M2.5 heat-set inserts, silicone cord gasket for basic splash and dust resistance (IP54 target, not certified),
camera lens flush with a short sun visor, no metal near the NFC area, USB-C port reachable for flashing.
Deliver: parts list, wiring diagram with the pin map above, step-by-step assembly guide, and a 3D render including an
exploded view.
```

### 7.1 Walkie con cámara · Español

```
Diseña un módulo de cinturón o pecho llamado «Alertín» para un walkie-talkie FRS de uso libre en obras de construcción.
Va entre la radio y su micrófono de solapa Kenwood de 2 pines. NUNCA debe transmitir por la radio: micrófono, PTT y
parlante de la solapa pasan directo por la caja como un cable empalmado y la electrónica no tiene conexión con esas
líneas (variante A). Variante B opcional: un relé de señal conmuta solo el vivo del parlante de solapa (NC = radio,
NO = audio del módulo a través de un transformador de aislación 1:1); si el módulo se queda sin energía, la radio
funciona igual que antes.
Piezas fijas (no sustituir):
- Cerebro: Seeed Studio XIAO ESP32-S3 Sense (21 × 17,8 mm + placa Sense), cámara OV3660 mirando AL FRENTE por una
  ventana frontal, micrófono PDM de la placa para las preguntas. Sin microSD.
- Audio: amplificador I2S MAX98357A (BCLK D6/GPIO43, LRC D7/GPIO44, DIN D8/GPIO7, VIN 5 V) + parlante de 40 mm 8 Ω 2-3 W
  con rejilla. La salida del MAX98357A es en puente: nunca conectar OUT− a masa.
- NFC: placa roja PN532 V3 (≈ 43 × 41 mm) en modo I2C (SDA D4/GPIO5, SCL D5/GPIO6, 3V3), antena justo detrás de una
  pared de 1,5-2 mm con el ícono NFC en relieve, a 10 mm o más del parlante y de cualquier metal.
- Dos pulsadores de 22 mm: CONSULTA (verde, cara superior, D0/GPIO1 a GND) y CAPTURA (amarillo, cara frontal bajo la
  cámara, D1/GPIO2 a GND), de distinta altura, cada uno con un anillo de protección de 3 mm para apretarlos con guantes
  de trabajo sin activarlos por accidente.
- Un LED WS2812 de estado detrás de una guía de luz esmerilada (D2/GPIO3), visible de frente.
- Energía: power bank USB-C externo en el bolsillo, cable USB-C con alivio de tensión a la XIAO. Sin batería interna.
Envolvente: máximo 110 × 70 × 40 mm, esquinas redondeadas, menos de 150 g sin power bank. Clip de cinturón atrás y
pasador para la correa del hombro. Prensaestopas para el cable de la radio y el de la solapa en el borde inferior, con
alivio de tensión por amarra plástica.
Restricciones: imprimible en FDM (cama 220 × 220 mm) en PETG o ASA sin soportes en caras vistas, paredes de 2,2 mm,
insertos térmicos M2.5, junta de cordón de silicona para resistencia básica a polvo y salpicaduras (meta IP54, sin
certificar), lente a ras con visera corta, nada metálico cerca del NFC, puerto USB-C accesible para programar.
Entrega: lista de partes, diagrama de cableado con el mapa de pines anterior, guía de armado paso a paso y render 3D con
vista explotada.
```

### 7.2 Cámara · English

```
Design a small wireless progress camera for construction sites called "Alertín Cam".
Fixed parts: Seeed Studio XIAO ESP32-S3 Sense with its OV3660 camera facing forward through a front window (optional
OV5640 autofocus module, plan the window for both); one 22 mm momentary push button (PHOTO, D1/GPIO2 to GND) on top with
a 3 mm guard ring for gloved use; one status LED (D2/GPIO3); power from an external USB-C power bank through a USB-C
cable with strain relief. No internal battery.
Envelope: max 55 x 40 x 30 mm body. Captive 1/4"-20 nut on the bottom for a tripod or clamp, plus a lanyard hole.
Short sun visor over the lens; nothing in front of the lens inside a 75-degree cone.
Constraints: FDM-printable in PETG or ASA without supports on visible faces, 2 mm walls, snap or M2.5 screws, basic
splash and dust resistance (IP54 target, not certified), USB-C reachable for flashing.
Deliver: parts list, wiring diagram, assembly guide and 3D render with exploded view.
```

### 7.2 Cámara · Español

```
Diseña una cámara inalámbrica pequeña de avance de obra llamada «Alertín Cam».
Piezas fijas: Seeed Studio XIAO ESP32-S3 Sense con su cámara OV3660 mirando al frente por una ventana frontal (opcional el
módulo OV5640 con autofoco: la ventana debe servir para ambos); un pulsador de 22 mm (FOTO, D1/GPIO2 a GND) arriba con
anillo de protección de 3 mm para usarlo con guantes; un LED de estado (D2/GPIO3); energía desde un power bank USB-C
externo por cable USB-C con alivio de tensión. Sin batería interna.
Envolvente: cuerpo de máximo 55 × 40 × 30 mm. Tuerca 1/4"-20 cautiva abajo para trípode o pinza, más un agujero para
cordón. Visera corta sobre el lente; nada delante del lente dentro de un cono de 75°.
Restricciones: imprimible en FDM en PETG o ASA sin soportes en caras vistas, paredes de 2 mm, encaje o tornillos M2.5,
resistencia básica a polvo y salpicaduras (meta IP54, sin certificar), USB-C accesible para programar.
Entrega: lista de partes, diagrama de cableado, guía de armado y render 3D con vista explotada.
```

### 7.3 Lentes · English

```
Design a clip-on camera module for standard clear safety glasses with straight temples, called "Alertín Glass"
(inspired by the MIT-licensed OpenGlass idea, own design).
Fixed parts: Seeed Studio XIAO ESP32-S3 Sense, OV3660 camera facing forward next to the hinge, onboard PDM microphone with
a 1.5 mm sound port; one 6 x 6 mm tactile button on the top edge (D1/GPIO2 to GND); power from a power bank in a vest
pocket through a thin 1.5 m USB-C cable routed behind the ear with two cable clips on the temple. No battery on the
glasses for this version; optional variant: a protected 3.7 V LiPo of max 400 mAh in a separate pod on the rear of the
temple, never touching the skin.
Envelope: clip body max 34 x 26 x 15 mm, total mass on the temple under 15 g (excluding cable), clamps temples 2.5-5 mm
thick without tools, does not block side vision or the lens of the glasses.
Constraints: FDM-printable in PETG without supports on visible faces, 1.6 mm walls, rounded edges, no sharp parts near
the face, works with work gloves (button raised 1 mm with a tactile ridge), small privacy LED visible from the front.
Deliver: parts list, wiring diagram, assembly guide and 3D render on a pair of safety glasses.
```

### 7.3 Lentes · Español

```
Diseña un módulo de cámara con clip para lentes de seguridad claros comunes de patilla recta, llamado «Alertín Glass»
(inspirado en la idea de OpenGlass, licencia MIT; diseño propio).
Piezas fijas: Seeed Studio XIAO ESP32-S3 Sense, cámara OV3660 mirando al frente junto a la bisagra, micrófono PDM de la
placa con un orificio de sonido de 1,5 mm; un pulsador de 6 × 6 mm en el borde superior (D1/GPIO2 a GND); energía desde un
power bank en el bolsillo del chaleco por un cable USB-C delgado de 1,5 m que pasa detrás de la oreja con dos sujetadores
en la patilla. Sin batería en los lentes en esta versión; variante opcional: LiPo de 3,7 V con protección de máximo
400 mAh en una cápsula aparte al final de la patilla, sin tocar la piel.
Envolvente: cuerpo del clip de máximo 34 × 26 × 15 mm, masa total en la patilla menor a 15 g (sin cable), se fija a
patillas de 2,5-5 mm de espesor sin herramientas y no tapa la visión lateral ni el lente.
Restricciones: imprimible en FDM en PETG sin soportes en caras vistas, paredes de 1,6 mm, cantos redondeados, nada filoso
cerca de la cara, usable con guantes (botón 1 mm sobresaliente con un relieve para el tacto), LED de privacidad pequeño
visible de frente.
Entrega: lista de partes, diagrama de cableado, guía de armado y render 3D sobre unos lentes de seguridad.
```

---

## 8. Compras de mañana y preguntas a Martín

### 8.1 Lista consolidada (descompuesta; todo es gasto de Rodrigo)

| # | Tienda | Qué | Cant. | CLP | Antes de pagar |
|---|---|---|---|---|---|
| 1 | **MechatronicStore** (web, despacho) | XIAO ESP32-S3 Sense | 4 | 91.960 | **Confirmar por WhatsApp (+56 9 7616 7930) que hay 4 y que despachan el lunes 14** |
| 2 | MechatronicStore | Módulo NFC PN532 | 3 | 13.470 | Confirmar stock |
| 3 | MechatronicStore | Tarjeta RFID 13,56 MHz | 6 | 2.940 | |
| 4 | MechatronicStore | Cable USB-C | 3 | 6.570 | |
| 5 | MechatronicStore | Relé 5 V 1 canal | 1 | 1.690 | |
| 6 | MechatronicStore | Pulsador 6 × 6 mm | 2 | 580 | |
| 7 | **MCI** (retiro en Providencia o despacho RM) | Botón 22 mm verde | 2 | 4.580 | |
| 8 | MCI | Botón 22 mm amarillo | 3 | 6.870 | 2 walkies + cámara |
| 9 | MCI | Mini parlante 8 Ω 2 W | 2 | 5.780 | |
| 10 | **Mercado Libre** («Llega mañana») | MAX98357A | 3 | ≈ 15.000 | Vendedor en Chile, no «Envío desde» |
| 11 | Mercado Libre | Micrófono de solapa Kenwood 2 pines | 2 | ≈ 20.000 | **Esperar respuesta de Martín (pregunta 1)** |
| 12 | Mercado Libre | Transformador de audio 1:1 | 1 | ≈ 3.000 | Solo si va la variante B |
| 13 | Retail | Power bank USB-C 5.000 mAh | 3 | ≈ 36.000 | Probar 30 min sin que se apague |
| 14 | Ferretería | Lentes de seguridad claros + tuerca 1/4" | 1 + 1 | ≈ 4.000 | |
| 15 | Cualquiera | Cable USB-C delgado 1,5 m, termorretráctil, perfboard, M2.5, LED | — | ≈ 7.000 | |
| | | **Total** | | **≈ 219.000 + despacho** | |

Plan B ya listo sin comprar: celular con WhatsApp (consejo §c). Si falla el stock de XIAO: §5.3.

### 8.2 Preguntas para Martín

1. ¿Qué radio exacta usamos? Las Motorola Talkabout FRS usan un solo jack de 2,5 mm [I], no Kenwood de 2 pines; el
   conector define el micrófono de solapa que se compra (fila 11).
2. ¿Puede medir con multímetro el patillaje de la radio y de la solapa (parlante, micrófono, PTT, masa) antes de soldar?
3. ¿Variante A (parlante en el módulo) para el 18-dic y B solo si sobra tiempo? ¿O ya tiene códec y transformador?
4. Su diseño traía «códec»: ¿pensaba captar con el micrófono de la solapa? Si sí, hace falta preamplificador y ADC; con
   la XIAO se capta con su micrófono PDM. Decidir con la prueba de 85 dB.
5. Botón de 22 mm: ¿pulsador con bloque de contacto (≈ 40 mm de fondo [I]) o pulsador corto? Cambia la envolvente.
6. ¿Dónde va el módulo: pecho, correa del hombro o cinturón? Con cámara, al pecho o al hombro.
7. ¿Cuántas horas de impresora tiene en la universidad entre el 13 y el 15-dic, y en qué material (PETG/ASA)?
8. ¿Corre Blueprint con estos prompts y sube el resultado a `conocimiento/hardware/`?

---

## 9. Verificación adversarial

| Conclusión | Lo que la contradice | Resolución |
|---|---|---|
| XIAO Sense para los tres | `RADIO-INTELIGENTE.md` recomendó ESP32-S3-BOX-3 (mejor audio, carcasa `woky/` Hack v0 lista) | BOX-3 sin vendedor en Chile y sin cámara; la cámara en el walkie (12-dic) la descarta para el hack. Queda para v1 |
| Pregunta por el micrófono de la XIAO | El diseño de Martín traía códec (¿micrófono de solapa?) y la solapa está a 5 cm de la boca | El micrófono PDM al pecho está más lejos [I]; se decide con el ensayo de 85 dB. Alternativa: INMP441 en el cuello |
| PN532 y no RC522 | RC522 es más barato (CLP 1.890-3.990 [V]) | RC522 solo por SPI: obliga a 4-5 pines más; el PN532 va por I2C en 2 pines, y es lo que fijó el consejo |
| Power bank y no LiPo | OpenGlass usa LiPo de 250 mAh y queda más limpio | LiPo chica no está en Chile esta semana [V MCI agotada, MechatronicStore solo 600 mAh]; el riesgo de calor lo marcó Martín |
| MAX98357A | No está en ninguna de las 3 tiendas | Mercado Libre [I] o PAM8403 con PWM (Afel [V]) |
| Total ≈ 220 mil | Rodrigo puso 100-200 mil | El camino crítico cabe (≈ 166 mil); cámara y lentes son «conectable» y «próximamente» |

## 10. Lo no verificado

- Mapa interno de pines de la XIAO Sense (cámara, PDM, microSD) y corriente de carga de su cargador: wiki de Seeed no
  releída hoy [I].
- Campo de visión de la OV3660 de la XIAO (≈ 65-70° [I]).
- Precio y stock de MAX98357A, micrófono de solapa Kenwood, transformador de audio y power bank en Mercado Libre [I]:
  Mercado Libre bloqueó la lectura automática del listado.
- Stock real de 4 XIAO Sense en MechatronicStore (la API dice «en stock», sin cantidad) [V parcial].
- Patillaje Kenwood K1 y el conector de las radios FRS que se usen [I].
- Consumo real (meta: power bank de 5.000 mAh dura una jornada de hack con WiFi, cámara y parlante) [I, medir].

## Fuentes (leídas el 12-dic-2026)

1. MechatronicStore, XIAO ESP32-S3 Sense, CLP 22.990 — https://www.mechatronicstore.cl/seeed-studio-xiao-esp32-s3-sense/ [V]
2. MCI Electronics, XIAO ESP32-S3 Sense, CLP 19.990, agotado — https://mcielectronics.cl/shop/product/placa-de-desarrollo-seeed-studio-xiao-esp32-s3-sense/ [V]
3. MechatronicStore, catálogo vía API pública WooCommerce (PN532 4.490, RC522 1.890/3.690, relé 5 V 1.690, botón 22 mm 1.790, parlantes, INMP441 5.890, LiPo 852540 600 mAh 12.990, tarjetas 490, pulsador 6×6 290, cable USB-C 2.190) [V]
4. MCI Electronics, API pública WooCommerce (botones 22 mm 2.290, parlante 8 Ω 2 W 2.890, ESP32-CAM 14.990 y 15.990 con base, RC522 5.990, LiPo 1.000 mAh agotada) [V]
5. Afel, búsqueda pública Shopify (PN532 7.000 sin stock, RC522 3.990, ESP32-CAM 14.000, base MB 2.500, PAM8403 1.000, relé 1.300, parlante 3 W 3.000, ESP32-S3 SuperMini 9.990, NTAG213 pack 5 3.000) [V]
6. MechatronicStore blog, 7-dic-2026: «el amplificador MAX98357A no está hoy en el catálogo» — https://www.mechatronicstore.cl/blog/flac-ogg-circuitpython-esp32-s3-max98357a [V snippet]
7. MechatronicStore, cámara OV5640 para XIAO, CLP 24.990 — https://www.mechatronicstore.cl/camara-ov5640-xiao-esp32s3-sense-autofoco [V snippet]
8. OpenGlass README (MIT, BOM, movido a Omi) — https://github.com/BasedHardware/OpenGlass/blob/main/README.md [V snippet]
9. omiGlass, Omi Developers (MIT, «batería y estabilidad sin validar») — https://docs.omi.me/doc/hardware/omiGlass [V snippet]
10. beststore.cl, XIAO Sense 52.900 con despacho del exterior [V snippet]
11. Internos: `CONTEXTO-EQUIPO.md`, `DECISIONES-CONSEJO-2026-12-08.md` §c y §e, `RADIO-INTELIGENTE.md`, `CATALOGO-DISPOSITIVOS.md`, `research/09`.
