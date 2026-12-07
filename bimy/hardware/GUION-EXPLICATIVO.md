# Guion explicativo · cómo se construye la radio inteligente de BIMY

**ORBI (casa ORBI) · 28-nov-2026 · v0.1 · borrador para `marketing` (skill `video-mbc`, motor HyperFrames).**
Antes de animar: `motion-mbc/MOTION.md` y el `frame.md` de la marca. Todo video MBC es 3D (three.js + GLB). Voces
ElevenLabs de los agentes según «voces oficiales v4» (motion-mbc#15): **no** inventar IDs. Narra **BIMY** (producto);
**ORBI** entra en las partes técnicas. Fuente técnica: `RADIO-INTELIGENTE.md` y `CATALOGO-DISPOSITIVOS.md`.

**Reglas del guion.**
- Estado honesto en pantalla: «prototipo» o «en diseño», nunca «ya disponible».
- **Nunca** «reconoce tu voz», «previene accidentes», «siempre conectado en el subterráneo», «gemelo digital»
  (`PLAN.md` §1; research 10 de `legal`: nada de voz biométrica).
- Nunca alguien usando la radio para guiar una carga de la grúa.
- Imágenes de personas reales solo con OK; para Bicho, solo las vistas sin rostros del repo y su estilo de marca.
- Estilo visual: Cristal claro (fondo crema con manchas, vidrio, tinta `#1D1D1F`), con logo y acento de BIM.

---

## A. Video corto · ~2 min · «La radio que sabe con quién habla»

| # | Tiempo | En pantalla | Voz (BIMY salvo que diga otra cosa) |
|---|---|---|---|
| 1 | 0:00-0:10 | Plano 3D de una obra en altura al amanecer; un capataz en piso 8 saca su walkie-talkie | «En la obra todo se conversa por radio. Pero la radio no sabe nada de tu obra.» |
| 2 | 0:10-0:22 | La BIMY Radio gira sobre fondo crema; el anillo de luz respira en azul | «Esta sí. Aprietas, preguntas y te responde BIMY.» |
| 3 | 0:22-0:38 | Primer plano: la tarjeta de la obra se acerca a la radio; aparece «Pedro · Capataz · Frente B» | «Al empezar el turno, acercas tu credencial o marcas tu PIN. Desde ahí, BIMY sabe con quién habla y qué puede contarte.» |
| 4 | 0:38-0:58 | Pantalla partida: capataz y administrador hacen la misma pregunta; dos respuestas distintas salen como burbujas de vidrio | «Al capataz le responde lo de su frente. Al administrador, además, el costo. Cada uno ve lo que le corresponde.» |
| 5 | 0:58-1:15 | Flujo de datos animado: radio → nube → pasarela de BIMY → modelo BIM; vuelve como voz a la radio y como plano al WhatsApp | «Lo corto te lo dice por la radio. El plano te llega a tu WhatsApp. Nada sensible se dice en voz alta.» |
| 6 | 1:15-1:32 | Corte de la torre: bajamos al subterráneo -3; la radio pasa a naranja «en cola»; al subir, a verde | «¿Sin señal en el subterráneo? Guarda tu pregunta y la envía apenas puede.» |
| 7 | 1:32-1:48 | Explosión rápida de piezas (carcasa, batería, placa, micrófonos, parlante, botón, anillo) | ORBI: «Por dentro: un computador diminuto, dos micrófonos que limpian el ruido, un chip que guarda la identidad de la radio y un botón que se usa con guantes.» |
| 8 | 1:48-2:00 | Radio sobre la losa, rótulo «Prototipo · Hack CChC, diciembre 2026»; logo BIM | «BIMY Radio. Tu obra, a un botón. Estamos construyendo el prototipo.» |

---

## B. Video largo · ~5 min · «Cómo se construyen los ojos y la voz de BIMY»

### Parte 1 · El problema (0:00-0:35)

| # | Tiempo | En pantalla | Voz |
|---|---|---|---|
| 1 | 0:00-0:15 | Obra 3D en movimiento; burbujas de radio por todas partes; un plano en papel que se moja | BIMY: «Una obra produce miles de preguntas al día. Las respuestas están en planos, especificaciones y programas que nadie lleva encima.» |
| 2 | 0:15-0:35 | Aparecen los cinco dispositivos alineados en vidrio: Radio, Cam Pluma, Cam Terreno, Bicho, robot a medida | «Por eso le damos a BIMY voz y ojos. Te mostramos cómo se construyen.» |

### Parte 2 · La radio, pieza por pieza (0:35-2:30)

| # | Tiempo | En pantalla | Voz |
|---|---|---|---|
| 3 | 0:35-0:55 | Tres radios lado a lado: walkie común, radio comercial con app, BIMY Radio; etiquetas «canal abierto», «licencia mensual», «nuestra» | ORBI: «Probamos tres caminos. La radio común: todos oyen todo y no sabe quién habla. La radio comercial: funciona, pero no es nuestra. Elegimos construir la propia, y además escuchar las radios que la obra ya tiene.» |
| 4 | 0:55-1:20 | Explosión 3D lenta; cada pieza se ilumina con su rótulo: «ESP32-S3: el computador», «2 micrófonos», «parlante», «botón PTT», «anillo de luz», «lector NFC», «chip de identidad», «batería», «módem 4G», «LoRa» | ORBI: «Cada pieza tiene un trabajo. El computador graba y comprime. Los micrófonos separan tu voz del ruido de la betonera. El chip de identidad guarda una llave que nunca sale de la radio.» |
| 5 | 1:20-1:40 | Diagrama de bloques del documento técnico (§2.3) dibujándose línea a línea | ORBI: «Así se conectan por dentro. Todo cabe en una carcasa impresa, que después pasa a inyección.» |
| 6 | 1:40-2:00 | Secuencia de turno: acta de entrega, tarjeta, PIN; rótulo «sin biometría · sin grabar el canal · el audio se borra al transcribir» | BIMY: «La radio se asigna a la obra y tú la activas con tu tarjeta o tu PIN. No grabamos el canal: solo escucho cuando me hablas, y el audio se borra apenas lo paso a texto.» |
| 7 | 2:00-2:20 | Flujo: radio → gateway de obra → Metabuild Agents → pasarela MCP → Metabuild BIM y el software de la obra; candados en la pasarela con roles | BIMY: «Tu pregunta pasa por una sola puerta, que decide qué puedo ver según tu rol. Yo nunca veo lo que no te corresponde.» |
| 8 | 2:20-2:30 | Firmware nuevo bajando a la radio; anillo arcoíris; una versión falla y vuelve a la anterior | ORBI: «Se actualiza por el aire, firmada por nosotros. Si una versión falla, vuelve sola a la anterior.» |

### Parte 3 · La cámara bajo la pluma (2:30-3:30)

| # | Tiempo | En pantalla | Voz |
|---|---|---|---|
| 9 | 2:30-2:50 | Grúa torre 3D; zoom a la pluma; se montan cámara, panel solar, batería y antena; rótulo «la instala la empresa de la grúa, con la grúa detenida» | ORBI: «En la pluma van dos cámaras, con energía solar propia. No tocan el control de la grúa y las instala la empresa de la grúa.» |
| 10 | 2:50-3:15 | Vista cenital de la losa: zonas que pasan de moldaje (gris) a fierro (naranja) a hormigón (azul), superpuestas al plano BIM | BIMY: «Desde arriba veo la losa: cuánto tiene moldaje, cuánto fierro, cuánto está hormigonado. Lo comparo con el modelo y te propongo el avance. Tú lo apruebas.» |
| 11 | 3:15-3:30 | Imágenes reales de monitoreo y sensores (cámara PoE, gateway, sonda de temperatura de losa) en placas de vidrio; rótulo «en diseño» | BIMY: «Las alertas se calculan en la obra. A internet sube solo el aviso.» |

### Parte 4 · Cámaras en terreno (3:30-3:55)

| # | Tiempo | En pantalla | Voz |
|---|---|---|---|
| 12 | 3:30-3:55 | Recorrido con cámara 360 en casco por un depto en terminaciones; bodega con marcadores ArUco y conteo; rostros difuminados | BIMY: «En los pisos, alguien recorre con una cámara 360 en el casco antes de cerrar cielos. En bodega, cámaras fijas cuentan materiales. Miro zonas, no personas.» |

### Parte 5 · Bicho y los robots a medida (3:55-4:40)

| # | Tiempo | En pantalla | Voz |
|---|---|---|---|
| 13 | 3:55-4:20 | Cambio a la marca de Bicho (fondo crema, logo del ojo con curita); fotos reales del repo sin rostros: chasis, celdas 18650, sensor de flujo óptico; gemelo 3D | Narración con la voz y el tono de Bicho, si el equipo team-39 lo aprueba: «Bicho es un robot que se programa solo. Si no sabe algo, escribe su código, lo prueba y, si falla, vuelve atrás.» |
| 14 | 4:20-4:40 | Bicho recorriendo la maqueta de obra; luego bocetos de robots a medida sobre la planta | BIMY: «En la obra, Bicho es un ojo más. Y si tu tarea se repite, diseñamos contigo el robot que la hace.» |

### Parte 6 · Cierre (4:40-5:00)

| # | Tiempo | En pantalla | Voz |
|---|---|---|---|
| 15 | 4:40-4:52 | Los cinco dispositivos en fila con su estado: «Prototipo», «En diseño», «A medida» | BIMY: «Esto es lo que estamos construyendo, con su estado real.» |
| 16 | 4:52-5:00 | Logo Metabuild BIM; «Una persona aprueba. Todo queda registrado.» | BIMY: «BIMY propone. Tú decides.» |

---

## Recursos que hacen falta

| Recurso | De dónde | Estado |
|---|---|---|
| GLB de la BIMY Radio (cerrada y en explosión) | `desarrollador-xr` desde el diseño de carcasa de la v0 | No existe |
| GLB de grúa torre, losa y torre con subterráneos | Biblioteca 3D de videos MBC / `desarrollador-xr` | Por revisar |
| Fotos reales de Bicho sin rostros | Repo de Bicho: `docs/robot/`, `contexto/medios/` | Existen; usar con OK del equipo |
| Imágenes reales de cámaras, gateway y sondas | Fotos propias al comprar (no de catálogo de proveedor) | Después de las compras |
| Voces de BIMY y ORBI | Voces oficiales v4 | Existen; falta OK de Sol según registro interno |
