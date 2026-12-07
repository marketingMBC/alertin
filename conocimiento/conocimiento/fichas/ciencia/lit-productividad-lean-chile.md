# Literatura científica sobre productividad y lean construction en Chile: mapa de autores, revistas, métodos de medición y hallazgos citables
Área: ciencia · Fecha: 2026-11-27 · Confianza: alta en metadatos (30 DOI verificados en Crossref el 27-nov-2026) y en las cifras de los 9 papers leídos completos; media en los que solo tienen resumen; baja en la serie histórica de RIC 1988-1990 (solo título y metadatos) · Autor: Investigación asistida por IA · Sirve a: Alertín (citar evidencia chilena cuando le pregunten «¿esto está probado?»), equipo del Hack CChC 2026, especialista openBIM, pitch del equipo

Convención: [V] leído en la fuente (PDF completo o resumen oficial en OpenAlex/Crossref) el 27-nov-2026 · [I] inferido, cita secundaria o cálculo propio.

**Para no duplicar.** Las definiciones de LPS, PPC, CNC, PCR, Takt y VDC y los valores de PPC de obras chilenas (Lagos y Alarcón 2020; Lagos et al. 2020; Alarcón et al. 2008; Barth et al. 2020) ya están en `fichas/oficio/last-planner-lean-chile.md`. La serie DICTUC de TP/TC/TNC, el informe CNP 2020 y el IPLC de la CDT están en `fichas/industria-chile/productividad-construccion-chile.md`. Los rendimientos HH por partida están en `fichas/oficio/rendimientos-mano-obra.md`. Esta ficha agrega **la bibliografía**: quién publica, dónde, con qué método, qué encontró y qué tan fuerte es cada evidencia.

## En una frase
La investigación chilena en productividad y lean nace en la PUC (Serpell y Alarcón, desde fines de los 80 en la Revista Ingeniería de Construcción), se consolida con el GEPUC y el software IMPERA en los 2000 y hoy se reparte entre la PUC, la PUCV (Herrera), la UBB (Forcael), la UNAB (Toledo) y la UdeC/UCSC (Araya, Sierra, Salazar). Su evidencia más fuerte es de **planificación** (PPC y Last Planner con decenas de obras); la de **productividad de mano de obra en terreno** es mucho más delgada: casos únicos, encuestas y muestreos de los 90.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Hay tres escalas de evidencia y no se mezclan.** (a) Macro: la productividad total de factores (PTF) de la construcción chilena estuvo plana 1986-2011 y cayó en 2011-2015 [V, Idrovo-Aguirre y Serey 2018]. (b) Empresa y proyecto: benchmarking de prácticas de gestión y PPC [V, Castillo et al. 2018; Alarcón et al. 2014]. (c) Cuadrilla: muestreo del trabajo TP/TC/TNC y cartas de balance [V, Toledo et al. 2025; Serpell, Alarcón y Ghio 1996]. Una cifra de una escala no sirve para hablar de otra.
2. **Lo que frena la productividad en terreno, según los propios trabajadores chilenos:** materiales, herramientas, retrabajo, equipos, disponibilidad de camiones y motivación. La razón principal de rotación fue la expectativa de sueldo [V, Rivas et al. 2011, encuestas a trabajadores y mandos medios de una constructora chilena].
3. **Lean sí mueve los indicadores, pero la evidencia es de casos.** En un desarrollo minero subterráneo (Codelco), al implementar LPS el avance diario subió de 12,7 a 20,5 m (+61 %), las tronaduras de 4,8 a 6,7 por día (+40 %) y el cumplimiento del programa de 60,9 % a 81,4 %, con menos variabilidad [V, Baladrón y Alarcón 2017, tabla 1]. Es un solo proyecto.
4. **Las empresas dicen que creen en lean más de lo que lo practican.** En el diagnóstico de 7 constructoras chilenas, 90 % de los gerentes dijo que lean es central, pero en las 11 obras visitadas solo 27 % medía el PCR, 36 % gestionaba el inventario de trabajo ejecutable, 36 % resolvía las CNC y 9 % estandarizaba procesos [V, Salvatierra et al. 2015, tabla 2].
5. **La medición manual es el cuello de botella, y ahí entra la visión por computador.** En una obra de 16 pisos en San Joaquín, un YOLOv5 entrenado con 1.500 imágenes clasificó posturas de carpinteros de moldaje de losa en trabajo productivo o contributivo con mAP > 0,85 en entrenamiento, pero en la medición real, en la tarea mejor resuelta, reconoció 34 de las 59 imágenes que el observador había clasificado como TP o TC (58 %): 34 de 47 en TP (72 %) y **0 de 12 en TC** [V, Toledo, Lorca y Mora 2025, tabla 1]. Prometedor, todavía no confiable para reemplazar al observador.
6. **Los cambios de turno también tienen costo de productividad medible.** En una faena minera a 3.850 m s. n. m., pasar de 14x7 (9,6 h) a 10x10 (11 h) costaba 27 HH por trabajador al mes reconocidas, más 2,32 % al mes de pérdida por fatiga estimada con un modelo probabilístico [V, Arriagada y Alarcón 2014].
7. **El diseño también es fuente de pérdida.** En proyectos de diseño chilenos las prácticas lean de diseño están en «niveles iniciales» (64 proyectos) y los equipos que usan BIM + lean interactúan más [V, Herrera et al. 2019 y 2021]. En 37 oficinas de cálculo se identificaron 25 actividades que no agregan valor [V, Muñoz-La Rivera et al. 2021].

## Detalle técnico

### A. Quién investiga y dónde publica
| Grupo / autor | Institución | Líneas | Revistas habituales |
|---|---|---|---|
| Luis Fernando Alarcón (GEPUC, IMPERA) | PUC | LPS, benchmarking, lean en minería, contratos colaborativos | RIC, IGLC, JCEM, JME [V, afiliaciones en los papers] |
| Alfredo Serpell | PUC | Mejoramiento de procesos, competitividad, sustentabilidad, residuos | IJPM, Revista de la Construcción, TEDE [V] |
| Rodrigo F. Herrera | PUCV (doctorado PUC) | Lean design management, BIM-lean, redes sociales (SNA), requisitos de software LPS | Sustainability, JCEM, Buildings, RIC, IGLC [V] |
| Luis A. Salazar, Fabián Retamal | PUC / UdeC | Perspectiva del lenguaje-acción (LAP) en reuniones semanales | IGLC [V] |
| Felipe Araya, Leonardo Sierra | UTFSM / UdeC | Cambios y productividad, COVID-19 en obras chilenas | RIC, Sustainability [V] |
| Eric Forcael | UBB | Desempeño post terremoto, BIM en puentes | Revista de la Construcción, IGLC [V] |
| Mauricio J. Toledo | UNAB | Visión por computador para medir productividad | IGLC 2025 [V] |
| Karina Barth, Marcus Sterzi, C. T. Formoso | Consultoría brasileña con constructoras chilenas | Takt, diseño del sistema de producción, trabajo estandarizado | IGLC 2020-2026 [V] |
| Tito Castillo, José L. Salvatierra | PUC / UNACH (Ecuador) | Benchmarking de prácticas de gestión, Obeya | JME, IGLC [V] |

Revistas chilenas: **Revista Ingeniería de Construcción** (RIC, PUC, ISSN 0718-5073; DOI `10.4067/s0718-5073...` hasta 2020 y `10.7764/ric...` desde 2021) y **Revista de la Construcción** (PUC, ISSN 0718-915X; DOI `10.4067/s0718-915x...` y `10.7764/rdlc...`) [V, Crossref]. Los artículos de RIC anteriores a ~2005 no tienen DOI.

### B. Fundacionales (1988-2003)
| Ref. | Qué aporta | Marca |
|---|---|---|
| Martínez y Alarcón (1988), «Programas de mejoramiento de la productividad para obras de construcción», RIC n.º 5, pp. 53-79. Sin DOI | Primeros programas de productividad en obra de la escuela UC | [V metadatos OpenAlex; contenido no leído] |
| Santana (1989), «El tiempo improductivo en obras de construcción», RIC. Sin DOI | Antecedente del TNC medido en obras chilenas | [V título; contenido no leído] |
| Martínez, Verbal y Serpell (1990), «Recomendaciones para aumentar la productividad en la construcción», RIC. Sin DOI | Recomendaciones de la escuela UC | [V título; contenido no leído] |
| Borcherding y Alarcón (1991), «Quantitative Effects on Construction Productivity», *The Construction Lawyer* 11(1):36-48. Sin DOI | 50 factores de productividad en 8 categorías | [I, cita en Arriagada y Alarcón 2014] |
| Serpell, Alarcón y Ghio (1996), IGLC-4. Sin DOI | Marco de mejoramiento: +10 % de TP en 324 viviendas sociales, +25 % en 2.000 viviendas | [V, ya detallado en `productividad-construccion-chile.md` §D] |
| Alarcón (ed.) (1997), *Lean Construction*, Balkema. DOI 10.4324/9780203345825 (reed. CRC 10.1201/9781482287356) | Primer libro compilado de lean construction, editado desde Chile | [V Crossref] |
| Serpell y Alarcón (1998), *Int. J. Project Management* 16(4):215-221. DOI 10.1016/s0263-7863(97)00052-5 | Metodología de mejoramiento de procesos de construcción | [V metadatos; resumen retenido por Elsevier] |
| Serpell (2002), *Administración de operaciones de construcción*, Ediciones UC/Alfaomega. Sin DOI | Fuente que se cita para «TP aceptable ≈ 60 %» | [I, citada por Matta et al. 2018] |
| Alarcón y Calderón (2003), Construction Research Congress, ASCE, pp. 1-8. DOI 10.1061/40671(2003)38 | Estrategias de implementación lean en empresas chilenas | [V Crossref; no leído] |

### C. Productividad de mano de obra y factores (evidencia chilena)
| Ref. | Muestra | Hallazgo | Marca |
|---|---|---|---|
| Rivas, Borcherding, González y Alarcón (2011), JCEM 137(4):312-320, DOI 10.1061/(asce)co.1943-7862.0000274 | Encuestas a trabajadores directos y mandos medios, una constructora chilena | Áreas críticas: materiales, herramientas, retrabajo, equipos, camiones, motivación. Rotación por expectativa de sueldo. Los factores coinciden con estudios de EE. UU., lo que valida agregar datos entre países | [V resumen] |
| Arriagada y Alarcón (2014), Rev. Constr. 13(1):9-14, DOI 10.4067/s0718-915x2014000100001 | Faena cobre-molibdeno, Atacama, > 5.000 trabajadores, arbitraje por conflicto de abril 2012 | 14x7x9,6 = 192 HH directas/mes; 10x10x11 = 165 HH/mes (27 HH de diferencia reconocida). Rangos de ineficiencia interpolados de Oglesby et al. (1989): 19-22 % y 21-23 %. Monte Carlo (10.000 iteraciones, @Risk): pérdida adicional de 7,41 h en dos meses = **2,32 % al mes**. Las partes aceptaron el resultado en dic-2012 | [V PDF completo] |
| Toledo, Lorca y Mora (2025), IGLC-33, pp. 810-821, DOI 10.24928/2025/0184 | Edificio de 16 pisos, 14 deptos por piso, 7.467 m², San Joaquín; cuadrilla de 4 carpinteros + 2 ayudantes en moldaje de losa | YOLOv5, 1.500 imágenes de 74 videos (GoPro, cada 5 s). mAP 0,5: 0,996 en instalación de paneles, 0,961 cinta perimetral, 0,914 puntales. En medición real (cámara fija, ~2 h de video), tarea de paneles: de 106 imágenes, 59 eran TP o TC según el observador; el algoritmo acertó 34 (58 %): TP 34/47 (72 %), TC 0/12. Cinta perimetral fue la peor tarea. No clasifica TNC: lo que no está en la taxonomía queda sin detectar | [V PDF completo] |
| Matta, Herrera, Baladrón, Giménez y Alarcón (2018), IGLC-26, pp. 144-154, DOI 10.24928/2018/0520 | Centro de salud en Santiago | Láminas BIM como instrucción visual en terreno: se cumplieron los plazos y bajó el tiempo de respuesta a RFI; 76 % de los encuestados dijo que las láminas fueron decisivas | [V PDF] |
| Bonesi, Sterzi, Orellana, Villanueva y Barth (2025), IGLC-33, pp. 436-447, DOI 10.24928/2025/0133 | Condominio de 120 viviendas, La Serena; obra gruesa de hormigón | Trabajo estandarizado + takt de **un piso cada 7 días**: menos variabilidad del ciclo, mejor orden del frente y kit estándar por cuadrilla. Resultados cualitativos más gráficos de adherencia | [V PDF] |

### D. Lean, planificación y desempeño (complementa la ficha de Last Planner)
| Ref. | Muestra | Hallazgo | Marca |
|---|---|---|---|
| Alarcón, Salvatierra y Letelier (2014), IGLC-22, pp. 547-558. Sin DOI | 36 proyectos chilenos con datos semanales en IMPERA (base total: 259 proyectos de 21 empresas) | PPC promedio 76 % en exitosos y 61 % en no exitosos; PPC y SPI con correlación positiva en 100 % de los proyectos, significativa (p < 0,10) en 36 % | [V PDF] |
| Salvatierra, Alarcón, López y Velásquez (2015), IGLC-23, pp. 642-651. Sin DOI | 7 constructoras (grupo «Building Excellence»), 11 obras visitadas | Nivel de implementación LPS por práctica: plan maestro 100 %, lookahead 91 %, PCR 27 %, inventario ejecutable 36 %, PPC 82 %, CNC 64 %, solución de CNC 36 %, estandarización 9 %, lookahead promedio 3,7 semanas. En 64 % de las obras la reunión no llega a causa raíz | [V PDF, tabla 2] |
| Lagos, Herrera y Alarcón (2017), IGLC-25, DOI 10.24928/2017/0255 | 18 proyectos, 16 componentes LPS | Los 10 proyectos con apoyo TI mejoraron 6 componentes. Dos componentes correlacionan con el PPC y mejoran con TI: estandarizar el proceso de planificación y liberar restricciones sistemáticamente | [V resumen] |
| Baladrón y Alarcón (2017), IGLC-25, pp. 137-144, DOI 10.24928/2017/0272 · ampliado en Alarcón, Baladrón, Gahona y Long (2023), RIC 38 (n.º especial), DOI 10.7764/ric.00085.21 | Desarrollo minero subterráneo de Codelco | Tiempo disponible 5,75 → 6,67 h (+16 %), avance 12,7 → 20,5 m/día (+61 %), CV del avance 50 % → 27 %. Correlación significativa entre PPC y su coeficiente de variación (21 semanas) | [V PDF 2017; resumen 2023] |
| Castillo, Alarcón y Pellicer (2018), JME 34(3), DOI 10.1061/(asce)me.1943-5479.0000606 | 9 constructoras en benchmarking colaborativo | Lo que distingue a las mejores: gestión de información y comunicación y prácticas lean de análisis, planificación y mejora de procesos | [V resumen] |
| Salazar, Retamal, Ballard, Arroyo y Alarcón (2019), IGLC-27, pp. 1241-1250, DOI 10.24928/2019/0148 · Retamal, Salazar, Herrera y Alarcón (2020), IGLC-28, pp. 109-118, DOI 10.24928/2020/0031 | 4 proyectos en Santiago; luego 2 en Santiago y 2 en Bogotá | Indicadores de calidad de las promesas en la reunión semanal (roles, condiciones de satisfacción). Los equipos chilenos mostraron más colaboración y confianza que los colombianos. Muestras pequeñas | [V PDF] |
| Lagos, Herrera, Muñoz y Alarcón (2022), IGLC-30, pp. 211-222, DOI 10.24928/2022/0124 | 2 proyectos chilenos, ≥ 18 semanas, encuesta de 50 ítems a 10 actores | La adopción madura de LPS mejora colaboración y desempeño | [V resumen] |
| Andrade y Arrieta (2011), Rev. Constr. 10(1):36-52, DOI 10.4067/s0718-915x2011000100005 | Subcontrato de cerámicas en un edificio, desde 70 % de avance (ago-2009) | PAC (= PPC) siempre sobre 84 %; CNC atribuibles al subcontrato bajaron de 46 % a 24 % del total; dominaron los materiales (52 %) | [V PDF] |
| Rojas Saavedra (2023), RIC 38 (n.º especial), DOI 10.7764/ric.00093.21 | Sistema de gestión «C+» de Codelco | Primera minera con premio Shingo (mayo 2023) | [V resumen] |

### E. Diseño, competitividad, macro y shocks
| Ref. | Hallazgo | Marca |
|---|---|---|
| Orozco, Serpell y Molenaar (2011), Rev. Constr. 10(1):91-107, DOI 10.4067/s0718-915x2011000100009 | Encuesta a gerentes de contratistas: el precio sigue siendo el criterio principal de adjudicación | [V resumen] |
| Idrovo-Aguirre y Serey (2018), Rev. Análisis Económico 33(1):29-54, DOI 10.4067/s0718-88702018000100029 | PTF de construcción 1986-2015 (Cobb-Douglas, capital y trabajo corregidos por calidad): plana hasta 2011 y a la baja después; el crecimiento se explica por acumulación de factores | [V resumen] |
| Herrera, Mourgues, Alarcón y Pellicer (2019), *Sustainability* 12(1):19, DOI 10.3390/su12010019 | 19 prácticas de lean design management en 3 categorías; 64 proyectos en niveles iniciales | [V resumen] |
| Herrera et al. (2021), JCEM 147(4), DOI 10.1061/(asce)co.1943-7862.0002014 · Herrera et al. (2021), *Buildings* 11(10):447, DOI 10.3390/buildings11100447 | Más usos BIM se asocian a más prácticas lean de diseño; con BIM-lean el equipo interactúa más (2 casos, SNA) | [V resumen] |
| Herrera, Mourgues y Alarcón (2018), IGLC-26, pp. 603-613, DOI 10.24928/2018/0493 | 9 proyectos de aeropuertos chilenos: buena gestión de requisitos pero baja interacción y alto retrabajo | [V resumen] |
| Muñoz-La Rivera, Vielma, Herrera y Gallardo (2021), *Sustainability* 13(8):4249, DOI 10.3390/su13084249 | 25 actividades sin valor en oficinas de cálculo estructural, confirmadas en 37 empresas | [V resumen] |
| Cortés, Herrera, Muñoz-La Rivera y Ávila (2020), RIC 35(2):126-134, DOI 10.4067/s0718-50732020000200126 | Requisitos de software basado en LPS y cómo los cumplen las herramientas del mercado | [V resumen] |
| Jerez Lazcano, Castañeda y Herrera (2025), RIC 40, DOI 10.7764/ric.00165.21 | Lean, Agile y BIM en diseño de edificios en altura | [V resumen] |
| Araya (2021), RIC 38(2), DOI 10.7764/ric.00001.21 | Revisión: los cambios son la causa principal de pérdida de productividad en la literatura internacional; en Chile casi no se han medido | [V resumen] |
| Araya y Sierra (2021), *Sustainability* 13(18):10082, DOI 10.3390/su131810082 · Araya et al. (2024), RIC 40(2), DOI 10.7764/ric.00146.21 | 40 entrevistas: 15 categorías de impacto COVID-19 y 6 tipos de actores; después, más plazo, salud mental y cadena de suministro como lecciones | [V resumen] |
| Salvatierra y Fuentes (2020), IGLC-28, pp. 265-276, DOI 10.24928/2020/0036 | Prácticas para salas Obeya en proyectos de inversión chilenos | [V resumen] |

### F. Cómo se mide en estos papers (lo que Alertín tiene que saber replicar)
- **Muestreo del trabajo / carta de balance de cuadrilla (CBC):** observación instantánea cada intervalo fijo (5 s en Toledo et al. 2025) de cada trabajador, clasificada en TP, TC o TNC según Oglesby et al. (1989) [V, Toledo 2025]. Equivalencia lean: TP = agrega valor; TC = no agrega valor pero es necesario; TNC = pérdida [V, Toledo 2025, que por error de tipeo asigna «NNVA» también al TNC; lo correcto es NVA, I].
- **PPC y PCR desde IMPERA:** semanales, por proyecto; la clasificación de éxito usa SPI y desviación de plazo [V, Alarcón et al. 2014].
- **Encuestas de factores (craftsmen questionnaires):** a trabajadores y mandos medios, método de Borcherding [V, Rivas et al. 2011].
- **Redes sociales (SNA):** encuestas de interacción a todos los últimos planificadores; métricas de densidad y centralidad [V, Lagos et al. 2022; Herrera 2021].
- **Pérdida por turno:** rangos de ineficiencia de tablas de la industria (NECA, Oglesby) más simulación cuando el libro de obra no tiene datos suficientes [V, Arriagada y Alarcón 2014].

## Cómo lo usa Alertín en obra
- **Responder con cita chilena** a «¿lean sirve acá?», «¿qué PPC es bueno?», «¿cuánto pierdo si cambio el turno?», «¿se puede medir productividad con cámaras?», con autor, año y tamaño de muestra.
- **Alertar sobre prácticas débiles** que la literatura chilena identifica como brechas: si el equipo no mide PCR, no gestiona inventario ejecutable o no cierra CNC con causa raíz, Alertín lo señala con Salvatierra et al. (2015) como referencia.
- **Proponer muestreo TP/TC/TNC** como medición base antes de prometer mejoras, con el protocolo de carta de balance (intervalo fijo, taxonomía de posturas por tarea).
- **Calibrar expectativas de visión por computador:** si un cliente pide «medir productividad con cámaras», Alertín cita Toledo et al. (2025): 58 % de acierto en terreno en la mejor tarea, 0 % en trabajo contributivo y sin TNC.
- **Turnos excepcionales en minería:** usar Arriagada y Alarcón (2014) como método para cuantificar reclamos por cambio de jornada.

## Errores comunes y trampas
- **Citar el mAP de entrenamiento como precisión en obra.** Toledo et al. reportan mAP 0,996 en entrenamiento y 58 % de acierto (34 de 59) en medición real para la misma tarea.
- **Generalizar un caso.** Baladrón y Alarcón (+61 % de avance) es un proyecto minero; no es un promedio del sector ni aplica directo a edificación.
- **Decir «38 % de la productividad de EE. UU.» como dato propio del paper.** Baladrón y Alarcón lo citan de McKinsey (2013): es fuente secundaria [V cita, I dato].
- **«Solo 30 % del tiempo es productivo» y «60 % es el TP aceptable».** Matta et al. (2018) lo atribuyen a estudios de terreno y a Serpell (2002); no son mediciones chilenas recientes [I].
- **Confundir PPC alto con productividad alta.** Andrade y Arrieta lo dicen explícitamente: PAC sobre 84 % «no es definitorio respecto de la productividad» [V].
- **Pellicer et al. (2012), *Engineering Management Journal*, DOI 10.1080/10429247.2012.11431935** aparece en búsquedas con Alarcón, pero el caso es una constructora **española**; no es evidencia chilena [V resumen].
- **Opitz et al. (2023), DOI 10.55033/ejmrv4n1-003**, sobre benchmarking en Chile, está en una revista multidisciplinaria de bajo perfil; usarla con cautela [V metadatos, I juicio].

## Verificación adversarial
| Conclusión | Fuente que contradice o matiza | Resolución |
|---|---|---|
| La productividad de la construcción chilena está estancada | Idrovo y Serey (2018) muestran caída de la PTF 2011-2015, no solo estancamiento; la CNP 2020 usa productividad laboral | Decir «estancada o a la baja según la medida» y nombrar la medida |
| Lean mejora el desempeño | Salvatierra et al. (2015): la implementación real es parcial; muchos casos son de consultoras con interés en el resultado (GEPRO, Barth/Sterzi) | Evidencia consistente pero de casos; declarar el conflicto de interés cuando el autor es consultor |
| La visión por computador puede medir TP/TC | Toledo et al. (2025): acierto bajo en terreno, sin TNC; Rana y Dang (2026, en `lit-progress-monitoring.md`): nada en TRL 8-9 | Usarla como asistencia al observador, no como reemplazo |

## Incertidumbres / no verificado
- No leí los artículos de RIC 1988-1990 (servidores de la PUC devuelven 403 y Cloudflare); solo títulos y metadatos.
- Serpell y Alarcón (1998): Elsevier retiene el resumen; el contenido queda [I].
- Alarcón et al. (2023) y Lagos et al. (2022): solo resumen; las cifras detalladas de 2023 no las pude leer (ojs.uc.cl devolvió una página de desafío).
- No encontré mediciones chilenas publicadas de TP/TC/TNC por muestreo posteriores a 2001 en revista indexada, aparte del caso de visión de Toledo (2025) y memorias de título [I, búsqueda en OpenAlex y Crossref el 27-nov-2026].

## Fuentes (todas consultadas el 27-nov-2026; DOI verificados en api.crossref.org)
1. Toledo, M. J., Lorca, M., Mora, M. (2025). IGLC-33, 810-821. https://doi.org/10.24928/2025/0184 · PDF iglcstorage.blob.core.windows.net (T1)
2. Arriagada, R., Alarcón, L. F. (2014). *Rev. de la Construcción* 13(1):9-14. https://doi.org/10.4067/s0718-915x2014000100001 · PDF scielo.conicyt.cl/pdf/rconst/v13n1/art01.pdf (T1)
3. Baladrón, C., Alarcón, L. F. (2017). IGLC-25, 137-144. https://doi.org/10.24928/2017/0272 (T1)
4. Alarcón, L. F., Baladrón, C., Gahona, P., Long, D. (2023). RIC 38 (n.º especial). https://doi.org/10.7764/ric.00085.21 (T1, resumen)
5. Alarcón, L. F., Salvatierra, J. L., Letelier, J. A. (2014). IGLC-22, 547-558. Sin DOI. https://iglcstorage.blob.core.windows.net/papers/attachment-39027887-7976-4747-a51f-96842282ce80.pdf (T1)
6. Salvatierra, J. L., Alarcón, L. F., López, A., Velásquez, X. (2015). IGLC-23, 642-651. Sin DOI. https://iglcstorage.blob.core.windows.net/papers/attachment-2cfcc2f3-3def-4023-a908-09eff2752f20.pdf (T1)
7. Rivas, R., Borcherding, J. D., González, V., Alarcón, L. F. (2011). JCEM 137(4):312-320. https://doi.org/10.1061/(asce)co.1943-7862.0000274 (T1, resumen)
8. Castillo, T., Alarcón, L. F., Pellicer, E. (2018). JME 34(3). https://doi.org/10.1061/(asce)me.1943-5479.0000606 (T1, resumen)
9. Idrovo-Aguirre, B. J., Serey, V. D. (2018). *Rev. Análisis Económico* 33(1):29-54. https://doi.org/10.4067/s0718-88702018000100029 (T1, resumen)
10. Serpell, A., Alarcón, L. F. (1998). IJPM 16(4):215-221. https://doi.org/10.1016/s0263-7863(97)00052-5 (T1, metadatos)
11. Alarcón, L. F. (ed.) (1997). *Lean Construction*. https://doi.org/10.4324/9780203345825 (T1, metadatos)
12. Alarcón, L. F., Calderón, R. (2003). Construction Research Congress. https://doi.org/10.1061/40671(2003)38 (T1, metadatos)
13. Lagos, C., Herrera, R. F., Alarcón, L. F. (2017). IGLC-25. https://doi.org/10.24928/2017/0255 (T1, resumen)
14. Lagos, C., Herrera, R. F., Muñoz, J., Alarcón, L. F. (2022). IGLC-30, 211-222. https://doi.org/10.24928/2022/0124 (T1, resumen)
15. Salazar, L. A., Retamal, F., Ballard, G., Arroyo, P., Alarcón, L. F. (2019). IGLC-27, 1241-1250. https://doi.org/10.24928/2019/0148 (T1)
16. Retamal, F., Salazar, L. A., Herrera, R. F., Alarcón, L. F. (2020). IGLC-28, 109-118. https://doi.org/10.24928/2020/0031 (T1)
17. Matta, G., Herrera, R. F., Baladrón, C., Giménez, Z., Alarcón, L. F. (2018). IGLC-26, 144-154. https://doi.org/10.24928/2018/0520 (T1)
18. Bonesi, F., Sterzi, M., Orellana, N. F. S., Villanueva, R. A. B., Barth, K. B. (2025). IGLC-33, 436-447. https://doi.org/10.24928/2025/0133 (T1)
19. Andrade, M., Arrieta, B. (2011). *Rev. de la Construcción* 10(1):36-52. https://doi.org/10.4067/s0718-915x2011000100005 (T1)
20. Orozco, F. A., Serpell, A., Molenaar, K. R. (2011). *Rev. de la Construcción* 10(1):91-107. https://doi.org/10.4067/s0718-915x2011000100009 (T1, resumen)
21. Herrera, R. F., Mourgues, C., Alarcón, L. F., Pellicer, E. (2019). *Sustainability* 12(1):19. https://doi.org/10.3390/su12010019 (T1, resumen)
22. Herrera, R. F., et al. (2021). JCEM 147(4). https://doi.org/10.1061/(asce)co.1943-7862.0002014 (T1, resumen)
23. Herrera, R. F., et al. (2021). *Buildings* 11(10):447. https://doi.org/10.3390/buildings11100447 (T1, resumen)
24. Herrera, R. F., Mourgues, C., Alarcón, L. F. (2018). IGLC-26, 603-613. https://doi.org/10.24928/2018/0493 (T1, resumen)
25. Muñoz-La Rivera, F., Vielma, J. C., Herrera, R. F., Gallardo, E. (2021). *Sustainability* 13(8):4249. https://doi.org/10.3390/su13084249 (T1, resumen)
26. Cortés, M. J., Herrera, R. F., Muñoz-La Rivera, F., Ávila, B. (2020). RIC 35(2):126-134. https://doi.org/10.4067/s0718-50732020000200126 (T1, resumen)
27. Jerez Lazcano, J., Castañeda, K., Herrera, R. F. (2025). RIC 40. https://doi.org/10.7764/ric.00165.21 (T1, resumen)
28. Araya, F. (2021). RIC 38(2). https://doi.org/10.7764/ric.00001.21 (T1, resumen)
29. Araya, F., Sierra, L. A. (2021). *Sustainability* 13(18):10082. https://doi.org/10.3390/su131810082 (T1, resumen)
30. Araya, F., et al. (2024). RIC 40(2). https://doi.org/10.7764/ric.00146.21 (T1, resumen)
31. Rojas Saavedra, J. (2023). RIC 38 (n.º especial). https://doi.org/10.7764/ric.00093.21 (T1, resumen)
32. Salvatierra, J. L., Fuentes, L. (2020). IGLC-28, 265-276. https://doi.org/10.24928/2020/0036 (T1, resumen)
33. Martínez, L. F., Alarcón, L. F. (1988). RIC n.º 5, 53-79. Sin DOI. https://revistaingenieriaconstruccion.uc.cl/index.php/ric/article/view/18075 (T1, metadatos)
34. Santana, J. M. (1989) y Martínez, L. F., Verbal, R., Serpell, A. (1990), RIC. Sin DOI (metadatos OpenAlex)
35. Crossref API (api.crossref.org/journals/0718-5073 y /0718-915X) y OpenAlex API, búsquedas del 27-nov-2026.

## Temas nuevos que abrió esta ficha (para el backlog)
- `lit-vision-productividad-cuadrillas`: visión y sensores para medir TP/TC/TNC (Toledo 2025, Jacobsen 2023, Alsakka 2023), con protocolo de piloto para Alertín.
- `turnos-excepcionales-mineria-productividad`: jornadas 14x7, 10x10, 4x3 en faenas, marco DT y pérdidas por fatiga (Arriagada y Alarcón 2014).
- `lean-mineria-codelco`: LPS y sistema C+ en desarrollo minero, como mercado para Alertín.
- `lean-design-management-chile`: diseño, oficinas de cálculo, BIM-lean (línea Herrera, PUCV).
- `perspectiva-lenguaje-accion-lps`: cómo se formula una promesa confiable en la reunión semanal (Salazar, Retamal), útil para el guion de Alertín.
