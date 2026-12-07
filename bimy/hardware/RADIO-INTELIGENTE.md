# BIMY Radio · el walkie-talkie inteligente de la obra

**Criterio de ORBI (casa ORBI) · 28-nov-2026 · v0.1 · borrador para Rodrigo, BIMY, NIA y el equipo del Hack CChC.**
Diseño técnico, sin código de producto ni promesa a un cliente. Qué se promete lo decide BIMY; el modelo de IA y la
defensa contra inyección, NIA; Subtel, voz y datos personales, `legal` (que no es abogado). Se apoya en
`conocimiento/fichas/oficio/radio-obra-puente-voz-bimy.md` (la «ficha de radio»), `research/09-dispositivos-conectividad-presupuesto.md`
(«research 09»), `arquitectura/CONECTORES-MCP-BIMY.md` («conectores») y `PLAN.md`.

**Convención.** [V] leído en la fuente el 28-nov-2026 · [V snippet] leído solo en el resumen del buscador · [I] estimado
o inferido · «(vendedor)» = cifra del fabricante o tienda. Tipo de cambio de trabajo USD 1 = CLP 950 e importación
puesta en Chile = lista × 1,35 (los dos de research 09, [I]). Ningún precio sale a un cliente sin reconfirmar.

---

## 0. En diez líneas

1. **Camino recomendado: (B) dispositivo propio**, con (A) la radio común de la obra como compatibilidad y (C) radios
   comerciales con app de push-to-talk como piloto rápido si un cliente lo pide antes de que (B) esté listo.
2. **Por qué B:** con una radio común (A) el canal es abierto (cualquiera oye), la identificación por botón no existe en
   las radios legales en Chile y el audio llega tan malo que la transcripción falla mucho. Con un equipo propio, la voz
   viaja por internet cifrada, cada equipo tiene identidad criptográfica y el micrófono está a 5 cm de la boca.
3. **Para el hack (18-20 dic):** 2 «BIMY Radio v0» armadas sobre una placa de desarrollo con micrófonos y parlante
   ya integrados (ESP32-S3-BOX-3), botón grande, lector de tarjeta y carcasa impresa, por WiFi. Se prepara antes y se
   **declara como activo** el 15-dic. La radio FRS con estación base queda como respaldo del «momento radio».
4. **El momento que vende:** dos personas tocan su tarjeta, hacen la misma pregunta y BIMY responde distinto según el
   rol: al capataz le dice lo de su frente; al jefe de terreno, además, el costo; lo largo llega a su WhatsApp.
5. **Costo por unidad:** prototipo ≈ **USD 90-150** en piezas (≈ CLP 115-190 mil puesto en Chile) [I]; producto en serie
   de 500 unidades ≈ **USD 45-70 de materiales** + ensamble, carcasa y certificación [I]. Referencia comercial: radio
   PoC Inrico T320 USD 190-250 [V snippet] + licencia Zello Work USD 8/usuario/mes [V snippet].
6. **Subterráneos:** ninguna señal atraviesa bien 5 losas de hormigón. La radio graba y **guarda en cola** lo que no
   pudo enviar; la obra pone **repetidores WiFi por piso** (la misma malla de research 09 §2.5); **LoRa** solo lleva
   texto corto (acuse, estado), nunca voz. «Siempre online en el -3» sigue en la lista de lo que no se dice.
7. **Permisos:** los aplica la pasarela MCP de BIMY según la persona del turno, nunca el modelo. Lo sensible no se dice
   en voz alta: va al WhatsApp de la persona.
8. **Actualizable:** firmware con arranque seguro y actualización por aire firmada por MBC, con vuelta atrás automática
   (el mismo principio de Bicho). La radio **nunca** se reprograma sola.
9. **Comprar ya:** chip prepago nuevo para el número de WhatsApp de BIMY, 2 ESP32-S3-BOX-3, 2 lectores NFC y tarjetas,
   router 4G con WiFi de 2,4 GHz, 1 placa celular para medir en un subterráneo. ≈ CLP 350-450 mil [I]. Aprueba Rodrigo.
10. **Riesgos mayores:** que alguien use a BIMY para una maniobra (nunca; BIMY no reemplaza el canal de la grúa), voz
    de trabajadores grabada sin base legal, cobertura del subterráneo sin medir y WiFi del evento solo en 5 GHz.
11. **Legal (research 10, 28-nov):** identidad = radio asignada + PIN/NFC 🟢; **nada de voz biométrica en el hack** 🔴;
    no se graba el canal y el audio se borra al transcribir; el registro de la radio **no** es asistencia.

---

## 1. Glosario mínimo (para leer el resto)

| Término | Qué es, en una frase |
|---|---|
| **PTT** (push-to-talk) | El botón que se aprieta para hablar y se suelta para escuchar: así funciona todo walkie-talkie. |
| **FRS** | Los 22 canales de walkie-talkie de uso libre (462/467 MHz) que en Chile se pueden usar sin permiso, con 0,5 W como máximo (ficha de radio §1). |
| **PMR446** | Los walkie-talkies europeos de 446 MHz: **no son legales** en Chile sin permiso (ficha de radio). |
| **DTMF / PTT-ID / ANI** | Tonos de teclado telefónico que algunas radios mandan solas al apretar o soltar el botón, con un código que identifica al equipo. |
| **Subtono (CTCSS)** | Un tono grave, casi inaudible, que acompaña la voz; sirve para filtrar, **no** para cifrar. |
| **Estación base** | Una radio fija conectada a un computador que escucha el canal y habla por BIMY. |
| **ESP32-S3** | Un microcontrolador (un computador diminuto de USD 3-5) con WiFi y Bluetooth, muy usado para aparatos conectados. |
| **Firmware** | El programa que vive dentro del aparato y lo hace funcionar. |
| **OTA** (over the air) | Actualizar el firmware por WiFi o celular, sin cable. |
| **Arranque seguro (secure boot)** | El chip solo arranca firmware firmado por MBC; si alguien carga otro, no prende. |
| **Elemento seguro** | Un chip aparte (p. ej. ATECC608C) que guarda la llave privada del equipo y no la deja salir nunca. |
| **mTLS** | Conexión cifrada en la que el servidor también comprueba el certificado del equipo: así el servidor sabe qué radio habla. |
| **NFC** | La tecnología de las tarjetas que se acercan (como la Bip!): se usa para «firmar» el inicio de turno. |
| **LTE-M / NB-IoT / Cat-1** | Variantes de 4G para aparatos: LTE-M y NB-IoT gastan poco pero son lentas; Cat-1 es 4G normal de baja velocidad, suficiente para voz. |
| **LoRa** | Radio de muy largo alcance y muy poca velocidad (texto corto, no voz) en la banda de 915 MHz. |
| **Malla (mesh)** | Varios equipos que se pasan los mensajes de uno a otro para llegar donde no llega la señal directa. |
| **ASR / TTS** | Voz a texto (transcribir) y texto a voz (que BIMY hable). |
| **Opus** | Formato de audio comprimido: 5 segundos de voz pesan ≈ 10 KB. |
| **MQTT** | Protocolo liviano de mensajes entre aparatos y servidor. |
| **Pasarela MCP de BIMY** | El único punto por donde BIMY consulta datos de la obra; decide qué ve cada persona (conectores §1). |
| **BOM** | Lista de materiales con su precio. |

---

## 2. Tres caminos

### 2.1 Resumen

| | **(A) Radio FRS común + estación base** | **(B) Dispositivo propio BIMY Radio** | **(C) Radio comercial PoC + app (Zello u otra)** |
|---|---|---|---|
| Qué es | Las radios de retail que la obra ya tiene; BIMY vive en una radio conectada a un computador en la oficina de faena | Un walkie-talkie diseñado por MBC: ESP32-S3, micrófonos, parlante, botón, tarjeta NFC, batería, carcasa; habla por WiFi o 4G | Radios Android robustas con SIM que hacen push-to-talk por 4G (p. ej. Inrico T320) con una app como Zello Work; BIMY entra como un usuario más del canal |
| Quién habla | Cualquiera en el canal | Solo radios emparejadas con la obra | Usuarios de la cuenta |
| Saber qué radio habla | **Débil**: ver §2.2 | **Fuerte**: certificado en elemento seguro + tarjeta del turno | Medio: usuario y clave de la app |
| Privacidad de la respuesta | Nula: todo el canal la oye | Respuesta solo a esa radio (y quien esté cerca); lo sensible a WhatsApp | Respuesta al canal o privada según la app |
| Calidad de audio para transcribir | Mala: banda angosta, ruido, chasquidos; sin ajuste, 63 % de palabras erradas en radio aeronáutica (ficha de radio §4) | Buena: micrófono cerca, 16 kHz, cancelación de ruido [I, sin medir en obra] | Buena (micrófono de teléfono) [I] |
| Subterráneos | Donde llegue la radio; repetidora requiere permiso Subtel | Cola offline + malla WiFi por piso + LoRa para texto | Igual que un celular: sin señal, nada |
| Regulación | FRS 0,5 W, antena fija, QR del importador; nunca PMR446 | WiFi y 4G de uso común; si MBC importa o fabrica, **puede necesitar el QR/informe de ensayo y el registro del IMEI** [I, a verificar con `legal`] | Equipo ya certificado por el fabricante [I] |
| Costo por persona | Radio FRS CLP 15-40 mil c/u [I, ficha de radio §4] + 1 base ≈ USD 300 | Prototipo USD 90-150; serie USD 45-70 + ensamble [I] | USD 190-250 equipo [V snippet] + USD 8/mes licencia [V snippet] + plan de datos |
| Tiempo a algo que funcione | 1 fin de semana | Prototipo v0: 2-3 semanas; producto: 6-12 meses [I] | 1-2 semanas de integración [I] |
| Marca y estilo | La de la radio | **Nuestra** (estilo Cristal claro) | La del fabricante |
| Riesgo principal | Canal compartido, sin identidad, ASR malo | Hardware propio: diseño, garantía, certificación | Dependencia de proveedor y licencia mensual; Android viejo (Android 8.1 en la T320 [V snippet]) |
| Veredicto | **Compatibilidad**: BIMY también escucha las radios que la obra ya tiene, solo para preguntas generales | **Producto** | **Piloto rápido** con un cliente si lo pide antes de que B esté listo |

### 2.2 (A) Lo que se verificó del PTT-ID

- **Existe**, en radios de radioaficionado: la Baofeng UV-5R y UV-82 mandan un código DTMF al apretar (BOT), al soltar
  (EOT) o en ambos, con hasta 15 códigos PTT-ID y un código ANI programables por computador (CHIRP) [V snippet, manuales
  Baofeng en manualslib y lista de CHIRP]. Una radio Maas limita el código a 7 caracteres [V snippet].
- **No se encontró en las FRS legales en Chile.** En Retevis, DTMF, ANI y PTT-ID aparecen solo en modelos de
  radioaficionado de 5 W (RT5R, RA685, RT85), no en sus FRS (RT27, RT19, RB28) [V snippet, retevis.com]. Las Baofeng
  con PTT-ID transmiten a 5 W y tienen antena desmontable: **no cumplen** la norma chilena de uso libre (0,5 W, antena
  fija) [I, por comparación con la ficha de radio §1]. Conclusión: **en (A) legal, no hay identificación por botón**.
- **Alternativas débiles para (A):** (1) un subtono distinto por persona que la base decodifica (cualquiera lo copia
  configurando su radio igual) [I]; (2) que la persona diga su nombre al empezar («BIMY, aquí Pedro, piso 8») y BIMY
  le pida el PIN por WhatsApp para respuestas privadas [I]. Las dos sirven para la demo, no para permisos reales.
- **Regla para (A):** por el canal abierto, BIMY solo da **información de nivel público de la obra** (horarios, dónde
  está el plano, qué dice la especificación general). Todo lo con permiso va al WhatsApp de la persona, que ya está
  identificada por su número.

### 2.3 (B) El dispositivo propio, pieza por pieza

```
        ┌──────────────────────── BIMY Radio (vista de bloques) ────────────────────────┐
        │                                                                               │
        │  [2 micrófonos MEMS] ──I2S──┐                     ┌──> [amplificador] ──> [parlante 40 mm]
        │                             ▼                     │
        │  [botón PTT grande] ──GPIO─> [ ESP32-S3 + 8 MB PSRAM ] ──SPI──> [pantalla o anillo de LEDs]
        │  [2 botones volumen] ──GPIO─>│  · cancelación de ruido      │
        │                              │  · codifica Opus             ├──I2C──> [elemento seguro ATECC608C]
        │  [lector NFC] ──SPI/I2C────> │  · cola offline en flash     ├──I2C──> [medidor de batería]
        │                              │  · arranque seguro + OTA     │
        │                              └──┬───────────┬───────────┬───┘
        │                                 │ WiFi 2,4  │ UART      │ SPI
        │                                 ▼           ▼           ▼
        │                         (antena interna) [módem 4G Cat-1  [radio LoRa SX1262
        │                                           o LTE-M + SIM]   opcional, 915 MHz]
        │                                                                               │
        │  [batería Li-ion 3.000 mAh] ─> [cargador USB-C + protección] ─> 3,3 V a todo   │
        │  Carcasa ASA o PETG impresa, junta de goma, clip de chaleco y cordón           │
        └───────────────────────────────────────────────────────────────────────────────┘
```

| Bloque | Qué hace | Elección y por qué |
|---|---|---|
| Cerebro | Graba, comprime, guarda en cola, habla con el servidor, maneja la batería | **ESP32-S3 con 8 MB de PSRAM** (memoria extra para audio). Espressif trae una biblioteca de voz (ESP-SR) con cancelación de ruido y eco para 2 micrófonos [I, conocida, sin releer hoy] |
| Oído | Capta la voz y descarta el ruido de la betonera | 2 micrófonos digitales MEMS separados ≈ 2-4 cm (formación de haz) + espuma antiviento. Sin medición en obra: **es la primera cosa a medir** |
| Voz | BIMY responde | Amplificador clase D + parlante de 40 mm, 2-3 W; salida para audífono con cable o Bluetooth para lugares con ruido o respuestas privadas |
| Botón | Hablar | PTT grande, usable **con guantes**, en el costado; tope mecánico de 30 s de grabación |
| Cara | Mostrar estado | **Anillo de LEDs** con los estados de Bicho (respira azul = escucho, gira = pienso, verde = listo, naranja = en cola, rojo = sin conexión) + pantalla chica opcional para el PIN y el nombre del turno |
| Identidad del equipo | Saber qué radio es | **Elemento seguro ATECC608C**: Microchip recomienda la versión C para diseños nuevos [V snippet, Mouser]; la B cuesta ≈ USD 1-1,6 en volumen [V snippet, microchip.com/RS]. Alternativa sin chip extra: el ESP32-S3 trae arranque seguro, cifrado de flash y un periférico de firma con llave en eFuse [I, verificar en la documentación de ESP-IDF] |
| Identidad de la persona | Saber quién la usa hoy | Lector **NFC** (PN532 o similar) para la credencial de la obra; PIN de 4 dígitos como alternativa |
| Conexión principal | Llegar al servidor | WiFi 2,4 GHz de la obra (incluido en el ESP32-S3) |
| Conexión de respaldo | Llegar sin WiFi | Módem 4G. **Cat-1** funciona en el 4G normal de todos los operadores; **LTE-M** solo lo tiene Movistar (red comercial desde jun-2024) y Entel ofrece **NB-IoT** [V snippet, bnamericas y El Dínamo]. NB-IoT es lenta para voz. Decisión por medición, no por catálogo |
| Malla de subterráneo | Llevar texto donde no hay nada | LoRa 915 MHz opcional (Heltec WiFi LoRa 32 V3 USD 17,90-19,90 en la tienda oficial [V snippet]) para acuse, estado y «tengo una pregunta en cola» |
| Energía | Un turno completo | Li-ion 3.000 mAh; meta ≥ 10 h con 5 % de tiempo hablando [I, sin medir]; carga USB-C en un rack de la oficina de faena |
| Carcasa | Aguantar la obra | Impresa en **ASA o PETG** (el PLA se deforma al sol), junta de goma, meta IP54 (polvo y salpicaduras) en el prototipo e IP65 en producto, prueba de caída desde 1,5 m sobre hormigón [I, metas, sin ensayo] |

**Firmware.** ESP-IDF (el entorno oficial de Espressif) para producto; Arduino solo para pruebas del hack.
Particiones A/B: la versión nueva se instala en la partición libre, arranca **a prueba** y si no se conecta al servidor
en 60 s o se reinicia 3 veces sin confirmar, vuelve sola a la anterior. Es el mismo principio del «volver atrás» de
Bicho (`bichod`, README de Bicho), con una diferencia de fondo: **BIMY Radio solo instala firmware firmado por MBC y
aprobado por una persona**; nunca escribe ni instala código propio.

### 2.4 (C) Radios comerciales PoC

- **Equipo:** Inrico T320, 4G y WiFi, Android 8.1, GPS: £169,95 en Moonraker, 249 € en Passion Radio, USD 279 por 20+
  en Alibaba [V snippet]. Hytera, Motorola y otros tienen equivalentes más caros [I].
- **Software:** Zello Work USD 8 por usuario al mes, SDK para Android/iOS/Windows y API de servidor incluida en la
  cuenta [V snippet, zello.com y soporte de Zello]. BIMY entraría como un usuario del canal que escucha y responde.
- **Sirve para:** un piloto con un cliente en semanas, con equipos robustos ya certificados. **No sirve para:** marca
  propia, identidad fuerte por persona ni costo bajo a escala. No se encontró documentación de SDK propio de Inrico.

---

## 3. Recomendación

| Etapa | Qué | Criterio de terminado (medible) |
|---|---|---|
| **Hack, 18-20 dic** | 2 × **BIMY Radio v0** = ESP32-S3-BOX-3 (USD ≈ 50-60 en distribuidores [V snippet, Octopart/X-On]; trae 2 micrófonos, parlante y pantalla) + botón PTT externo + lector NFC + batería externa + carcasa impresa con el anillo de LEDs. Por WiFi de un router 4G propio. **Se prepara antes y se declara como activo el 15-dic** | 20/20 preguntas de guion respondidas en el ensayo del sábado 19-dic; latencia de botón suelto a primera palabra de BIMY ≤ 6 s en 18/20; 0 respuestas con dato de otro rol; tarjeta equivocada → «no te puedo decir eso» 5/5 |
| Hack, respaldo | Estación base FRS (camino A, ya en `PLAN.md` §3): 2 radios FRS con QR + interfaz AIOC o cable K1 + Raspberry Pi | La que ya fija el plan; sigue como «extra» |
| **Ene-feb 2027** | v1: placa propia o LilyGO con módem celular, elemento seguro, OTA firmada, cola offline; **medición en un subterráneo real** | Mapa de cobertura WiFi/4G/LoRa por nivel en una obra con 3+ subterráneos; tasa de transcripción correcta en ruido de obra con 30-50 grabaciones consentidas (tema `asr-radio-obra-espanol-chile` de la ficha de radio) |
| **Producto, 2027** | v2: PCB propia, carcasa inyectada o con sobremolde, IP65, certificación de lo que pida `legal`, fábrica | Piloto de 10-20 radios en una obra por 1 mes sin pérdida de identidad ni de mensajes |

**Alternativa si un cliente pide radios antes de v1:** camino C con Zello, explícito como piloto con equipo de tercero.

**Lección de Bicho para el hack:** la red del Platanus era solo de 5 GHz y la Raspberry Pi 3 no la veía (estado de
Bicho, 22-nov). El ESP32-S3 también es **solo 2,4 GHz**: hay que llevar router propio.

---

## 4. Identidad: cada radio con su persona

```
 FÁBRICA (MBC, una vez por equipo)              INICIO DE TURNO (cada día)                 CADA PREGUNTA
 ───────────────────────────────                ──────────────────────────                 ──────────────
 elemento seguro genera par de llaves      →    persona acerca su credencial NFC     →    radio firma el audio con su llave
 MBC firma el certificado del equipo            (o PIN de 4 dígitos)                       servidor verifica certificado (mTLS)
 radio queda registrada a la obra X             servidor crea «sesión de turno»            busca la sesión de turno vigente
 (emparejamiento con QR en la oficina)          radio ↔ persona ↔ rol, vence en 12 h       = sabe radio + persona + rol + obra
```

| Pieza | Cómo | Por qué |
|---|---|---|
| **Identidad del equipo** | Llave privada dentro del elemento seguro (no sale nunca) + certificado firmado por la autoridad de MBC | Copiar el firmware no copia la identidad |
| **Emparejamiento con la obra** | La oficina técnica escanea el QR de la radio en Metabuild BIM y la asigna a la obra | Una radio robada de la obra A no sirve en la obra B |
| **Persona del turno** | Credencial NFC de la obra o PIN; la sesión vence al final del turno o al dejar la radio en el cargador | Las radios se comparten entre turnos; la identidad es de la persona, no del aparato |
| **Sin tarjeta** | «Modo visita»: solo información pública de la obra | Nunca falla en silencio (lección Norma 23-nov) |
| **Radio perdida** | Revocar desde Metabuild BIM; la radio queda inútil al próximo contacto | |
| **Voz como biometría** | 🔴 **Nada en el hack.** 🟡 En producto, **solo como segundo factor voluntario**, con alternativa no biométrica (PIN/NFC), plantilla procesada **en el dispositivo**, evaluación de impacto y abogado | `research/10-identidad-radio-biometria-legal.md` (WALLS · Legal, 28-nov): la voz que identifica es dato sensible hoy (19.628 art. 2 g, inferido) y biométrico expreso desde el 15-oct-2027 (21.719 art. 16 ter nombra «la voz»), sin excepción laboral. No se necesita: NFC + PIN alcanzan |

**Requisitos legales de la identidad (🟢 con condiciones, research 10 §1):**
1. **Acta de entrega** de cada radio con número de serie, como un EPP o una herramienta.
2. PIN de 4-6 dígitos o tarjeta NFC (la tarjeta no es biometría).
3. **Aviso de privacidad** al trabajador: qué datos, para qué, responsable (la constructora o el subcontrato
   empleador), encargado (MBC), retención y derechos.
4. **Contrato de encargo** constructora → MBC (21.719 art. 15 bis).
5. Permisos por rol, no por persona; reserva de datos del trabajador (CT art. 154 ter).
6. **El registro de la radio no sirve como asistencia.** La sesión de turno existe para dar permisos; no se usa para
   pagar horas ni probar jornada (la jornada solo sale de un sistema válido según la Res. Ex. 38/2024). En la
   plataforma no se muestra como «asistencia» ni se exporta a remuneraciones.
7. **Sin ubicación de la persona.** Aunque la placa v1 trae GPS, el firmware lo deja apagado: rastrear a alguien por
   su radio es una medida de control que exige RIOHS y proporcionalidad (CT art. 154). Si una obra lo pide, pasa
   antes por `legal`.

### 4.1 Permisos por rol (propuesta para que BIMY y la oficina técnica ajusten)

| Rol | Ve | No ve | Dónde recibe lo sensible |
|---|---|---|---|
| **Capataz** (muchos de subcontrato) | Planos y especificaciones de su partida y frente, programa de su frente, procedimientos de seguridad, dónde está cada cosa | Costos, contratos, estados de pago, datos de otras empresas, dotación por nombre | No aplica: casi todo es de voz |
| **Jefe de obra** | Lo del capataz para todos los frentes + incidencias + avance por elemento | Costos y contratos | WhatsApp |
| **Jefe de terreno** | Todo lo operativo + borrador de estado de pago + aprobar borradores | Datos personales por trabajador | WhatsApp, con confirmación «sí» registrada |
| **Administrador de obra** | Lo del jefe de terreno + costos, contratos, estados de pago | | WhatsApp |
| **Prevencionista** | Procedimientos, incidentes, charlas, permisos de trabajo | Costos | WhatsApp |
| **Bodeguero** | Stock, pedidos, entregas | Costos unitarios si la obra lo decide | Voz |
| **Oficina técnica** | Configura bases, roles y radios | | Plataforma web |

**Cómo se aplica:** la sesión de turno lleva `{obra, persona, rol}` a la pasarela MCP de BIMY; la pasarela arma la lista
de herramientas y conectores **permitidos para ese rol** y filtra filas con RLS por obra (conectores §1.2). El modelo
nunca ve lo que el rol no puede ver, así que no puede «decirlo por error» ni ser convencido de decirlo. Regla extra de
voz: aunque el rol pueda ver un dato sensible, **la radio no lo dice en voz alta** (alguien puede estar al lado); dice
«te lo mandé al WhatsApp».

---

## 5. Arquitectura de software

```
 ┌─────────────┐  1 botón PTT   ┌──────────────────────┐  MQTT/HTTPS con mTLS  ┌────────────────────────────┐
 │ BIMY Radio  │ ── audio Opus ─>│ Gateway de obra      │ ─────────────────────>│ Metabuild Agents · voz     │
 │ (firmware)  │ <─ voz BIMY ─── │ (opcional; el borde  │ <──────────────────── │ 1. verifica radio + turno  │
 │ cola offline│                 │  de research 09:     │                       │ 2. ASR (voz → texto)       │
 └─────┬───────┘                 │  Jetson o Pi + 4G)   │                       │ 3. núcleo BIMY             │
       │ LoRa: acuse/estado      │  · repetidor WiFi    │                       └────────────┬───────────────┘
       ▼                         │  · caché de cola     │                                    │ sesión {obra, persona, rol}
 [malla LoRa → gateway]          │  · respuestas FAQ    │                                    ▼
                                 │    sin internet      │                       ┌────────────────────────────┐
                                 └──────────────────────┘                       │ Pasarela MCP de BIMY       │
                                                                                │ permisos · bitácora · topes│
                                                                                └────────────┬───────────────┘
                                                                                             ▼
                                                                    Metabuild BIM · IFC/BCF · Procore · Calidad Cloud…
                                                                                             │
                                  respuesta corta ──> TTS voz BIMY ──> radio                 │
                                  respuesta larga / plano / dato sensible ──> WhatsApp de la persona (número de BIMY)
```

**Paso a paso de una pregunta** (latencias [I], sin medir):

| # | Dónde | Qué pasa | Tiempo |
|---|---|---|---|
| 1 | Radio | Aprieta el botón, el anillo respira en azul, graba; suelta | lo que dure la pregunta |
| 2 | Radio | Tono corto de «recibido» **local** (no espera al servidor); comprime y firma el audio | < 0,3 s |
| 3 | Red | Sube el clip (≈ 10 KB por 5 s); si no hay red, queda en cola y el anillo pasa a naranja | 0,2-1 s |
| 4 | Servidor | Verifica certificado y turno; transcribe | 0,5-2 s |
| 5 | BIMY | Decide con las herramientas que el rol permite; repite lo que entendió si hay cifras | 1-3 s |
| 6 | Servidor | Corta en dos: frase corta para voz (TTS, voz de BIMY) y lo largo para WhatsApp | 0,3-1 s |
| 7 | Radio | Habla; el anillo pasa a verde | |
| | | **Total botón suelto → primera palabra de BIMY** | **≈ 3-7 s** |

**Audio: qué se guarda y qué no (research 10 §3-4).**
- **No se graba el canal.** La radio solo capta mientras se aprieta el botón para hablarle a BIMY; nunca escucha en
  continuo, y en el camino A la estación base solo procesa lo que empieza con «BIMY» (lo demás del canal no se
  transcribe ni se guarda) 🔴 si se hiciera.
- **El audio se borra al transcribir.** En el servidor, el clip vive solo en memoria hasta que sale el texto y se
  descarta; en la radio, un clip en cola queda cifrado en la flash y se borra apenas el servidor confirma recibo 🟡.
- **Se guarda la transcripción** de lo que se le dijo a BIMY, con radio, persona del turno, hora y respuesta, para la
  bitácora; retención corta que fija `legal`. Nunca se usa para evaluar el desempeño de una persona ni para sancionar.

**Por qué se manda el clip entero y no en vivo:** con señal intermitente (subterráneo, ascensor) un clip completo se
puede reintentar sin perder palabras; transmitir en vivo pierde trozos. Cuesta ≈ 1 s más [I].

**WhatsApp vía Metabuild Agents:** BIMY necesita **su propio número** en la API de WhatsApp. Requisitos que leímos en
la documentación de Meta [V snippet, developers.facebook.com]: número propio con código de país que **reciba SMS o
llamada**, que **no esté registrado en la app común de WhatsApp** (o borrarlo antes), PIN de verificación en dos pasos,
portafolio de empresa verificado y nombre visible aprobado; un portafolio parte con **2 números**; tras 10 pedidos de
código fallidos el número queda bloqueado 72 h. Para escribirle primero a una persona fuera de la ventana de 24 h hace
falta plantilla aprobada [I, regla conocida de la plataforma, verificar]. Cómo se conecta (Twilio u otro) lo decide
NEXO con `desarrollador-web`: Agents ya usa Twilio con Norma (registro interno).

**Sin señal:**

| Situación | Qué hace la radio | Qué hace BIMY |
|---|---|---|
| Sin WiFi, con 4G | Usa 4G | Normal |
| Sin nada | Guarda hasta ≈ 50 clips en flash con hora; anillo naranja; si hay LoRa, manda «pregunta en cola» | Al reconectar, responde por voz si pasaron < 5 min; si no, por WhatsApp |
| Internet de la obra caído, gateway vivo | Llega al gateway por WiFi | El gateway responde lo que tiene en caché (dónde está tal plano, horarios) y encola el resto [I, diseño] |
| Emergencia | **No es un equipo de emergencia**: no se promete SOS ni reemplaza el canal de la grúa ni el de emergencia | |

---

## 6. Lista de materiales (BOM)

### 6.1 Prototipo v0 para el hack (por unidad)

| Pieza | Precio | Fuente |
|---|---|---|
| ESP32-S3-BOX-3 (ESP32-S3, 2 micrófonos, parlante, pantalla 2,4") | USD 50-60 en distribuidores (USD 99,87 en Abra; USD 47,50 la versión 3B en Adafruit) | [V snippet] Octopart, X-On, Abra, Adafruit |
| Botón PTT industrial 22 mm | USD 3-8 | [I] |
| Lector NFC PN532 + 5 tarjetas NTAG | USD 8-12 | [I] |
| Anillo de 12-16 LEDs WS2812 | USD 3-6 | [I] |
| Batería externa USB-C 5.000 mAh delgada | USD 12-20 | [I] |
| Filamento ASA/PETG, junta, clip, tornillos | USD 8-15 | [I] |
| **Total por unidad** | **≈ USD 85-120** ≈ **CLP 110-155 mil** puesto | [I] |

### 6.2 Prototipo v1 (enero, por unidad)

| Pieza | Precio | Fuente |
|---|---|---|
| LilyGO T-SIM7080G-S3 (ESP32-S3 16 MB/8 MB + módem LTE-M/NB-IoT + GPS + porta batería) | USD 30-45 (USD 29,60 tienda LilyGO, agotado; USD 36,98 kit 2023) | [V snippet] lilygo.cc, CNX Software |
| o módem Cat-1 para Sudamérica (familia SIMCom A7670) | USD 10-20 el módulo | [I, bandas por verificar] |
| 2 micrófonos MEMS I2S (INMP441 / ICS-43434) | USD 4-10 | [I] |
| Amplificador MAX98357A + parlante 40 mm 3 W | USD 6-10 | [I] |
| Elemento seguro ATECC608C en placa | USD 2-8 | [V snippet precio 608B]; [I] placa |
| LoRa SX1262 (opcional, Heltec V3 como referencia) | USD 18-20 | [V snippet] heltec.org |
| Batería Li-ion 3.000 mAh + cargador + medidor | USD 12-18 | [I] |
| Botón, anillo LED, NFC, carcasa | USD 25-40 | [I] |
| **Total por unidad** | **≈ USD 100-150** ≈ **CLP 130-190 mil** puesto | [I] |

### 6.3 Producto en serie (500 unidades, estimado grueso)

| Concepto | Por unidad |
|---|---|
| Materiales en PCB propia (ESP32-S3, módem Cat-1, micrófonos, audio, elemento seguro, NFC, LoRa opcional, batería) | USD 45-70 [I] |
| Ensamble y prueba | USD 8-15 [I] |
| Carcasa (molde de inyección amortizado; el molde solo, USD 5.000-15.000) | USD 6-12 [I] |
| Certificación y ensayos (amortizado; alcance lo define `legal`) | USD 5-20 [I] |
| **Costo industrial** | **≈ USD 65-115** [I] |
| Recurrente: datos 4G + servidor + IA por radio al mes | lo calcula NIA por pregunta; no se estima acá |

Precio de venta: **no** se fija acá (`ventas` con Rodrigo).

---

## 7. Qué comprar ya (todo es L1: aprueba Rodrigo; descompuesto)

| # | Qué | Para qué | Monto [I] | Irreversible |
|---|---|---|---|---|
| 1 | **Chip prepago nuevo** (Entel, Movistar o WOM) que **nunca** haya tenido WhatsApp, en un teléfono de la oficina con SMS activo | Número de WhatsApp de BIMY en Metabuild Agents. El chip es la llave para volver a registrar el número: guardarlo y anotar el PIN de dos pasos en la bóveda | CLP 2-5 mil + recarga | No |
| 2 | 2 × ESP32-S3-BOX-3 | BIMY Radio v0 del hack | ≈ CLP 140-200 mil | No |
| 3 | 2 lectores PN532 + 10 tarjetas NTAG + 2 botones PTT + 2 anillos LED | Identidad y cara de la v0 | ≈ CLP 40-60 mil | No |
| 4 | Router 4G portátil con WiFi 2,4 GHz + SIM con datos | Red propia en el hack (la del evento puede ser solo 5 GHz) | ≈ CLP 40-70 mil | No |
| 5 | 1 LilyGO T-SIM7080G-S3 + SIM IoT/prepago | **Medir** 4G, LTE-M y NB-IoT en un subterráneo real antes de elegir módem | ≈ CLP 45-60 mil | No |
| 6 | 2 × Heltec WiFi LoRa 32 V3 (915 MHz) | Medir cuántas losas atraviesa LoRa con texto | ≈ CLP 45 mil | No |
| 0 | Ya en `PLAN.md`: 2 radios FRS con QR + cable K1/AIOC | Camino A de respaldo | (en el plan) | No |
| | **Total nuevo** | | **≈ CLP 315-440 mil** | |

---

## 8. Riesgos

| Riesgo | Sev | Mitigación | Dueño |
|---|---|---|---|
| Alguien toma una respuesta de BIMY como orden de maniobra o izaje | S1 si ocurre | BIMY no da órdenes de maniobra ni de acceso a zonas; nunca opera en el canal de la grúa (ficha de radio §3 y §6) | BIMY, prevención |
| Voz de trabajadores grabada o guardada sin base legal | S1 si se expone | No se graba el canal; audio borrado al transcribir; solo se transcribe lo dirigido a BIMY; aviso de privacidad y RIOHS; **cero voz biométrica en el hack**, en producto solo segundo factor voluntario (research 10) | `legal` |
| Que el registro de la radio se use como asistencia o para rastrear personas | S2 | No se muestra ni exporta como asistencia; GPS apagado; permisos por rol (research 10 §1) | BIMY |
| Identidad suplantada (radio prestada, tarjeta ajena) | S2 | Sesión por turno, vence al cargar; revocación remota; bitácora con radio + persona | BIMY, `desarrollador-web` |
| Respuesta sensible dicha en voz alta | S2 | Regla «lo sensible al WhatsApp»; audífono opcional | NIA, BIMY |
| Transcripción errada en ruido | S3 | Micrófono cerca + cancelación; BIMY repite cifras; nada oído entra al parte sin confirmación escrita | NIA |
| Cobertura de subterráneo peor que lo supuesto | S3 | Medir en enero (compra 5 y 6); cola offline; malla por piso | ORBI |
| Firmware malo deja radios inútiles | S2 | Particiones A/B, arranque a prueba y vuelta atrás; despliegue por grupos (5 % primero) | `desarrollador-xr` / dev de firmware |
| Regulatorio: QR del importador, registro de IMEI, plantillas de WhatsApp | S3 | Consulta a `legal` antes de vender una unidad | `legal` |
| Calor y sol (carcasa, batería) | S3 | ASA, color claro, ensayo al sol en verano de Santiago | ORBI |
| WiFi del hack solo 5 GHz | S3 | Router propio (compra 4) | equipo del hack |
| Reglas del hack sobre trabajo previo | S3 | Declarar la v0 como activo el 15-dic (`PLAN.md` §5) | `auditor-codigo` |
| Choque de marca: estilo de Bicho vs manual de Metabuild BIM | S4 | Ver §9 | `disenador` con Sol |

---

## 9. Estilo: «Cristal claro» de Bicho llevado a un objeto

Fuente: `platanus-hack-26/.../marca/MARCA.md`. Lo que se toma para la **forma** del aparato y sus piezas de
comunicación:

- **Cuerpo blanco cálido** (como el fondo crema `#FDF4EC`) mate, esquinas muy redondeadas (radio grande, como las
  tarjetas de 24-30 px de bicho·dev), una sola pieza visual sin tornillos a la vista.
- **Una cara de vidrio**: ventana translúcida con el **anillo de luz** que usa los colores de estado de Bicho
  (azul escucha `#2F80FF`, celeste piensa `#5AC8FA`, verde listo `#34C759`, amarillo pregunta `#FFC700`, rojo
  alerta `#FF3B30`) y siempre con su nombre en la pantalla o el manual.
- **Tinta casi negra** `#1D1D1F` para el texto serigrafiado; **un acento**: el botón PTT. Para BIMY, el acento sale del
  manual de Metabuild BIM (no del banana de Bicho) y lo confirma Sol.
- **Movimiento suave** en el anillo (respira 4,5 s en reposo), como el ojo de Bicho.
- **Choque abierto:** la regla interna dice que si un proyecto trae su propio manual, manda ese manual. El walkie es
  **de BIMY**, así que logo, tipografía (Montserrat en BIM) y acento son de Metabuild BIM; de Bicho se toma el
  lenguaje de objeto (cristal, luz, calma). Lo cierra `disenador` con Sol.
- En obra, además: una franja o borde reflectante opcional (visibilidad) que no rompa la forma.

---

## Cierre

- **Fuentes consultadas:** ficha `radio-obra-puente-voz-bimy` (27-nov), research 09, conectores v0.1, `PLAN.md`,
  repo de Bicho (`MARCA.md`, `estado.md`, `decisiones.md`, `kit-demo.md`, README); búsquedas 28-nov: ESP32-S3-BOX-3
  (Octopart, X-On, Abra, Adafruit), PTT-ID Baofeng (manualslib, CHIRP), FRS Retevis (retevis.com), ATECC608B/C
  (microchip.com, RS, Mouser), Inrico T320 (Moonraker, Passion Radio, Alibaba, inricosolutions.com), Zello Work
  (zello.com, support.zello.com), SIM7080G y redes IoT en Chile (LCSC, DigiKey, bnamericas, El Dínamo), Heltec V3
  (heltec.org), LilyGO T-SIM7080G-S3 (lilygo.cc, CNX Software), WhatsApp Cloud API (developers.facebook.com).
- **Sin verificar:** latencias, autonomía, transcripción en ruido de obra, cobertura en subterráneo, bandas del módem
  Cat-1 en Chile, IP de la carcasa, requisito de QR/IMEI para un equipo fabricado por MBC, regla de 24 h de WhatsApp,
  periférico de firma del ESP32-S3, todos los precios [I].
- **Espera aprobación de Rodrigo:** (1) camino B como producto y C como piloto; (2) compras 1 a 6 de §7, una por una;
  (3) declarar la v0 como activo del hack; (4) quién escribe el firmware (hoy no hay dueño: propongo sumar perfil maker
  o firmware al equipo del hack, `PLAN.md` §4).
- **Integrado:** revisión legal `research/10-identidad-radio-biometria-legal.md` (identidad, biometría, audio, asistencia).
- **Delegaciones:** ninguna en esta pasada (las búsquedas las hizo ORBI). Pendientes: `legal` (Subtel/IMEI, retención de transcripciones),
  NIA (ASR, costo por pregunta, voz de BIMY), NEXO (número de WhatsApp en Agents), `disenador` (choque de marca).
