# Last Planner System y lean construction en Chile: niveles de planificación, restricciones, PPC, CNC, PCR, Takt, VDC y cómo Alertín persigue restricciones
Área: oficio · Fecha: 2026-11-27 · Confianza: alta en definiciones (Ballard 2000, leído) y en los valores chilenos de PPC, PCR y CNC (6 papers con datos de obras chilenas, leídos completos); media en adopción actual en Chile (cifras de IMPERA autodeclaradas por la UC, sin encuesta sectorial reciente); baja en Takt en Chile (un solo caso publicado) · Autor: Investigación asistida por IA · Sirve a: Alertín (agente de obra), equipo del Hack CChC 2026 (Track 02, «agente que persigue restricciones»), especialista openBIM, pitch del equipo

Convención: [V] leído en la fuente, con fecha de consulta · [I] inferido, práctica de obra sin fuente escrita verificada o cálculo propio. Todas las lecturas son del 27-nov-2026 salvo que se indique otra fecha.

## En una frase
El Last Planner System (LPS, «Sistema del Último Planificador») planifica en cascada, con el plan maestro y el de fases a nivel grueso, un lookahead de 3 a 12 semanas (en edificación chilena, típicamente 4 a 6) donde se **liberan restricciones** y un plan semanal con **compromisos** de quien ejecuta, que se mide con el **PPC**. En Chile lo instaló la escuela UC (Alarcón, GEPUC) desde 2001, sobre todo con el software **IMPERA**. Los datos chilenos muestran que las obras que terminan en plazo tienen un PPC de 76-83 %, contra 61-69 % en las que se atrasan. Ese es el ciclo semanal que Alertín puede perseguir.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **LPS separa lo que DEBE hacerse, lo que PUEDE hacerse y lo que SE HARÁ.** El plan semanal solo puede comprometer tareas que ya pueden ejecutarse, sin restricciones pendientes. Lo que todavía no puede hacerse se prepara en el lookahead [V, Ballard 2000 §3.2 «Should-Can-Will-Did»; Alarcón, Masterclass UC 2025, láminas «Cómo trabajar en el PUEDE»].
2. **PPC = tareas completadas ÷ tareas comprometidas en la semana × 100.** Es binario: una tarea al 90 % cuenta como no cumplida [V, Ballard 2000 p. 3-3; Alarcón et al. 2014 §«Indicators»].
3. **Valores chilenos de referencia:**
   - Obras de edificación en altura que terminaron en plazo: **PPC promedio 83 %**, contra 68,5 % en las atrasadas (25 obras, 7 empresas, 2014-2019).
   - En una muestra anterior: 76 % contra 61 % (13 obras).
   - Con el aprendizaje, una empresa pasó de 55 % a 88 % y otra de 50 % a 76 % entre 2001 y 2003.
   
   [V, Lagos y Alarcón 2020 tabla 3; Alarcón, Salvatierra y Letelier 2014 tabla 1; Alarcón et al. 2008 §2.1]
4. **La variabilidad del PPC importa tanto como el promedio.** En las obras exitosas la desviación estándar del PPC fue de 10,9 %, contra 14,9 % en las atrasadas. La diferencia ya es significativa en el primer 10 % de avance: 74 % contra 61 % de PPC [V, Lagos y Alarcón 2020 tablas 3 y 4]. Esto permite alertar temprano.
5. **Las causas de no cumplimiento (CNC) dicen más que el PPC en obras industriales.** En 23 obras industriales chilenas, el PPC promedio no distinguió a las exitosas (70,5 %) de las atrasadas (66,2 %). Lo que sí las separó fue el origen de las CNC: en las exitosas, menos del 40 % eran internas o atribuibles a la constructora; en las atrasadas, más del 60 %. Cada 10 puntos más de CNC causadas por la constructora suman unos 5,1 puntos de desviación de plazo [V, Lagos et al. 2020 tablas 4-6].
6. **El indicador de restricciones que se usa en Chile es el PCR, no un «IRR».** En IMPERA y en la escuela UC se llama **PCR**: «Porcentaje de Cumplimiento de Restricciones» o «Porcentaje de Restricciones Liberadas». Se calcula como restricciones liberadas ÷ restricciones por liberar [V, Masterclass UC 2025; Lagos et al. 2020]. No encontré «IRR» como sigla establecida en la literatura chilena. Alertín debe entender ambos nombres y responder con «PCR».
7. **Detectar más restricciones vale más que tener un PCR alto.** Las obras industriales que cumplieron plazo gestionaron **el doble de restricciones por cada 100 tareas a la semana** (8,4 contra 4,1). En cambio, su PCR fue algo menor (59,9 % contra 67,8 %, diferencia no significativa) [V, Lagos et al. 2020 tabla 4]. Una obra que anota pocas restricciones y las libera todas no está mejor que otra: probablemente no las está viendo.
8. **Implementarlo a medias es lo normal.** En una constructora chilena de vivienda, las reuniones semanales se hacían sin subcontratistas y las tareas semanales no tenían fecha de inicio ni de término. Además se confundían restricciones con CNC y el PPC se calculaba mal [V, Barth et al. 2020, fase 1]. Las barreras que reportó GEPUC fueron falta de tiempo, falta de capacitación, organización y falta de autocrítica [V, Alarcón et al. 2008 §5].

## Detalle técnico

### 1. Niveles de planificación
| Nivel | Horizonte | Qué produce | Quién | Fuente |
|---|---|---|---|---|
| Plan maestro (programa general, hitos) | Toda la obra | Hitos contractuales, ruta crítica gruesa, en carta Gantt | Oficina técnica y administrador de obra | [V, Ballard 2000 cap. 3; Lagos et al. 2020 §LPS: «long term plans define the basic schedule milestones»] |
| Plan por fases (*phase scheduling*, *pull planning*) | Una fase: obra gruesa, terminaciones, instalaciones | Secuencia planificada «desde el hito hacia atrás» por los que ejecutan, con holguras explícitas | Equipo de la fase con subcontratistas | [V, Lagos et al. 2020: «planned from end to finish … Phase Scheduling»; Ballard 2000 §3.4] |
| Lookahead (planificación intermedia) | De 3 a 12 semanas según el proyecto. En Chile se ven 4 semanas [Arroyo y Valladares 2016] y «más de 3 semanas» [Alarcón et al. 2014]. El ejemplo de Ballard hace entrar las tareas 6 semanas antes | Análisis de restricciones, liberación y **inventario de trabajo ejecutable** (*workable backlog*) | Jefe de terreno, oficina técnica, adquisiciones, subcontratistas | [V, Ballard 2000 p. 3-8: «3 to 12 weeks … decided based on … lead times»] |
| Plan semanal (*weekly work plan*) | 1 semana (a veces 2) | Compromisos por tarea, con responsable, cantidad y fechas | Capataces, jefes de cuadrilla y subcontratistas (los «últimos planificadores») | [V, Lagos et al. 2020; Ballard 2000 §3.2] |
| Coordinación diaria | 1 día | Ajuste del día, avisos de bloqueo y de seguridad | Capataces y jefe de terreno | [I: Ballard y Tommelein 2016/2021 lo incluyen como reunión diaria (*daily huddle*), pero no leí el texto. En Chile se suele fundir con la charla de 5 minutos] |

**Criterios de calidad de una tarea comprometida** (Ballard 2000 p. 3-3): bien definida (se puede saber sin ambigüedad si se terminó), en la secuencia correcta, en la cantidad correcta según el rendimiento de la cuadrilla y **sana o ejecutable** (*sound*), es decir, con todo el prerrequisito listo y todos los recursos disponibles [V].

### 2. Análisis de restricciones
- **Tipos de restricción según Ballard** (tabla 3.4): contrato, diseño, *submittals* (aprobaciones de muestras o planos de taller), materiales, trabajo previo (prerrequisito), espacio, equipos, mano de obra y «otras». Otras pueden ser permisos, inspecciones y aprobaciones [V, Ballard 2000 §3.4.1].
- **Taxonomía práctica para una obra chilena** (adaptación propia de Ballard [I]):

| Tipo | Ejemplo en obra chilena | Quién la libera típicamente | Evidencia de liberación |
|---|---|---|---|
| Diseño / información | Detalle de escalera sin resolver, RFI pendiente con el calculista, incompatibilidad de arquitectura con instalaciones | Oficina técnica, con el proyectista | RFI respondida, plano revisión X |
| Materiales | Fierro sin despacho, cerámica importada en tránsito, hormigón sin programar con la planta | Adquisiciones / bodega | OC emitida, guía de despacho, recepción en bodega |
| Mano de obra | Cuadrilla de yeso sin contratar, falta de maestros | Jefe de terreno / RR. HH. | Nómina en obra |
| Equipos | Grúa ocupada, alzaprimas o moldaje en otro frente, bomba de hormigón | Jefe de terreno / arriendos | Reserva confirmada |
| Subcontratos | Contrato de instalaciones sanitarias sin firmar, subcontratista sin cuadrilla | Administrador de obra | Contrato firmado, inicio de faena |
| Permisos / inspecciones | Recepción de la ITO, inspección de SEC o del sanitario, permiso municipal de ocupación de vía | Oficina técnica / ITO | Libro de obra, certificado |
| Prerrequisito (trabajo previo) | Losa sin descimbrar, tabiquería sin cerrar antes del yeso | La cuadrilla anterior | Avance verificado |
| Espacio / acceso | Frente ocupado por otra cuadrilla, acopio bloqueado | Jefe de terreno | Plano de layout actualizado |
| Seguridad | Barandas perimetrales sin instalar, andamio sin certificar | Prevención de riesgos | Checklist firmado |

  Arroyo y Valladares (2016) registran capacitación de seguridad, instalación de andamios, materiales y equipos como restricciones típicas en vivienda social chilena [V]. El experto en prevención de riesgos actuó ahí como «último planificador» [V].
- **Ciclo de liberación**: se identifica la restricción, se asigna un responsable y una fecha de liberación, se hace seguimiento y se verifica. Si la restricción no se libera, la tarea no entra al plan semanal [V, Alarcón et al. 2014 §b: «definition of responsibilities and release dates. Verification…»]. En el proyecto de Arroyo y Valladares cada tarea llevaba estado «ok» (sin restricciones) o «pendiente», y con el sistema maduro se seguían las restricciones **a diario** [V, Arroyo y Valladares 2016 §«Look Ahead» y §«Results»].
- **El lookahead no se obtiene recortando el plan maestro.** Solo entran o avanzan en la ventana las tareas cuyas restricciones se puedan liberar a tiempo [V, Ballard 2000 p. 3-8 y regla 2].

### 3. Indicadores
| Indicador | Fórmula | Nivel | Valores chilenos con fuente |
|---|---|---|---|
| **PPC** (porcentaje de plan completado; PAC en Colombia) | tareas completadas ÷ comprometidas × 100, por semana | Corto plazo | Ver §4 |
| **PCR** (porcentaje de cumplimiento / liberación de restricciones) | restricciones liberadas ÷ restricciones por liberar (en la semana) | Mediano plazo | Edificación: las obras exitosas tienen un PCR promedio sobre 35 % desde el 10 % de avance y las no exitosas nunca lo alcanzan [V, Alarcón et al. 2014 fig. 2]. Industrial: 59,9 % en las exitosas y 67,8 % en las atrasadas, diferencia no significativa [V, Lagos et al. 2020] |
| **Restricciones por 100 tareas por semana** | n.º de restricciones de la semana ÷ tareas × 100 | Mediano plazo | 8,4 en las obras exitosas contra 4,1 en las atrasadas, diferencia significativa al 95 % [V, Lagos et al. 2020 tabla 4] |
| **TMR** (*Tasks Made Ready*) | tareas del inventario ejecutable ÷ tareas del lookahead previstas para la semana siguiente | Mediano plazo | No hay valores chilenos publicados en lo leído [V def., Lagos et al. 2020 citando a Hamzeh y Aridi 2013] |
| **CNC** (causas de no cumplimiento) | Una causa estandarizada por cada tarea no cumplida | Corto plazo | Ver §5 |
| **SPI** (índice de desempeño del programa, de valor ganado) | avance real ÷ avance programado | Largo plazo | En 36 obras, el 100 % mostró correlación positiva entre PPC y SPI semana a semana, significativa en 13 [V, Alarcón et al. 2014] |

**Advertencia sobre umbrales.** El 35 % de PCR viene de una muestra de edificación de 2014 y no sirve como meta universal: en las obras industriales de 2020 el PCR no distinguió a las exitosas de las atrasadas. Alertín debe reportar el PCR junto con el número de restricciones por tarea, nunca solo [I, del contraste entre Alarcón et al. 2014 y Lagos et al. 2020].

### 4. PPC en Chile: lo que dicen los datos
| Estudio | Muestra | Resultado |
|---|---|---|
| Alarcón, Diethelm, Rojo y Calderón (2008), RIC 23(1), DOI 10.4067/s0718-50732008000100003 | 77 proyectos chilenos de 12 empresas, 2001-2003 (39 de baja altura, 15 de altura, 11 industriales pesados, 12 industriales livianos) | El PPC promedio subió en los tres años. Una empresa pasó de 55 % a 88 % y otra de 50 % a 76 %. Con apoyo informático (Plan Control), la probabilidad de llegar a PPC ≥ 80 % fue de **39 %, contra 21 % sin él**. Mejoras de desempeño de 7 % a 48 % reportadas por 8 empresas, y hasta 86 % de productividad en obras puntuales [V] |
| Alarcón, Salvatierra y Letelier (2014), IGLC-22 | 36 obras chilenas con IMPERA (base de 259 proyectos de 21 empresas a sep-2013) | Obras exitosas: PPC promedio 76 % (mediana 78 %, d. e. 21,3). No exitosas: 61 % (mediana 64 %, d. e. 26,9). «Si al 25 % de avance el PPC promedia 60 %, es muy probable que la obra no sea exitosa» [V] |
| Lagos y Alarcón (2020), IGLC-28, DOI 10.24928/2020/0052 | 25 edificios en altura de 7 empresas, 2014-2019, 1.495 semanas | Exitosas: **83,0 %** (d. e. 10,9). Atrasadas: **68,5 %** (d. e. 14,9). Las exitosas tuvieron 55 % menos CNC en total. Regresión: DP = 0,706 − 0,797 × PPC (R² 0,464), es decir, cada punto de PPC baja la desviación de plazo en unos 0,8 puntos. Criterio de éxito: desviación < 8 % y SPI ≥ 94 % [V] |
| Arroyo y Valladares (2016), IGLC-24 | Condominio Juanita Aguirre, Conchalí: 80 departamentos de 56 m², 4 pisos, vivienda social, Constructora Oval | Meta de la empresa: **PPC ≥ 85 % en promedio mensual**. No se alcanzó hasta la semana 6, y después se estabilizó sobre 83 %. Terminó en 10 meses contra 12 contractuales (17 % antes), con 18 % de utilidad (contra 10 % presupuestado), 0 accidentes y 25 reclamos de posventa (otras obras de la empresa: 47 a 285). Ojo: el CEO de la constructora es coautor [V] |
| Botero y Álvarez (2005), Ingeniería & Desarrollo 17 (**Medellín, Colombia**, no Chile) | 12 obras, 2003 | PAC promedio 75,5 %. Más de 85 % «muy bueno» y menos de 60 % «pobre». Obra 60: 85 % acumulado en 24 semanas [V] |

**Bandas operativas que Alertín puede usar** [I, síntesis de los estudios anteriores, no son una norma]:
- Bajo 60 %: alerta roja.
- Entre 60 % y 70 %: el perfil típico de las obras chilenas que se atrasan.
- Entre 75 % y 85 %: el perfil de las que terminan en plazo.
- Sobre 90 % sostenido: sospechar de compromisos demasiado holgados o de un PPC «maquillado» (ver Errores comunes).

### 5. Causas de no cumplimiento (CNC)
- **Lista de Ballard** (2000 p. 3-3): directivas o información defectuosa, no aplicar los criterios de calidad (por ejemplo, planificar demasiado), falla en recursos compartidos, cambio de prioridad y error de diseño o de proveedor [V].
- **Evolución en Chile 2001-2003** [V, Alarcón et al. 2008 §2.3]:
  - En el primer año dominaban la mala planificación y la interferencia en terreno.
  - Al tercer año, los **subcontratistas** pasaron a ser el 24 % de las causas, la mala planificación y la interferencia el 15 %, y la mala planificación de materiales el 10 %.
  - Las causas de subcontratistas crecieron cerca de 200 %, en parte porque creció la subcontratación.
  - Al subir el PPC, las causas se desplazan **de internas a externas**.
- **Clasificación recomendada** [V, Lagos et al. 2020 tabla 2]:
  - Por **origen**: *interna* (controlable por la obra: coordinación de suministros, asignación de recursos) o *externa* (clima, accidentes, terceros, cambios regulatorios).
  - Por **parte responsable**: *contratista principal* (errores de planificación, productividad, coordinación en terreno, calidad, trámites internos), *mandante* (cambios y atrasos de diseño, detenciones, entrega de terreno y permisos) o *terceros* (proveedores, subcontratistas, otros contratistas, inspectores).
- **Valores**: en las obras exitosas, 39,8 % de CNC internas y 37,8 % del contratista principal. En las atrasadas, 62,5 % y 60,9 %. Correlación de 0,77 entre el porcentaje de CNC del contratista principal y la desviación de plazo [V, Lagos et al. 2020 tablas 5-6].
- **En vivienda social**, las tres CNC principales fueron prerrequisito no terminado, subcontratistas y mano de obra, esta última por escasez en el mercado [V, Arroyo y Valladares 2016]. En Medellín, subcontratista y actividad previa sumaron 43,75 % [V, Botero y Álvarez 2005].
- **Volumen típico**: en las obras industriales chilenas se registraron en promedio 7 CNC y 11 restricciones por semana, con 344 restricciones y 175 CNC por obra [V, Lagos et al. 2020 §Sample]. Ese es el tamaño del flujo que un agente tendría que manejar.

### 6. La reunión semanal
- Contenido según Arroyo y Valladares (2016) [V]: análisis de las tareas planificadas, identificación de restricciones, asignación de responsables, análisis de CNC y nuevos compromisos de todas las especialidades.
- Duración: unas 2 h al principio, que bajaron a **45 min** con mejor preparación.
- Asisten profesionales (programador, prevencionista), supervisores de terreno y personal administrativo (jefe de logística).
- Mostrar en gráficos el PPC por supervisor tuvo un «impacto positivo inmediato» [V].
- Requisito que falla seguido en Chile: que estén los **subcontratistas** [V, Barth et al. 2020]. La literatura también reporta que el análisis de restricciones ocurre antes, durante y después de la reunión, no solo en ella [V, Arroyo y Valladares 2016, citando a Alarcón 2008].

### 7. Adopción en Chile
- **GEPUC** (Centro de Excelencia en Gestión de Producción, PUC) promueve desde 2001 alianzas de implementación colaborativa entre constructoras, con reuniones periódicas, talleres, plenarios y visitas a obra. Se financió con el FONDEF D01I1004 y tuvo apoyo de la CChC [V, Alarcón et al. 2008 §1 y agradecimientos]. Chile fue sede de la IGLC-14 en 2006 [V, ídem].
- **IMPERA** es el software LPS de la UC, desarrollado desde 2003. Su tamaño creció así:
  - 259 proyectos de 21 empresas a sep-2013 [V, Alarcón et al. 2014].
  - Más de 480 proyectos en 2020 [V, Lagos et al. 2020].
  - Más de 1.500 proyectos, más de 800 usuarios, más de 130 empresas y más de 20.000 semanas de datos [V, Masterclass UC 2025; cifras autodeclaradas, T2].
  
  Hoy tiene una app móvil para registrar avances, CNC y restricciones en terreno [V, impera.cl, vendedor].
- **Constructoras con casos publicados**:
  - Constructora Oval, en vivienda social [V, Arroyo y Valladares 2016].
  - Una constructora de vivienda en altura de ingreso medio (anónima), con 10 proyectos entre 2016 y 2019, PSD + LPS + Takt y consultoría brasileña (UFRGS / LD Consulting) [V, Barth et al. 2020].
  - Dos constructoras chilenas en el estudio de redes sociales de Castillo, Alarcón y Salvatierra (2018), JCEM 144(3), DOI 10.1061/(asce)co.1943-7862.0001443 [V, resumen].
  - Los estudios de IMPERA anonimizan a las empresas (A-R).
- **Contratos colaborativos** (IPD y afines): solo el 14 % de 86 profesionales chilenos encuestados había participado en uno [V, Sepúlveda, Alarcón y Mesa 2024, IGLC-32]. Lean en Chile sigue siendo sobre todo LPS dentro de contratos tradicionales [I].
- **Sin encuesta sectorial reciente** que diga qué fracción de constructoras chilenas usa LPS. Toda cifra de «penetración» es [I].

### 8. Takt planning
- **Definición**: el takt es la unidad de tiempo en la que debe producirse una unidad de producción (tasa de oferta) para igualar la tasa a la que el cliente la necesita (tasa de demanda). Se combina con **áreas takt**, es decir, zonas de obra del mismo tamaño de trabajo, y con un «tren» de paquetes de trabajo que avanza de área en área [V, Binninger, Dlouhy y Haghsheno 2017, IGLC-25, DOI 10.24928/2017/0297].
- **En Chile**: Barth et al. (2020), IGLC-28, DOI 10.24928/2020/0124. Una constructora residencial implementó en 3 años el diseño del sistema de producción (PSD), LPS y control de tiempo de ciclo y takt, con planificación por ubicación, control de trabajo en curso (WIP) e índice de completitud de lotes [V]. Es el único caso chileno publicado que encontré [I].
- **Relación con LPS**: Takt define el ritmo y la secuencia por ubicación (el «DEBE»). LPS asegura que cada vagón del tren llegue a su área sin restricciones (el «PUEDE»). En edificación en altura con piso tipo, el ciclo por piso de obra gruesa ya funciona como takt de hecho [I; ver `fichas/oficio/secuencia-edificio-hormigon.md`].

### 9. VDC (Virtual Design and Construction)
- Marco de CIFE (Stanford): BIM (modelo de producto) + ICE (ingeniería concurrente integrada, sesiones con todos los actores) + métricas + gestión de producción lean [V, Mandujano, Alarcón, Kunz y Mourgues 2016, Revista de la Construcción 15(3), DOI 10.4067/s0718-915x2016000300011].
- Usar el marco VDC completo aumenta las interacciones positivas con lean más que mirar solo BIM con lean [V, resumen de Mandujano et al. 2021, IGLC-29, DOI 10.24928/2021/0124].
- En el flujo de información de VDC, cinco desperdicios explican el 80 % de las ocurrencias: exceso de movimiento, exceso de inventario, sobreproducción, esperas y conocimiento no usado [V, Mandujano et al. 2016].
- Para Alertín, VDC es el puente entre las restricciones de **diseño** del lookahead (RFI, incompatibilidades) y el modelo BIM, y el terreno de Alertín y el especialista openBIM [I].

### 10. Predicción temprana con datos LPS
- Lagos y Alarcón (investigación en curso, presentada en 2025) predicen el SPI final con árboles de regresión. Usan 6 métricas de alcance, 16 indicadores LPS y 6 de redes de colaboración. Reportan R² de 0,81 en proyectos de prueba y un error menor a 5 % **desde el 25 % de avance** [V, Masterclass UC 2025; resultado no publicado con revisión de pares, T2].
- El apoyo informático multiplicó el uso de la información de restricciones en la gestión semanal: de 30 % a 92 % de los proyectos [V, Masterclass UC 2025, citando a Lagos, Herrera y Alarcón 2017/2019].
- Antecedentes: González, Alarcón y Mundaca (2008), Production Planning & Control 19(5):461-474, DOI 10.1080/09537280802059023, propusieron los índices PRI y PPI en una obra de viviendas. González et al. (2010), JCEM 136(10):1129-1139, DOI 10.1061/(asce)co.1943-7862.0000215, propusieron el **Reliable Commitment Model**, que pronostica la producción semanal con trabajadores, buffers y planes [V, resúmenes].

## Cómo lo usa Alertín en obra

### Preguntas que podrá responder
- «¿Cuál fue el PPC de esta semana y por qué bajó?» Responde con el PPC, las CNC en Pareto y el reparto entre internas y externas y por responsable.
- «¿Qué restricciones vencen antes del jueves y de quién son?»
- «¿Estamos en el perfil de una obra que se atrasa?» Compara el PPC acumulado y su desviación estándar con las bandas chilenas del §4, citando la fuente.
- «¿Qué es el PCR / IRR?» Responde con la definición y aclara que en Chile se dice PCR.

### Implementación del caso Track 02: «un agente que toma las restricciones de la reunión semanal y las persigue hasta liberarlas»
La formulación del Track 02 viene del encargo. No verifiqué las bases de la CChC [I].

**Datos.** Una tabla `restriccion` con estos campos:

| Campo | Contenido |
|---|---|
| `id` | Identificador |
| `tarea_id` | Tarea del lookahead, con ubicación (torre, piso, eje) y partida del itemizado |
| `tipo` | Taxonomía del §2 |
| `descripcion` | Texto de la restricción |
| `responsable` | Persona y empresa: constructora, subcontrato, proveedor, mandante, ITO |
| `fecha_compromiso_liberacion` | Fecha comprometida en la reunión |
| `fecha_necesaria` | Inicio de la tarea menos el plazo de abastecimiento |
| `estado` | abierta → en gestión → liberada / vencida / anulada |
| `evidencia_liberacion` | Foto, OC, guía de despacho, RFI respondida, folio del libro de obra |
| `origen` | Fecha de la reunión semanal y, si existe, minuta o audio |
| `historial` | Mensajes y cambios de fecha, con autor |

Además, la tabla `compromiso_semanal` (tarea, responsable, cantidad, cumplida sí/no, CNC, origen interno/externo, parte responsable) y el lookahead de 4 a 6 semanas.

**Ingesta.**
1. Alertín recibe la minuta o el audio de la reunión semanal y propone la lista de restricciones con todos los campos.
2. El jefe de terreno u oficina técnica la **confirma** antes de que empiece la persecución, porque una transcripción de audio no es fuente escrita: los nombres y las fechas se confirman.
3. Si IMPERA u otro software LPS ya está en uso, se importa desde ahí. No verifiqué si IMPERA tiene una API pública [I].

**Mensajes** (WhatsApp o correo; cada uno nombra la tarea, la ubicación, la fecha y qué evidencia sirve):
- **Al crearse la restricción**: aviso al responsable.
- **A mitad de plazo**: «¿Va en fecha?», con opciones *sí / necesito X / no llega*.
- **48 h antes de la fecha comprometida**: recordatorio, con petición de evidencia.
- **Fecha vencida sin evidencia**: el estado pasa a *vencida* y se escala a quien asignó (jefe de terreno, luego administrador de obra).
- **Viernes o víspera de la reunión**: resumen. Incluye lo liberado, lo vencido, las tareas de la semana siguiente que siguen bloqueadas (no deberían comprometerse) y las nuevas restricciones detectadas en terreno.

**Regla de oro.** Alertín **no da por liberada una restricción sin evidencia** y sin confirmación de quien la asignó. Tampoco compromete nada a nombre de nadie: los mensajes a subcontratistas y proveedores externos se envían con plantillas que la obra aprobó antes.

**Indicadores del tablero:**
- PCR semanal (liberadas a tiempo ÷ comprometidas para la semana).
- Restricciones por 100 tareas (cobertura; la meta es *subir*, ver §3).
- Antigüedad media de las restricciones abiertas, porcentaje de vencidas y reprogramaciones por restricción.
- TMR: tareas de la semana siguiente sin restricciones ÷ tareas previstas.
- PPC semanal y acumulado, con su desviación estándar.
- Pareto de CNC por tipo, por origen interno/externo y por parte (constructora, mandante, terceros).
- Correlación entre las restricciones no liberadas y las CNC de la semana siguiente, para ver si el lookahead está viendo lo que después falla.

**Alertas** (umbrales [I] derivados de §4-§5, calibrables por obra):
- PPC acumulado < 70 % pasado el 10 % de avance.
- Desviación estándar del PPC > 15 %.
- CNC internas > 60 %.
- Una tarea comprometida en el plan semanal con restricción abierta (viola la regla de ejecutabilidad).
- Restricciones por 100 tareas bajo 5, que sugiere que no se están viendo.

**Datos personales.** Los teléfonos y nombres de capataces y trabajadores de subcontratos son datos personales. Desde el 15-oct-2027 rige la Ley 21.719 (fecha movida por la Ley 21.855; hoy rige la Ley 19.628), así que se necesita base de licitud (relación contractual de obra), mínimo necesario y nada de rankings públicos de personas [I; ver ficha de normativa de datos si existe]. Mostrar el PPC «por supervisor» en la reunión funciona como motivación [Arroyo y Valladares 2016], pero Alertín no lo debe usar para evaluar a las personas.

## Errores comunes y trampas
- **PPC maquillado**: comprometer poco, cerrar como «cumplida» una tarea al 80 % o cambiar los compromisos después de ejecutados. Lagos y Alarcón (2020) sacaron de su muestra los proyectos que cambiaban compromisos ex post [V]. Alertín debe registrar el compromiso con fecha y hora antes de la semana y no permitir que se edite después.
- **Confundir restricción con CNC.** La restricción es *ex ante*: lo que falta para poder hacer la tarea. La CNC es *ex post*: por qué no se hizo. En Chile se observó esta confusión [V, Barth et al. 2020].
- **Lookahead recortado del Gantt** sin análisis de restricciones, o lookahead «informal». Las obras con lookahead formal tuvieron más PPC que las que solo tenían plan semanal [V, Alarcón et al. 2008 §2.2].
- **Reunión sin subcontratistas.** Los subcontratistas son la primera CNC en Chile (24 %) [V, Alarcón et al. 2008].
- **Usar un umbral de PCR como meta universal.** Ver §3: un PCR alto con pocas restricciones detectadas engaña.
- **«IRR»**: no es la sigla usada en Chile. Si alguien la usa, preguntar si se refiere al PCR.
- **Citar a Botero como evidencia chilena**: su estudio es de Medellín (Colombia).
- **Sobrevender resultados.** Los mejores casos (+86 % de productividad, +80 % de utilidad) son obras puntuales, y uno de ellos tiene como coautor al dueño de la constructora. El dato agregado chileno es que **8 empresas reportaron de 7 % a 48 % de mejora** [V, Alarcón et al. 2008]. Ninguna cifra sale a clientes sin verificar su fuente.

## Fuentes (URL, fecha de consulta)
1. Ballard, H. G. (2000). *The Last Planner System of Production Control*. Tesis doctoral, Univ. de Birmingham. http://etheses.bham.ac.uk/4789/1/Ballard00PhD.pdf (27-nov-2026). T1.
2. Alarcón, L. F., Diethelm, S., Rojo, O., y Calderón, R. (2008). Assessing the impacts of implementing lean construction. *Revista Ingeniería de Construcción* 23(1):26-33. DOI 10.4067/s0718-50732008000100003. PDF: https://scielo.conicyt.cl/pdf/ric/v23n1/art03.pdf (27-nov-2026). T1.
3. Alarcón, L. F., Salvatierra, J. L., y Letelier, J. A. (2014). Using Last Planner Indicators to Identify Early Signs of Project Performance. IGLC-22, Oslo, pp. 547-558. https://iglcstorage.blob.core.windows.net/papers/attachment-39027887-7976-4747-a51f-96842282ce80.pdf (27-nov-2026). T1.
4. Lagos, C., y Alarcón, L. F. (2020). Using Percent Plan Completed for Early Success Assessment in the Last Planner System. IGLC-28. DOI 10.24928/2020/0052. https://iglcstorage.blob.core.windows.net/papers/attachment-1eadd323-2c76-4d0b-b9a3-c1f00371a132.pdf (27-nov-2026). T1.
5. Lagos, C., Alarcón, L. F., Basoalto, F., y Del Río, O. (2020). Using Reasons for Non-Compliance to Assess Project Performance in the Last Planner System. IGLC-28, pp. 241-252. DOI 10.24928/2020/0090. https://iglcstorage.blob.core.windows.net/papers/attachment-27dffecb-8c64-4458-8a5e-d74ed78644a0.pdf (27-nov-2026). T1.
6. Arroyo, P., y Valladares, O. (2016). Last Planner System: Implementation, Evaluation and Comparison of Results in the Construction of a Social Housing Project in Chile. IGLC-24, Boston, pp. 153-162. https://iglcstorage.blob.core.windows.net/papers/attachment-1588626f-8adb-47f1-ac4c-9efeaf7e8386.pdf (27-nov-2026). T1, con conflicto de interés declarado (coautor CEO).
7. Barth, K. B., Sterzi, M. P., Formoso, C. T., Alliende, J. I., Bertín, D., y Del Río, J. (2020). Implementation of Production System Design in House Building Projects: A Lean Journey in Chile. IGLC-28. DOI 10.24928/2020/0124. https://iglcstorage.blob.core.windows.net/papers/attachment-88bc9f0f-227f-4d7a-9a68-13b3b98adb01.pdf (27-nov-2026). T1.
8. Botero, L. F., y Álvarez, M. E. (2005). Last planner, un avance en la planificación y control de proyectos de construcción: estudio del caso de la ciudad de Medellín. *Ingeniería & Desarrollo* 17:148-159. https://rcientificas.uninorte.edu.co/index.php/ingenieria/article/download/2394/1557 (27-nov-2026). T1 (Colombia).
9. Alarcón, L. F. (2025). Masterclass Diplomado Lean Project Management, Educación Profesional Ingeniería UC. https://educacionprofesional.ing.uc.cl/app/uploads/2025/08/Masterclass-Diplomado-Lean-PM-LFA.pdf (27-nov-2026). T2 (presentación; incluye resultados no publicados).
10. Binninger, M., Dlouhy, J., y Haghsheno, S. (2017). Technical Takt Planning and Takt Control in Construction. IGLC-25, pp. 605-612. DOI 10.24928/2017/0297 (27-nov-2026). T1.
11. Mandujano, M. G., Alarcón, L. F., Kunz, J., y Mourgues, C. (2016). Identifying waste in virtual design and construction practice from a Lean Thinking perspective. *Revista de la Construcción* 15(3). DOI 10.4067/s0718-915x2016000300011. https://scielo.conicyt.cl/pdf/rconst/v15n3/art11.pdf (27-nov-2026). T1.
12. Mandujano, M. G., Alarcón, L. F., Dave, B., y Mourgues, C. (2021). Understanding the Interaction Between Virtual Design, Construction and Lean Construction. IGLC-29, pp. 107-115. DOI 10.24928/2021/0124 (resumen en OpenAlex, 27-nov-2026). T1, solo resumen.
13. Sepúlveda, I., Alarcón, L. F., y Mesa, H. A. (2024). Perceptions of Collaborative Contracts from the Perspective of Lean Construction in Chile. IGLC-32, pp. 95-107. DOI 10.24928/2024/0126 (27-nov-2026). T1.
14. González, V., Alarcón, L. F., y Mundaca, F. (2008). Investigating the relationship between planning reliability and project performance. *Production Planning & Control* 19(5):461-474. DOI 10.1080/09537280802059023 (resumen, 27-nov-2026). T1, solo resumen.
15. González, V., Alarcón, L. F., Maturana, S., y Mundaca, F. (2010). Improving Planning Reliability and Project Performance Using the Reliable Commitment Model. *JCEM* 136(10):1129-1139. DOI 10.1061/(asce)co.1943-7862.0000215 (resumen, 27-nov-2026). T1, solo resumen.
16. Castillo, T., Alarcón, L. F., y Salvatierra, J. L. (2018). Effects of Last Planner System Practices on Social Networks and the Performance of Construction Projects. *JCEM* 144(3). DOI 10.1061/(asce)co.1943-7862.0001443 (resumen, 27-nov-2026). T1, solo resumen.
17. IMPERA, sitio oficial. https://www.impera.cl (27-nov-2026). Vendedor.

No verificado: Ballard y Tommelein (2016/2021), *Current Process Benchmark for the Last Planner System*, DOI 10.60164/47e7h7a1b (no se pudo descargar el PDF desde escholarship). La afirmación sobre la coordinación diaria queda [I]. El dato «CChC 2013: más del 20 % de los proyectos se atrasan y cerca del 80 % excede el presupuesto» aparece en la Masterclass UC 2025 sin la fuente primaria [I].

## Temas nuevos que abrió esta ficha (para el backlog)
- `takt-planning-edificacion-altura` (oficio): takt, áreas takt, tren de trabajo y ciclo de piso tipo en edificios chilenos; métricas de ritmo y WIP (Barth 2020, Formoso 2026).
- `vdc-cife-ice-chile` (oficio): VDC en Chile, sesiones ICE, métricas de producción y BIM, y la relación con restricciones de diseño y RFI.
- `contratos-colaborativos-ipd-chile` (inmobiliario): IPD, alianzas y contratos colaborativos en Chile, incluidas las licitaciones públicas y la encuesta de Sepúlveda 2024.
- `prediccion-plazo-indicadores-lps` (ciencia): modelos para predecir el SPI y la desviación de plazo con PPC, PCR, CNC y redes (Lagos y Alarcón; González RCM), y los datos que necesitaría Alertín.
- `abastecimiento-lead-times-obra-chile` (oficio): plazos de abastecimiento típicos en Chile (fierro, hormigón, ascensores, ventanas, cerámica importada), que fijan la ventana del lookahead.
