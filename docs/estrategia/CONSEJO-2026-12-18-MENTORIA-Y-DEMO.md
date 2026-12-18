# Consejo estratégico · Alertín después de la mentoría · ¿qué forma de producto llevamos a la demo? · 2026-12-18

Viernes 18-dic-2026, ~20:30. Hack CChC 2026 (18-20 dic, track obra). Demos: domingo 20, 09:30. Plazo del consejo: 35 min.
Proyecto del equipo Alertín (Rodrigo, Martín, Vicente). El consejo recomienda; **decide el equipo**.

**Convocados (6), voto a ciegas en paralelo, todos con el mismo modelo (Opus 5.5):** IA y voz · hardware y
dispositivo · obra y BIM · mercado y competencia (investigación) · legal (agente de IA, no abogado) · factibilidad
técnica en 36 h (auditoría de código). Preside y redacta: presidencia del consejo (no vota).

**Evidencia común:** transcripción de la mentoría con el mentor de Melón (proveedor de hormigón) y de la reunión
interna posterior (18-dic, Granola) · este repo en `dev` (`65eb880`): `CLAUDE.md` (reglas 1-15), `pitch/GUION-DEMO.md`,
`docs/arquitectura/*`, `DECISIONES-CONSEJO-2026-12-08.md`, `equipo/ORGANIGRAMA-Y-ROLES.md` · ficha cargada en la
plataforma del hack (problema, solución, avance) · registro de sesiones de trabajo del 6 al 17-dic (2 consultas): la
plataforma BIM de la obra ya expone para Alertín escrituras `avance/`, `incidencia/`, `peligro/`, `foto/` y una
bitácora de terreno con sondeo de 4 s, medida en 2-5 s en local, sobre una obra ficticia de prueba.

**Criterios (100):** impacto en el jurado y diferenciación 30 · factibilidad en 36 h con el hardware que hay 25 ·
privacidad, legalidad y confianza 20 · responde las objeciones del mentor 15 · identidad y trazabilidad 10.

---

## Resumen en 5 líneas
1. **Recomendación: opción 3, híbrido.** Un oyente pasivo en UN canal crítico (grúa-rigger) genera alertas tempranas; el
   módulo identificado con tarjeta es el único que **ejecuta** acciones, siempre con el «sí» de una persona.
2. **Votación: clara y unánime con condiciones** (A 0 · C 6 · R 0 · riesgo medio 3,0). Los 6 la eligieron como su opción.
3. **Condición común:** la regla 8 del repo, el aviso de privacidad, el pitch y la ficha cambian **el mismo día**
   (antes del domingo 09:00). Si no, la demo contradice lo que el equipo dice que hace.
4. **Demo:** viento en el canal de la grúa → alerta → el jefe de terreno, con su tarjeta, suspende el izaje y reprograma
   el camión de hormigón → cambia una incidencia en la plataforma BIM de la obra y sale el WhatsApp al proveedor.
5. **Camino crítico:** radio receptora → cable → laptop → paso a texto → detector → WhatsApp. Valla: **sábado 14:00**.

---
## A. Análisis completo de la mentoría

Fuente: transcripción Granola de la mentoría del 18-dic (micrófono de Rodrigo, hablantes sin separar; desde «Bien,
tengo preguntas» habla sobre todo el mentor). Gravedad para el jurado: **Alta** (puede tumbar la demo o el puntaje de
valor de uso) · **Media** (pregunta probable, se responde con una frase preparada) · **Baja** (matiz).

| # | Qué dijo el mentor (paráfrasis) | Gravedad | Respuesta preparada (una o dos frases, para decir en voz alta) |
|---|---|---|---|
| 1 | **El 80 % de las obras trabaja con Excel o planillas**, sin software con API; ERP propios o a medias; cada administrador ordena su obra «a la buena o a la mala». ¿Para quién es esto? | Alta | «Alertín no necesita un software caro: el primer conector es la planilla que la obra ya tiene (Google Sheets o Excel en Drive) y la plataforma BIM de la obra cuando existe. En la demo mostramos los dos: la acción cae en la plataforma y se refleja en la planilla de avance.» Implementación: una plantilla de planilla mínima (partida, piso, eje, %, fecha, quién) es parte del piloto. |
| 2 | **Foco: elijan UN dolor.** Seguridad o productividad («todo es plata»); propone el **avance real diario** porque hoy llega a fin de semana. Ojo con la competencia que ya está ahí. | Alta | «Elegimos un dolor: lo que se dice por radio en el izaje y el hormigonado y nunca llega al sistema. De ahí salen dos cosas medibles: alertas tempranas de seguridad en el canal de grúa y avance del día cuando el capataz lo reporta.» El pitch deja de enumerar cámaras, lentes, bodega y reuniones. |
| 3 | **¿Por qué un dispositivo propio** si se puede escuchar la radio existente o una central que oye los 5 canales? Barrera de entrada baja con la radio de ellos. | Alta | «Las dos cosas, con roles distintos: un receptor fijo escucha UN canal crítico (grúa) sin tocar las radios de nadie, barato; el módulo personal con tarjeta existe solo para quien da órdenes que cambian sistemas. Escuchar alerta; identificarse permite actuar.» |
| 4 | **Identidad y riesgo de instrucciones falsas**: si escuchas la central no sabes quién habla; alguien puede pedir tonteras o dar avances falsos. NFC se roba. | Alta | «Lo que se escucha en el canal solo genera alertas, nunca cambia un sistema. Toda acción que cambia algo (avance, cancelar un camión) exige tarjeta NFC + cargo en la matriz de permisos + confirmación de una persona por WhatsApp. La tarjeta prueba posesión; la confirmación prueba persona.» |
| 5 | **Cobertura y prohibición de celulares**: si en la losa no se puede sacar el teléfono, ¿a dónde llega el plano? ¿Señal de datos o wifi? | Media | «En zona sin celular, Alertín responde corto al oído y deja el detalle en el WhatsApp para cuando la persona sale de la zona, o se lo manda al jefe de terreno. El módulo habla con un gateway en la caseta por wifi o LoRa; no depende de la señal del trabajador.» |
| 6 | **El agente tiene que ACTUAR, no solo responder**: subir el avance al 45 %, cancelar el camión de hormigón y que me llamen, mandar un correo. | Alta | Se responde con la demo: el agente cambia el estado de un elemento en la plataforma BIM de la obra, crea una incidencia y deja listo el correo/WhatsApp al proveedor de hormigón para reprogramar el camión; una persona aprueba con un toque. Cambia la regla 6 del repo (solo lectura) por «escribe como propuesta con aprobación». |
| 7 | **Ruido, chilenismos y falsos positivos**: «no van a entender nada porque hablan mal»; si alertas por algo que no pasó por la radio, falsos positivos. | Media | «Transcribimos con vocabulario de obra y glosario propio, y solo alertamos cuando coinciden dos señales (palabra de riesgo + contexto: viento, zona, carga) con confianza mínima; bajo el umbral la alerta queda como "para revisar", no suena. Medimos falsos positivos en el piloto.» |
| 8 | **Costo del piloto**: si tengo que comprar 30 equipos e invertir para probar, es difícil. Piensen en algo con mayor viabilidad. | Media | «Piloto de 30 días con un receptor por obra en el canal de la grúa + 3 módulos para jefe de terreno, capataz de obra gruesa y prevencionista. Sin cambiar radios.» (Cifra en pesos: no se dice hasta tener cotización.) |
| 9 | **Idea nueva: escuchar la radio para detectar incidencias antes de que ocurran** (despunte botado en zona no designada que hizo ceder el terreno; viento en el canal grúa-rigger), como la startup de detección temprana de robos (mecheros) que conoció en el centro de innovación UC. | Alta (es la oportunidad) | Es la diferenciación: cámaras ven lo que ya pasó; la radio dice lo que **está por pasar** («hay 30 km/h, la carga va a pendular», «bótenlo ahí nomás»). El equipo la adopta en UN canal: grúa-rigger. |
| 10 | **Sabotaje**: trabajadores que tiran tallas por radio o un guardia enojado; cómo incentivar que no lo saboteen. | Media | «El oyente no evalúa personas ni rankea a nadie (regla 15): alerta sobre la operación, no sobre quién la dijo. Aviso visible y acordado con el comité paritario; el canal ya es comunicación de trabajo. Si el trabajador gana algo (menos preguntas repetidas, su avance cuenta el mismo día) no tiene razón para sabotear.» |
| 11 | (adicional) Grabar reuniones semanales y mandar la información al sistema; registrar «quién dijo qué». | Baja | Fuera de foco para el hack. Se menciona solo como «después». |
| 12 | (adicional) Su propio dolor como proveedor: el camión mixer esperando afuera pierde calidad y descuadra la frecuencia de despacho (30-45-60 min). | Media (es puente al jurado) | Se usa en la demo: el agente reprograma o avisa al proveedor cuando el hormigonado se detiene por viento. Une su dolor con el nuestro. |

### Las 3 lecciones más importantes
1. **Un dolor, no un catálogo.** El jurado va a premiar UNA historia que una obra implemente el lunes. Cortamos lentes,
   cámara fija y bodega del pitch; queda radio → alerta temprana + acción.
2. **Escuchar sirve para alertar; actuar exige identidad.** Esa separación responde al mismo tiempo «por qué dispositivo
   propio», «instrucciones falsas» y «sabotaje».
3. **Un agente actúa.** En la demo algo tiene que CAMBIAR en un sistema (estado en la plataforma BIM de la obra,
   correo o WhatsApp al proveedor), con una persona que aprueba. Responder preguntas pasa a ser el complemento.

---

## B. Mapa de canales de radio de una obra chilena de edificación en altura

**Cómo leerlo.** [V] = verificado con fuente (URL leída el 18-dic). [V*] = leído en el extracto del buscador, el PDF
no abrió: confirmar en el original antes de decirlo al jurado. [I] = inferido (experiencia de obra del equipo,
transcripción de la mentoría o deducción). Lo que cambia de una obra a otra (número de canales, quién comparte canal)
es [I]: el mentor habló de «los 5 canales que tienen hoy día» las obras, y la grúa suele tener canal exclusivo.

**Fuentes citadas.**
- F1 [V] Emol, 17-jul-2026: en Chile no hay norma única para grúas torre; la regulación está repartida (Ley 16.744,
  DS 44, DS 594, LGUC, NCh); fiscalizan DT, Seremi y DOM; las mutualidades capacitan y certifican operadores pero no
  sancionan. Precedente: grúa caída sobre 6 casas en Coquimbo con ráfagas fuertes.
  https://www.emol.com/noticias/Economia/2026/07/17/1205928/grua-coquimbo-responsabilidades.html
- F2 [V*] Guía preventiva de grúas torre (Polpaico) que cita NCh 2431, 2437 y 2438: rigger capacitado y certificado,
  comunicación operador-rigger, anemómetro en la pluma, maniobras prohibidas con viento sobre 64 km/h.
  https://polpaico.azurewebsites.net/wp-content/uploads/Guia-Apoyo-Preventivo-Gruas-Torres-OK.pdf
- F3 [V*] Codelco, estándar de izaje: la comunicación deficiente entre operador, rigger y señalero es causa de pérdida de
  control de la carga; control = comunicación bidireccional efectiva. Prohíbe celular en tareas críticas (norma interna,
  no ley). https://codelco.com/prontus_codelco/site/docs/20261124/20261124163900/sigoecc00303_rev02.pdf
- F4 [V*] Res. Ex. Subtel 1.985/2017 (equipos de alcance reducido, radios de uso libre), con modificaciones 2025 y
  2026. https://www.bcn.cl/leychile/navegar?idNorma=1109333
- F5 [I] NCh 170:2016 trae una cláusula de plazos de transporte del hormigón; el valor (se suele citar 90 min) no se
  leyó. No decir la cifra.
- F6 [I] Mentoría 18-dic: frecuencia de despacho de camiones mixer cada 30, 45 o 60 min; el camión que espera afuera
  pierde calidad y descuadra el siguiente.
- **No citar:** NCh 2728 (no apareció en ninguna búsqueda) · 72 km/h (es norma española) · un protocolo de ACHS, Mutual,
  IST o CChC específico de radios en grúa (no se encontró) · DS 594 como norma de grúas (es marco general).

### B.1 Canal por canal

| Canal | Quién habla | Qué se dice (ejemplos) | Frecuencia | Decisión o riesgo que pasa por ahí | Marca |
|---|---|---|---|---|---|
| **Grúa: operador ↔ rigger / señalero** | Operador de grúa torre, rigger, señalero, capataz de obra gruesa | «Tengo la carga», «baja lento», «para», «hay mucho viento, la carga va a pendular», «sube el balde a la losa 8» | Continua en turno (decenas de maniobras por hora) | Izaje de fierro, moldajes y balde de hormigón; carga suspendida sobre personas; suspensión por viento | Comunicación operador-rigger como control crítico [V*] F2, F3 · límite de viento lo fija el fabricante, guías chilenas citan 64 km/h [V*] F2 · contenido de las frases [I] |
| **Hormigonado: camión mixer, bomba, capataz** | Capataz de hormigón, operador de bomba, jefe de terreno, laboratorio o autocontrol; la planta del proveedor por teléfono | «Llegó el camión 3», «cono ok / rechazado», «para la bomba», «que no despachen más», «junta en eje 4» | Muy alta los días de hormigonado; nula otros días | Recibir o rechazar hormigón, parar el vaciado, pedir o cancelar camiones, junta fría | Frecuencia de despacho y pérdida de calidad: mentor [I] F6 · plazo de transporte [I] F5 · resto [I] |
| **Administración / jefe de terreno** | Administrador de obra, jefe de terreno, oficina técnica | «Cambia la secuencia», «llega el ITO a las 11», «¿qué revisión tiene la lámina?» | Media, todo el día | Cambios de programa, coordinación de subcontratos, recepciones | [I] |
| **Prevención de riesgos** | Prevencionista, capataces, comité paritario | «Detén la faena en la losa 8», «falta baranda eje D», «permiso de altura» | Media, con picos ante hallazgos | Detención de faenas, permisos de trabajo, incidentes | Marco legal DS 44 y Ley 16.744 [V] F1 · uso por radio [I] |
| **Emergencia (canal común o prioritario)** | Todos; manda prevención o jefe de terreno | «Accidente en el subterráneo», «evacuación», «incendio» | Baja, pero absoluta | Rescate, evacuación; aquí Alertín nunca habla ni reemplaza el protocolo | [I] |
| **Enfierradura** | Capataz de enfierradores, jefe de terreno, calidad | «Necesito la grúa para el fierro del muro», «listo para recibir», «faltan estribos» | Media | Recepción de armaduras antes de hormigonar | [I] |
| **Moldaje / carpintería** | Capataz de carpintería, maestros | «Moldaje listo eje 4», «descimbre losa 6», «necesito grúa» | Media | Liberar para hormigonar, descimbre (plazos) | [I] |
| **Bodega y portería / accesos** | Bodeguero, portero o guardia | «Llegó el mixer», «entra camión de fierro», «despunte para retiro» | Media | Ingreso de camiones, despachos, dónde se descarga y dónde se bota el despunte | [I]; caso del despunte en zona no designada: mentor (transcripción) |
| **Instalaciones (subcontratos)** | Eléctrico, sanitario, clima | «Corta la energía del piso 5», «pasada en losa» | Baja-media; mucho va por celular | Pasadas antes de hormigonar, cortes | [I] |
| **Terminaciones (subcontratos)** | Capataces de subcontrato | «Entrego el depto 803», «falta material» | Baja por radio; mayoría por celular o WhatsApp | Entregas parciales, posventa | [I] |

### B.2 Priorización (1 a 5; total = plata + jerarquía + tiempo)

Plata = costo de lo que se decide ahí cuando sale mal · Jerarquía = cargo de quien da las órdenes en ese canal ·
Tiempo = urgencia (segundos o minutos para reaccionar).

| # | Canal | Plata | Jerarquía | Tiempo | Total | Crítico por radio | Por qué |
|---|---|---|---|---|---|---|---|
| 1 | Hormigonado (mixer + bomba) | 5 | 4 | 5 | **14** | Sí | Hormigón rechazado, camión esperando, junta fría: plata inmediata [I] |
| 2 | **Grúa ↔ rigger / señalero** | 5 | 3 | 5 | **13** | **Sí** | Riesgo de fatalidad y de detener la obra; la comunicación es control crítico reconocido [V*] F2, F3 |
| 3 | Administración / jefe de terreno | 4 | 5 | 3 | **12** | Sí | Decisiones de mayor rango; buena parte va por celular [I] |
| 4 | Prevención de riesgos | 4 | 4 | 4 | **12** | Sí | Una detención o un incidente cierra frentes [I] |
| 5 | Emergencia | 3 | 4 | 5 | **12** | Sí | Baja frecuencia; Alertín solo escucha y registra, nunca interviene [I] |
| 6 | Bodega / portería | 3 | 1 | 4 | 8 | Sí (llegada del mixer) | Bisagra entre el proveedor y el hormigonado [I] |
| 7 | Enfierradura | 3 | 2 | 3 | 8 | Parcial | Depende de la grúa [I] |
| 8 | Moldaje / carpintería | 3 | 2 | 3 | 8 | Parcial | Depende de la grúa [I] |
| 9 | Instalaciones | 2 | 2 | 2 | 6 | No | Mayormente celular [I] |
| 10 | Terminaciones | 2 | 1 | 2 | 5 | No | Mayormente celular o WhatsApp [I] |

**Por qué la demo va en el canal de la grúa y no en el de hormigonado (el de más puntaje):** el de grúa funciona todos
los días (el de hormigonado solo los días de vaciado), tiene un riesgo que el jurado entiende en un segundo (viento con
carga suspendida), un respaldo verificable (F1-F3) y **une los dos**: cuando el viento para la grúa, se para el balde de
hormigón y hay que reprogramar el camión, que es justo el dolor del mentor.

---

## C. Decisión estratégica: votos

### Agregado (script `agregar.py`, 6 votos)

| Opción | A | C | R | Apoyo A+C | Riesgo medio | Estado | La eligieron |
|---|---|---|---|---|---|---|---|
| 1 · Módulo personal con botón + acciones reales | 1 | 5 | 0 | 100 % | 2,17 | clara (respaldo) | 0 |
| 2 · Oyente de canal solo | 0 | 2 | 4 | 33 % | 3,83 | **rechazada** | 0 |
| **3 · Híbrido: oyente en UN canal + módulo identificado que ejecuta** | 0 | 6 | 0 | **100 %** | 3,00 | **clara con condiciones** | **6 de 6** |
| 4 · No hacer nada (guion actual) | 1 | 0 | 5 | 17 % | 2,83 | rechazada | 0 |

No hubo segunda vuelta: nadie votó R a la opción 3 y la condición es la misma en los 6 votos.

### Votos por convocado (opción 3)

| Convocado | Voto | Riesgo | Condición |
|---|---|---|---|
| IA y voz | C | 3 | Oyente en radios propias con aviso; la alerta no actúa sola; ficha y regla 8 actualizadas antes del dom 09:00 |
| Hardware | C | 3 | Oyente en el laptop (no en el ESP32), un canal, LED o aviso de «escuchando», sin guardar audio crudo, plan B pregrabado probado 20 veces |
| Obra y BIM | C | 3 | Un canal, solo el equipo hablando; audio descartado; la alerta nunca escribe avance; si no pasa la valla del sáb 14:00, va en clip |
| Mercado | C | 3 | Canal declarado; acciones solo desde el módulo identificado; umbral de viento = el del fabricante, citado |
| Legal (no abogado) | C | 3 | Canal anunciado; transcripción efímera, solo se guardan eventos; sin identificar voces; la alerta propone, no sanciona |
| Factibilidad | C | 3 | El oyente de un canal pasa a ser P0; el módulo queda en NFC + botón confirmar (audio bidireccional solo si sobra tiempo) |

### Recomendación: opción 3, híbrido

- **Por qué:** es la única que responde a la vez las tres objeciones más graves del mentor: foco en un dolor (alerta
  temprana en el izaje), identidad contra instrucciones falsas (solo actúa quien pasa tarjeta y tiene el cargo) y
  agente que actúa (cambia la plataforma BIM de la obra y avisa al proveedor). Además diferencia frente a cámaras
  (ven lo que ya pasó), weavix (cambia las radios de la obra) y Procore (no escucha la obra).
- **Qué se sacrifica:** la consulta por voz «¿qué hago hoy?» como momento central, los lentes y la cámara fija; la
  promesa «no escucha el canal» (se reemplaza por «escucha un solo canal declarado»).
- **Con la opción 1 como respaldo:** si a las 14:00 del sábado el oyente no pasa la valla, se presenta la opción 1
  con el oyente en un clip grabado con hora visible y declarado.

### Condiciones (todas obligatorias)
1. **Regla 8 nueva** en `CLAUDE.md`, el aviso, el pitch y la ficha, el mismo día. Texto propuesto: «Solo capta con
   el botón apretado, salvo UN canal declarado (grúa), anunciado por voz y en cartel; transcribe en el momento, no
   guarda audio, no identifica voces».
2. **Regla 6 nueva** (hoy «solo lectura del software de obra»): «Escribe en el software de obra solo como propuesta,
   y la propuesta se ejecuta cuando una persona identificada y con el cargo permitido dice sí».
3. Lo que se oye en el canal es **dato, nunca instrucción**: una frase en la radio nunca dispara una herramienta; crea
   una alerta propuesta.
4. Reglas 9 y 10 intactas: nada transmite al canal (el optoacoplador al PTT no se usa) y nadie se identifica por la voz.
5. En el hack: solo voces del equipo, datos ficticios, radios propias. Todo lo previo al evento se declara.

### Disenso y riesgos que quedan
- No hubo votos R a la opción 3. El disenso real está en la **opción 2**: factibilidad y legal la aceptaban con
  condición (la más barata de construir; posible con actores y canal propio); los otros 4 la rechazan por identidad y
  regla 8. Queda registrado: si el módulo falla, la tentación será mostrar solo el oyente; eso es la opción 2 y no se
  recomienda sin decir en voz alta que las acciones requieren identidad.
- Riesgo medio declarado 3 en los 6 votos: el oyente es la pieza nueva y nada está medido (paso a texto con ruido,
  salida de audio de las Motorola, latencia).
- Legal: para un piloto real hace falta reglamento interno, aviso a los trabajadores y revisión de un abogado
  (Código del Trabajo art. 154 N°5, Código Penal art. 161-A, Ley 21.719 con vigencia en disputa); para la demo basta
  con canal propio, actores del equipo y aviso.

### Líneas rojas registradas
1. Ninguna acción hacia afuera (camión, correo, avance) sale del audio del canal sin tarjeta y un «sí» humano.
2. Ninguna captación sin aviso; un solo canal, declarado; sin audio crudo guardado.
3. Nadie se identifica por la voz; ninguna alerta evalúa, sanciona ni rankea personas (regla 15).
4. Nada transmite al canal ni usa radios fuera de la norma Subtel.
5. Ningún límite de norma ni cifra de precisión, ahorro o latencia sin fuente o sin medir; nunca «somos los únicos»
   (VoiceBrain, Prizym y Delphini ya escuchan radios en seguridad pública; decir «no encontramos uno para obra que
   además actúe»).
6. Nada se presenta como as-built ni como dato del edificio real de la sede: todo rotulado SIMULADO.

---

## D. Demo de 5 minutos recomendada

**Escena:** obra ficticia en la plataforma BIM de la obra. **Canal:** grúa (una radio Motorola fija en el canal como
receptora, conectada por cable al laptop). **Personas:** M = operador de grúa, R = rigger y luego capataz, V = jefe de
terreno. **Pantalla dividida:** izquierda, la plataforma BIM de la obra en el piso de la maniobra; derecha arriba, la
bitácora (qué se oyó, regla que saltó, fuente, quién confirmó, hora); derecha abajo, espejo del WhatsApp del jefe de
terreno. Cartel en la mesa con el aviso del canal.

| Tiempo | Qué pasa | Qué se ve en pantalla | Qué cambia en un sistema |
|---|---|---|---|
| 0:00-0:30 | R: el problema en una frase («lo más importante de la obra se dice por radio y se pierde») y lee el aviso: «Este canal de la grúa lo escucha Alertín para alertas de seguridad; no guarda audio, no identifica voces, las acciones requieren tarjeta». | Aviso del canal; bitácora vacía | — |
| 0:30-1:30 | **Escena 1, el oyente.** Por el canal de la grúa: M «Juan, tengo 60 en la pluma, la carga va a pendular». R: «Dale nomás, súbela al 8». | En segundos: bitácora con la frase transcrita, regla «viento con carga suspendida» y fuente (canal, hora); pin rojo de **incidencia propuesta** en la zona de izaje; WhatsApp al jefe de terreno: «Posible incidencia: viento con carga suspendida. ¿Detener izaje?» | Incidencia propuesta en la plataforma BIM de la obra |
| 1:30-2:30 | **Escena 2, la acción.** V pasa su tarjeta JEFE DE TERRENO por el módulo, aprieta el botón y dice: «Alertín, suspende el izaje en la losa 8 y reprograma el camión de hormigón de las 11 para las 12:30». Alertín: «Listo para confirmar». V toca **Sí** en WhatsApp. | La incidencia pasa de propuesta a **abierta** con autor (cargo), hora y fuente; sale un WhatsApp (o correo) al «proveedor de hormigón» (teléfono del equipo) con la reprogramación; la bitácora muestra quién confirmó | Estado de la incidencia en la plataforma BIM + mensaje enviado al proveedor ficticio |
| 2:30-3:15 | **Escena 3, identidad.** Alguien dice por el canal «cancela el camión»: solo queda como alerta, no actúa. R pasa la tarjeta CAPATAZ y pide reprogramar otro camión: «Eso lo decide el jefe de terreno; se lo propongo». | Bitácora: «instrucción oída en el canal: no ejecutada» y «denegada por cargo, propuesta enviada» | Nada se ejecuta: esa es la prueba |
| 3:15-4:00 | **Escena 4, el avance (se corta primero si falta tiempo).** Baja el viento; R con tarjeta CAPATAZ y REPORTE: «Losa 8, eje 4, moldaje listo». V aprueba. | El elemento cambia de color a ejecutado y el avance del piso sube (p. ej. 40 → 45 %, rotulado SIMULADO); fila nueva en la planilla de avance | Avance en la plataforma BIM + fila en la planilla (respuesta al 80 % en Excel) |
| 4:00-5:00 | Cierre: un dolor (lo que se dice en la grúa y no llega al sistema), escuchar alerta e identificarse actúa, piloto de 30 días con un receptor en el canal de la grúa y 3 módulos, sin cambiar radios. | Lámina final | — |

### Plan B offline
- **Audio:** el diálogo grúa-rigger actuado por el equipo, grabado en WAV, entra por la misma entrada de audio del
  laptop (o suena por una segunda radio). Se dice en voz alta que es pregrabado.
- **WhatsApp caído:** la confirmación se hace con el botón del módulo y la bitácora muestra el mensaje «en cola».
- **Plataforma BIM caída o sin red:** bitácora local + reproducción de la escena; nunca se muestra como en vivo.
- **Todo caído:** video de la demo completa grabado antes del control del sábado, con hora visible.
- Red propia (router 4G); nada depende del wifi del evento.

### Lo mínimo que hay que construir de aquí al domingo (≈ 19,5 h-persona + ensayo)

| # | Pieza | Dueño | h | Cuándo |
|---|---|---|---|---|
| 1 | Radio receptora fija en el canal de la grúa → divisor y cable a tarjeta de sonido USB del laptop; medir nivel, squelch y código CTCSS; confirmar conector de las Motorola (muchas usan 2,5 mm) | Martín | 1-2 | vie noche |
| 2 | Esqueleto en `hack/` (servidor + bitácora) | Vicente | 1,5 | vie noche |
| 3 | Detección de voz + segmentos ≤ 15 s + paso a texto con vocabulario de izaje; medir 2 proveedores con 30 frases del equipo | Vicente | 3 | sáb mañana |
| 4 | Detector: reglas (viento sobre umbral, «pendula», carga suspendida, «bótalo ahí») y, si da el tiempo, un modelo chico que clasifica los 30 s previos | Vicente | 3 | sáb mañana |
| 5 | Alerta por WhatsApp al jefe de terreno con botones Sí/No (reutiliza el kit previo de `whatsapp/`, declarado) | Rodrigo | 2 | sáb mañana |
| 6 | Conector a la plataforma BIM de la obra: `incidencia/` y `avance/` con credencial nueva de la obra ficticia (la anterior no se guardó: generar otra y revocar la vieja) | Rodrigo | 2 | vie noche / sáb |
| 7 | Acción tras el sí: mensaje al proveedor de hormigón ficticio + registro de quién confirmó | Rodrigo | 2 | sáb tarde |
| 8 | Módulo: lectura NFC + botón CONFIRMAR / REPORTE (audio bidireccional solo si sobra) | Martín | 3 | sáb |
| 9 | Regla 8, regla 6, aviso, pitch y ficha; grabar plan B y video | Rodrigo | 2 | sáb noche, antes dom 09:00 |

**Valla del sábado 14:00:** las piezas 1 → 3 → 4 → 5 pasan completas 9 de 10 veces con ruido de sala. Si no pasa, se
presenta la opción 1 y el oyente va en clip declarado.
**Orden de recorte si hay atraso:** escena 4 (avance) → consulta por voz → módulo físico (se confirma solo por
WhatsApp acreditado) → modelo de lenguaje del detector (quedan las reglas).

---

## E. Cambios a la ficha (editable hasta el domingo 09:00)

La decisión cambia el enfoque, así que la ficha cambia. Frase antigua → frase nueva.

| Campo | Frase antigua | Frase nueva |
|---|---|---|
| Problema | «En obra la información crítica viaja por radio y de palabra: la tarea del día, el avance, una alerta de seguridad, un cambio de plano.» | «En obra la información crítica viaja por radio: en el canal de la grúa se avisa que hay viento con la carga arriba, y en el de hormigonado que hay que parar el camión.» |
| Problema | «Esas conversaciones son uno de los inputs más importantes del proyecto y hoy se pierden: nadie las registra y no llegan al software de la obra.» | «Esas advertencias se pierden: nadie las registra, no llegan al software de la obra y nadie actúa a tiempo. La comunicación operador-rigger es un control crítico reconocido en los izajes.» |
| Solución | «Alertín le pone cerebro a la radio que la obra ya usa. Es un dispositivo de cintura (ESP32, micrófono I2S, lector NFC y audífono) que va junto al walkie-talkie y convierte en información útil lo que el trabajador consulta o reporta por voz.» | «Alertín le pone cerebro a la radio que la obra ya usa, en dos piezas: un oyente que escucha UN canal crítico (la grúa) y avisa antes de que ocurra un incidente, y un módulo de cintura con tarjeta NFC con el que la persona a cargo ejecuta la acción.» |
| Solución | «Solo escucha mientras se aprieta CONSULTA o REPORTE; no graba el canal.» | «El oyente escucha solo el canal declarado, con aviso por voz y en cartel; transcribe en el momento, no guarda audio y no identifica voces. El módulo solo capta con el botón apretado.» |
| Solución | «Con REPORTE informa avance por voz y Alertín lo deja como propuesta para que una persona lo apruebe. Alertín propone; una persona decide.» | «Lo que se oye en el canal solo genera alertas. Las acciones (suspender un izaje, reprogramar un camión de hormigón, subir el avance en la plataforma BIM de la obra) se piden con la tarjeta y se ejecutan cuando una persona con el cargo permitido dice sí.» |
| Solución | «Alertín consulta en solo lectura, mediante conectores MCP, las plataformas de la obra (en la demo, la plataforma de planos)» | «Alertín lee las plataformas de la obra y escribe en ellas solo lo aprobado, mediante conectores MCP (en la demo, la plataforma BIM de la obra y una planilla de avance, porque la mayoría de las obras trabaja en planillas)» |
| Avance | «conectores MCP de solo lectura, respuesta por voz y WhatsApp, flujo de REPORTE con aprobación humana y bitácora.» | «oyente del canal de la grúa (radio receptora → laptop → paso a texto → detector de incidencias), alertas por WhatsApp, acciones con tarjeta y aprobación humana sobre la plataforma BIM de la obra, y bitácora.» |
| Avance | «Falta: conectar el audio de la radio por cable (optoacoplador)…» | «Falta: conectar por cable la radio receptora al laptop, medir el paso a texto con ruido de obra, medir la latencia de punta a punta y ensayar la demo.» |

No cambia: «Privacidad por diseño: aviso al trabajador conforme a la Ley 21.719, identidad por credencial y sin
biometría.» Sigue siendo cierto con el aviso nuevo.

---

## Qué se ejecuta, quién y cuándo

| Qué | Quién | Cuándo |
|---|---|---|
| Decidir si se adopta la opción 3 | Equipo (Rodrigo, Martín, Vicente) | Vie 18, esta noche |
| Medir salida de audio de una Motorola al laptop | Martín | Vie 18, noche |
| Credencial nueva de la obra ficticia en la plataforma BIM de la obra | Rodrigo | Vie 18, noche |
| Regla 6 y 8 en `CLAUDE.md`, aviso, pitch y guion (PR aparte a `dev`) | Rodrigo | Sáb 19, antes de la valla |
| Valla del oyente | Equipo | Sáb 19, 14:00 |
| Ficha editada | Rodrigo | Antes del dom 20, 09:00 |
| Verificar en el PDF original los 64 km/h (F2) antes de decirlo | Rodrigo | Sáb 19 |

## Lo que queda sin verificar
- Salida de audio y conector de las 4 Motorola; banda en que operan (uso libre según Subtel).
- Precisión del paso a texto con ruido de obra; latencia de punta a punta (estimada 3-6 s, sin medir).
- 64 km/h (F2), estándares de Codelco (F3) y resolución Subtel (F4): leídos en extracto.
- Plazo de transporte de NCh 170 (F5) y artículos de la Ley 21.719 y del Código del Trabajo citados por legal.

## Decide el equipo
El consejo recomienda la opción 3 con las condiciones de arriba. No se envió nada a nadie y no se tocó la plataforma del
hack. Este documento va en la rama `docs/consejo-mentoria-2026-12-18` sin mergear.

*Relatoría: presidencia del consejo · 18-dic-2026.*
