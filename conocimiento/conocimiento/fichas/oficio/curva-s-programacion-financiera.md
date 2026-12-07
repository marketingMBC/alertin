# Programación y control de obra: Gantt, ruta crítica, curva S y valor ganado
Área: oficio · Fecha: 2026-11-27 · Confianza: alta en lo normativo y en las fórmulas de EVM · media en umbrales de alerta y uso de software en Chile (diseño propio y uso de obra, marcados [I])

Autor: investigación asistida por IA para Alertín. Convención: [V] leído en la fuente con fecha · [I] inferido, uso de obra o diseño propio sin fuente escrita.
No repite: Last Planner, PPC y la relación PPC-SPI (ver `last-planner-lean-chile.md`), mecánica del estado de pago, retenciones y reajuste (ver `estados-de-pago-ito.md`), estructura del itemizado (ver `itemizado-partidas.md`), mayores gastos generales por aumento de plazo (ver `gastos-generales-utilidades-desglose.md`).

## En una frase
La obra se controla comparando tres curvas acumuladas contra el tiempo: lo **programado** (línea base, PV), lo **ejecutado valorizado** (valor ganado, EV) y lo **gastado o pagado** (AC); de su razón salen el SPI y el CPI, y en obra pública chilena el programa y la programación financiera son documentos del contrato con consecuencias de plazo, multa y término anticipado.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El programa es contractual en obra pública.** MOP: la oferta trae un programa de trabajo «en forma de carta Gantt con relación de precedencia» y un **Programa Mensual de Inversiones** en % del valor de la propuesta; dentro de 30 días desde la adjudicación el contratista somete un **Programa Oficial** de tipo ruta crítica con camino crítico y holguras principales, que queda **invariable salvo resolución** (DS 75 MOP arts. 76 y 139) [V, LeyChile idNorma 233103, leído 27-nov-2026]. SERVIU: la oferta trae cronograma de plazos contractuales, programa en carta Gantt y **programación financiera** sin valores pro forma ni anticipos (DS 236 art. 31 n.º 1.4); el programa y el programa financiero se pueden perfeccionar dentro de 15 días desde el inicio y pasan a formar parte del contrato (art. 73) [V, iura.cl espejo BCN versión 2025, leído 27-nov-2026].
2. **Hay dos programas, no uno.** El **oficial** (línea base) no se toca; los **programas de trabajo actualizados** reflejan el avance real y la recuperación de atrasos, con la periodicidad que fije el inspector fiscal (DS 75 art. 139) [V]. Medir el atraso contra el programa actualizado y no contra el oficial esconde el atraso [I].
3. **Umbral duro: 30 % de atraso.** MOP: atraso injustificado de más de 30 % respecto del avance total del programa oficial habilita término anticipado, además de multas (DS 75 art. 161). SERVIU: lo mismo contra el programa de trabajo, evaluado **cada 10 % del plazo o en cada estado de pago** (DS 236 art. 82) [V]. La norma no dice si el 30 % es relativo o en puntos porcentuales [I: ver Trampas].
4. **El atraso por fuerza mayor se pierde si no se justifica a tiempo**: por escrito antes de 30 días desde ocurrido (DS 75 art. 161; DS 236 art. 82 para atrasos parciales > 5 % del avance programado) [V].
5. **Valor ganado en tres números**: SPI = EV/PV (avance), CPI = EV/AC (eficiencia de costo), EAC = AC + (BAC − EV)/índice (pronóstico). SPI < 1 = atrasado; CPI < 1 = gastando más de lo que vale lo hecho (GAO-20-195G tabla 23, p. 257) [V, leído 27-nov-2026].
6. **El estado de pago no es el costo real.** Para el mandante el EP es su AC; para la constructora el EP es **ingreso**, y su AC sale de la contabilidad de obra (facturas, remuneraciones, subcontratos). Calcular el CPI de la constructora con el EP da un CPI ≈ 1 que no dice nada [I].
7. **SPI en pesos no ve la ruta crítica**: un SPI de 0,97 puede ocultar una partida crítica atrasada compensada con avance adelantado en partidas con holgura. El SPI se lee junto con la holgura total de las actividades críticas (GAO-16-89G, BP 7; GAO-20-195G p. 258 pide revisar la holgura de las actividades que se atrasan) [V].

## Detalle técnico

### 1. Programa: Gantt, CPM y holguras
| Concepto | Qué es | Fuente |
|---|---|---|
| Programa de trabajo (MOP) | «La ordenación dentro del plazo del contrato, del desarrollo de las diversas etapas, partidas o ítem de la obra, sea que ellas deban ser ejecutadas en forma simultánea o sucesiva» (art. 4 n.º 39) | DS 75 [V] |
| Programa de trabajo (SERVIU) | «Ordenación cronológica, dentro del plazo del contrato…» (definiciones, art. 2) | DS 236 [V, PDF MINVU 2009] |
| Programa Oficial (MOP) | Ruta crítica con todos los ítem, cantidades de obra, camino crítico y holguras principales; consistente con la oferta; plazo ≤ el del proyecto o el ofrecido; invariable salvo resolución | DS 75 art. 139 [V] |
| CPM | Método de Kelley y Walker (1959) para calcular el camino de duración máxima en una red de actividades | Kelley y Walker 1959, DOI 10.1145/1460299.1460318 [V metadatos Crossref] |
| Holgura total | Cuánto puede atrasarse una actividad antes de mover la fecha de término; las del camino crítico tienen la mínima; holgura «irrazonablemente alta» indica lógica faltante | GAO-16-89G BP 7 [V] |
| Holgura libre | Cuánto puede atrasarse sin mover a ninguna sucesora | GAO-16-89G BP 3 (p. 58) y BP 7 [V] |
| Holgura negativa | Sale de restricciones de fecha o de ejecutar en otra secuencia; toda actividad con holgura negativa se cuestiona | GAO-16-89G BP 7 [V] |
| Restricciones duras | SNLT, FNLT, MSON, MFON fijan la fecha y vuelven crítica la actividad; usarlas con criterio | GAO-16-89G BP 2 [V] |
| Actualización | Si se reporta mensual, actualizar semanal; si se reporta semanal, seguir diario | GAO-16-89G BP 9, p. 121 [V] |
| Re-línea base | Debe ser rara; borra las variaciones históricas; si se hace seguido, el alcance no se entiende o falta disciplina | GAO-16-89G BP 10, p. 139 [V] |
| BEI | Actividades terminadas ÷ actividades que debían estar terminadas a la fecha de corte; no pondera lo crítico; siempre vale 1 al final | GAO-16-89G p. 143 [V] |

Las 10 buenas prácticas del GAO para un programa: capturar todas las actividades, secuenciarlas, asignar recursos, estimar duraciones, trazabilidad horizontal y vertical, camino crítico válido, holgura razonable, análisis de riesgo del programa, actualizar con avance real y lógica, y mantener una línea base (GAO-16-89G, índice) [V]. Sirven como lista de revisión del programa que entrega un contratista.

### 2. Curva S física y financiera
- **Curva S física (programada)**: suma acumulada del avance ponderado. Peso de cada partida = su valor en el presupuesto ÷ total; el % programado por período sale de repartir cada barra del Gantt en el tiempo (normalmente lineal dentro de la barra) [I, práctica usual].
- **Curva S real**: mismo cálculo con las cantidades medidas en terreno. La distancia vertical entre ambas es el atraso en %; la horizontal es el atraso en tiempo [I].
- **Curva S financiera**: la programación financiera (SERVIU) o el Programa Mensual de Inversiones (MOP) en $ o UF, contra los EP efectivamente cursados [V existencia: DS 236 art. 31 1.4 c; DS 75 art. 76 f].
- **Consecuencia financiera SERVIU**: si el EP supera la programación financiera, el SERVIU paga a lo menos la programación; si el EP es menor, el siguiente se paga a la UF que habría correspondido de haberse respetado la programación; mínimo un EP cada 28 días, no más seguido que 14 (DS 236 art. 114) [V]. Cambios de obra que alteran el plazo obligan a reprogramación financiera en 7 días hábiles (art. 103) [V, PDF 2009].
- **Curva de caja de la constructora** [I]: costo acumulado (AC) versus ingreso acumulado (EP pagados, menos retenciones, más anticipo y su devolución). El descalce entre ambas curvas es la necesidad de capital de trabajo; con EP mensual y pago a 30 días, la constructora financia de 1 a 2 meses de costo.
- **% de avance financiero ≠ % físico**: el % del EP (ponderado por $) difiere del físico si el programa pondera por HH, si hay pro forma o anticipos, o si se cobró de más o de menos (ya tratado en `estados-de-pago-ito.md`).

### 3. Valor ganado (EVM)
Norma de origen: **EIA-748** (32 guías para sistemas de gestión de valor ganado; versión EIA-748-D de enero de 2019) y el *Practice Standard for Earned Value Management* del PMI (2.ª ed., 2011), ambas citadas por el GAO [V metadatos en GAO-20-195G; texto de las normas no leído, son de pago].

| Sigla | Nombre (DoD / PMI) | Fórmula | Lectura |
|---|---|---|---|
| PV | BCWS, valor planificado | presupuesto del trabajo programado a la fecha | curva S programada en $ |
| EV | BCWP, valor ganado | presupuesto del trabajo ejecutado a la fecha | lo hecho, a precio de presupuesto |
| AC | ACWP, costo real | costo real del trabajo ejecutado | lo gastado |
| BAC | presupuesto a término | Σ presupuesto | |
| SV / CV | variación de plazo / costo | EV − PV / EV − AC | negativo = malo |
| SPI | índice de desempeño del programa | EV / PV | < 1 atraso |
| CPI | índice de desempeño de costo | EV / AC | < 1 sobrecosto |
| EAC | estimación a término | AC + (BAC − EV) / índice | índice = CPI, SPI, CPI × SPI o promedios móviles |
| TCPI | índice de desempeño por completar | (BAC − EV) / (EAC − AC), o contra BAC | eficiencia que falta lograr |
| % planificado / completo / gastado | | PV/BAC, EV/BAC, AC/BAC | % gastado ≫ % completo = sobrecosto |
Fuente: GAO-20-195G tablas 23 y 24, pp. 257-265 [V, leído 27-nov-2026].

Reglas del GAO útiles en obra [V, GAO-20-195G]:
- Reasignar recursos desde actividades con **SPI > 1,10** hacia las que tienen **SPI < 0,90**, revisando la holgura de las que se atrasan (p. 258).
- Si el **TCPI supera al CPI en más de 5 puntos**, la EAC es demasiado optimista (p. 258).
- Con más de 700 programas de defensa, hay poca opción de enderezar un proyecto pasado el **15-20 % de avance**; desde el 15 % los indicadores predicen el resultado (pp. 214 y 249). Son programas de defensa, no obras: tomar como orden de magnitud [I].
- EAC con CPI acumulado da la EAC más baja posible; el SPI acumulado sirve más al principio (tabla 24, p. 265).
- Métodos para medir EV: fórmula fija (0/100, 50/50) solo en paquetes de 1-2 períodos; % completo con base objetiva; hitos ponderados; **medición física** («cantidad de hormigón colocado») (tabla 21, p. 231). En edificación la medición física por partida del itemizado es el método natural [I].

**Ejemplo** [I, cifras ficticias]: contrato BAC 100.000 UF, corte semana 20. PV 40.000, EV 34.000, AC 37.000. SV = −6.000; CV = −3.000; SPI = 0,85; CPI = 0,92. EAC (CPI) = 37.000 + 66.000/0,92 ≈ 108.800 UF. EAC (CPI × SPI) = 37.000 + 66.000/0,78 ≈ 121.500 UF. TCPI contra BAC = 66.000/63.000 = 1,05, contra un CPI de 0,92: 13 puntos sobre lo logrado, terminar en presupuesto es improbable según la regla del GAO.

### 4. Pronóstico de plazo: el límite del SPI en pesos
- El SPI clásico (EV/PV) tiende a 1 al final de toda obra, porque al terminar EV = PV = BAC, aunque se termine tarde [I, propiedad aritmética; el GAO dice lo mismo del BEI, p. 143].
- **Earned schedule** (Lipke): mide el tiempo en que el EV actual debió lograrse según la línea base (ES) y usa SPI(t) = ES/AT. Literatura de pronóstico con EVM: Lipke et al. 2009 (IJPM 27:400-407, DOI 10.1016/j.ijproman.2008.02.009) [V metadatos]; Vandevoorde y Vanhoucke 2006 (IJPM, DOI 10.1016/j.ijproman.2005.10.004) [V metadatos]; Barrientos-Orellana et al. 2021 compararon 27 métodos deterministas en 4.100 redes artificiales: precisión y estabilidad empeoran en redes más paralelas y el método «AT + PD-ESmin» fue el más preciso y estable (ECAM, DOI 10.1108/ecam-12-2020-1045) [V resumen S2, leído 27-nov-2026]. Andrade, Martens y Vanhoucke 2019 lo prueban con proyectos reales, mayoría de construcción (AutCon, DOI 10.1016/j.autcon.2018.11.030) [V resumen].
- En Chile, Lagos y Alarcón usan SPI ≥ 94 % como criterio de obra exitosa (ver `last-planner-lean-chile.md`).

### 5. BIM y programa (4D/5D)
IFC 4.3 trae el programa en el modelo: `IfcWorkSchedule` con tipo **BASELINE / PLANNED / ACTUAL**, y por tarea `IfcTaskTime` con ScheduleStart/Finish, EarlyStart, LateFinish, **FreeFloat, TotalFloat, IsCritical**, ActualStart/Finish, RemainingTime y **Completion** [V, buildingSMART IFC4.3.x-development en GitHub, leído 27-nov-2026]. Integrar BIM y EVM para medir avance es línea de investigación (Alzraiee 2018, CRC, DOI 10.1061/9780784481264.067) [V metadatos].

### 6. Software usual en Chile [I, sin fuente escrita verificada]
| Software | Uso típico | Nota |
|---|---|---|
| MS Project (escritorio) | Programa de la oferta y Gantt de obra en edificación; formato que piden muchas bases | Exporta XML |
| Primavera P6 (Oracle) | Minería, energía, concesiones y obras grandes MOP; mandantes con PMO | Exporta XER/XML; maneja líneas base múltiples y EVM |
| Excel | Curva S, programación financiera y EP en casi todas las obras | Donde se cometen la mayoría de los errores de fórmula |
| Planificadores lean, 4D (Synchro, Navisworks Timeliner) | Last Planner, simulación 4D | Ver ficha de LPS |
Ni el DS 75 ni el DS 236 exigen un software: piden «carta Gantt con relación de precedencia», «ruta crítica» o «el sistema que el SERVIU indique en las bases especiales» (DS 75 art. 76; DS 236 art. 73) [V]. Los formatos concretos vienen en las bases de cada licitación.

## Cómo lo usa Alertín en obra
**Cálculo (diseño propio, [I]):**
1. **Línea base**: se carga el programa oficial (XML de MS Project, XER de P6 o `IfcWorkSchedule` BASELINE) y se congela. Cada tarea se enlaza a partidas del itemizado y estas a elementos del modelo (IfcSlab, IfcWall…).
2. **PV(t)** = Σ partidas (valor de la partida × % programado a t), repartiendo lineal dentro de la barra salvo que el programa traiga curva de recursos.
3. **EV(t)** = Σ partidas (precio unitario × cantidad medida), con cantidad medida contra el modelo (elementos marcados ejecutados, con su cantidad IFC) o por cubicación de terreno; tope en la cantidad contratada: el exceso va como aumento de obra aparte, no infla el EV.
4. **AC**: vista **mandante/ITO** = EP aprobados acumulados; vista **constructora** = costo real del ERP. Alertín dice siempre qué vista usa, y si no tiene costo real, **no calcula CPI de constructora**: muestra «EP − EV» (sobre o subfacturación).
5. SPI y CPI acumulados y del período, EAC en tres variantes (CPI, CPI × SPI, promedio 3 períodos), TCPI, y SPI(t) por earned schedule desde el 60 % de plazo.
6. Cruce con la ruta crítica: holgura total de las tareas críticas y casi críticas en cada corte.

**Alertas (umbrales de diseño propio [I], salvo las marcadas [V]):**
| Alerta | Regla | Base |
|---|---|---|
| Atraso sostenido | SPI acumulado < 0,90 en dos cortes semanales seguidos | GAO usa 0,90 como frontera de «struggling» [V]; las dos semanas son diseño [I] |
| Atraso crítico oculto | SPI ≥ 0,95 pero una tarea crítica con holgura total < 0 | GAO-16-89G BP 7 [V] + diseño [I] |
| Sobrecosto | CPI acumulado < 0,95 (vista constructora) | [I] |
| EAC optimista | TCPI − CPI > 0,05 | GAO-20-195G p. 258 [V] |
| Riesgo de término | Atraso acumulado ≥ 20 % del avance programado, aviso antes del 30 % legal | DS 75 art. 161 / DS 236 art. 82 [V] + aviso anticipado [I] |
| Plazo de justificación | Atraso parcial > 5 % del avance programado con causa de fuerza mayor: avisar el día 1, vence a los 30 días | DS 236 art. 82; DS 75 art. 161 [V] |
| EP fuera de programación | EP < programación financiera (SERVIU) | DS 236 art. 114 [V] |
| Desfase EP/EV | |EP − EV| acumulado > 3 % del contrato | [I] |
| Programa sin actualizar | Sin actualización en 2 períodos de reporte | GAO-16-89G BP 9 [V] + diseño [I] |
| Re-línea base frecuente | 2 o más rebaselines en el contrato | GAO-16-89G BP 10 [V] |

**Preguntas que podrá responder**: «¿cuánto vamos atrasados y en qué partidas?», «¿llegamos al plazo?», «¿cuánto nos va a costar terminar?», «¿cuánto deberíamos cobrar este mes según la programación financiera?», «¿qué tareas críticas se comieron la holgura?», «¿el programa que nos mandó el contratista cumple las 10 prácticas del GAO?».

## Errores comunes y trampas
- **Usar el EP como AC de la constructora**: el CPI da ~1 por construcción en contratos a serie de precios unitarios [I].
- **Medir contra el programa actualizado**: el atraso desaparece del gráfico pero no del contrato; el oficial es invariable salvo resolución (DS 75 art. 139) [V].
- **El «30 %»**: «atraso… de más de un 30 % respecto al avance total de la obra consultada en el mencionado programa» (DS 75 art. 161) [V]. Lectura relativa: programado 50 %, real < 35 %. Lectura en puntos: real < 20 %. No encontré dictamen que lo resuelva [I]: Alertín muestra las dos y avisa con la más exigente.
- **SPI convergente a 1** al final de obra: usar SPI(t).
- **Curva S con pesos por plazo y no por $**: produce un % de avance que no calza con ningún EP [I].
- **Pro forma y anticipo dentro de la programación financiera SERVIU**: el DS 236 art. 31 1.4 c) los excluye [V].
- **EV de partidas «abiertas» con 50/50** en partidas largas (estructura de 6 meses) infla el avance; el GAO restringe la fórmula fija a paquetes de 1-2 períodos [V].
- **Holgura alta = lógica rota**, no tranquilidad (GAO-16-89G BP 7) [V]. Lo mismo para restricciones de fecha que imponen el camino crítico.
- **DS 236**: la versión vigente (espejo BCN 2025) dice «FTO» donde el texto de 2009 decía «I.T.O.»; citar del texto vigente [V, comparación 27-nov-2026].
- **Cifras de defensa de EE. UU. (15-20 %)** no son estudios de obras chilenas [I].

## Fuentes (URL, fecha de consulta)
1. DS 75/2004 MOP, Reglamento para Contratos de Obras Públicas, arts. 4 n.º 39, 76, 139, 143, 146, 161. LeyChile idNorma 233103, https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=233103 (27-nov-2026). T1.
2. DS 236/2002 V. y U., Reglamento de contratos de obras SERVIU, arts. 31 n.º 1.4, 73, 82, 83, 103, 114. Texto vigente: https://iura.cl/dto-236-minvu/31 , /73 , /82 , /114 (espejo BCN versión 2025, 27-nov-2026), T1 vía espejo; texto 2009: https://www.minvu.gob.cl/wp-content/uploads/2019/05/DS_236_02_ACT_24_04_09.pdf (27-nov-2026). T1.
3. GAO-20-195G, *Cost Estimating and Assessment Guide*, marzo 2020, cap. 18-19 (tablas 21, 23, 24; pp. 214, 231, 249, 257-265). https://www.gao.gov/assets/gao-20-195g.pdf (27-nov-2026). T1 (gobierno EE. UU.).
4. GAO-16-89G, *Schedule Assessment Guide: Best Practices for Project Schedules*, diciembre 2015, BP 2, 7, 9, 10. https://www.gao.gov/assets/gao-16-89g.pdf (27-nov-2026). T1.
5. Kelley, J. E., y Walker, M. R. (1959). Critical-path planning and scheduling. Eastern Joint Computer Conference, pp. 160-173. DOI 10.1145/1460299.1460318 (metadatos Crossref, 27-nov-2026). T1.
6. Lipke, W., Zwikael, O., Henderson, K., y Anbari, F. (2009). Prediction of project outcome: the application of statistical methods to earned value management and earned schedule performance indexes. IJPM 27:400-407. DOI 10.1016/j.ijproman.2008.02.009 (metadatos, 27-nov-2026). T1, sin resumen leído.
7. Vandevoorde, S., y Vanhoucke, M. (2006). A comparison of different project duration forecasting methods using earned value metrics. IJPM. DOI 10.1016/j.ijproman.2005.10.004 (metadatos, 27-nov-2026). T1.
8. Barrientos-Orellana, A., Ballesteros-Pérez, P., Mora-Meliá, D., González-Cruz, M., y Vanhoucke, M. (2021). Stability and accuracy of deterministic project duration forecasting methods in earned value management. ECAM. DOI 10.1108/ecam-12-2020-1045 (resumen S2, 27-nov-2026). T1.
9. de Andrade, P. A., Martens, A., y Vanhoucke, M. (2019). Using real project schedule data to compare earned schedule and earned duration management project time forecasting capabilities. AutCon. DOI 10.1016/j.autcon.2018.11.030 (resumen S2, 27-nov-2026). T1.
10. Alzraiee, H. (2018). Integrating BIM and Earned Value Management System to Measure Construction Progress. CRC 2018. DOI 10.1061/9780784481264.067 (metadatos, 27-nov-2026). T1.
11. buildingSMART, IFC 4.3: IfcWorkSchedule, IfcWorkScheduleTypeEnum, IfcTaskTime. https://github.com/buildingSMART/IFC4.3.x-development/tree/master/docs/schemas (27-nov-2026). T1.
12. EIA-748-D (2019) y PMI *Practice Standard for EVM* 2.ª ed. (2011): solo metadatos vía GAO-20-195G; texto de pago no leído.

## Temas nuevos que abrió esta ficha (para el backlog)
- `atraso-30-por-ciento-termino-anticipado` (normativa): cómo interpretan CGR y tribunales el 30 % de atraso de DS 75 art. 161 y DS 236 art. 82, y multas asociadas.
- `earned-schedule-pronostico-plazo` (ciencia): ES, SPI(t), p-factor, EDM y qué método de pronóstico usar según topología de red (Vanhoucke y coautores).
- `programa-mop-bases-formato-software` (oficio): qué formato de programa (MS Project, P6, XER) piden bases MOP, SERVIU, concesiones y mandantes privados grandes.
- `bim-4d-5d-ifc-workschedule` (proyectos): llevar el programa y el costo al IFC (IfcWorkSchedule, IfcTask, IfcCostSchedule) y medir avance desde el modelo.
- `flujo-caja-constructora-capital-trabajo` (inmobiliario): descalce costo-ingreso, anticipo, retenciones, factoring de EP.
- `analisis-retrasos-delay-analysis` (oficio): métodos de análisis de atrasos (TIA, as-planned vs as-built, windows) para reclamos de plazo.
