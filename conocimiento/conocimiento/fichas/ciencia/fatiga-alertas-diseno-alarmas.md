# Fatiga de alarmas y diseño de alertas: evidencia de salud, industria de procesos y construcción, ISA-18.2 / IEC 62682 y reglas de Alertín
Área: ciencia · Fecha: 2026-11-28 · Confianza: media (cifras de salud leídas en resúmenes de Europe PMC y en el texto del Sentinel Event Alert 50; metas de alarmas de proceso leídas en la hoja HSE CHIS6 y en el webinar ABB/IChemE 2021, no en el texto de ISA-18.2 ni de IEC 62682, que son de pago; construcción con pocos datos de campo; las reglas para Alertín son diseño propio [I] derivado de esa evidencia) · Autor: Investigación asistida por IA · Sirve a: Alertín (motor de alertas), desarrollo de IA, prevencionista del piloto

Convención: [V] = leído en la fuente el 28-nov-2026 · [I] = inferido, diseño propio o fuente secundaria sin confirmar · «(vendedor)» = material de un proveedor.

**No se repite** lo que ya está en otras fichas: precisión y recall de detectores de casco, arnés y borde, umbral 0,6 de Kang 2026 y meta de precisión ≥ 0,90 para «persona en borde» (`ciencia/lit-safety-vision.md` §«Qué umbral de alerta es defendible»); Chan, Louis & Albert 2020 sobre alarmas de proximidad redundantes (`lit-safety-vision` punto 9 y ref. 46); persistencia e histéresis en la zona bajo carga izada (`ciencia/izaje-carga-suspendida-zona-exclusion.md` §6); ausencia de reducción medida de accidentes por alertas tecnológicas y tabla de tipos de alerta (`efectividad-intervenciones-preventivas.md` §D); bandas Subtel, canal de la grúa y half-duplex (`oficio/radio-obra-puente-voz.md`); bases de licitud para datos de trabajadores (`ley-21719-datos-trabajadores-obra.md`).

## En una frase
Cuando un sistema avisa de más, la gente responde en proporción a lo que confía en él y termina ignorándolo o apagándolo (85-99 % de las alarmas clínicas no requieren acción; en Milford Haven dos operadores recibieron 275 alarmas en 11 minutos); la industria de procesos lo resolvió con un presupuesto explícito (≈1 alarma cada 10 minutos por operador dedicado, menos de 10 en los primeros 10 minutos de una emergencia, unas tres prioridades repartidas ≈80/15/5) y con indicadores medidos, y Alertín debe hacer lo mismo con topes mucho más bajos porque en obra nadie tiene como oficio mirar alarmas.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Salud: la mayoría de las alarmas no sirve.** El Sentinel Event Alert 50 de The Joint Commission (8-abr-2013) estima que **entre 85 y 99 %** de las señales de alarma no requieren intervención clínica, registra **98 eventos** ligados a alarmas entre enero 2009 y junio 2012 (**80 muertes**) y nombra la **fatiga de alarmas** como el factor contribuyente más común; entre los factores también aparecen alarmas apagadas indebidamente (36) y ajustes inadecuados (21) [V, texto del alerta, leído 28-nov-2026]. Sendelbach & Funk (2013) resumen que **72 a 99 %** de las alarmas clínicas son falsas [V, resumen Europe PMC].
2. **El caso medido más grande: 187 alarmas audibles por cama al día.** Drew et al. (2014) registraron **2.558.760 alarmas en 31 días** en cinco UCI con 461 pacientes adultos; **88,8 %** de 12.671 alarmas de arritmia anotadas eran falsos positivos y **93 %** de las 168 taquicardias ventriculares verdaderas no duraron lo suficiente para requerir tratamiento. Recomiendan retardos para alarmas de parámetros y limitar la fibrilación auricular a inicio y término [V, resumen Europe PMC, doi 10.1371/journal.pone.0110274].
3. **Industria de procesos: el desastre que fijó las reglas.** En la refinería Texaco de Milford Haven (24-jul-1994), «en los últimos 11 minutos antes de la explosión los dos operadores tuvieron que reconocer, aceptar y actuar sobre **275 alarmas**»; la HSE concluyó que había demasiadas alarmas y mal priorizadas [V, HSE Chemical Information Sheet No 6 «Better alarm handling»]. La misma hoja fija las metas del EEMUA 191: promedio en operación normal **no más de una alarma cada diez minutos** y **no más de diez** en los primeros diez minutos tras una alteración mayor; **unas tres prioridades**, repartidas por ejemplo **5 % alta, 15 % media y 80 % baja**, según la consecuencia de no responder [V, HSE CHIS6].
4. **ISA-18.2 / IEC 62682 convirtieron eso en indicadores.** Según la comparación del webinar ABB/IChemE (6-may-2021): alarma promedio aceptable 1 cada 10 minutos, pico < 10 en los primeros 10 minutos, < 1 % de los períodos de 10 minutos con más de 10 alarmas, < 1 % de las horas con más de 30, alarmas permanentes < 5 (IEC) o < 10 (EEMUA), **cero alarmas parpadeantes** y **cero supresiones no autorizadas**, avalanchas < 1 % del período [V, diapositiva 15, (vendedor) ABB con IChemE]. Yokogawa traduce la tabla de ISA-18.2 a **≈150 alarmas al día (≈6/h) «muy probablemente aceptable»** y **≈300 al día (≈12/h) «máximo manejable»** por operador [V, Tennant, *Control Engineering* sep-2013, (vendedor)]. Esas cifras son para **un operador de sala de control cuyo trabajo es atender alarmas**; no se copian a una obra.
5. **La gente responde en proporción a la confiabilidad.** Bliss, Gilson & Deaton (1995): la mayoría no responde a todas las alarmas sino que **iguala su tasa de respuesta a la probabilidad de que la alarma sea verdadera** («probability matching») [V, TLDR Semantic Scholar, doi 10.1080/00140139508925269]. Una alerta con 50 % de precisión será atendida, a la larga, la mitad de las veces, también cuando es verdadera [I, consecuencia].
6. **La repetición y la complejidad desgastan más que el volumen.** Ancker et al. (2017), 112 clínicos, 2010-2013: un cuarto de las alertas de fármacos y un tercio de los recordatorios eran **repetidos para el mismo paciente en el mismo año**; la aceptación de un recordatorio **cae 30 % por cada recordatorio adicional por consulta** y **10 % por cada 5 puntos más de repetidos**; la carga de trabajo por sí sola no se asoció [V, resumen S2, doi 10.1186/s12911-017-0430-8]. Van der Sijs et al. (2006): las alertas de seguridad de fármacos se ignoran en **49 a 96 %** de los casos [V, resumen Europe PMC, doi 10.1197/jamia.m1809].
7. **Construcción: el mecanismo está documentado, las cifras de campo no.** Blackmon & Gramopadhye (1995) observaron que los trabajadores **ignoran las alarmas de retroceso como parte del ruido general** y que una alarma personal discriminante bajó el tiempo de respuesta [I, resumen citado por buscador; doi 10.1061/(ASCE)0733-9364(1995)121:2(166) verificado en Crossref]. Un informe NIOSH sobre etiquetas de aviso de retroceso atribuye menor eficacia a la **habituación** y a la ambigüedad en zonas congestionadas [I, resumen vía buscador]. En visión, Zaidi et al. (2024) reconocen que clasificar cuadro a cuadro **dispara falsas alarmas** y proponen una ventana temporal, con una baja promedio de falsas alarmas de solo **2,03 %** en cinco videos [V, resumen S2, doi 10.3390/buildings14061878]. No se encontró ningún estudio que reporte falsas alarmas por cámara y por día en obra real (búsqueda 28-nov-2026).
8. **Software: «unas pocas veces al día».** El libro de SRE de Google: «solo puedo reaccionar con urgencia unas pocas veces al día antes de fatigarme», «toda página debe ser accionable», si merece respuesta robótica no debe ser página, y el correo de alertas «rara vez se lee» [V, sre.google cap. 6]; tope de **2 incidentes por turno de 12 horas** de guardia [V, sre.google cap. 11].
9. **Para Alertín: tres prioridades, tope por rol, el resto al resumen.** La traducción defendible a obra es: **crítica** (vida en riesgo ahora) por voz, **urgente** (hay que hacer algo en el turno) por WhatsApp con botón de respuesta, **informativa** al resumen diario; con un tope de interrupciones por rol y día y con la precisión medida en terreno; detalle en «Cómo lo usa Alertín» [I, diseño].

## Detalle técnico

### 1. Evidencia por sector

| Sector | Dato | Fuente |
|---|---|---|
| Salud, hospital | 85-99 % de señales sin intervención; 98 eventos 2009-2012, 80 muertes; fatiga de alarmas = factor más común | [V] The Joint Commission, Sentinel Event Alert 50, 8-abr-2013 |
| Salud, revisión | 72-99 % de alarmas clínicas falsas; alarma de 2014 como Meta Nacional de Seguridad del Paciente | [V] Sendelbach & Funk 2013, *AACN Adv Crit Care*, doi 10.1097/nci.0b013e3182a903f9 |
| Salud, UCI | 2.558.760 alarmas / 31 días; 187 audibles por cama al día; 88,8 % de arritmias falsas | [V] Drew et al. 2014, *PLoS One* 9(10):e110274 |
| Salud, mejora | Ajustar valores por defecto y personalizar límites redujo **43 %** las alarmas críticas en una unidad | [V] Graham & Cvach 2010, *Am J Crit Care*, doi 10.4037/ajcc2010651 |
| Salud, revisión integrativa | Desensibilización ligada a alta tasa de falsas, **bajo valor predictivo positivo**, falta de estándar y muchos equipos que alarman | [V] Cvach 2012, *Biomed Instrum Technol*, doi 10.2345/0899-8205-46.4.268 |
| Salud, meta-análisis | 16 estudios, 4.084 enfermeras UCI: fatiga moderada; mayor sin capacitación en manejo de alarmas (puntaje 31,5 contra 25,9 del total agrupado) | [V] Wang et al. 2026, *Intensive Crit Care Nurs*, doi 10.1016/j.iccn.2026.104608 |
| Software clínico | Alertas de fármacos ignoradas 49-96 % | [V] van der Sijs et al. 2006, *JAMIA* |
| Software clínico | −30 % de aceptación por recordatorio extra por consulta; repetidos pesan | [V] Ancker et al. 2017, *BMC Med Inform Decis Mak* |
| Procesos | 275 alarmas en 11 min antes de la explosión; metas 1/10 min y < 10 en 10 min; 5/15/80 % | [V] HSE CHIS6 |
| Procesos | Rediseño en planta de gas: de 400 a 8 alarmas por 10 minutos; paradas de 25 a 6 al año | [V, (vendedor) ABB/IChemE 2021, diap. 31] |
| Factores humanos | Respuesta proporcional a la confiabilidad (probability matching) | [V TLDR] Bliss et al. 1995, *Ergonomics* |
| Factores humanos | Automatización diagnóstica con confiabilidad bajo ≈0,70 rinde peor que no tenerla | [I, resumen citado por buscador; doi 10.1080/14639220500370105 verificado en Crossref] Wickens & Dixon 2007 |
| Factores humanos | La respuesta del cerebro visual a un aviso cae fuerte desde la **segunda** exposición; avisos que cambian de forma habitúan menos | [V TLDR] Anderson et al. 2015, CHI, doi 10.1145/2702123.2702322 |
| Construcción | Alarmas de proximidad redundantes → desactivar o ignorar | [V] Chan et al. 2020 (en `lit-safety-vision`) |
| Construcción | Alarma de retroceso ignorada como ruido | [I] Blackmon & Gramopadhye 1995 |
| Construcción, visión | Ventana temporal sobre detecciones; −2,03 % falsas alarmas promedio | [V] Zaidi et al. 2024, *Buildings* 14(6):1878 |
| Software | Pocas páginas al día; 2 incidentes por turno de 12 h; todo aviso accionable | [V] Google SRE book, cap. 6 y 11 |

### 2. ISA-18.2 e IEC 62682: qué son y qué exigen

- **ANSI/ISA-18.2** (EE. UU., ed. 2009 y 2016) e **IEC 62682** (internacional, ed. 1.0 2014, **ed. 2.0 publicada 8-dic-2022**, adoptada como EN IEC 62682 en 2023) son normas de gestión del ciclo de vida de las alarmas en industria de procesos (continua, batch y discreta) [I, metadatos del IEC Webstore vía buscador; texto de pago, no leído]. **EEMUA 191** (Reino Unido) es una guía, no una norma, y es anterior (1999) [V, ABB/IChemE diap. 4 y 8].
- **Definición de alarma** (IEC 62682 3.1.7): medio audible o visible que indica al operador una falla de equipo, desviación del proceso o condición anormal **que requiere una respuesta oportuna** [V, cita en ABB/IChemE diap. 9]. Corolario práctico: los eventos normales («bomba detenida», «válvula cerrada») **no** son alarmas [V, diap. 10]; la HSE agrega que los indicadores de estado no deben designarse como alarmas [V, CHIS6].
- **Prioridad** (IEC 62682 3.1.22): función de la gravedad de la consecuencia y del **tiempo disponible para responder** [V, cita en diap. 22].
- **Ciclo de vida**: filosofía de alarmas → identificación → racionalización (cada alarma con causa, consecuencia, acción y tiempo de respuesta) → diseño → implementación → operación → mantenimiento → monitoreo y evaluación → gestión del cambio → auditoría [I, estructura conocida de ISA-18.2; ABB/IChemE diap. 16-17 muestran parte].

| Indicador | Meta citada | Fuente |
|---|---|---|
| Tasa promedio en operación normal | ≤ 1 cada 10 min (≈6/h, ≈150/día) aceptable; ≈2 cada 10 min (≈12/h, ≈300/día) máximo manejable | [V] HSE CHIS6; Yokogawa 2013 (vendedor) |
| Pico tras alteración mayor | < 10 en los primeros 10 min | [V] HSE CHIS6; ABB/IChemE |
| Avalancha (flood) | > 10 alarmas en 10 min; < 1 % del tiempo en avalancha | [V] ABB/IChemE diap. 15 |
| Horas con > 30 alarmas | < 1 % | [V] ABB/IChemE (columna IEC) |
| Alarmas permanentes (standing/stale) | < 5 (IEC) / < 10 (EEMUA) | [V] ABB/IChemE |
| Parpadeantes (chattering) y fugaces | 0 | [V] ABB/IChemE (columna IEC) |
| Supresiones o cambios de atributos no autorizados | 0 | [V] ABB/IChemE |
| Reparto de prioridades | ≈80 % baja, ≈15 % media, ≈5 % alta, < 1 % «crítica» | [V] HSE CHIS6; pirámide ABB/IChemE diap. 24 |

Las fuentes secundarias no coinciden en algunos umbrales (definición de parpadeante, «10 alarmas» como requisito ISA) [I, buscador]: usar las metas como punto de partida y fijar las propias en una «filosofía de alarmas» escrita, que es lo que exigen las normas [I].

### 3. Falsos positivos de visión en seguridad de obra: la aritmética

- **Precisión = valor predictivo positivo de la alerta.** Con precisión 0,80 (arnés, Fang 2018, ver `lit-safety-vision`), 1 de cada 5 alertas es falsa; por probability matching, la gente terminará atendiendo ≈80 % de ellas, también de las verdaderas [I, Bliss 1995 aplicado].
- **La tasa base manda.** Si una condición peligrosa real aparece 2 veces al día y la cámara analiza 8 h a 1 evaluación por segundo (28.800 evaluaciones), una tasa de falsos positivos de **0,1 %** por evaluación produce ≈29 falsas al día contra 2 verdaderas: precisión ≈6 % [I, cálculo ilustrativo]. Por eso las métricas por imagen de los papers no sirven para fijar umbrales: hay que medir **falsas alarmas por cámara por turno**.
- **Lo que baja falsas alarmas** [I salvo donde se indica]: persistencia k de n cuadros y seguimiento de la misma persona (Zaidi 2024 [V]; `izaje` §6); histéresis; zonas de exclusión del cuadro (el estrobador autorizado); suprimir por estado conocido (grúa sin carga, obra fuera de turno); **confirmación humana en el resumen** antes de escalar clases de precisión baja; calibrar el umbral con fotos de la obra, no con el paper.
- **El costo de equivocarse es asimétrico.** Para una persona bajo carga izada, un falso negativo puede matar; un falso positivo cuesta una interrupción. Para «falta casco en bodega» es al revés de importante. Por eso cada clase tiene su umbral y su canal, no uno global [I].

### 4. Umbral, agrupación, silencio y escalamiento (patrones de diseño)

| Técnica | Qué hace | Origen |
|---|---|---|
| Racionalización | Cada alerta tiene condición, consecuencia, acción, dueño y tiempo de respuesta; si no hay acción, no es alerta | [V] IEC 62682 def. 3.1.7; HSE CHIS6 «eliminar alarmas sin respuesta definida» |
| Banda muerta y retardo | No alertar por cruces breves del umbral; salir con margen | [V] HSE CHIS6 «ajustar deadbands»; Drew 2014 «retardos» |
| Deduplicación | Misma condición, mismo lugar = una sola alerta que se actualiza | [V] Ancker 2017 (repetidos bajan aceptación) |
| Agrupación por situación | Muchas alertas de una causa (corte de luz, lluvia) = un mensaje «situación» | [I] patrón de «flood» en EEMUA |
| Supresión por estado | No avisar lo que es normal en ese estado (equipo fuera de servicio, fin de turno) | [V] HSE CHIS6 «suprimir alarmas de planta fuera de servicio» |
| Archivado temporal (shelving) | Silenciar con motivo, autor y vencimiento; nunca indefinido | [V] meta «0 supresiones no autorizadas», ABB/IChemE |
| Escalamiento | Sin acuse en el plazo de la prioridad → siguiente persona de la cadena | [I] práctica de guardia (SRE, salud) |
| Avisos variados | Cambiar formato para reducir habituación (con cuidado: el formato debe seguir siendo reconocible) | [V TLDR] Anderson 2015 |

### 5. Canal: radio, WhatsApp o llamada

| Canal | A favor | En contra | Uso en Alertín |
|---|---|---|---|
| **Radio** (canal propio de Alertín) | Inmediata; llega con manos ocupadas y casco; todos los del canal la oyen | Half-duplex, sin registro propio, puede pisar a otros; prohibido el canal de la grúa (ver `radio-obra-puente-voz`) | Solo **crítica**, frase corta con lugar y acción [I] |
| **Llamada de voz** (teléfono) | La más interruptiva; exige contestar; confirmación por tecla («marque 1») | En ruido de obra se pierde; no sirve a quien está en la zona de peligro | Escalamiento de una **crítica** sin acuse por radio, y crítica fuera de turno a la guardia [I] |
| **WhatsApp individual** | Registro, foto, botones de respuesta, asincrónico | Se silencia; se pierde entre grupos; no garantiza lectura | **Urgente** con botones «Lo tomo / No aplica / Más tarde» [I] |
| **WhatsApp, resumen** | Agrupa lo informativo en 1-2 mensajes | Si es largo no se lee | **Informativa**, 07:30 y cierre [I] |
| **Grupo de WhatsApp de la obra** | Ya existe en casi toda obra | Mezcla avisos con conversación; responsabilidad difusa | No usar para alertas [I] |
| **Señal local** (baliza, bocina, vibración) | Llega al trabajador en peligro | Se vuelve ruido si suena siempre (Blackmon 1995 [I]) | Fuera del alcance de Alertín salvo integración específica [I] |

Restricciones técnicas de WhatsApp Business: el límite de mensajería es el número de usuarios distintos a los que el negocio puede enviar **fuera de una ventana de atención** en 24 h móviles; un portafolio nuevo parte en **250** y sube a 2.000, 10.000, 100.000 o ilimitado según calidad [V, developers.facebook.com, «Messaging limits», leído 28-nov-2026]. Fuera de la ventana de 24 h abierta por una respuesta del usuario solo se pueden enviar **plantillas** aprobadas [I, documentación de Meta y terceros vía buscador]. Consecuencia: la alerta urgente se diseña como plantilla de «utilidad» y el resumen invita a responder para abrir la ventana [I]. WhatsApp no es un canal de emergencia garantizado: lo crítico va por voz [I].

### 6. Horario y desconexión en Chile

El derecho legal a desconexión (al menos **12 horas continuas** en 24, y ninguna comunicación ni orden en días de descanso, permisos o feriado) rige para **trabajadores a distancia que distribuyen su horario y teletrabajadores excluidos de jornada** [V, Código del Trabajo art. 152 quáter J, Ley 21.220, LeyChile idNorma 207436, leído 28-nov-2026]; para plataformas digitales, art. 152 quáter Z (Ley 21.431) [V]. Para el trabajador presencial de obra no hay un derecho general de desconexión: hay proyectos de ley (boletines 11110-13, 12284-13, 16349-13) [V, listados en LeyChile, estado no revisado]. Aun así, por diseño, Alertín no manda urgentes ni informativas fuera del turno de cada persona [I].

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)

### Reglas concretas [I, diseño propio derivado de §1-§5; revisar con el prevencionista del piloto]

**1. Tres prioridades más el resumen.**

| Prioridad | Criterio | Ejemplos | Canal | Acuse y escalamiento | Reparto objetivo |
|---|---|---|---|---|---|
| **Crítica** | Riesgo de muerte o lesión grave **ahora**, respuesta en minutos | Persona bajo carga izada; borde sin protección con persona; accidente reportado; sensor de excavación o gas fuera de rango | Radio canal Alertín + WhatsApp con foto | Sin acuse en **2 min** → llamada al mismo; sin acuse en **5 min** → llamada al siguiente de la cadena (jefe de terreno → administrador de obra) | ≤ 5 % |
| **Urgente** | Hay que actuar **en este turno** o se pierde algo (plazo, hormigonado, permiso) | Stock bajo el mínimo para el hormigonado de mañana; camión sin confirmar; viento cerca del límite de grúa; permiso de trabajo vencido | WhatsApp individual con botones | Sin acuse en **60 min** → un solo recordatorio; sin acuse en **2 h** → jefe de terreno | ≈15 % |
| **Informativa** | Sirve para decidir, no exige acción inmediata | Avance del día, desviaciones menores, hallazgos de baja confianza, tendencias | Resumen 07:30 (y cierre opcional 17:30) | Sin acuse | ≈80 % |

**2. Tope de interrupciones (crítica + urgente) por rol y turno.** Partiendo del «pocas veces al día» de SRE y de que en obra nadie es operador de alarmas (las ≈6/h de ISA-18.2 son para una persona dedicada):

| Rol | Tope de interrupciones por turno | Resúmenes |
|---|---|---|
| Prevencionista (experto en prevención) | **6** | 1 diario + semanal |
| Jefe de terreno | **5** | 1 diario |
| Capataz | **3**, solo de su frente | No (le llega lo suyo como urgente) |
| Bodeguero | **4** | 1 diario |
| Administrador de obra | **2** (solo escalamientos y críticas) | 1 diario |
| Gerente de proyecto, ITO, mandante | **0** salvo crítica con lesión | Semanal |

Si una persona supera su tope **3 turnos en una semana**, no se le mandan más: se revisa la regla que más alerta (racionalización). Las críticas no se recortan por tope; si hay más de **1 crítica por rol y día** en promedio semanal, la regla está mal calibrada o la obra tiene un problema real, y ambas cosas se le dicen al administrador.

**3. Qué va siempre al resumen y nunca interrumpe.** Detecciones de visión con precisión medida bajo **0,9** en esa obra; EPP en zonas sin riesgo inmediato (casco en bodega); repeticiones de un hallazgo ya avisado y abierto; tendencias (rendimiento, consumo, ausentismo); todo lo informativo de subcontratos; lo que ocurre fuera del turno de la persona salvo críticas a la guardia.

**4. Agrupación y avalancha.** Misma condición + mismo lugar + abierta = actualizar la alerta existente, no crear otra. Más de **5 alertas en 10 minutos** a una persona = se cierran en un solo mensaje «situación» con la causa probable (por ejemplo, corte de luz, lluvia, cámara movida). Mientras hay una crítica activa en un frente, se suprimen urgentes e informativas de ese frente.

**5. Silencio.** Urgentes e informativas: «Más tarde» con vencimiento (máximo fin de turno) y motivo, registrado. Críticas: no se silencian; solo «No aplica» con motivo, que el prevencionista revisa ese día. Ninguna regla se apaga sin autor, motivo y fecha de vuelta.

**6. Degradar automáticamente.** Una clase de alerta cuya precisión en terreno (confirmadas / total) cae bajo **0,5** durante 2 semanas baja de urgente a informativa hasta recalibrar; bajo **0,9** una clase crítica de visión pasa a «confirmar en resumen» [I; meta 0,9 de `lit-safety-vision`].

**7. Cómo medir si la gente las ignora.** Indicadores semanales, **por rol y por regla, no por persona** (no comparar ni exponer a nadie; base de licitud en `ley-21719-datos-trabajadores-obra`):

| Indicador | Cómo se calcula | Señal de alarma |
|---|---|---|
| Tasa de acuse | Acusadas / enviadas, por prioridad | Crítica < 100 %; urgente < 80 % |
| Tiempo a acuse | Mediana y percentil 90 | Sube semana a semana con el mismo volumen (desensibilización) |
| Tasa de acción | Cerradas con acción registrada / acusadas | Acusan pero no hacen nada: «clic para callar» |
| Precisión en terreno | Confirmadas / total, por clase | < 0,5 urgente; < 0,9 crítica de visión |
| «No aplica» y «Más tarde» | Por regla | > 30 % en una regla = regla mala |
| Repetidas | Alertas sobre el mismo hallazgo en 7 días | Ancker: los repetidos bajan la aceptación |
| Abiertas > 24 h | Conteo | > 5 (meta IEC de permanentes) |
| Parpadeantes | Se abren y cierran ≥ 3 veces en 1 h | > 0 |
| Interrupciones vs tope | Por rol y turno | > tope 3 turnos en la semana |
| Alerta de prueba | Una urgente de prueba marcada como tal, al azar, 1 vez por semana; un simulacro crítico mensual por radio | Sin acuse = canal o persona fuera de servicio |
| Las 10 que más suenan | % del total | Si 10 reglas son la mitad del volumen, se racionalizan primero esas |

### Preguntas que podrá responder
- «¿Por qué no me avisaste por WhatsApp lo del casco?» → era informativa: está en el resumen de las 07:30.
- «¿Cuántas alertas me mandaste esta semana y cuántas eran verdaderas?»
- «¿Qué regla está metiendo más ruido?»
- «¿Qué dice la industria sobre cuántas alarmas aguanta una persona?»

### Alertas que podrá dar (sobre sí misma)
- «Esta semana la regla X tuvo 38 % de "No aplica": propongo bajarla a resumen.»
- «El tiempo a acuse de urgentes subió de 12 a 41 min en tres semanas con el mismo volumen.»
- «Simulacro crítico sin acuse por radio: revisar canal y batería.»

## Errores comunes y trampas
- **Copiar las 6-12 alarmas por hora de ISA-18.2 a la obra.** Son para un operador de sala de control dedicado; un jefe de terreno camina, coordina y decide [I].
- **Mandar alertas al grupo de WhatsApp de la obra.** Responsabilidad difusa y habituación de todos al mismo tiempo [I].
- **Medir el detector por mAP y no por falsas alarmas por cámara y turno.** La tasa base destruye la precisión aunque el paper diga 95 % [I, §3].
- **Silenciar sin vencimiento.** Una regla apagada «un ratito» queda apagada para siempre; la meta normativa es cero supresiones no autorizadas [V, ABB/IChemE].
- **Llamar «alarma» a un estado normal** («grúa detenida», «portón abierto en horario») [V, IEC 62682 vía ABB/IChemE].
- **Reportar quién ignora alertas con nombre y apellido.** Se mide por rol y regla; las fallas de una persona no se exponen [I, regla de casa].
- **Confundir que la fatiga de alarmas está probada en obra con cifras.** El mecanismo está en salud y procesos con datos duros; en construcción hay pocos estudios de campo y ninguno con falsas alarmas por día [V, búsqueda 28-nov-2026].
- **Citar a Wickens & Dixon «0,70» como hecho.** Solo leído en un resumen de buscador; el texto está tras pago [I].
- **Citar 1-dic-2026 para la Ley 21.719.** Rige desde el 15-oct-2027 (Ley 21.855) [V, ficha `ley-21719-datos-trabajadores-obra`].

## Fuentes (URL, fecha de consulta)
1. The Joint Commission, Sentinel Event Alert Issue 50 «Medical device alarm safety in hospitals», 8-abr-2013. https://digitalassets.jointcommission.org/api/public/content/f65e5c9df2b94000a99445e0a7877007 (PDF, 28-nov-2026)
2. Sendelbach S., Funk M. (2013). Alarm fatigue: a patient safety concern. *AACN Adv Crit Care*. doi 10.1097/nci.0b013e3182a903f9 (resumen Europe PMC, 28-nov-2026)
3. Drew B. J. et al. (2014). Insights into the problem of alarm fatigue with physiologic monitor devices. *PLoS One* 9(10):e110274. doi 10.1371/journal.pone.0110274 (resumen Europe PMC, 28-nov-2026)
4. Graham K. C., Cvach M. (2010). Monitor alarm fatigue: standardizing use of physiological monitors and decreasing nuisance alarms. *Am J Crit Care*. doi 10.4037/ajcc2010651 (Europe PMC, 28-nov-2026)
5. Cvach M. (2012). Monitor alarm fatigue: an integrative review. *Biomed Instrum Technol* 46(4):268. doi 10.2345/0899-8205-46.4.268 (Europe PMC, 28-nov-2026)
6. Wang K. et al. (2026). Alarm fatigue levels and associated factors among ICU nurses: systematic review and meta-analysis. *Intensive Crit Care Nurs*. doi 10.1016/j.iccn.2026.104608 (Europe PMC, 28-nov-2026)
7. van der Sijs H. et al. (2006). Overriding of drug safety alerts in CPOE. *JAMIA*. doi 10.1197/jamia.m1809 (Europe PMC, 28-nov-2026)
8. Ancker J. S. et al. (2017). Effects of workload, work complexity, and repeated alerts on alert fatigue in a clinical decision support system. *BMC Med Inform Decis Mak*. doi 10.1186/s12911-017-0430-8 (Semantic Scholar, 28-nov-2026)
9. Health and Safety Executive. Chemical Information Sheet No 6 «Better alarm handling» (lecciones de Texaco Milford Haven). https://www.hse.gov.uk/pubns/chis6.pdf (28-nov-2026)
10. HSE. The explosion and fires at the Texaco Refinery, Milford Haven, 24 July 1994 (ficha de caso). https://www.hse.gov.uk/comah/sragtech/casetexaco94.htm (28-nov-2026)
11. ABB / IChemE, webinar «Alarm Management – A Practical Guide», 6-may-2021, diapositivas 4-31 (vendedor). https://www.icheme.org/media/16019/icheme-alarm-management-practical-guide-06_05_2021.pdf (28-nov-2026)
12. Tennant M. (2013). Implementing alarm management per the ANSI/ISA-18.2 standard. *Control Engineering*, sep-2013, vía Yokogawa (vendedor). https://www.yokogawa.com/us/library/resources/media-publications/implementing-alarm-management-per-the-ansi-isa-182-standard-control-engineering/ (28-nov-2026)
13. IEC 62682:2022 ed. 2.0, ficha del IEC Webstore (solo metadatos vía buscador). https://webstore.iec.ch/publication/65543 (28-nov-2026)
14. Bliss J. P., Gilson R. D., Deaton J. E. (1995). Human probability matching behaviour in response to alarms of varying reliability. *Ergonomics*. doi 10.1080/00140139508925269 (Crossref y Semantic Scholar, 28-nov-2026)
15. Wickens C. D., Dixon S. R. (2007). The benefits of imperfect diagnostic automation. *Theoretical Issues in Ergonomics Science* 8(3). doi 10.1080/14639220500370105 (Crossref; umbral 0,70 solo vía buscador, 28-nov-2026)
16. Anderson B. B. et al. (2015). How polymorphic warnings reduce habituation in the brain. CHI 2015. doi 10.1145/2702123.2702322 (Semantic Scholar, 28-nov-2026)
17. Blackmon R. B., Gramopadhye A. K. (1995). Improving construction safety by providing positive feedback on backup alarms. *J Constr Eng Manage* 121(2):166. doi 10.1061/(ASCE)0733-9364(1995)121:2(166) (Crossref; resumen vía buscador, 28-nov-2026)
18. Zaidi S. F. A. et al. (2024). Vision-based construction safety monitoring utilizing temporal analysis to reduce false alarms. *Buildings* 14(6):1878. doi 10.3390/buildings14061878 (Semantic Scholar, 28-nov-2026)
19. Chan K., Louis J., Albert A. (2020). Incorporating worker awareness in the generation of hazard proximity warnings. *Sensors* 20(3):806. doi 10.3390/s20030806 (Semantic Scholar, 28-nov-2026)
20. Google, *Site Reliability Engineering*, cap. 6 «Monitoring Distributed Systems» y cap. 11 «Being On-Call». https://sre.google/sre-book/monitoring-distributed-systems/ · https://sre.google/sre-book/being-on-call/ (28-nov-2026)
21. Meta, WhatsApp Business Platform, «Messaging limits». https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits (28-nov-2026)
22. Código del Trabajo, arts. 152 quáter J (Ley 21.220) y 152 quáter Z (Ley 21.431). LeyChile idNorma 207436, https://nuevo.leychile.cl/servicios/Navegar/get_norma_json?idNorma=207436 (28-nov-2026)

## Temas nuevos que abrió esta ficha (para el backlog)
- `filosofia-alertas` (oficio, P1): documento de filosofía de alertas del piloto (catálogo racionalizado regla por regla: condición, consecuencia, acción, dueño, plazo, prioridad, canal), al estilo ISA-18.2, para firmar con el prevencionista.
- `whatsapp-business-plantillas-alertas` (oficio, P2): plantillas de utilidad, botones, ventana de 24 h, precios por mensaje y qué pasa si el número baja de calidad; respaldo por SMS.
- `senales-acusticas-obra-iso-7731` (normativa, P2): señales de peligro audibles y visuales en obra (ISO 7731, alarmas de retroceso, balizas) y su efectividad en ruido.
