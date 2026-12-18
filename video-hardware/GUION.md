# Alertín · cómo está hecho el hardware · guion

Video para el equipo (Rodrigo, Vicente, Martín) · Hack CChC 2026 · 13-dic-2026 · 16:9 1920×1080 30 fps · 232 s.

**Voz:** «David - Clear, Warm and Patient» (biblioteca pública de ElevenLabs, `dQ0C8BEdKF2odmELvNee`, español latino neutro), modelo `eleven_multilingual_v2`, velocidad 1,08 + atempo 1,06. No es voz de ningún personaje. **Música:** ElevenLabs Music, generada para este video (`audio/musica.LICENCIA.txt`).

**Fuentes:** `conocimiento/hardware/TRES-DISPOSITIVOS.md` (rama hardware/tres-dispositivos-2026-12-12), `conocimiento/hardware/imprimir-hack/` (rama hardware/piezas-imprimibles-2026-12-12: .blend, STL, specs, PLAN-IMPRESION.md), `pitch/GUION-DEMO.md` (rama pitch/demo-hack-2026-12-12).

**Diferencias entre fuentes, resueltas así en el video:** las carcasas impresas ponen CAPTURA (16 mm) arriba y CONSULTA (22 mm) al frente con anillo LED; TRES-DISPOSITIVOS proponía CAPTURA de 22 mm al frente. Manda la carcasa real. Energía: se muestra power bank USB-C (recomendado) o LiPo interna (la que traen las carcasas). Lector: la carcasa tiene bolsillo universal (RC522 o PN532); se muestra el PN532 por I2C del BOM. La «bahía PCB de Martín (códec + relé)» de la carcasa no se muestra: en la variante A no hay relé.

## Gancho

_Imagen:_ Radio FRS + módulo Alertín + solapa. Título: «La radio de obra que pregunta, ve y reporta».

- **   0.8-   9.1 s** · En la obra, la radio es lo único que todos llevan encima. Alertín le suma tres cosas: puede preguntar, puede ver y puede reportar. Sin cambiar la radio.

## 01 · El cerebro común

_Imagen:_ Macro 3D de la XIAO ESP32-S3 Sense (placa + Sense separándose). Etiquetas: OV3660 3 MP, micrófono PDM, WiFi 2,4 GHz, PSRAM 8 MB. Luego diagrama 3D del viaje de una consulta: botón → voz/foto → WiFi → servidor → Alertín → parlante / WhatsApp / modelo BIM (una persona aprueba).

- **   9.9-  22.0 s** · Los tres dispositivos comparten el mismo cerebro: una placa XIAO ESP32 S3 Sense. Del tamaño de una estampilla, trae cámara, micrófono, wifi y memoria extra para guardar la pregunta si se corta la red.
- **  22.3-  38.9 s** · Así viaja una consulta. Aprietas el botón y el módulo graba tu voz, o saca una foto, y la sube por wifi al servidor. Ahí se transcribe, y Alertín responde: en voz, por el parlante; el detalle, a tu WhatsApp; y si es avance, queda propuesto en el modelo BIM, hasta que una persona lo apruebe.

## 02 · Walkie con cámara

_Imagen:_ Despiece animado del módulo (carcasas reales de imprimir-hack). Cada pieza sale hacia la cámara con su nombre, para qué sirve y «Si falta…». Power bank USB-C (recomendado) o LiPo interna. Cierre: radio + cable de paso + solapa, pulso ámbar que va de la radio a la solapa sin pasar por la electrónica.

- **  39.7-  43.8 s** · Primero, el walkie. Va en el cinturón, junto a la radio de siempre. Abrámoslo.
- **  44.2-  48.6 s** · Al centro, la XIAO. Sin ella no hay nada: es la que escucha, ve y se conecta.
- **  49.0-  55.9 s** · Su cámara mira al frente por una ventana con visor reemplazable. Sin cámara, el avance sería solo palabras: con ella queda una foto.
- **  56.3-  64.9 s** · El botón CONSULTA, grande y al frente: mientras lo aprietas, graba. Sin él, el módulo no sabría cuándo escuchar, y escuchar todo el tiempo no es aceptable.
- **  65.3-  73.7 s** · CAPTURA va arriba, más chico y con un collar de tres nervios, para que con guantes no se confundan. Sin él, una pregunta larga podría disparar una foto.
- **  74.1-  81.1 s** · El amplificador recibe audio digital y mueve el parlante. Sin ellos, Alertín no tiene voz en una obra con ochenta y cinco decibeles.
- **  81.4-  90.4 s** · El lector NFC. Acercas tu tarjeta y se abre tu turno: así Alertín sabe si eres capataz o administrador. Sin lector, todos recibirían las mismas respuestas.
- **  90.8-  96.5 s** · El anillo de luz muestra el estado: escuchando, pensando o en cola. Sin él, no sabes si te escuchó.
- **  96.9- 106.8 s** · La energía: lo recomendado es un power bank por USB C, que da cinco volts al amplificador. La alternativa es una batería interna; las carcasas ya traen su espacio.
- ** 107.1- 122.4 s** · Y lo más importante: el cable de la radio. Micrófono, botón de hablar y parlante de la solapa pasan directo, empalmados dentro de la caja. El módulo no toca esas líneas: si se apaga, la radio funciona igual. Y por cableado, no por programa, nunca puede transmitir por el canal.

## 03 · Esquema de conexión

_Imagen:_ Esquemático animado con pines reales (TRES-DISPOSITIVOS §4.1): CONSULTA D0, CAPTURA D1, LED D2, PN532 SDA D4 / SCL D5 / 3V3, MAX98357A BCLK D6 / LRC D7 / DIN D8 / 5V, GND común. Nota: la radio no se conecta al módulo (variante A).

- ** 123.2- 141.8 s** · Así se conecta. CONSULTA al pin D cero y CAPTURA al D uno, ambos a tierra. El anillo de luz, al D dos. El lector NFC, por I dos C: D cuatro y D cinco, con tres coma tres volts. El amplificador, por I dos S: D seis, D siete y D ocho, con cinco volts.

## 04 · Armado, en orden

_Imagen:_ Las piezas vuelan a su lugar en el orden del guion; lista de 7 pasos a la izquierda.

- ** 142.6- 155.7 s** · Se arma en este orden: botones y anillo en el frente; la XIAO, con la cámara en su ventana; el lector, detrás de la pared; parlante y amplificador; la energía; y el cable de paso, amarrado. Cuatro tornillos, y el clip.

## 05 · Cámara de obra

_Imagen:_ Despiece corto y montajes: trípode (tuerca 1/4"-20), viga (2 imanes Ø10×3), ala del casco (clip), base a 35° sobre la maqueta.

- ** 156.5- 161.5 s** · La cámara de obra es la misma placa, en una caja de cuarenta y dos por cincuenta y dos milímetros.
- ** 161.9- 175.3 s** · Se monta donde haga falta: tuerca de un cuarto de pulgada para trípode, dos imanes para andamio o viga, un clip al ala del casco, o una base a treinta y cinco grados sobre la maqueta. Saca una foto cada pocos minutos y la deja en el modelo.

## 06 · Lentes

_Imagen:_ Cápsula sobre la patilla, despiece con las tapas clip de 4, 5 y 6 mm; ≈ 28 g; manos libres.

- ** 176.1- 190.4 s** · Los lentes: una cápsula sobre la patilla, con la cámara junto a la bisagra. La tapa clip viene en tres grosores, de cuatro, cinco y seis milímetros, para que no gire. Cerca de veintiocho gramos, y las manos libres: el maestro enseña mientras trabaja.

## 07 · Impresión y pruebas

_Imagen:_ Probeta imprimiéndose capa a capa (cabezal), frente del walkie, cama con las 15 piezas. Tarjeta final: módulo apagado → radio funciona; CONSULTA ×20 → 0 transmisiones.

- ** 191.2- 205.9 s** · Para imprimir, primero va la probeta de encaje: poco más de una hora, o media hora en una impresora rápida. Con las piezas en la mano prueba la placa, los botones, la tuerca, el imán y los insertos. Si algo no calza, se ajusta una medida y se regenera.
- ** 206.2- 221.5 s** · Después, el frente del walkie, la pieza más larga: cuatro horas y media. El kit completo suma unas veinte horas, sin soportes. Y antes de la demo, dos pruebas: con el módulo apagado, la radio funciona; y veinte veces CONSULTA, cero transmisiones.

## Cierre

_Imagen:_ Los tres dispositivos juntos. «Una placa. Tres formas de llevarla. La radio sigue siendo la radio.» Firma: anillo de luz + «Alertín · Hack CChC 2026».

- ** 222.3- 228.2 s** · Una placa. Tres formas de llevarla. Y una regla que no se negocia: la radio sigue siendo la radio.

- ** 228.5- 232.2 s** · firma «Alertín · Hack CChC 2026» (sin voz).

Subtítulos: `subtitulos.srt` (y versión con subtítulos quemados).
