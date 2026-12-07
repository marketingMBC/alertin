# Radio de obra (walkie-talkie) y puente de voz para que Alertín hable por radio: bandas libres Subtel, canal de la grúa, hardware y riesgos
Área: oficio · Fecha: 2026-11-27 · Confianza: media (bandas y potencias de uso libre leídas en el texto refundido vigente de la Res. Ex. Subtel 1.985/2017, versión Res. Ex. 1.247 de 3-jul-2026; permiso de servicio limitado leído en la Ley 18.168 y ChileAtiende; canal dedicado de la grúa verificado en norma de EE. UU. y en estándar minero chileno, sin norma chilena de construcción que lo diga; hardware y latencias en buena parte [I]) · Autor: Investigación asistida por IA · Sirve a: Alertín (puente radio-IA, reglas de uso), desarrollo de IA (prototipo), revisión legal (Subtel y datos personales)

Convención: [V] = leído en la fuente el 27-nov-2026 · [I] = inferido, práctica de obra o fuente sin confirmar · «(vendedor)» = dato de un proveedor o fabricante.

**No se repite** lo que ya está en otras fichas: marco legal de la grúa torre, rigger, señalero y la regla ACHS «el gruero acata al estrobador y a cualquiera solo en PARADA» (`oficio/grua-torre-regulacion-operacion.md` §5); señalero «con radio o señales de mano» y un solo señalero por maniobra (`oficio/prevencion-riesgos-obra.md`); alucinaciones de Whisper (≈1 % de frases inventadas, Koenecke et al. 2024) y la regla «una cifra oída no entra al parte sin confirmación escrita» (`ciencia/vlm-parte-diario-obra.md` §5 y trampas); audio de trabajadores y Ley 21.719 (`normativa/videovigilancia-laboral-dt-ley21719.md`). Acá va el delta: qué radios se pueden usar sin permiso en Chile, cuándo hace falta permiso Subtel, por qué Alertín nunca transmite en el canal de la grúa y cómo se arma el puente radio-computador.

## En una frase
En Chile los walkie-talkies de uso libre son los «transceptores portátiles» de la norma de equipos de alcance reducido de Subtel: los 22 canales tipo FRS de 462/467 MHz con **0,5 W p.i.r.e. como máximo**, antena fija al equipo y código QR del importador, además de 27 MHz (100 mW), 40,66-40,70 MHz y 433 MHz (10 mW) y cinco canales de 49 MHz; **PMR446 (446 MHz) no está en la lista**, y cualquier otra radio (las Motorola o Kenwood profesionales de VHF/UHF con repetidora) necesita permiso de servicio limitado de Subtel. Alertín puede hablar por radio con una segunda radio conectada a una tarjeta de sonido USB, en un canal propio, con frases cortas, sin datos sensibles y **nunca en el canal de la grúa**.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Uso libre = Res. Ex. Subtel 1.985/2017, art. 1 letra a).** Transceptores portátiles en 26.960-27.410 kHz, 40,66-40,70 MHz, 433,05-434,79 MHz, 462,540-462,740 MHz, 467,550-467,725 MHz y 49,830/49,845/49,860/49,875/49,890 MHz [V, texto refundido por Res. Ex. 1.247 de 3-jul-2026, D.O. 10-jul-2026, rectificada D.O. 17-jul-2026, LeyChile idNorma 1225920]. Los «equipos de alcance reducido» se caracterizan por su «escasa capacidad para causar interferencias» [V, considerando c) de la Res. 1.247]. Que se usen sin concesión ni permiso es la lectura del sistema (la norma regula al equipo, no al usuario, y Subtel la distingue del permiso de servicio limitado), pero **la norma no lo dice con esas palabras** [I]; ante una consulta formal, preguntarlo a Subtel.
2. **462/467 MHz: 22 frecuencias exactas, 12,5 kHz, 0,5 W p.i.r.e. y sin poder subir potencia.** Las portadoras permitidas son 462,5500 a 462,7250 (15) y 467,5625 a 467,7125 (7); la p.i.r.e. «no deberá exceder 500 mW» y los equipos «no deberán poseer la capacidad de incremento de su potencia» por sobre eso; la antena es un elemento simple con la base «permanentemente adherida al gabinete» [V, art. 1 a.1, a.3 y a.4]. Son las mismas 22 frecuencias del FRS de EE. UU. [V, 47 CFR 95.563], pero allá los canales 1-7 y 15-22 admiten **2 W** ERP [V, 47 CFR 95.567]: una radio «FRS 2 W» o una GMRS de 5 W comprada afuera **no cumple** en Chile [I, por comparación de las dos normas].
3. **PMR446 no es de uso libre en Chile.** La banda europea de 446,0-446,2 MHz no aparece en ninguna parte de la norma de alcance reducido (cero menciones de «446») [V, búsqueda en el texto vigente]. Radios PMR446 importadas desde Europa no calzan con la norma chilena [I].
4. **Toda radio de uso libre debe traer el código QR del importador; sin él «no podrán operar».** Desde la Res. 737/2025 la certificación Subtel quedó solo para equipos médicos (literales g y h); los transceptores portátiles (literal a) llevan un código QR en el empaque, el equipo o el manual, que remite al informe de ensayo [V, art. 2 n.º 1 y 2; ChileAtiende ficha 18375]. El texto agrega: «No podrán operar los equipos» de esos literales «si no incorporan un código QR» [V, art. 2].
5. **Uso libre = canal compartido y sin protección.** Los equipos de alcance reducido no deben interferir a concesionarias, «no estarán protegidos respecto de interferencias que eventualmente puedan recibir», y si interfieren deben suspender las transmisiones; las bandas «son de uso compartido» [V, art. 3]. Traducido a obra: en un canal FRS te puede hablar encima la obra del lado, un guardia o un niño con un juguete, y no hay a quién reclamar [I]. **Para la grúa, eso es un riesgo de seguridad.**
6. **Radios profesionales con frecuencia propia = permiso de servicio limitado (Ley 18.168 art. 9).** Los servicios limitados (necesidades específicas de una empresa) requieren «permiso otorgado por resolución exenta de la Subsecretaría», por diez años renovables [V, Ley 18.168 arts. 3 c) y 9]. El trámite pide formulario, listado de equipos y antenas, justificación, antecedentes legales de la sociedad y memoria técnica firmada por ingeniero o técnico en telecomunicaciones [V, ChileAtiende ficha 3832]. En la práctica, la constructora o el arrendador de radios es el titular del permiso [I].
7. **Quién usa radio en la obra chilena.** El gruero con el rigger o señalero (el gruero «prácticamente no ve la carga» en altura) [V, caso Hytera de SalfaCorp en el Costanera Center, (vendedor)]; ofertas de trabajo de rigger piden guiar al operador «con señales manuales o comunicación radial» [I, avisos laborales vía buscador]; capataces, jefe de terreno, bodega, portería y prevención [I, práctica]. En altura las radios analógicas sin repetidora dejan zonas muertas e interferencias en lo alto de las torres [V, caso SalfaCorp (vendedor)].
8. **El canal de la grúa es sagrado.** No hay una norma chilena de construcción que lo diga con esas palabras (búsqueda 27-nov-2026), pero: la norma de EE. UU. exige que las señales por radio a la grúa vayan por un **canal dedicado**, probado en sitio antes de operar, y que el gruero las reciba **manos libres** [V, 29 CFR 1926.1420 a-c]; el estándar de controles críticos de izaje de Codelco trata la comunicación bidireccional operador-rigger como **control crítico** y lista como factores que la erosionan la «saturación de las frecuencias radiales» y la «frecuencia radial interrumpida por otras áreas», y pide un protocolo de silencio radial en emergencias [V, Codelco SIGO-ECC-003-10, v00, 28-oct-2021, minería]. **Regla para Alertín: jamás transmite en el canal de la grúa, ni siquiera para avisar algo urgente.**

## Detalle técnico

### 1. Bandas de uso libre en Chile (transceptores portátiles)
Fuente: Res. Ex. 1.985/2017, art. 1 letra a), texto vigente desde el 17-jul-2026 [V, LeyChile idNorma 1225920 y 1109333].

| Banda | Frecuencias | Límite de potencia | Equivalente extranjero | Sirve en obra |
|---|---|---|---|---|
| 26.960-27.410 kHz | 40 canales del Servicio de Banda Local | 100 mW en c.c. a la etapa final de RF (o 130 mW consumidos) | Banda ciudadana (CB) de baja potencia [I] | Poco: antena larga, ruido [I] |
| 40,66-40,70 MHz | Banda | 10 mW p.i.r.e. | ISM 40 MHz [I] | No (juguetes, telemandos) [I] |
| 49,830 a 49,890 MHz | 5 frecuencias | 100 mW en c.c. | Monitores de bebé, juguetes [I] | No [I] |
| 433,05-434,79 MHz | Banda | **10 mW p.i.r.e.** | LPD433 europeo [I] | Alcance muy corto [I] |
| **462,540-462,740 y 467,550-467,725 MHz** | **22 portadoras** (15 + 7), 12,5 kHz | **500 mW p.i.r.e.**, sin capacidad de subir potencia | **FRS de EE. UU.** (mismas 22 frecuencias; allá 2 W en 15 de ellas) | **Sí: es el walkie-talkie de retail** [I] |
| 446,0-446,2 MHz | — | **No está en la norma** | PMR446 europeo | **No** sin permiso [I] |

Otras exigencias del literal a): emisiones fuera de banda atenuadas al menos 20 dB respecto de la portadora (a.2) y antena simple fija al gabinete (a.3) [V]. La Res. 1.247/2026 solo estandarizó la notación («potencia» pasa a «p.i.r.e.», guion en los rangos) y eliminó el subliteral de tolerancia de frecuencia; dejó constancia de que no altera «los rangos de frecuencia regulados ni las obligaciones técnicas» [V, considerando f) y resuelvo primero].

Consecuencia para el puente de Alertín: si se usa una radio de uso libre, **el puente no puede llevar antena externa, amplificador ni radio base de mayor potencia**; tiene que ser un portátil intacto con su antena original y su QR [I, por a.3, a.4 y art. 2].

### 2. Radio con permiso (servicio limitado) vs uso libre
| | Uso libre (FRS chileno) | Servicio limitado con permiso Subtel |
|---|---|---|
| Base legal | Res. Ex. 1.985/2017 art. 1 a) [V] | Ley 18.168 arts. 3 c) y 9 [V] |
| Frecuencia | 22 canales compartidos con todo el mundo [V] | Asignada al permisionario [I] |
| Potencia | 0,5 W p.i.r.e. [V] | La del permiso; portátiles VHF/UHF profesionales típicamente hasta 4-5 W [I, catálogos] |
| Protección contra interferencias | Ninguna [V, art. 3] | Sí, como servicio autorizado [I] |
| Repetidora | No (portátil con antena fija) [I] | Posible; un oficio Subtel de 2018 indicaba falta de factibilidad de frecuencias para repetidoras en algunas regiones, incluida la RM [I, resumen de buscador; PDF no legible, vigencia sin verificar] |
| Trámite | Ninguno para el usuario; el importador pone el QR [V] | Permiso por resolución exenta, 10 años, memoria técnica firmada [V] |
| Recomendación para grúa | No [I] | Sí, canal dedicado [I] |

### 3. La grúa y la radio: qué se pide y qué significa para Alertín
| Requisito | Fuente | Marca |
|---|---|---|
| Probar en sitio el equipo de transmisión de señales antes de operar, para que la transmisión sea «effective, clear, and reliable» | 29 CFR 1926.1420(a), OSHA | [V] |
| Canal dedicado; excepción: varias grúas y señaleros pueden compartir uno para coordinarse | 1926.1420(b)(1) | [V] |
| Recepción del gruero manos libres | 1926.1420(c) | [V] |
| Comunicación bidireccional operador-rigger = control crítico; protocolo escrito, pruebas punto a punto, radios con carga y baterías de respaldo, asignación de frecuencia, prohibir celulares y música, silencio radial en emergencias | Codelco SIGO-ECC-003-10 (2021), CCP1 | [V, minería; aplicable a obra por analogía, I] |
| «Se cuenta con sistema de comunicación entre operador de grúa torre y rigger» en la lista de chequeo | Guía de Apoyo Preventivo Grúas Torre (Polpaico), que cita NCh 2438 | [I, snippet de buscador; PDF no descargable] |

Qué hace Alertín con esto:
- **Nunca transmite** en el canal de la grúa, ni en el de emergencia de la obra si existe [regla de diseño].
- **Tampoco escucha y transcribe** el canal de la grúa para dar instrucciones: un error de transcripción ahí no tiene uso legítimo y Alertín no reemplaza al señalero (ver regla «solo lectura» en `grua-torre-regulacion-operacion`) [I].
- Si la obra pide que Alertín «oiga» la grúa para registro, se discute con prevención y revisión legal antes; por defecto no [I].
- En la configuración, el canal de la grúa queda en una **lista negra** del software y, si es posible, fuera de la memoria de la radio de Alertín (la radio solo tiene programado su canal) [I, diseño].

### 4. Técnica del puente radio ↔ IA
**Arquitectura mínima** [I salvo lo marcado]:
```
radio portátil (canal Alertín) ──K1──> interfaz USB (tarjeta de sonido + PTT) ──USB──> mini PC / Raspberry Pi
   RX: audio del parlante → entrada de micrófono → detector de voz → ASR → LLM de Alertín
   TX: texto de Alertín → TTS → salida de audio → entrada de micrófono de la radio, con PTT por GPIO/CM108
```

| Pieza | Opción | Notas | Marca |
|---|---|---|---|
| Conector | **Kenwood K1 (2 pines: 3,5 mm + 2,5 mm)**, el de Baofeng, Kenwood, Wouxun, TYT, AnyTone | Lleva parlante, micrófono y PTT en dos plugs; **el PTT comparte contacto con el micrófono** (se activa cerrando a masa) | [V, README AIOC: «PTT/UART contact … connected to the same TRS contact»]; asignación exacta de pines [I: los cables comerciales no coinciden entre sí, verificar con multímetro] |
| Interfaz | **AIOC** (All-In-One-Cable, abierto): aparece como tarjeta de sonido USB, puerto serie y PTT tipo CM108 | Hardware v1.2 (25-sep-2025), niveles de línea o micrófono ajustables, entrada COS | [V, github.com/skuep/AIOC]; costo de placas ≈ USD 60 por 5 unidades sin impuestos ni envío [V, README (proyecto)] |
| Interfaz alternativa | Cable K1 a 3,5 mm + tarjeta de sonido USB barata con VOX de la radio | Lo más barato, lo peor para PTT (ver VOX) | [V, foro Digirig (usuario)]; [I] calidad |
| PTT por GPIO | GPIO de Raspberry Pi → optoacoplador → contacto PTT del K1 | El opto aísla masas (evita lazo de tierra y zumbido) y protege el GPIO, que es de 3,3 V sin protección | [V, Dire Wolf «Raspberry Pi APRS» v1.8 sep-2025, §3.3.4 y ejemplo de interfaz con «PTT opto-isolator to break up ground loop»] |
| PTT por chip de audio | GPIO del chip CM108/CM119 de la tarjeta USB | «Solución ordenada: todo va por un solo cable USB» | [V, Dire Wolf User Guide v1.8 oct-2025] |
| Limitador de transmisión | Temporizador por hardware (CMOS 555) que corta a ≈10 s, más el *time-out timer* de la radio | Evita una radio «pegada» transmitiendo y bloqueando el canal | [V, circuito sugerido en Raspberry-Pi-APRS §3.3.4]; TOT de la radio [I] |
| Software | Dire Wolf (módem), AllStarLink o un script propio en Python con detector de voz + ASR + TTS | Dire Wolf y AllStarLink probados con AIOC | [V, README AIOC] |

**VOX vs PTT cableado.** El VOX de la radio mantiene el transmisor encendido ≈0,5 s después de que termina el audio (en un portátil popular, 500 ms por defecto y 250 ms como mínimo); Dire Wolf recomienda evitarlo salvo que corte en menos de 50 ms [V, User Guide v1.8 §9.2.15.1]. Para voz es tolerable, pero además el VOX **se come la primera sílaba** y puede dispararse con el ruido de la obra [I]. **Para Alertín: PTT cableado (GPIO u CM108) con aislamiento, nunca VOX.**

**Recepción y transcripción.** El audio de radio es de banda angosta, con compresión, chasquidos de squelch y ruido de fondo [I]. La mejor referencia pública es el control de tránsito aéreo: Whisper-small sin ajuste tiene **63,32 % de WER** en el corpus ATCO2 y baja a **22,69 %** ajustado con audio real del dominio [V, Bagat et al., arXiv 2606.21340, Tabla 1]; con ajuste fino específico (distil-Whisper + LoRA, ≈70 h de radio aeronáutica) se reporta 3,86 % [V, arXiv 2503.22692]. No se encontró ningún estudio de reconocimiento de voz sobre radio de obra ni en español de Chile [I, búsqueda 27-nov-2026]. Supuesto de trabajo: **sin ajuste, Alertín va a entender mal una parte importante de lo que oiga por radio** [I], y además el ASR puede inventar frases en silencios (ver `vlm-parte-diario-obra`).

**Half-duplex.** La radio no escucha mientras transmite: si alguien habla mientras Alertín habla, se pierde [I]. Alertín debe esperar canal libre (squelch cerrado + un margen), hablar poco y soltar [I].

**Latencia** [I, estimación sin medición propia]: fin de la frase del usuario → detección de silencio (0,5-1 s) → ASR (0,3-2 s) → LLM (0,5-3 s) → TTS (0,3-1 s) → PTT + primera sílaba (0,2-0,5 s). Total esperable **2-7 s** por turno. En radio eso se siente largo; conviene un acuse corto inmediato («Alertín, recibido») y la respuesta después [I].

**Costo de un prototipo** [I, precios de referencia sin cotizar]: radio FRS con QR 30-80 mil CLP el par; interfaz AIOC o equivalente 20-50 USD; Raspberry Pi 5 o mini PC 80-200 USD; total de hardware bajo 300 USD más ASR/LLM/TTS en la nube o local. **Con radio profesional bajo permiso** (para conversar en el canal de la obra) se suma la radio del mismo modelo que la flota y la inclusión del equipo en el permiso de la constructora [I].

### 5. Riesgos
| Riesgo | Por qué | Mitigación | Marca |
|---|---|---|---|
| Interferir comunicaciones de seguridad | Transmisión pegada, VOX disparado por ruido, Alertín hablando sobre el señalero | Canal propio, PTT cableado, limitador ≈10 s, lista negra del canal de grúa, esperar canal libre | [I; limitador V] |
| Canal abierto | En FRS cualquiera con una radio de retail escucha; el subtono (CTCSS/DCS) **no cifra**, solo filtra lo que se oye | Nunca nombres con faltas, RUT, montos, claves, direcciones de clientes ni datos de salud por radio | [I] |
| Datos personales | Grabar o transcribir voces de trabajadores es tratar datos personales; la ficha de videovigilancia recomienda «sin audio» en cámaras | No guardar audio crudo por defecto; transcribir solo lo dirigido a Alertín; revisar con revisión legal (Ley 19.628 hoy, 21.719 desde el 15-oct-2027) | [V regla en `videovigilancia-laboral-dt-ley21719`; I aplicación a radio] |
| Ruido y errores de ASR | WER alto en radio sin ajuste | Confirmar por radio lo entendido («Entendí: 3 camiones de hormigón a las 14:00, ¿confirmas?»); cifras al parte solo con confirmación escrita | [V cifras ATC; I mitigación] |
| Latencia | 2-7 s por turno | Acuse corto inmediato, respuestas de una frase | [I] |
| Equipo no conforme | Radio FRS 2 W, GMRS, PMR446, antena externa | Comprar con QR Subtel; no modificar antena | [V norma; I casos] |
| Instrucción de seguridad | Que alguien tome lo que dice Alertín como orden de izaje o de acceso a zona | Alertín no da órdenes de maniobra; frases de información, no de mando | [I, regla de diseño] |

### 6. Reglas de habla de Alertín por radio (propuesta)
1. Canal propio, nunca el de la grúa ni el de emergencia; si la obra declara silencio radial, Alertín calla.
2. Se identifica al empezar: «Aquí Alertín».
3. Una idea por transmisión, menos de 10 segundos.
4. Cifras dichas de dos maneras cuando importa («catorce, uno-cuatro») y pide confirmación.
5. Nunca datos sensibles: nombres asociados a faltas, salud, sueldos, RUT, claves, montos de contrato.
6. Nunca órdenes de maniobra, de acceso a zona de exclusión ni de izaje.
7. Lo que oye por radio es [sin verificar] hasta confirmación escrita.

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «¿Puedo comprar estos walkie-talkies PMR446 que vienen de España?» → No calzan con la norma chilena de uso libre; buscar FRS de 22 canales con QR Subtel y 0,5 W.
- «¿Necesito permiso Subtel para las radios de la grúa?» → Si son FRS de uso libre, no hay trámite, pero el canal es compartido y sin protección; para la grúa se recomienda radio profesional con permiso de servicio limitado y canal dedicado.
- «Alertín, avisa por radio que llegó el camión de hormigón» → Lo dice en su canal propio, con frase corta, sin nombres ni montos.
- Alerta: «La radio de Alertín está programada con el canal de la grúa» (validación de configuración).
- Alerta: «Transmisión de Alertín superó 10 s: corte por limitador» (registro técnico).
- Alerta: «Radio sin código QR en el inventario de equipos» (bodega/prevención).

## Errores comunes y trampas
- **«FRS es libre en todo el mundo, sirve cualquier walkie de Amazon»**: en Chile el límite es 0,5 W p.i.r.e. en los 22 canales; las FRS de EE. UU. llegan a 2 W en 15 canales y las GMRS a 5 W o más.
- **«PMR446 es libre en Chile»**: no figura en la norma.
- **«El subtono hace privado el canal»**: no; solo silencia lo que no tiene el mismo tono.
- **«Pongámosle una antena más grande a la radio de Alertín para que llegue al piso 20»**: en uso libre la antena debe ser fija al gabinete; para alcance, radio con permiso y repetidora.
- **Usar el VOX de la radio para el puente**: corta sílabas, se dispara con ruido y deja el transmisor encendido ≈0,5 s.
- **Confiar en la transcripción de radio**: 63 % de WER sin ajuste en radio aeronáutica; en obra, sin datos, hay que suponer peor.
- **Confundir «certificación Subtel» con QR**: desde 2025 los walkie-talkies no se certifican; el importador pone el QR que remite al informe de ensayo.
- **Citar una norma chilena de «canal exclusivo de grúa»**: no se encontró; lo que existe es OSHA 1926.1420, el estándar Codelco y la práctica.

## Fuentes (URL, fecha de consulta)
1. Res. Ex. 1.247 (Subtel), 3-jul-2026, modifica y refunde la Res. Ex. 1.985/2017, norma técnica de equipos de alcance reducido; art. 1 a), arts. 2-5 y considerandos. https://www.bcn.cl/leychile/navegar?idNorma=1225920 (JSON nuevo.leychile.cl, 27-nov-2026) [T1]
2. Res. Ex. 1.985 (Subtel), 6-oct-2017, versión con notas de Res. 855/2019 y 737/2025. https://www.bcn.cl/leychile/navegar?idNorma=1109333 (27-nov-2026) [T1]
3. Subtel, texto refundido Res. 1.985/2017 con Res. 855/2019 (PDF), art. 3. https://www.subtel.gob.cl/wp-content/uploads/2019/10/Refundido_Res_1985_de_2017_2_855_2019.pdf (27-nov-2026) [T1]
4. Ley 18.168, General de Telecomunicaciones, arts. 3 c), 8 y 9. https://www.bcn.cl/leychile/navegar?idNorma=29591 (27-nov-2026) [T1]
5. ChileAtiende, «Normativa de equipos de alcance reducido», ficha 18375. https://www.chileatiende.gob.cl/fichas/18375 (27-nov-2026) [T1]
6. ChileAtiende, «Permiso de servicio limitado para necesidades específicas de telecomunicaciones», ficha 3832. https://www.chileatiende.gob.cl/fichas/3832 (27-nov-2026) [T1]
7. 47 CFR 95.563 y 95.567 (FRS) y 95.1763/95.1767 (GMRS), eCFR versión 1-nov-2026. https://www.ecfr.gov (API, 27-nov-2026) [T1, EE. UU.]
8. 29 CFR 1926.1420, «Signals: radio, telephone or other electronic transmission of signals». https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.1420 (27-nov-2026) [T1, EE. UU.]
9. Codelco, SIGO-ECC-003-10 «Gestión de controles críticos: pérdida de control maniobras de izaje», v00, 28-oct-2021, CCP1. https://www.sigweb.cl/wp-content/uploads/2011/08/SIGO-Gestion-de-Controles-Criticos-Perdida-de-control-maniobras-de-izaje.pdf (27-nov-2026) [T2, minería]
10. Hytera, caso «Chile SalfaCorp 2011» (Costanera Center). https://www.hytera.com/br/industries/case-study/commercial/Chile-SalfaCorp-2011.html (27-nov-2026) [vendedor]
11. Dire Wolf User Guide v1.8 (oct-2025), §2 opciones de PTT y §9.2.15.1 «Should I use wired PTT or VOX?». https://github.com/wb2osz/direwolf/blob/master/doc/User-Guide.pdf (27-nov-2026) [T2, documentación técnica]
12. Dire Wolf «Raspberry Pi APRS» v1.8 (sep-2025), §3.3.4 GPIO y limitador 555. https://github.com/wb2osz/direwolf/blob/master/doc/Raspberry-Pi-APRS.pdf (27-nov-2026) [T2]
13. AIOC (All-In-One-Cable), README, hardware v1.2. https://github.com/skuep/AIOC (27-nov-2026) [T2, proyecto abierto]
14. Bagat, Zhang, Yamagishi et al., «Synthetic Audio Generation Framework for Air Traffic Control Speech Recognition», arXiv 2606.21340, Tabla 1. https://arxiv.org/abs/2606.21340 (27-nov-2026) [T1 preprint]
15. Mirzaei et al., «Enhancing Aviation Communication Transcription: Fine-Tuning Distil-Whisper with LoRA», arXiv 2503.22692. https://arxiv.org/abs/2503.22692 (27-nov-2026) [T1 preprint]
16. Zuluaga-Gómez et al., «ATCO2 corpus», arXiv 2211.04054. https://arxiv.org/abs/2211.04054 (27-nov-2026) [T1 preprint]
17. Foro Digirig, «BTECH APRS-K1 audio cable» (diferencias de pinout entre cables K1). https://forum.digirig.net/t/btech-aprs-k1-audio-cable/2621 (vía buscador, 27-nov-2026) [T3]

## Temas nuevos que abrió esta ficha (para el backlog)
- `asr-radio-obra-espanol-chile` — medir WER de ASR sobre audio de radio FRS en obra (ruido, jerga, cifras) con 30-50 grabaciones consentidas; ajuste fino.
- `permiso-subtel-servicio-limitado-radios-obra` — costo, plazos y estado real de factibilidad de frecuencias UHF/VHF y repetidoras en la RM; quién es titular (constructora o arrendador).
- `protocolo-comunicaciones-izaje-obra` — protocolo escrito de radio para grúa torre en edificación (prueba punto a punto, silencio radial, palabras de PARADA), adaptado del estándar minero.
- `tts-voz-radio` — inteligibilidad de la voz sintética por radio de banda angosta (velocidad, ecualización, prueba con trabajadores).
