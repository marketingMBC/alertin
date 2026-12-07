# Takt planning en edificación en altura: zonas, trenes, takt por piso, buffers, ritmos chilenos (pisos/mes) y cómo Alertín mide el ciclo real de piso con la cámara de la grúa
Área: oficio · Fecha: 2026-11-27 · Confianza: alta en el método (Frandson 2013, Dlouhy 2018 y 2019, leídos completos) y en las cifras chilenas de ritmo del CDT 2013 (PDF recuperado de Wayback y leído); media en casos chilenos de takt (2 papers IGLC de la misma consultora, Barth 2020 y Bonesi 2025, con resultados mayormente cualitativos); baja en la conversión a «días por piso» (cálculo propio) y en la medición por cámara (hay literatura de piezas sueltas, no un sistema validado de ciclo de piso completo) · Autor: Investigación asistida por IA · Sirve a: Alertín (agente de obra), equipo del Hack CChC 2026 (Track 02), especialista openBIM

Convención: [V] leído en la fuente, con fecha de consulta · [I] inferido, práctica de obra sin fuente escrita verificada o cálculo propio. Todas las lecturas son del 27-nov-2026.

**Para no duplicar.** La definición corta de takt, área takt y tren, la relación LPS-takt y la mención de Barth et al. 2020 están en `fichas/oficio/last-planner-lean-chile.md` §8. El ciclo de piso día a día (trazado → fierro de muros → moldaje y hormigonado de muros → moldaje de losa → fierro de losa → hormigonado), las variantes de sectorización y moldaje túnel, el descimbre y la alerta «dos pisos seguidos sobre el ciclo» están en `fichas/oficio/secuencia-edificio-hormigon.md` §1-§2. La curva S y la programación financiera están en `fichas/oficio/curva-s-programacion-financiera.md`. Bonesi et al. 2025 está resumido en `fichas/ciencia/lit-productividad-lean-chile.md`. Las cámaras de gancho y de pluma (proveedores, métodos, riesgo de colgar cosas del gancho) están en `research/02-vision-sensores-maquinas.md` §3. Acá va el delta: el método takt paso a paso, los buffers, la línea de balance, los ritmos chilenos con fuente y la medición del ciclo con cámara.

## En una frase
El takt planning divide el edificio en zonas de igual contenido de trabajo (en altura: el piso o un sector del piso), fija un ritmo común (el takt, por ejemplo un piso cada 7 días) y hace pasar por esas zonas un «tren» de cuadrillas en orden fijo. En la obra gruesa chilena ese ritmo se mide en **pisos por mes**: el CDT (2013) registró de 1,5 a 3,1 pisos/mes en 5 edificios, usó como meta 2,5 pisos/mes para plantas de 1.000 m² y reportó obras con dos grúas que apuntan a 6 pisos/mes. Alertín puede verificar ese ritmo con una cámara cenital en la pluma: marca la hora en que cada sector cambia de estado (moldaje → fierro → hormigón) y avisa cuando un vagón se pasa del takt más su holgura.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Takt ≠ ciclo.** El takt es el ritmo que exige el plan: tiempo disponible ÷ número de zonas. El tiempo de ciclo es lo que se demora cada cuadrilla en su zona, y se diseña **un poco menor** que el takt para que quede holgura [V, Bonesi et al. 2025, componentes del trabajo estandarizado]. Si una cuadrilla tiene un ciclo mayor que el takt, el tren se rompe.
2. **Se diseña con las cuadrillas, no en la oficina.** Frandson et al. (2013) proponen seis fases iterativas: reunir información (cada subcontrato colorea en planta lo que hace en un día, el *color-up*), definir zonas, entender la secuencia de oficios, medir duraciones con estudios de primera ejecución (*first-run studies*), balancear el flujo y armar el plan de producción [V]. En su caso (revestimiento exterior de un hospital en Sacramento) un takt de 4 días bajó de 11 a 5,5 meses el plan para la terminación parcial de las fachadas; los tres primeros planes takt fallaron y todos los siguientes se cumplieron [V].
3. **El takt se controla por debajo del takt.** Una vez fijado el ritmo, la zona se parte en incrementos menores (días, medios días) para ver antes de que termine el takt si no se va a cumplir y corregir a tiempo [V, Frandson 2013, fase 6]. Para Alertín: el control es diario, no semanal.
4. **En obra gruesa chilena el ritmo lo marca el moldaje y el recurso crítico es la grúa.** Lo dice textual el CDT: «la partida que marca el ritmo es el moldaje y el recurso crítico es la grúa»; el hormigonado «es el fin de un ciclo» y rara vez es el cuello de botella [V, CDT 2013 §6.1-6.2]. El takt de obra gruesa se diseña desde las fases de moldaje de muros y las horas grúa.
5. **Los buffers se planifican, no se esconden.** Dlouhy et al. (2019), tras analizar más de 100 proyectos con takt, clasifican diez tipos de holgura: fin de semana, takt vacío, arranque, decaimiento, entrega parcial, takt completo de holgura (feriados, lluvia), vagón de holgura (por ejemplo, el tiempo de fraguado), holgura dentro del vagón, takt de holgura entre trenes y holgura final calculada [V]. En edificios, el **takt de holgura entre el tren de obra gruesa y el de terminaciones** es el que más importa.
6. **Achicar zonas acelera, pero cuesta control.** Partir cada zona en dos duplica el número de takts a controlar y de traslados de cuadrilla, y deja menos tiempo para reaccionar [V, Dlouhy 2019, fig. 4-5]. Sectorizar un piso en 2-3 sectores tiene ese precio: más coordinación diaria de grúa, fierro y moldaje.
7. **Takt, línea de balance y Last Planner no compiten.** La línea de balance (LOB) es el gráfico de ubicación contra tiempo donde se ve el takt como líneas paralelas. El takt fija el «DEBE» por ubicación y el LPS asegura el «PUEDE» liberando restricciones antes de que llegue el tren [V, Barth 2020 categoría 6: «primera versión de la LOB → fijar takt → balancear ciclos → buffers → hitos»; LPS-takt en `last-planner-lean-chile` §8].
8. **El tren de terminaciones también es takt.** El CDT (2013) ya describía, sin llamarlo takt, que una obra con ritmo de 1 piso de obra gruesa por semana debería llevar el mismo ritmo en yesos, tabiques, eléctricas y cerámicas, con cada partida dedicada a un piso distinto y sin pasar al siguiente hasta terminarlo, para evitar el **avance ficticio** (mucho avance con remates pendientes) [V, CDT 2013 §IV-V].

## Detalle técnico (cifras, artículos, procedimientos, con [V] fuente+fecha o [I])

### 1. Método en tres niveles (Dlouhy et al. 2018, KIT)
| Nivel | Qué se decide | Quién | En un edificio chileno [I] |
|---|---|---|---|
| Macro | Takt y áreas takt de todo el proyecto, prioridad de áreas, trenes por fase (estructura, terminaciones, instalaciones) | Gerencia de proyecto y mandante | «Obra gruesa: 1 piso por takt de 7 días; terminaciones: 1 piso por takt de 5 días, a 4 pisos de distancia» |
| Norma | Paquetes de trabajo por oficio dentro de cada vagón y sus pasos | Administrador, jefes de terreno, subcontratos | Vagón «fierro de losa» = malla inferior, calugas, malla superior, pasadas |
| Micro | Pasos de trabajo diarios de cada cuadrilla | Capataces | Tarea diaria del capataz de moldaje en el sector 2 |
Fuente del modelo: [V, Dlouhy, Binninger, Oprach y Haghsheno 2018, DOI 10.24928/2018/0476; ejemplo macro con takt semanal y diez áreas]. La adaptación a Chile es [I].

### 2. Ritmos de obra gruesa en Chile con fuente (CDT 2013, estudio CALIBRE)
| Dato | Valor | Marca |
|---|---|---|
| Avance real de 5 edificios en altura (2010-2011), en pisos/mes por partida | Obra A 2010: hormigón 3,00 · moldaje 3,04 · fierro 3,13. Obra B 2010: 2,51 · 2,56 · 2,28. Obra C 2011: 1,95 · 2,64 · 2,61. Obra D 2011: 1,54 · 1,62 · 1,59. Obra E 2011: 1,50 · 1,69 · 1,71 | [V, CDT 2013, gráfico «Avance en piso por partida y proyecto»] |
| Meta de avance de referencia | 2,5 pisos tipo por mes con planta promedio de 1.000 m²; el CDT advierte que con escasez de mano de obra calificada (2011) se hizo difícil de cumplir | [V, ídem] |
| Metas que fija la propuesta | «2, 3, 4, etc. pisos/mes», que no siempre se cumplen | [V, CDT 2013 §6.2] |
| Ejemplo de fases | 6 fases de muro (1 por día) y 3 de losa (cada 2 días) equivalen a 3,5 pisos/mes si se cumplen | [V, ídem] |
| Techo con 2 grúas | Empresas con 2 grúas y bomba o capacho buscan ritmos de hasta 6 pisos/mes | [V, CDT 2013 §6.1] |
| Rendimiento de grúa en moldaje | Mediana 25 m² de moldaje por hora grúa (m²/HG), máximo registrado 42; escenarios 15 (pesimista) a 35 (optimista) | [V, CDT 2013, benchmarking CALIBRE] |
| Horas grúa por día | No debería pasar de 9 h; en la práctica se usa 11 h (colación + hora extra) | [V, ídem] |
| Moldaje de muros por día | 1 grúa: 150 a 200 m²/día; 2 grúas: más de 300 m²/día | [V, CDT 2013 §6.4] |
| Uso de la grúa en moldaje según cómo se hormigona | Solo capacho con 1 grúa: 55 % del tiempo de grúa disponible para moldaje; solo capacho con 2 grúas: 45 % | [V, tabla CDT 2013; las demás filas de la tabla no se leyeron completas] |

**Conversión a días por piso** [I, cálculo propio con 22 días hábiles por mes]: 6 pisos/mes ≈ 3,7 días hábiles por piso; 3,5 ≈ 6,3; 3,0 ≈ 7,3; 2,5 ≈ 8,8; 1,5 ≈ 14,7. El rango de 5 a 7 días hábiles por piso de `secuencia-edificio-hormigon` cae dentro de lo medido por el CDT para obras buenas; las obras D y E de 2011 iban a 2-3 semanas por piso.

**Corrección a otra ficha.** `secuencia-edificio-hormigon.md` dejó la meta de 2,5 pisos tipo «presumiblemente por mes» y en [I] porque el PDF del CDT daba 404. Recuperado de Wayback (captura del 5-jun-2023) y leído: la unidad es **pisos/mes** (eje del gráfico y texto §6.2) [V]. El equipo puede subir esa línea a [V].

### 3. Casos chilenos de takt publicados
| Caso | Qué hicieron | Ritmo | Resultado | Marca |
|---|---|---|---|---|
| Constructora de vivienda en altura de ingreso medio, 10 proyectos 2016-2019 (Barth et al. 2020, IGLC-28) | Diseño del sistema de producción (PSD) con 8 categorías de decisión; la 6 arma la LOB, fija el takt, balancea ciclos, ubica buffers e hitos; la 7 diseña el proceso crítico (superestructura) en lotes con mapa de estaciones de trabajo | Plan de superestructura por secciones de muro y de losa en 3 semanas (fig. 2) | Seis beneficios declarados; control de takt y ciclo por «desviación de ritmo» y «varianza del tiempo de ciclo»; WIP medido con índice de completitud de lotes y mapas de calor | [V, DOI 10.24928/2020/0124] |
| Condominio de 120 departamentos en 8 torres de 7 pisos, La Serena, abr-nov 2024 (Bonesi et al. 2025, IGLC-33) | Trabajo estandarizado sobre takt en la estructura de hormigón (muros, vigas, losas); LOB para planificar y controlar | **Takt de un piso cada 7 días**; la empresa buscaba hormigonar losa todos los días | Menos variabilidad del ciclo, mejor orden de la losa, menos horas extra y menos observaciones en protocolos; resultados en gráficos, sin cifras tabuladas | [V, DOI 10.24928/2025/0133] |
| Edificio Nuevo Huertos, San Pedro de la Paz, 2016 (tesis UCSC, Sandoval) | Medición lean de moldaje y hormigonado en torre sur de 5 pisos (~607 m²/piso), moldaje PERI; losa en 2 ciclos y muros en 4 ciclos por piso | Obra gruesa de la torre en ~14 semanas desde el 7-mar-2016 | La espera de grúa fue la causa más repetida de tiempo no productivo (capacho con grúa, brazo que no alcanzaba muros lejanos, fallas eléctricas) | [V, tesis UCSC 2016]; ~2,8 semanas por piso es [I] |
| Edificio de 7 pisos + 1 subterráneo, 3.753 m² en terreno de 624 m² (tesis U. de Chile 2024, Sandoval Luengo) | Programación con LPS y CPM sin seguimiento de problemas de obra gruesa | — | 62 % de los atrasos se atribuyen a mala programación del hormigonado (moldaje y grúa disponibles, feriados no analizados, rendimientos de cuadrilla ligados a falta de espacio); los profesionales percibían solo 54 % de ese 62 % | [V resumen, DOI 10.58011/f6dn-dp43; el PDF pide verificación de navegador] |

**GEPUC y takt.** No encontré publicaciones de GEPUC ni del Centro de Excelencia en Gestión de Producción UC sobre takt en edificios chilenos (búsqueda del 27-nov-2026). Hay una tesis UC sobre takt y LPS en escuelas de Lima, Perú (Zelaya Moya, DOI 10.7764/tesisuc/coc/107266) [V existencia]. Los dos casos chilenos publicados son de la misma consultoría brasileña (LD Consulting / UFRGS) [V autores]: es evidencia de una sola escuela.

### 4. Línea de balance (LOB) y LBMS
- La LOB grafica ubicaciones (pisos) en el eje vertical y tiempo en el horizontal; cada oficio es una línea y su pendiente es su ritmo. Con takt todas las líneas son paralelas; si una cuadrilla es más lenta su línea se acuesta y alcanza a la siguiente (choque) o abre un hueco (WIP) [I, lectura estándar; base: Arditi, Tokdemir y Suh 2001, DOI 10.1046/j.1365-232x.2001.00186.x, V título y DOI].
- Los practicantes ya fijaban ritmos con LOB antes de que se hablara de takt en construcción [V, Frandson 2013, introducción].
- El **LBMS** (sistema de gestión basado en ubicaciones, Kenley y Seppänen) agrega pronósticos: proyecta la línea real de cada oficio y avisa del choque antes de que ocurra. Seppänen, Ballard y Pesonen (2010) proponen cómo integrar LBMS con LPS en plan maestro, programación por fases, lookahead y plan semanal, a partir de Skanska Finlandia y un hospital en EE. UU.; el propio paper dice que el proceso falta probarlo en obra [V resumen, DOI 10.60164/87i4g2d4i].
- Diferencia práctica [I]: el LBMS acepta ritmos distintos y los pronostica; el takt obliga a un mismo ritmo y rebalancea cuadrillas o zonas para lograrlo.

### 5. Buffers en un edificio en altura (aplicación de Dlouhy 2019) [método V, ejemplos I]
| Tipo | Ejemplo en obra gruesa o terminaciones chilenas |
|---|---|
| Holgura sistémica | Sábado y domingo, o el sábado medio día |
| Takt vacío | Un piso donde no entra nadie una semana porque el yeso no estaba coordinado |
| Takt completo de holgura | Feriados de septiembre, temporal de lluvia o viento que para la grúa |
| Vagón de holgura | Tiempo de espera para descimbrar la losa según resistencia exigida por el calculista |
| Holgura dentro del vagón | Takt de 2,5 días con 2 días de trabajo: medio día de holgura (ejemplo del paper) |
| Takt de holgura entre trenes | 2 a 4 pisos de distancia entre la losa en ejecución y el primer piso con tabiques, por reapuntalamiento y seguridad |

### 6. Cómo mediría Alertín el ciclo real de piso con la cámara de la grúa
**Qué cámara.** Una cámara cenital en la pluma (o fija en la torre mirando la losa en ejecución) que saque una imagen cada pocos minutos. Nada colgado del gancho que no sea accesorio de izaje certificado [I; ver `research/02-vision-sensores-maquinas.md` §3.2].

**Qué estados se reconocen por sector de la losa** [I, diseño propio]:
| Estado | Señal visual | Hora que se registra |
|---|---|---|
| E0 Trazado | Losa recién hormigonada limpia, líneas de trazado, arranques de fierro | Inicio del ciclo del piso |
| E1 Moldaje de muros | Paneles verticales cerrando ejes; grúa moviendo paneles | Inicio y fin del vagón moldaje de muros |
| E2 Hormigón de muros | Capacho o manga de bomba sobre muros | Fin del vagón muros |
| E3 Moldaje de losa | Superficie de tableros o mesas cubriendo el sector | Inicio y fin del vagón moldaje de losa |
| E4 Fierro de losa | Malla visible sobre el tablero, cajas y ductos | Inicio y fin del vagón fierro |
| E5 Hormigonado de losa | Hormigón fresco cubriendo el sector, platachado | Fin del ciclo del piso |
Ciclo real del piso = hora E5 − hora E0 del mismo nivel; ciclo del vagón = fin − inicio de su estado por sector.

**Qué dice la literatura de que esto es factible** (por piezas, no el sistema completo):
- Una cámara de vigilancia de obra basta para seguir el giro de la pluma y, con el plano de faena, clasificar la actividad de la grúa en «hormigonado» o «movimiento de otros materiales» [V resumen, Yang, Vela, Teizer y Shi 2014, DOI 10.1061/(ASCE)CP.1943-5487.0000242].
- Los datos de la propia grúa muestran un patrón reconocible de hormigonado con capacho, con fases y avance [V resumen, Danel et al. 2022/2024, ECAM 31: 939-956, DOI 10.1108/ECAM-10-2021-0936].
- La segmentación semántica (U-Net mejorada) siguió en tiempo real el avance del hormigonado y detectó atrasos e interrupciones, con 90,85 % de precisión de segmentación en una obra real [V resumen, Zhang et al. 2025, DOI 10.1016/j.dibe.2025.100609].
- Revisión general del uso de fotos, time-lapse y video para medir desempeño en obra: Yang, Park, Vela y Golparvar-Fard 2015, DOI 10.1016/j.aei.2015.01.011 [V título y DOI].
- **No encontré** un trabajo que reconozca el ciclo completo moldaje → fierro → hormigón desde la grúa en edificios residenciales. Es un hueco, y por eso un buen tema para el hack [I, búsqueda del 27-nov-2026].

**Cómo detecta que un tren se atrasa** [I, reglas propuestas]:
1. **Vagón sobre takt.** Si un vagón lleva más tiempo en su sector que su ciclo planificado más su holgura, se avisa ese mismo día (control por debajo del takt, Frandson 2013).
2. **Desviación de ritmo.** Ciclo real menos takt, piso a piso. Dos pisos seguidos con desviación positiva = alerta al administrador (regla ya propuesta en `secuencia-edificio-hormigon`); tendencia creciente = el takt no es realista y hay que rebalancear.
3. **WIP abierto.** Más sectores con moldaje de losa que el plan permite sin hormigonar = trabajo en curso acumulado (señal de Barth 2020: WIP e índice de completitud de lotes).
4. **Grúa saturada.** Si la grúa pasa más de 9 h diarias ocupada o la fracción de tiempo en moldaje cae bajo lo planificado (55 % con 1 grúa y capacho), el vagón de moldaje de muros va a fallar (umbrales del CDT 2013).
5. **Buffer entre trenes.** Si la distancia entre la losa en ejecución y el piso con tabiques baja del mínimo planificado, se avisa a obra gruesa y a terminaciones. El piso de terminaciones no se ve desde la grúa: ese dato viene del plan semanal LPS o de la cámara de la ITO en el piso.
6. **Hormigonado fuera de horario.** El CDT dice que a veces se hormigona fuera del horario oficial: la cámara debe registrar esas horas o el ciclo saldrá mal medido.

**Límites legales y de personas.** La cámara mide sectores de losa, no personas. Una cámara usada para controlar el trabajo de personas debe cumplir los límites de la DT (Ord. 2328/130, ver `fichas/industria-chile/muestreo-trabajo-tp-tc-tnc.md`). La Ley 21.719 de datos personales entra en vigencia el **15 de octubre de 2027**, no el 1-dic-2026, porque la Ley 21.855 cambió su artículo primero transitorio [V, LeyChile, Ley 21.855 art. único N° 2, leído 27-nov-2026]. Las otras fichas que dicen «rige desde el 1-dic-2026» deben corregirse. Los indicadores son por cuadrilla o subcontrato, nunca rankings de trabajadores.

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «¿A qué ritmo vamos?» → pisos/mes y días por piso de los últimos 3 pisos, comparados con el takt del plan y con los datos CDT (1,5 a 3,1 pisos/mes medidos; 2,5 de meta; 6 como techo con 2 grúas).
- «¿Me alcanza una grúa para 3 pisos al mes con 1.000 m² de planta?» → cálculo con m² de moldaje de muro por piso, 25 m²/HG de mediana y 55 % de uso en moldaje; si no alcanza, las tres salidas del CDT: segunda grúa, cambiar a bomba o rediseñar las fases.
- «¿Cuántos sectores hago por piso?» → muestra el equilibrio de Dlouhy: más sectores dan un takt más corto, pero más takts que controlar y menos tiempo para reaccionar.
- «¿Qué vagón atrasa el tren?» → el estado con mayor desviación de ciclo en la semana, medido con las horas que registra la cámara.
- Alertas: vagón sobre takt + holgura; dos pisos seguidos sobre takt; WIP de losas abiertas; grúa sobre 9 h; buffer entre obra gruesa y terminaciones bajo el mínimo; avance ficticio en terminaciones (pisos con yeso «terminado» que siguen apareciendo en el plan semanal con remates).

## Errores comunes y trampas
- **Copiar el takt del folleto o de otra obra.** El CDT muestra que las metas de 2010 no sirvieron para 2011 por escasez de mano de obra y cambios normativos tras el 27F. El takt se valida con los primeros pisos (*first-run*).
- **Confundir takt con «trabajar más rápido».** El takt nivela: la cuadrilla rápida espera y la lenta se refuerza o se le achica la zona.
- **Medir el ritmo por hormigonado.** El hormigón es el fin del ciclo; el que marca el ritmo es el moldaje de muros (CDT 2013). Una cámara que solo ve camiones mixer ve tarde el atraso.
- **Esconder la holgura en cada partida.** Dlouhy 2019: el buffer se hace visible y se ubica (vagón de fraguado, takt de holgura entre trenes, holgura final).
- **Sectorizar sin grúa.** Más sectores exigen más movimientos de grúa por día; si la grúa ya está saturada, el takt corto no se sostiene.
- **Creer que hay mucha evidencia chilena.** Son dos papers de una misma consultora y tesis aisladas; las cifras de ritmo más sólidas son del CDT 2013 y tienen más de 13 años.
- **Pisos no tipo.** Primer piso, pisos con cambio de planta, transferencias y cubierta no siguen el takt: se planifican como takts vacíos o trenes distintos [I].

## Fuentes (URL, fecha de consulta)
1. Frandson, A., Berghede, K., y Tommelein, I. D. (2013). Takt Time Planning for Construction of Exterior Cladding. IGLC-21, Fortaleza, pp. 527-536. Sin DOI. https://www.iglc.net/papers/details/902/pdf (27-nov-2026). T1.
2. Dlouhy, J., Binninger, M., y Haghsheno, S. (2019). Buffer Management in Takt Planning: An Overview of Buffers in Takt Systems. IGLC-27, pp. 429-440. DOI 10.24928/2019/0226. https://iglcstorage.blob.core.windows.net/papers/iglc-9264d6a7-5e55-4e10-bbb7-fdb460c41313.pdf (27-nov-2026). T1.
3. Dlouhy, J., Binninger, M., Oprach, S., y Haghsheno, S. (2018). Mastering Complexity in Takt Planning and Takt Control: Using the Three Level Model. IGLC-26. DOI 10.24928/2018/0476 (27-nov-2026). T1.
4. Barth, K. B., Sterzi, M. P., Formoso, C. T., Alliende, J. I., Bertín, D., y Del Río, J. (2020). Implementation of Production System Design in House Building Projects: A Lean Journey in Chile. IGLC-28. DOI 10.24928/2020/0124 (27-nov-2026). T1.
5. Bonesi, F., Sterzi, M., Orellana, N. F. S., Villanueva, R. A. B., y Barth, K. B. (2025). Roadmap for Implementing Standardized Work in Construction Process with Takt Time Planning. IGLC-33, pp. 436-447. DOI 10.24928/2025/0133 (27-nov-2026). T1.
6. CDT (abr-2013). Productividad en obras de edificación en Chile (Asesorías CALIBRE). Captura Wayback del 5-jun-2023: http://web.archive.org/web/20230605075720id_/https://www.cdt.cl/download/132812/ (archivo truncado a 1 MB, texto rescatado con Ghostscript; 27-nov-2026). T1.
7. Sandoval Carrasco, N. C. (2016). Estudio para identificar las demoras en los procesos de hormigonado y colocación de moldaje en edificación en altura. Memoria de Ingeniería Civil, UCSC. https://tesis.ucsc.cl/bitstreams/c01c0300-9a7b-4a1a-a2cb-9a616703079f/download (27-nov-2026). T1 (memoria de título).
8. Sandoval Luengo, J. A. (2024). Incidencia de la programación de hormigonado para obras habitacionales. Memoria, U. de Chile. DOI 10.58011/f6dn-dp43. https://repositorio.uchile.cl/handle/2250/203737 (solo resumen, 27-nov-2026). T1.
9. Seppänen, O., Ballard, G., y Pesonen, S. (2010). The Combination of Last Planner System and Location-Based Management System. Lean Construction Journal, 43-54. DOI 10.60164/87i4g2d4i (27-nov-2026). T1.
10. Arditi, D., Tokdemir, O. B., y Suh, K. (2001). Scheduling system for repetitive unit construction using line-of-balance technology. ECAM 8, 90-103. DOI 10.1046/j.1365-232x.2001.00186.x (solo metadatos, 27-nov-2026). T1.
11. Kenley, R., y Seppänen, O. (2006/2010). Location-Based Management for Construction. Routledge. DOI 10.4324/9780203030417 (solo metadatos, 27-nov-2026). T1.
12. Yang, J., Vela, P., Teizer, J., y Shi, Z. (2014). Vision-Based Tower Crane Tracking for Understanding Construction Activity. J. Comput. Civ. Eng. 28(1), 103-112. DOI 10.1061/(ASCE)CP.1943-5487.0000242 (resumen, 27-nov-2026). T1.
13. Danel, Lafhaj, Puppala, BuHamdan, Lienard y Richard (2022, en línea; 2024, vol. 31). Identifying tower crane activities with data: the case of the concrete pouring. ECAM 31, 939-956. DOI 10.1108/ECAM-10-2021-0936 (resumen, 27-nov-2026). T1.
14. Zhang et al. (2025). Vision-based real-time progress tracking and productivity analysis of the concrete pouring process. Developments in the Built Environment 21, 100609. DOI 10.1016/j.dibe.2025.100609 (resumen, 27-nov-2026). T1.
15. Yang, J., Park, M.-W., Vela, P. A., y Golparvar-Fard, M. (2015). Construction performance monitoring via still images, time-lapse photos, and video streams. Advanced Engineering Informatics 29, 211-224. DOI 10.1016/j.aei.2015.01.011 (solo metadatos, 27-nov-2026). T1.
16. Ley 21.855, modifica la Ley 21.719 (vigencia 15-oct-2027). LeyChile JSON: https://nuevo.leychile.cl/servicios/Navegar/get_norma_json?idLey=21855 (27-nov-2026). T1.
17. Existencia, sin leer el contenido: Tommelein (2017), Collaborative Takt Time Planning of Non-Repetitive Work, DOI 10.24928/2017/0271; Jabbari, Tommelein y Kaminsky (2020), Workload leveling based on work space zoning for takt planning, Autom. Constr. 118, DOI 10.1016/j.autcon.2020.103223; Power (2024), Takt complementing Last Planner System on residential construction projects, DOI 10.5130/ajceb.v24i4/5.8846; Lehtovaara et al. (2020), Takt Maturity Model (Finlandia, 17 proyectos residenciales terminados), DOI 10.24928/2020/0017; Zelaya Moya, tesis UC, DOI 10.7764/tesisuc/coc/107266 (Crossref, 27-nov-2026).

## Temas nuevos que abrió esta ficha (para el backlog)
- `dimensionamiento-grua-horas-grua` (oficio): ábacos CDT de horas grúa contra m² de moldaje, capacho, bomba o manga, y cuándo poner una segunda grúa.
- `tren-terminaciones-avance-ficticio` (oficio): secuencia de ingreso de terminaciones (eléctricas → yeso → tabiques → nivelación), avance ficticio y takt de terminaciones en edificios chilenos.
- `vision-ciclo-piso-camara-pluma` (ciencia): dataset y modelo para reconocer los estados E0-E5 de losa desde la pluma (hueco en la literatura; candidato para el hack).
- `ley-21719-vigencia-2027` (normativa): corregir en todas las fichas la fecha de vigencia por la Ley 21.855 (15-oct-2027) y lo que cambia para cámaras y datos en obra.
