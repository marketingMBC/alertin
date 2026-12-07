# Predecir atrasos de obra con indicadores Last Planner y valor ganado: qué se puede, con cuántos datos y cómo lo valida Alertín
Área: oficio · Fecha: 2026-11-27 · Confianza: media (alta en la evolución del PPC por tramo de avance de Lagos y Alarcón 2020 y en el caso de clases desbalanceadas de Awada et al. 2021, ambos leídos completos; media en TMR, porque la evidencia es de simulación; baja en la precisión de los modelos de ML, de los que solo leí resúmenes) · Autor: Investigación asistida por IA · Sirve a: Alertín (agente de obra), equipo del Hack CChC 2026 (Track 02), especialista openBIM, pitch del equipo (qué se puede prometer)

**Para no duplicar.** Las definiciones de LPS, PPC, PCR, CNC, TMR y los valores chilenos acumulados de PPC y CNC están en `fichas/oficio/last-planner-lean-chile.md`. SPI, CPI, EAC, la tabla de alertas de valor ganado y la propiedad de que el SPI en pesos converge a 1 están en `fichas/oficio/curva-s-programacion-financiera.md`. Takt y LBMS están en `fichas/oficio/takt-planning-edificacion-altura.md`. La bibliografía chilena de lean está en `fichas/ciencia/lit-productividad-lean-chile.md`. Esta ficha agrega lo que falta: **cómo se pronostica el plazo**, qué precisión reporta cada método y con cuánta muestra, y qué alerta honesta puede dar Alertín con pocas obras.

## En una frase
Con LPS se puede separar desde el primer 10 % de avance a las obras que van a terminar atrasadas de las que no. El mejor modelo chileno publicado pronostica el resultado de plazo con un error medio de 1,24 puntos, pero usó 164 obras. Con pocas obras, Alertín no debe vender una «IA que predice»: debe dar **alertas por reglas con umbral citado más tendencia**, un rango de plazo por earned schedule y una validación declarada contra obras cerradas.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **PPC y CNC son indicadores adelantados; SPI y CPI son rezagados.** El SPI y el CPI necesitan desviaciones grandes para moverse y son poco precisos al principio de la obra [V, Lagos y Alarcón 2020 §«Background», citando a Lipke et al. 2009]. El PPC, en cambio, separa a las obras exitosas de las atrasadas desde el tramo de 0-10 % de avance: 74 % contra 61 %, p = 0,009 [V, Lagos y Alarcón 2020 tabla 4].
2. **La diferencia se sostiene en toda la obra, de 13 a 15 puntos de PPC.** La desviación estándar del PPC de las obras atrasadas es 6 a 9 puntos mayor. Las exitosas suben su PPC de forma pareja, cerca de 1 punto por cada 10 % de avance, de ~75 % a ~85 %. Las atrasadas tienen un peak en el tercio medio y **caen en el último tercio** (62 % en el tramo 80-90 %) [V, Lagos y Alarcón 2020 tabla 4, figs. 3-4].
3. **Esa evidencia es de 25 obras, no de 48.** De 48 edificios en altura con IMPERA (2014-2019) se excluyeron los que cambiaron la línea base tarde y los que no aplicaban LPS de forma sistemática. Quedaron 13 exitosas y 12 atrasadas [V, ídem §«Case selection» y §«Success criteria»]. Una obra con LPS desordenado puede no comportarse así.
4. **Un modelo chileno con ML existe y es el referente.** Lagos, Herrera, Mac Cawley y Alarcón (2024) evaluaron 18 modelos con 15 indicadores LPS. Usaron 1.464 puntos de muestra de 164 proyectos en 9 tramos de ejecución. El modelo elegido pronosticó el resultado de plazo con **MAE de 1,24 % y R² de 0,96** en promedio, «usando solo indicadores LPS», y los autores lo proponen como alerta temprana dentro de software LPS [V, resumen en el Portal del Investigador ANID, leído 27-nov-2026]. No leí el texto completo: no sé si la validación fue por proyecto o por punto. Si fue por punto, puntos de una misma obra pueden quedar a la vez en entrenamiento y en prueba, y el error real sería mayor [I].
5. **TMR predice el plazo mejor que PPC, pero solo en simulación.** En 46.656 escenarios simulados, al subir el TMR baja la duración del proyecto, con rendimientos decrecientes sobre TMR ≈ 0,4. Un PPC alto, en cambio, puede convivir con una obra larga: hubo PPC cercano a 1 con TMR ≈ 0,2 y duraciones sobre 75 semanas. Los autores agregan que el PPC «puede maquillarse» comprometiendo poco [V, Hamzeh, Zankoul y Rouhana 2015, CME 33(4), conclusiones]. No hay validación con obras reales chilenas.
6. **El earned schedule es la línea base honesta para pronosticar la fecha de término.** Batselier y Vanhoucke (2015) evaluaron los métodos de pronóstico EVM en 51 proyectos reales, la mayoría de construcción, y concluyen que se logran pronósticos «muy precisos» y que el mejor método depende del momento y de la estructura de la red [V, resumen OpenAlex]. Con suavizamiento exponencial y *reference class forecasting* mejoraron sobre esos métodos en 23 proyectos reales [V, Batselier y Vanhoucke 2017, resumen UGent].
7. **«93 % de exactitud» puede ser un modelo que no detecta nada.** En 1.001 solicitudes de hormigonado de un edificio residencial, solo 8 % fueron rechazadas. Un random forest tuvo **93,3 % de exactitud con 11,1 % de recall**: detectó 1 de cada 9 rechazos. Tras balancear y ajustar, quedó en 91,1 % de exactitud, 44 % de precisión y 61,1 % de recall [V, Awada, Srour y Srour 2021, J. Manage. Eng. 37(1), tablas 3 y 5]. Si casi todas las semanas son «normales», la exactitud no dice nada. Alertín debe reportar recall y falsas alarmas.

## Detalle técnico (cifras, artículos, procedimientos, con [V] fuente+fecha o [I])

### 1. Evolución del PPC por tramo de avance (Chile, edificación en altura)
Fuente: Lagos y Alarcón 2020, IGLC-28, DOI 10.24928/2020/0052, tabla 4 [V, PDF leído 27-nov-2026]. «Éxito» = desviación de plazo < 8 % y SPI ≥ 94 %, regla obtenida con K-means sobre SPI y desviación.

| Tramo (acumulado) | PPC atrasadas | PPC exitosas | d. e. PPC atrasadas | d. e. PPC exitosas |
|---|---|---|---|---|
| 0-10 % | 61 % | 74 % | 19 % | 9 % |
| 0-30 % | 65 % | 78 % | 18 % | 9 % |
| 0-50 % | 68 % | 80 % | 16 % | 10 % |
| 0-70 % | 69 % | 81 % | 16 % | 9 % |
| 0-100 % | 68 % | 83 % | 15 % | 10 % |

Todas las diferencias del acumulado son significativas (p ≤ 0,004). Correlaciones (Pearson) con el resultado final: PPC promedio con la desviación de plazo, r = 0,68; con el SPI, r = 0,58. Total de CNC con la desviación de plazo, r = 0,50; CNC por semana con el SPI, r = 0,57 [V, tabla 2]. Las obras exitosas registraron 8,7 CNC por semana, contra 16,3 [V, tabla 3].

### 2. Métodos de pronóstico de plazo: qué reportan
| Familia | Trabajo | Datos | Qué predice | Precisión reportada | Lectura |
|---|---|---|---|---|---|
| Comparación de grupos LPS | Lagos y Alarcón 2020, DOI 10.24928/2020/0052 | 25 obras chilenas, 1.495 semanas | Éxito o atraso (clasificación) | Diferencias significativas desde 0-10 % de avance; regresión de la desviación de plazo con el PPC, R² 0,464 | [V PDF] |
| ML sobre indicadores LPS | Lagos, Herrera, Mac Cawley y Alarcón 2024, AutCon 167:105716, DOI 10.1016/j.autcon.2024.105716 | 164 proyectos, 1.464 puntos, 15 indicadores, 9 tramos | Combinación del SPI al término planificado y la desviación de plazo al término | MAE 1,24 %, R² 0,96 (promedio de tramos) | [V resumen ANID]; esquema de validación sin verificar |
| ML para métricas LPS | Shehab, Salhab, Pourrahimian, Noueihed y Lucko 2022, CRC, DOI 10.1061/9780784483978.031 | No declarado en el resumen | Las propias métricas LPS (p. ej. PPC futuro) | Marco y modelos «comparados y refinados», sin cifra en el resumen | [V resumen] |
| Simulación del lookahead | Hamzeh et al. 2015, CME 33(4), DOI 10.1080/01446193.2015.1047878 | 46.656 escenarios simulados | Duración según TMR y PPC | Cualitativo: TMR liga más con la duración que el PPC | [V PDF] |
| Confiabilidad y productividad | González, Alarcón y Mundaca 2008, PP&C 19(5), DOI 10.1080/09537280802059023 | Una obra de vivienda | Índices PRI (confiabilidad por actividad) y PPI (productividad) | Relación «positiva y fuerte», sin cifra en el resumen | [V resumen]; obra chilena [I, por los autores] |
| EVM / earned schedule | Batselier y Vanhoucke 2015, JCEM, DOI 10.1061/(ASCE)CO.1943-7862.0001008 | 51 proyectos reales, mayoría construcción + Monte Carlo | Duración y costo finales | «Muy precisos»; el mejor método depende del momento y de la red | [V resumen] |
| EVM + suavizamiento + clase de referencia | Batselier y Vanhoucke 2017, IJPM, DOI 10.1016/j.ijproman.2016.10.003 | 23 proyectos reales | Duración y costo | Mejora «considerable» sobre los mejores métodos previos | [V resumen] |
| Bayes sobre la curva S | Kim y Reinschmidt 2009, JCEM 135(3):178, DOI 10.1061/(ASCE)0733-9364(2009)135:3(178) | Estudio comparativo | Duración con intervalo de confianza | Al principio, más precisa que EVM y ES y tan precisa como CPM | [V resumen] |
| Filtro de Kalman + ES | Kim y Reinschmidt 2010, JCEM, DOI 10.1061/(ASCE)CO.1943-7862.0000192 | 2 proyectos reales | Duración probabilística | Usable desde el inicio «sin pérdida significativa» de precisión | [V resumen] |
| ML de factores de riesgo | Gondia, Siam, El-Dakhakhni y Nassar 2020, JCEM 146(1), DOI 10.1061/(ASCE)CO.1943-7862.0001736 | 51 proyectos (Egipto), puntajes de riesgo declarados por jefes de proyecto | Magnitud del atraso | Naive Bayes mejor que árbol de decisión, con validación cruzada | [V resumen]; n = 51 y Egipto [V, según Awada et al. 2021] |
| Ensambles de ML | Egwim et al. 2021, MLWA 6:100166, DOI 10.1016/j.mlwa.2021.100166 | Encuesta a expertos | Atraso sí o no | Los ensambles superan al algoritmo individual | [V resumen]; tamaño de muestra sin verificar (PDF bloqueado) |
| ML sobre flujo de datos de obra | Awada, Srour y Srour 2021, J. Manage. Eng. 37(1):04020104, DOI 10.1061/(ASCE)ME.1943-5479.0000873 | 1.001 solicitudes de hormigonado, 1 proyecto | Rechazo de la inspección y su efecto en la duración | Recall 61,1 %; la duración difiere 10 % de la del CPM con holguras fijas | [V PDF] |

**Patrón que sale de la tabla** [I]: los modelos «de factores de riesgo» (Gondia, Egwim) se entrenan con encuestas o puntajes que da una persona. Sirven para estudiar causas, pero no para operar una obra semana a semana. Los modelos que usan **datos que la obra ya registra** (LPS en Lagos 2024, solicitudes de inspección en Awada 2021) son los que Alertín puede alimentar.

### 3. Combinar LPS con valor ganado: la matriz de concordancia
LPS mira la semana, el valor ganado mira el contrato. En 36 obras chilenas el PPC y el SPI se movieron juntos en el 100 % de los casos, de forma significativa en el 36 % [V, Alarcón et al. 2014, ya en `last-planner-lean-chile.md`]. Cuando se separan, la discordancia es la señal [I, diseño]:

| PPC (4 semanas) | SPI(t) earned schedule | Lectura probable | Qué pide Alertín |
|---|---|---|---|
| Alto (≥ 80 %) | ≥ 0,95 | En control | Nada; vigilar la tendencia |
| Alto | < 0,90 | Compromisos holgados (se compromete poco) o plan semanal desconectado del maestro: se cumple lo prometido, pero no lo crítico | Comparar tareas comprometidas contra la ruta crítica y la carga contra el rendimiento de cuadrilla (Hamzeh 2015: el PPC «puede maquillarse») |
| Bajo (< 70 %) | ≥ 0,95 | La holgura está absorbiendo la variabilidad; el atraso todavía no llega al contrato | Alerta temprana: es la ventana en que la acción sirve (Lagos y Alarcón 2020) |
| Bajo | < 0,90 | Atraso confirmado | Escalar: plan de recuperación y CNC internas por partida |

El SPI(t) se calcula con el earned schedule: ES = C + (EV − PV_C) ÷ (PV_C+1 − PV_C), donde C es el último período completo cuyo PV es ≤ EV, y SPI(t) = ES ÷ AT (tiempo real) [I, fórmula estándar de Lipke; no leí el artículo original, la definición de ES y SPI(t) está en `curva-s-programacion-financiera.md`]. Pronóstico de duración: IEAC(t) = AT + (PD − ES) ÷ PF, donde PD es la duración planificada. Con PF = 1, se asume que el resto se ejecuta según el plan; con PF = SPI(t), que sigue el ritmo actual [I, estándar ES]. **Alertín muestra las dos como un rango**, no como un número.

### 4. Alerta temprana honesta con pocas obras (diseño de Alertín, [I] salvo lo marcado)
**Principio:** con menos de unas 20 obras cerradas de la misma tipología, Alertín **no entrena un modelo**. Usa reglas cuyos umbrales vienen de la literatura chilena, más tendencia sobre la propia obra, y cada alerta dice de dónde sale su umbral. Lagos 2024 necesitó 164 proyectos. Con 5 obras, un modelo de ML solo memoriza.

| Regla | Disparo | Base del umbral |
|---|---|---|
| R1 · PPC de obra atrasada | PPC acumulado < 70 % pasado el 10 % de avance | Las atrasadas promedian 61-69 % en todos los tramos, las exitosas 74-83 % [V, Lagos y Alarcón 2020 tabla 4] |
| R2 · Variabilidad | d. e. del PPC de las últimas 8 semanas > 15 % | Atrasadas 15-19 %, exitosas 9-10 % [V, ídem]; la ventana de 8 semanas es diseño [I] |
| R3 · Caída del último tercio | Pendiente del PPC negativa en 3 tramos de 10 % seguidos después del 60 % de avance | Patrón de las obras atrasadas [V, ídem fig. 3]; la regla es diseño [I] |
| R4 · CNC propias | > 60 % de las CNC del mes atribuibles a la constructora | Atrasadas 60,9 %, exitosas 37,8 %, en obras industriales [V, Lagos et al. 2020, en `last-planner-lean-chile.md`] |
| R5 · Ceguera de restricciones | < 5 restricciones por 100 tareas a la semana | 4,1 en las atrasadas contra 8,4 en las exitosas, en obras industriales [V, ídem]; el corte en 5 es diseño [I] |
| R6 · Lookahead vacío | TMR < 0,4 sostenido 3 semanas | Sobre ~0,4 el beneficio en duración se aplana, en simulación [V, Hamzeh et al. 2015]; aplicarlo a obra real es [I] |
| R7 · Discordancia | PPC ≥ 80 % y SPI(t) < 0,90 en dos cortes seguidos | Matriz §3 [I]; el 0,90 es del GAO (ver `curva-s-programacion-financiera.md`) |
| R8 · Rango de término | IEAC(t) con PF = SPI(t) supera el plazo contractual en > 5 % | [I]; se reporta junto con el IEAC con PF = 1 |

**Tendencia:** sobre la serie semanal de PPC, Alertín calcula la media móvil de 4 semanas y la pendiente de las últimas 6. Una alerta por tendencia se dispara solo si la pendiente sigue en la misma dirección dos semanas seguidas, para no alertar por una semana con lluvia [I, diseño].

**Cómo se habla:** «En las 25 obras chilenas estudiadas por Lagos y Alarcón, las que terminaron atrasadas tenían a esta altura un PPC de 65 % en promedio; tu obra va en 63 %. No es una predicción: es la señal que en esa muestra apareció antes del atraso». Nunca: «la IA predice que te vas a atrasar 4 semanas».

### 5. Cómo se valida (y con cuántos datos)
1. **Backtesting con obras cerradas.** Se reproduce la obra semana a semana, usando en cada corte solo los datos disponibles hasta ese día, y se registra cuándo se habría disparado cada regla [I, diseño].
2. **Etiqueta de resultado fija antes de mirar:** «atrasada» = desviación de plazo ≥ 8 % o SPI final < 94 %, el criterio de Lagos y Alarcón 2020 [V], para que sea comparable con la literatura chilena.
3. **Métricas que importan:** recall (de las obras que se atrasaron, en cuántas alertó), falsas alarmas por obra y mes, y **anticipación** (semanas entre la primera alerta y el momento en que el SPI cruzó 0,90). La exactitud no se usa sola: ver el 93,3 % con recall de 11,1 % [V, Awada et al. 2021].
4. **Pronóstico de duración:** error absoluto del IEAC(t) contra la duración real al 25, 50 y 75 % de avance, comparado con la línea base ingenua (plazo contractual) y con el ES de PF = 1 [I, diseño en la línea de Batselier y Vanhoucke 2015].
5. **Separación por obra, no por semana:** cuando haya suficientes obras para un modelo, se valida dejando fuera una obra completa (*leave-one-project-out*). Mezclar semanas de una misma obra en entrenamiento y en prueba infla la precisión [I].
6. **Modo sombra:** en obras nuevas, Alertín registra la alerta sin mostrarla al equipo, y al cierre se compara contra el resultado. Recién con esa evidencia se activa [I].
7. **Escalones de datos** [I, juicio]: menos de 10 obras = solo reglas con umbral de la literatura. Entre 10 y 30 obras de una tipología = recalibrar umbrales y probar una regresión logística simple con 2 o 3 variables (PPC acumulado, d. e., % de CNC internas). Desde ~100 obras con LPS sistemático = vale la pena intentar el enfoque de Lagos 2024.

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «¿Vamos a llegar al plazo?» → rango IEAC(t) con PF = 1 y PF = SPI(t), estado R1-R8 y comparación con las obras chilenas de referencia, con n y fuente.
- «¿Por qué alertás si el SPI está en 0,97?» → porque PPC y CNC son adelantados y el SPI rezagado (Lagos y Alarcón 2020), y muestra en qué regla y tramo está.
- «Tenemos PPC 92 % y vamos atrasados, ¿cómo?» → matriz de concordancia: revisar si lo comprometido es lo crítico y si se compromete poco.
- «¿Ustedes tienen IA que predice atrasos?» → «Tenemos alertas con umbrales publicados de obras chilenas y las validamos contra tus obras cerradas. El modelo con ML que se publicó en Chile usó 164 proyectos».
- Alerta semanal de cierre de plan: R1-R8 con semáforo, cada una con su fuente y la pendiente de las últimas 6 semanas.

## Errores comunes y trampas
- **Vender R² 0,96 como precisión de Alertín.** Es de Lagos 2024, con 164 proyectos IMPERA y un esquema de validación que no verifiqué; no se transfiere a una obra sin ese historial [I].
- **Usar la exactitud con clases desbalanceadas.** Si 9 de cada 10 semanas están «bien», un modelo que siempre dice «bien» tiene 90 % de exactitud [V, Awada et al. 2021 §«Unbalanced data»].
- **Tomar los umbrales chilenos como norma.** Salen de 25 obras de edificación (PPC) y 23 industriales (CNC, restricciones), seleccionadas por aplicar LPS de forma sistemática [V]. En otra tipología pueden no servir.
- **Confiar en el TMR como si estuviera probado en terreno.** La evidencia de Hamzeh 2015 es de simulación [V]; en lo leído no hay valores de TMR de obras chilenas.
- **Usar el SPI en pesos para pronosticar el término.** Converge a 1 al final aunque la obra termine tarde; para la fecha se usa el SPI(t) (ver `curva-s-programacion-financiera.md`).
- **Entrenar con encuestas de factores de riesgo** (estilo Gondia o Egwim) y aplicarlo a una obra: predicen desde la opinión de un jefe de proyecto, no desde los datos de la semana [I].
- **Validar por semana mezclando obras:** infla el resultado; se valida por obra completa [I].
- **Cambiar la línea base y seguir comparando:** Lagos y Alarcón 2020 excluyeron esas obras por la misma razón [V]. Alertín marca el rebaseline y reinicia la serie de SPI(t).

## Fuentes (URL, fecha de consulta)
1. Lagos, C., y Alarcón, L. F. (2020). Using Percent Plan Completed for Early Success Assessment in the Last Planner System®. IGLC-28, pp. 469-480. DOI 10.24928/2020/0052. PDF IGLC leído completo, 27-nov-2026. T1.
2. Lagos, C. I., Herrera, R. F., Mac Cawley, A. F., y Alarcón, L. F. (2024). Predicting construction schedule performance with last planner system and machine learning. *Automation in Construction* 167:105716. DOI 10.1016/j.autcon.2024.105716. Resumen en https://investigadores.anid.cl/es/public_search/work?id=762489 (27-nov-2026); texto completo cerrado (ScienceDirect 403). T1.
3. Hamzeh, F. R., Zankoul, E., y Rouhana, C. (2015). How can «tasks made ready» during lookahead planning impact reliable workflow and project duration? *Construction Management and Economics* 33(4):243-258. DOI 10.1080/01446193.2015.1047878. PDF en scholarworks.aub.edu.lb, leído 27-nov-2026. T1.
4. Awada, M., Srour, F. J., y Srour, I. M. (2021). Data-Driven Machine Learning Approach to Integrate Field Submittals in Project Scheduling. *Journal of Management in Engineering* 37(1):04020104. DOI 10.1061/(ASCE)ME.1943-5479.0000873. PDF en scholarworks.aub.edu.lb (copia de autor), leído 27-nov-2026. T1.
5. Batselier, J., y Vanhoucke, M. (2015). Empirical Evaluation of Earned Value Management Forecasting Accuracy for Time and Cost. *JCEM*. DOI 10.1061/(ASCE)CO.1943-7862.0001008. Resumen vía api.openalex.org, 27-nov-2026. T1.
6. Batselier, J., y Vanhoucke, M. (2017). Improving project forecast accuracy by integrating earned value management with exponential smoothing and reference class forecasting. *IJPM*. DOI 10.1016/j.ijproman.2016.10.003. Resumen en https://biblio.ugent.be/publication/8504456, 27-nov-2026. T1.
7. Batselier, J., y Vanhoucke, M. (2015). Evaluation of deterministic state-of-the-art forecasting approaches for project duration based on earned value management. *IJPM*. DOI 10.1016/j.ijproman.2015.04.003. Solo metadatos (Crossref), 27-nov-2026. T1.
8. Kim, B.-C., y Reinschmidt, K. F. (2009). Probabilistic Forecasting of Project Duration Using Bayesian Inference and the Beta Distribution. *JCEM* 135(3):178. DOI 10.1061/(ASCE)0733-9364(2009)135:3(178). Resumen OpenAlex, 27-nov-2026. T1.
9. Kim, B.-C., y Reinschmidt, K. F. (2010). Probabilistic Forecasting of Project Duration Using Kalman Filter and the Earned Value Method. *JCEM*. DOI 10.1061/(ASCE)CO.1943-7862.0000192. Resumen OpenAlex, 27-nov-2026. T1.
10. Gondia, A., Siam, A., El-Dakhakhni, W., y Nassar, A. H. (2020). Machine Learning Algorithms for Construction Projects Delay Risk Prediction. *JCEM* 146(1). DOI 10.1061/(ASCE)CO.1943-7862.0001736. Resumen en experts.mcmaster.ca y OpenAlex, 27-nov-2026. T1.
11. Egwim, C., Alaka, H., Toriola-Coker, L., Balogun, H., y Sunmola, F. (2021). Applied artificial intelligence for predicting construction projects delay. *Machine Learning with Applications* 6:100166. DOI 10.1016/j.mlwa.2021.100166. Resumen OpenAlex, 27-nov-2026 (PDF CC BY-NC-ND con 403 a lectores automáticos). T1.
12. Shehab, L., Salhab, D., Pourrahimian, E., Noueihed, K., y Lucko, G. (2022). Machine Learning Framework to Predict Last Planner System Performance Metrics. Construction Research Congress 2022. DOI 10.1061/9780784483978.031. Resumen OpenAlex, 27-nov-2026. T1.
13. González, V., Alarcón, L. F., y Mundaca, F. (2008). Investigating the relationship between planning reliability and project performance. *Production Planning & Control* 19(5):461-474. DOI 10.1080/09537280802059023. Resumen OpenAlex, 27-nov-2026. T1.
14. Lipke, W., Zwikael, O., Henderson, K., y Anbari, F. (2009). Prediction of project outcome. *IJPM* 27:400-407. DOI 10.1016/j.ijproman.2008.02.009. Solo metadatos; citado por Lagos y Alarcón 2020 sobre la imprecisión temprana del SPI. T1.

## Temas nuevos que abrió esta ficha (para el backlog)
- `lagos-2024-ml-lps-texto-completo` (ciencia): conseguir el texto de Lagos et al. 2024 (vía repositorio UC o los autores) para verificar el esquema de validación, los 15 indicadores y cuál variable pesa más.
- `solicitudes-inspeccion-ito-como-dato` (oficio): las solicitudes de hormigonado y las inspecciones de la ITO (libro de obra) como flujo de datos para pronosticar, a la Awada 2021, en formato chileno.
- `tmr-medicion-en-obra-chile` (oficio): cómo medir TMR y tareas nuevas («New tasks») en un lookahead chileno, y si IMPERA lo reporta.
- `backtesting-alertas-obra` (proyectos): protocolo para reconstruir 5-10 obras cerradas de una constructora piloto y medir recall, falsas alarmas y anticipación de R1-R8.
- `earned-schedule-pronostico-plazo` (ciencia): ya propuesto en `curva-s-programacion-financiera.md`; esta ficha suma Kim y Reinschmidt (Bayes y Kalman) y Batselier y Vanhoucke 2017 (XSM con clase de referencia).
