# Grúa torre en Chile: regulación, permisos, operador, viento, accidentes y qué datos puede leer Alertín
Área: oficio · Fecha: 2026-11-27 · Confianza: media (OGUC, DS 44, DS 594 y Ley 21.718 leídos en el corpus legal; títulos y vigencia de las NCh verificados en el catálogo del INN el 27-nov-2026 [corregido vuelta4]; el texto de las NCh no se leyó; no se encontró límite de viento chileno verificable ni causa oficial de los accidentes de 2026) · Autor: Investigación asistida por IA · Sirve a: Alertín (preguntas y alertas de izaje), especialista openBIM (reglas sobre plano de faena y programa)

Convención: [V] = leído en la fuente el 27-nov-2026 · [V-sec] = leído en una fuente que cita o lista la norma (la norma misma no se leyó) · [I] = inferido, práctica de obra o fuente sin confirmar · «(vendedor)» = dato de un proveedor. Fusiona el tema `grua-torre-certificacion-operador`.

**Verificación vuelta 4 (27-nov-2026, revisión de código):** OGUC 5.1.3, 5.1.6, 5.8.1 y 5.8.2, DS 44 arts. 10, 18 y 60, DS 594 art. 43 y Ord. DT 2438/2014 releídos: calzan. Dos correcciones: (1) el régimen de declaración jurada vigente es el del art. 5.1.3 OGUC (DS 10 de 2025, desde el 25-abr-2026), no el artículo cuarto transitorio de la Ley 21.718, que dejó de aplicarse; (2) las cuatro NCh figuran «Vigente» en el catálogo del INN y tres de ellas son normas oficiales por decreto. El límite de viento sigue sin cifra chilena verificada. Detalle en `verificacion/2026-11-27-vuelta4.md`.

**No se repite** lo que ya está en otras fichas: umbrales generales de izaje, plan de izaje, 5 m a línea aérea y PTAR (`oficio/prevencion-riesgos-obra.md` §D-E); grúa en la secuencia de obra gruesa y ciclo de piso (`oficio/secuencia-edificio-hormigon.md` §4); perfiles ChileValora de operador de grúa torre y rigger con sus códigos (`oficio/perfiles-chilevalora-construccion.md`); cámaras de gancho y de pluma para medir avance (`research/02-vision-sensores-maquinas.md` §4). Acá va el delta: el marco legal artículo por artículo, las NCh por título, permisos municipales, viento fuera de servicio, señales, accidentes 2026 y la telemetría que Alertín podría leer.

## En una frase
En Chile no hay un reglamento único de grúas torre: la instalación se autoriza dentro del permiso de edificación con plano de radios de giro y carta de responsabilidad del montador/operador (OGUC 5.1.3 y 5.1.6), la seguridad laboral sale del art. 184 del Código del Trabajo y del DS 44/2024, la técnica de cuatro NCh de 1997-1999 (terminología, características y seguridad, montaje, operación) que solo obligan si un contrato o la carta de responsabilidad las invoca, y el límite de viento lo fija el manual de cada grúa; Alertín puede leer viento, carga y eventos de la grúa, pero nunca comandarla.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El permiso de la grúa va dentro del permiso de edificación.** La OGUC pide, para instalar la grúa, un plano de emplazamiento con los radios de giro y una carta de responsabilidad del profesional o empresa a cargo del montaje y operación «señalando las Normas Técnicas que regularán la actividad» (art. 5.1.3 n.º 2), y da por incluido en el permiso de edificación el de instalación de grúas si se adjuntaron esos antecedentes (art. 5.1.6) [V, OGUC en corpus legal]. La carta es la que vuelve exigibles las NCh en esa obra [I].
2. **Se puede instalar antes del permiso, con declaración jurada.** El art. 5.1.3 de la OGUC (texto del DS 10 de 2025, vigente desde el 25-abr-2026) habilita la instalación de la grúa como **obra auxiliar** con una declaración jurada archivada en la DOM durante la tramitación del permiso (o desde la DJ de inicio de obras), en el formulario MINVU, firmada por propietario, arquitecto y demás profesionales, con declaración de dominio y copia de la solicitud de permiso [V, corpus legal]. La DOM archiva sin revisar el contenido, previo pago de derechos, y fiscaliza después [V, Circular DDU 542 §6.5, §9.4 y §9.5, PDF leído 27-nov-2026]. [corregido vuelta4: la ficha presentaba como vigente el artículo cuarto transitorio de la Ley 21.718 («obra preliminar», mención a la Ley 19.300); ese transitorio dejó de aplicarse con el DS 10 y la DDU 542 §9.6 dejó sin efecto la DDU 515. El reemplazo no está en la ficha `ley-21826-permisos-dom-2026`, sino en el 5.1.3 OGUC y la DDU 542]
3. **Cuatro NCh de grúa torre, todas de fines de los 90 y todas vigentes** [V metadatos, catálogo INN ecommerce.inn.cl, 27-nov-2026]: NCh 2422:1997 *Terminología y clasificación* · NCh 2431:1999 *Características y requisitos de seguridad* · NCh 2437:1999 *Condiciones de operación* · NCh 2438:1999 *Requisitos de montaje*. Las tres de 1999 fueron declaradas Normas Oficiales de la República por el DS 64 (V. y U.) de 13-abr-1999 [V, LeyChile idNorma 136422]. **NCh 2458 no es de grúas** (redes y pantallas de protección, ver `prevencion-riesgos-obra`). [corregido vuelta4: antes decía «vigencia sin verificar» y solo daba por oficial la 2431]
4. **Operador: requisitos de NCh 2437, sin licencia estatal.** La DT resume NCh 2437.Of1999: 18 años, 4.º medio o equivalente, condiciones psicosomáticas adecuadas y certificado médico (vértigo, reflejos, visión, audición, psicotécnico) [V, Ord. DT 2438 de 4-jul-2014]. La DT se declaró **sin competencia** para pronunciarse sobre las empresas certificadoras y concluyó que el empleador solo debe permitir operar a quien tenga «conocimiento, destreza y experiencia necesarios, certificados por la entidad competente» (art. 184 CdT) [V, ídem]. La certificación ChileValora existe y es voluntaria (ver `perfiles-chilevalora-construccion`).
5. **El DS 594 art. 43 (licencia de conducir) no resuelve la grúa torre.** Exige licencia de la Ley de Tránsito para *conducir maquinaria automotriz* (incluye «grúas») y alarma de retroceso en grúas y camiones [V, corpus legal]; la grúa torre no se conduce por vías, así que esa licencia aplica al camión pluma y la grúa móvil, no al gruero de torre [I].
6. **DS 44/2024 obliga a dos cosas concretas con la grúa:** informar a los trabajadores el contenido sustancial del manual y fichas del fabricante, y tener un procedimiento de trabajo seguro con programa de operación y mantenimiento y control permanente de funcionamiento para máquinas con riesgo de atrapamiento o lesión (art. 10) [V, corpus]; ante riesgo grave e inminente (viento sobre el límite, grúa dañada) suspender la faena y evacuar, y cualquier trabajador puede interrumpir sus labores (art. 18) [V, corpus].
7. **Viento: manda la tabla del fabricante, y fuera de servicio la grúa debe quedar en giro libre (veleta).** El regulador británico documenta colapsos por freno de giro aplicado o parcialmente liberado al dejar la grúa fuera de servicio [V, HSE safety bulletin «Tower crane slew brakes»]. La cifra de 64 km/h que circula en Chile se atribuye a NCh 2431 en una guía de un proveedor de hormigón, sin verificar contra la norma [I]; 72 km/h (20 m/s) es la cifra típica de manuales europeos para suspender la operación, no una norma chilena [I, nota técnica CPA vía buscador].
8. **2026 tuvo dos caídas públicas sin causa oficial publicada**: Puerto Varas (19-feb, sobre la costanera, cortó tendido eléctrico, sin heridos, fiscalización DT) y Coquimbo (16-jul, durante un sistema frontal, sobre viviendas y autos, investigación de Serviu/Seremi MINVU, la constructora responde los daños) [V, prensa T2]. El viento anunciado no exime: el caso fortuito exige probar instalación, mantención y preparación correctas [V, Emol 17-jul-2026, abogados citados].

## Detalle técnico

### 1. Marco legal: quién manda en qué
| Capa | Instrumento | Qué dice sobre la grúa torre | Quién fiscaliza | Marca |
|---|---|---|---|---|
| Urbanística | OGUC art. 5.1.3 n.º 2 | Plano de emplazamiento con radios de giro + carta de responsabilidad del montaje y operación con las normas técnicas que aplicarán | DOM | [V, corpus] |
| Urbanística | OGUC art. 5.1.6 | El permiso de edificación incluye la instalación de grúas si se adjuntaron los antecedentes | DOM | [V, corpus] |
| Urbanística | OGUC art. 5.8.1 | Vecino que se sienta amenazado por grúas o andamios en el sitio vecino pide inspección de la DOM (trámite del art. 5.1.22); daños, arts. 18 y 19 LGUC | DOM; tribunales | [V, corpus] |
| Urbanística | OGUC art. 5.8.2 | Elevadores de materiales y andamios **en aceras** requieren permiso especial de la DOM, con derechos y plazo, revocable | DOM | [V, corpus]; la grúa sobre acera por analogía [I] |
| Urbanística | OGUC art. 5.1.3 inc. 1-2 (DS 10 de 2025) + Circular DDU 542 §9 | Instalación de grúas como obra auxiliar con declaración jurada archivada, durante la tramitación del permiso | DOM | [V, corpus y PDF DDU 542] [corregido vuelta4: antes citaba el art. cuarto transitorio de la Ley 21.718, sin aplicación desde el 25-abr-2026] |
| Laboral | CdT art. 184 | Deber general de protección eficaz | DT | [V, vía Ord. DT 2438/2014] |
| Laboral | DS 44/2024 arts. 10, 18 | Manual del fabricante informado, procedimiento de operación y mantención, suspensión ante riesgo grave | DT, Seremi Salud, organismo administrador | [V, corpus] |
| Sanitaria | DS 594 art. 43 | Licencia de conducir para maquinaria automotriz; alarma de retroceso en grúas móviles | Seremi Salud | [V, corpus] |
| Técnica | NCh 2422, 2431, 2437, 2438 | Terminología, seguridad, operación, montaje | Solo si contrato o carta las invoca | [V-sec títulos] |
| Minería (no obra) | DS 72/1985 Reglamento de Seguridad Minera, arts. 45 y 373 | Entrenamiento completo y operación solo por personal autorizado | Sernageomin | [V, citado en Ord. DT 2438/2014] |

Roles reportados tras Coquimbo: DT (normas laborales), Seremi de Salud (condiciones sanitarias), DOM (autoriza instalación y verifica permisos y seguros), mutualidades (capacitan y certifican operadores, sin facultad sancionatoria) [V, Emol 17-jul-2026].

**Proyecto de ley:** no se encontró un proyecto vigente específico de grúas torre (búsqueda 27-nov-2026). Una memoria de Ingeniería de Ejecución en Prevención de Riesgos de la USM (2008) ya proponía normativa regulatoria para grúas torre [V, metadatos repositorio USM; texto no leído].

### 2. Permisos municipales en la práctica
- **Derechos por ocupar Bien Nacional de Uso Público (BNUP).** Ejemplo Ñuñoa, Ordenanza N.º 26 (mod. oct-2024), art. 21: montaje y desmontaje de grúas, andamios y cierros sobre BNUP paga por m² y por día 0,08 UTM (primeros 60 días), 0,14 UTM (61-120) y 0,20 UTM (más de 120) [V, PDF municipal]. Además, en el título de tránsito cobra un «permiso operación grúa o similar» diario en UTM con tramos por horario [V, ídem]. Cada comuna fija sus montos: se consulta la ordenanza de derechos de la comuna de la obra [I].
- **Barrido de la pluma sobre la calle o los vecinos («vuelo»):** no se encontró una norma chilena que lo regule expresamente [I, búsqueda 27-nov-2026]. Lo que sí existe: el plano de radios de giro del 5.1.3, la inspección DOM a pedido del vecino (5.8.1) y la responsabilidad por daños de la LGUC. En obra se gestiona con acuerdo con vecinos, restricción de giro (limitador de zona) y sin carga sobre terceros [I, práctica].
- **Ocupación de calzada para montaje con autogrúa:** permiso de tránsito municipal y plan de desvío; ver `secuencia-edificio-hormigon` fila 0 [I].

### 3. Normas técnicas (solo metadatos; texto del INN no reproducido)
| Norma | Título | Lo que se le atribuye en fuentes chilenas | Marca |
|---|---|---|---|
| NCh 2422:1997 | Grúas torre - Terminología y clasificación | Vocabulario de partes y tipos | [V metadatos, catálogo INN 27-nov-2026, «Vigente»] |
| NCh 2431.Of1999 | Grúas torre - Características y requisitos de seguridad | Pestillo de gancho, capacidad marcada en el gancho, anemómetro en la pluma, suspender sobre 64 km/h, línea de vida en la escala de la cabina | Título, vigencia y carácter oficial [V, catálogo INN y DS 64/1999]; contenido [I, guía Polpaico vía buscador] |
| NCh 2437:1999 | Grúas torre - Condiciones de operación | Requisitos del operador (edad, escolaridad, exámenes); distancias a líneas según tensión; rigger certificado | Título, vigencia y carácter oficial [V, catálogo INN y DS 64/1999]; requisitos del operador [V-sec, Ord. DT 2438/2014]; resto [I, guía Polpaico] |
| NCh 2438:1999 | Grúas torre - Requisitos de montaje | Montaje y supervisión del equipo montador | Título, vigencia y carácter oficial [V, catálogo INN y DS 64/1999]; contenido [I] |

Lista de chequeo de cables útil en terreno: en grúas torre y portal se recomienda cambiar el cable si hay más de **6 alambres quebrados en un paso** o **3 en un solo torón** [V, ACHS «Manual de Equipos de Levante», tabla p. 8, sin fecha].

### 4. Ciclo de vida de la grúa en la obra
| Etapa | Qué se hace | Quién firma o certifica | Marca |
|---|---|---|---|
| Proyecto | Elegir modelo por radio y carga en punta; plano de radios de giro; interferencias con otras grúas, líneas y vecinos | Constructora + proveedor | [I] |
| Fundación | Dado o base calculada con las reacciones del fabricante | Calculista | [I]; detalle en `secuencia-edificio-hormigon` |
| Antecedentes DOM | Plano de emplazamiento + carta de responsabilidad, dentro del permiso o con DJ de obras auxiliares | Profesional/empresa montadora | [V, OGUC 5.1.3 y 5.1.6; DDU 542 §9] |
| Montaje | Con autogrúa, según NCh 2438 y manual; zona acordonada | Empresa montadora | [V-sec título; I procedimiento] |
| Puesta en marcha | Prueba de carga, ajuste de limitadores (carga, momento, carrera, giro, zona), anemómetro operativo; certificado de operatividad | Proveedor o empresa de inspección | [I]; no se encontró organismo de inspección obligatorio por ley en Chile |
| Operación | Inspección diaria del gruero (lista del manual), semanal/mensual del mantenedor, registro en libro de la grúa | Gruero, mantenedor, prevención | [I]; ChileValora incluye «inspeccionar grúa según manual» en el perfil del operador [V-sec] |
| Telescopaje y arriostramiento | Subir tramos y anclar a la estructura según manual | Montadora | [I] |
| Fuera de servicio | Gancho arriba y sin carga, carro hacia el mástil, freno de giro liberado (veleta) | Gruero | [V, HSE]; posición exacta según manual [I] |
| Desmontaje | Plan de izaje, autogrúa, a veces con la obra terminada alrededor | Montadora | [I] |

Certificación de la grúa: hay empresas que ofrecen en Chile inspección, prueba de carga y certificación de grúas y accesorios (vendedor) [I], y mandantes que exigen «certificación técnica vigente del equipo» por contrato (estándar Colbún, ver `prevencion-riesgos-obra`). Que sea obligatoria por ley, no se encontró [I].

### 5. Operador, rigger y señalero
- **Gruero (operador):** requisitos NCh 2437 (ver Lo esencial 4). Evidencia que conviene pedir: certificado médico/psicotécnico vigente, curso del modelo de grúa, y si el mandante lo exige, certificación ChileValora del perfil «Operador(a) Grúa Torre» [V-sec]. No hay licencia estatal obligatoria encontrada [I].
- **Rigger y señalero:** el rigger planifica la maniobra, estroba y coordina; el señalero guía al gruero cuando no ve la carga. Regla del manual ACHS: el gruero **acata siempre las señales del estrobador y solo obedece a otra persona cuando le hace la señal de PARADA** [V, ACHS Manual de Equipos de Levante, p. 2]. Señales uniformes acordadas antes de empezar, nadie viaja en el gancho ni en la carga, el gruero no abandona los controles con carga suspendida [V, ídem].
- **Zona de exclusión:** bajo la carga y en el radio de giro con carga; demarcada y sin personas [V, estándar Colbún citado en `prevencion-riesgos-obra`]. La carga no pasa sobre personal ni instalaciones [V, ACHS manual].
- **Líneas eléctricas:** la consulta que originó el Ord. DT 2438/2014 reclamaba criterios distintos entre certificadoras (3,05 m vs 4,60 m) para grúas de alto tonelaje [V]; el criterio ACHS de 5 m está en `prevencion-riesgos-obra` [V].

### 6. Viento
| Afirmación | Estado | Fuente |
|---|---|---|
| El límite en servicio y fuera de servicio lo fija el fabricante para cada configuración | Se sostiene | [V, Liebherr (vendedor), pero **para grúas móviles**; misma lógica en notas CPA para torre, I] |
| Lo decisivo es la ráfaga a la altura de la pluma, no el viento a 10 m de las apps | Se sostiene como principio | [V, Liebherr, grúas móviles (vendedor)] |
| Fuera de servicio la grúa torre debe quedar en giro libre para orientarse con el viento | Se sostiene | [V, HSE safety bulletins slew brakes] |
| Anemómetro obligatorio en grúas torre (salvo autodesplegables bajo 30 m de gancho) | Se sostiene en Europa (EN 14439) | [I, documento Manitowoc vía buscador]; en Chile se le atribuye a NCh 2431 [I] |
| 64 km/h es el límite chileno | Se matiza | Atribuido a NCh 2431 por la guía Polpaico; no leído en la norma [I] |
| 72 km/h (20 m/s) es el límite | Se matiza | Cifra habitual de manuales europeos para sacar de servicio [I, CPA TIN 027] |
| Coquimbo cayó con ráfagas de X km/h | Sin verificar | Ninguna de las fuentes leídas da la cifra |

### 7. Accidentes en Chile con fuente
| Fecha | Lugar | Qué pasó | Consecuencias | Investigación | Fuente |
|---|---|---|---|---|---|
| 19-feb-2026 | Puerto Varas, costanera (entre Punta de Diamante y Antonio Varas) | Grúa de una obra en construcción se desploma hacia la calle y la playa | Sin heridos (evacuación previa); tendido eléctrico afectado, desvíos | Inspección del Trabajo inicia fiscalización (Seremi del Trabajo) | [V, BioBioChile 19-feb-2026] |
| 16-jul-2026 | Coquimbo (Ignacio Serrano con Carlos Condell, según CNN) | Grúa colapsa durante sistema frontal con ráfagas fuertes | Cifras dispares: 3 a 6 viviendas, 4 a 6 vehículos, 0 a 1 lesionado leve | Serviu y Seremi MINVU inspeccionan; revisión de segunda grúa del sector; constructora responde con seguros; evaluación preliminar descarta falla de la máquina | [V, CNN Chile, Meganoticias, T13, 16-17 jul-2026] |
La prensa llama «grúa pluma» a ambas; en Chile ese nombre se usa también para la grúa torre, y para el camión pluma, así que el tipo exacto no queda confirmado en el texto [I]. Estadística de accidentes por mecanismo: `industria-chile/accidentabilidad-construccion`.

### 8. Telemetría, anticolisión y cámaras (lo que existe y qué podría leer Alertín)
| Sistema | Qué hace | Datos que expone | Acceso | Marca |
|---|---|---|---|---|
| Limitador de carga y de momento | Corta el movimiento si la carga o el momento superan la curva | Eventos de sobrecarga, % de carga | Registrador de la grúa; a veces telemetría del fabricante | [I] |
| Anticolisión y limitación de zona (AMCS, SMIE) | Evita choque entre grúas y prohíbe zonas (calle, colegio vecino) | Posición de pluma y carro, intervenciones | Plataforma web del proveedor (AMCS «IoT Lifting» con SIM 3G/4G) | (vendedor) [I, Cranes Today]; las 23 grúas Liebherr del aeropuerto de Santiago llevaban AMCS [V, Liebherr (vendedor)]; norma europea EN 17076 [I] |
| Telemática del fabricante (Liebherr LiDAT, Manitowoc/Potain Connect, CraneSTAR) | Flota: posición, horas, mensajes de error, documenta sobrecargas y operación incorrecta | Varias veces al día según suscripción | Portal del fabricante, credencial del dueño de la grúa; API pública no documentada en lo leído | (vendedor) [I, páginas Liebherr y Crane Hot Line vía buscador] |
| Anemómetro conectado | Viento en la punta de la pluma | Velocidad y ráfaga | Directo o vía telemetría | [I] |
| Cámara de gancho / de pluma | Visión del gruero en izajes ciegos; avance por fotogrametría | Video, ciclos, peso (si trae celda) | Ver `research/02-vision-sensores-maquinas` §4 | (vendedor) |

**Regla para Alertín: solo lectura.** Alertín lee viento, eventos de limitador y zona, ciclos y horas; cruza con el programa y el plan de izaje; alerta a personas. **Nunca** envía comandos, ajusta limitadores, desactiva zonas ni reemplaza al gruero o al señalero. Un limitador es un dispositivo de seguridad: el DS 44 art. 60 obliga a que el reglamento interno prohíba «la manipulación indebida de los dispositivos de seguridad y de protección» (n.º 3) y dejarlos inoperantes (n.º 4) [V, corpus].

## Cómo lo usa Alertín en obra
**Preguntas que puede responder**
- «¿Qué tengo que presentar a la DOM para instalar la grúa?» → OGUC 5.1.3 n.º 2 y 5.1.6, o DJ de obras auxiliares del mismo 5.1.3 si se instala antes del permiso (DDU 542), más derechos de BNUP de la comuna.
- «¿El gruero necesita licencia?» → No hay licencia estatal; requisitos NCh 2437 (si la carta de responsabilidad la invoca) y deber del 184 CdT; certificación ChileValora voluntaria.
- «¿Con cuánto viento paro?» → Con lo que diga la tabla del fabricante de *esa* grúa en *esa* configuración; si no está cargada en el sistema, Alertín lo dice y no inventa.
- «¿Qué hago al terminar el turno con viento anunciado?» → Procedimiento fuera de servicio del manual: gancho arriba sin carga, giro libre, verificar que nada impida girar.
- «¿Qué NCh pido en el contrato con el proveedor de la grúa?» → 2431, 2437, 2438 (y 2422 como vocabulario); las cuatro figuran vigentes en el INN al 27-nov-2026.

**Alertas que puede dar (solo lectura)**
| Disparador | Dato | Mensaje tipo |
|---|---|---|
| Viento ≥ 80-90 % del límite del manual cargado por la obra | Anemómetro | «Ráfaga en punta 55 km/h, límite del manual 72: preparar detención» |
| Pronóstico de sistema frontal y grúa sin registro de «fuera de servicio» al cierre | Pronóstico + checklist | «Viento fuerte anunciado esta noche: confirmar giro libre y gancho arriba» |
| Evento de sobrecarga o intervención anticolisión | Telemetría | «3 cortes por momento hoy en grúa 2: revisar plan de izaje y tabla» |
| Izaje programado sobre calle o vecinos sin plan de izaje | Programa + plano de radios | «Izaje sobre BNUP mañana sin plan cargado» |
| Gruero sin examen vigente en la nómina del día | Documentos | «Certificado médico del operador vence el viernes» |
| Grúa saturada | Ciclos por hora vs. programa | Ver `secuencia-edificio-hormigon` |

**Lo que no hace:** no certifica la grúa ni su montaje, no ajusta ni puentea limitadores, no autoriza izajes, no decide reanudar después de viento: eso es del gruero, el supervisor de izaje, la montadora y el prevencionista.

## Errores comunes y trampas
- **Decir «la NCh 2437 es obligatoria».** Las NCh obligan cuando un reglamento las oficializa o un contrato o carta de responsabilidad las invoca; la OGUC obliga a *declarar* las normas técnicas en la carta [V, OGUC 5.1.3]. Las NCh 2431, 2437 y 2438 son normas oficiales (DS 64 de 1999, V. y U.), pero «oficial» no es lo mismo que «obligatoria»: no se encontró reglamento que exija su cumplimiento directo [V el decreto; I la conclusión]. [corregido vuelta4]
- **Citar «NCh 2438» como error de numeración.** Existe: es *Requisitos de montaje* (1999) [V-sec]. Y no confundirla con el **Ord. DT 2438/2014**, que es otra cosa (dictamen sobre operadores). Esta ficha corrige la nota de `secuencia-edificio-hormigon` §4 que la daba como probable error.
- **Citar NCh 2458 como norma de grúas:** es de redes y pantallas de protección.
- **Usar el DS 594 art. 43 para exigir licencia clase D al gruero de torre:** ese artículo es para maquinaria que se conduce [I].
- **Dejar la grúa con freno de giro aplicado de noche** «para que no se mueva»: es la causa documentada de colapsos fuera de servicio [V, HSE].
- **Usar la app del celular (viento a 10 m)** para decidir: la ráfaga en la punta es mayor [V-principio, Liebherr grúas móviles].
- **«Grúa pluma» en la prensa** puede ser grúa torre o camión pluma: preguntar.
- **Creer que el caso fortuito cubre una tormenta anunciada** [V, Emol, opinión de abogados, T2].
- **Fuente mal aplicada en la base:** `prevencion-riesgos-obra` §D usa la nota Liebherr «¿Cómo sopla el viento hoy?» para grúas torre; la nota es de **grúas móviles y sobre orugas**. El principio (ráfaga en la punta, tabla del fabricante) se sostiene, pero la cita debe decir grúa móvil.

## Verificación adversarial
| Conclusión | Fuente que contradice o tensiona | Resolución |
|---|---|---|
| No hay reglamento único de grúas torre | Ninguna encontrada; DS 44 es general | Se sostiene [V, Emol + búsqueda de proyectos] |
| No hay licencia estatal del operador | DT 2438/2014 menciona operadores con licencia clase D | Esa consulta era de grúas de alto tonelaje (móviles); para torre no se encontró licencia [I] |
| 64 km/h es límite chileno | Manuales y CPA usan 72 km/h; fabricante manda | Ninguna cifra universal; se usa la del manual [I] |
| NCh 2431 es la única «oficial» | DS 64 (V. y U.) de 13-abr-1999 declara oficiales la 2431, la 2437 y la 2438 | Resuelto: las tres son oficiales [V, LeyChile idNorma 136422] [corregido vuelta4] |
| Coquimbo fue por viento | T13: preliminar «se descartan fallas en la máquina»; autoridades investigan «más allá» del clima | Causa oficial no publicada al 27-nov-2026 |

## Incertidumbres / no verificado
- Texto de las NCh 2422, 2431, 2437 y 2438 (la vigencia quedó verificada en `ecommerce.inn.cl/search?q=nch2431` el 27-nov-2026; la guía Polpaico sigue caída). En particular, si la NCh 2431 trae o no los 64 km/h.
- Si alguna comuna tiene ordenanza específica de grúas torre (vuelo, seguro, certificado de montaje). Solo se leyó Ñuñoa.
- Organismo de inspección obligatorio para certificar la grúa: no encontrado.
- Cifra de viento y causa oficial del colapso de Coquimbo; resultado de la fiscalización DT de Puerto Varas.
- API abierta de AMCS, SMIE, LiDAT o Potain Connect.

## Fuentes (URL, fecha de consulta)
1. OGUC (DS 47 MINVU), arts. 5.1.3, 5.1.6, 5.8.1, 5.8.2 — corpus legal `corpus-legal/articulos/oguc-ds-47.jsonl` (LeyChile), leído 27-nov-2026.
2. DS 44/2024 MINTRAB, arts. 10, 18, 60 — `ds-44-2024-mintrab.jsonl`, 27-nov-2026.
3. DS 594 MINSAL, art. 43 — `ds-594-minsal.jsonl`, 27-nov-2026.
4. Ley 21.718, art. cuarto (transitorio) — `ley-21718.jsonl`, 27-nov-2026. [corregido vuelta4: sin aplicación desde el 25-abr-2026; queda como antecedente]
5. Dirección del Trabajo, Ord. N.º 2438 de 4-jul-2014. https://dt.gob.cl/legislacion/1624/w3-article-103585.html (27-nov-2026)
6. Catálogo «Normas Chilenas Vigentes», sigweb, feb-2013 (lista INN con títulos y precios). https://sigweb.cl/wp-content/uploads/2013/03/Catalogo-Normas-Oficiales-de-Chile-febrero-2013.pdf · y «Listado de Normas Chilenas Área C», oct-2008: https://sigweb.cl/wp-content/uploads/biblioteca/NormasOficialesINN.pdf (27-nov-2026)
7. MINVU, Circular DDU 542 (Ord. n.º 265, 24-abr-2026), §3, §6.5 y §9; deja sin efecto la DDU 515. https://www.minvu.gob.cl/wp-content/uploads/2026/04/DDU-542.pdf (PDF leído por el verificador, 27-nov-2026)
7 bis. INN, catálogo de normas, NCh2422:1997, NCh2431:1999, NCh2437:1999 y NCh2438:1999, estado «Vigente». https://ecommerce.inn.cl/search?q=nch2431 (27-nov-2026) · DS 64 (V. y U.) de 13-abr-1999, «Declara normas oficiales de la República». https://www.bcn.cl/leychile/navegar?idNorma=136422 (27-nov-2026)
8. Municipalidad de Ñuñoa, Ordenanza N.º 26 de derechos (mod. oct-2024), art. 21 y título IV. https://www.nunoa.cl/app/uploads/2025/01/Modificaciaon-Ordenanza-N-u26.pdf (27-nov-2026)
9. ACHS, «Manual de Equipos de Levante» (J. Escobar). https://nuevo.achs.cl/docs/librariesprovider2/empresa/centro-de-fichas/trabajadores/manual-en-equipos-de-levante.pdf (27-nov-2026)
10. Emol, «Grúa Coquimbo: responsabilidades», 17-jul-2026. https://www.emol.com/noticias/Economia/2026/07/17/1205928/grua-coquimbo-responsabilidades.html (27-nov-2026)
11. CNN Chile, 16-jul-2026. https://www.cnnchile.com/pais/grua-colapsa-por-fuerte-viento-en-coquimbo-reportan-un-lesionado-y-cinco-casas-afectadas/ · https://www.cnnchile.com/pais/gobierno-anuncia-investigacion-tras-caida-de-grua-en-coquimbo-por-los-danos-debera-responder-la-constructora/ (27-nov-2026)
12. Meganoticias, 17-jul-2026. https://www.meganoticias.cl/nacional/527168-gobierno-inicia-investigacion-desplome-grua-construccion-viviendas-coquimbo-17-07-2026.html (27-nov-2026)
13. T13, 17-jul-2026. https://www.t13.cl/noticia/nacional/grua-pluma-cayo-sobre-casas-coquimbo-esto-dijo-empresa-cargo-sobre-incidente-17-7-2026 (27-nov-2026)
14. BioBioChile, Puerto Varas, 19-feb-2026. https://www.biobiochile.cl/noticias/nacional/region-de-los-lagos/2026/02/19/video-grua-se-desploma-en-sector-costanera-de-puerto-varas.shtml (27-nov-2026)
15. HSE (Reino Unido), safety bulletins «Tower crane slew brakes». https://www.hse.gov.uk/safetybulletins/tower-crane-slew-brakes.htm (27-nov-2026, vía buscador)
16. Liebherr, «¿Cómo sopla el viento hoy?» (grúas móviles; vendedor). https://www.liebherr.com/es-co/grúas-automotrices-y-sobre-orugas/revista-del-cliente/mi-consejo/como-sopla-el-viento-hoy-5030110 (27-nov-2026)
17. Liebherr, 23 grúas torre en el aeropuerto de Santiago, AMCS (vendedor). https://www.liebherr.com/es-ar/grúas-torre/aplicaciones/operaciones-de-la-grúa/santiago-de-chile-4843412 (27-nov-2026)
18. CPA Tower Crane Interest Group, TIN 027 (viento, 20 m/s), vía buscador; PDF no descargable. https://www.cpa.uk.net/downloads/182/CPA-TCIG-TIN-027-Issue-C-140701.pdf
19. Liebherr LiDAT (vendedor) https://liebherr.com/en-ca/group/about-liebherr/services/fleet-management-lidat/fleet-management-lidat-3721120 · Cranes Today sobre AMCS/SMIE https://www.cranestodaymagazine.com/?p=6417 (27-nov-2026, vía buscador)
20. USM, memoria «Análisis de las normas chilenas y propuesta de normativas regulatorias aplicadas a grúas torre» (2008), metadatos DSpace. https://repositorio.usm.cl/entities/tesis/35438440-0edf-4b44-bfea-8eecfcc06bfe/full

## Temas nuevos que abrió esta ficha (para el backlog)
- `camion-pluma-y-gruas-moviles` (oficio): licencia A5/D, DS 594 art. 43, tablas de carga, estabilizadores; el otro «gruero».
- `ordenanzas-municipales-obra-bnup` (normativa): derechos de ocupación de BNUP, horarios de faena y grúa en 5-6 comunas de alta edificación (Santiago, Providencia, Las Condes, Ñuñoa, Estación Central, Viña).
- `ascensores-montacargas-obra-ley-20296` (normativa): montacargas y alzahombres de obra, registro de instaladores y certificadores.
- `limitadores-grua-telemetria-api` (ciencia/proyectos): qué datos exponen AMCS, SMIE, LiDAT y Potain Connect y con qué contrato; insumo para integraciones de solo lectura de Alertín.
