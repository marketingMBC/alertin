# Glosario · Last Planner System y lean construction en Chile
Fecha: 2026-11-27 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/oficio/last-planner-lean-chile.md`
Convención: [V] verificado en fuente (leída el 27-nov-2026) · [I] uso de obra en Chile o inferencia sin fuente escrita verificada. Este glosario no repite términos ya definidos en otros: PPC y carta Gantt están en `jerga-obra-chilena`; valor ganado, TP/TC/TNC e IPLC están en `rendimientos-mano-obra` y `productividad-construccion-chile`.

## Sistema y niveles
- **Last Planner System (LPS) / Sistema del Último Planificador**: sistema de planificación y control de producción de Ballard y Howell. Planifica en cascada (maestro → fases → lookahead → semanal) y mide la confiabilidad de los compromisos. Fuente: Ballard 2000 [V].
- **último planificador (last planner)**: quien compromete el trabajo de una unidad de producción, como el capataz, el jefe de cuadrilla o el subcontratista. En Chile también el prevencionista o el jefe de logística, en lo que les toca. Fuente: Ballard 2000 §3.2; Arroyo y Valladares 2016 [V].
- **DEBE / PUEDE / SE HARÁ / SE HIZO (should-can-will-did)**: lógica del LPS. Solo se compromete (SE HARÁ) lo que PUEDE hacerse; lo que no puede, se prepara. Fuente: Ballard 2000 §3.2; Masterclass UC 2025 [V].
- **plan maestro**: programa de hitos de toda la obra, a nivel grueso. Fuente: Lagos et al. 2020 [V].
- **plan por fases / phase scheduling / pull planning**: programación de una fase hacia atrás, desde su hito, hecha por quienes la ejecutan y con holguras explícitas. En Chile se le dice «sesión de pull» o «planificación pull». Fuente: Lagos et al. 2020 [V]; denominación local [I].
- **lookahead / planificación intermedia**: ventana móvil de 3 a 12 semanas (en edificación chilena, típicamente 4 a 6) donde se analizan y liberan restricciones. Fuente: Ballard 2000 p. 3-8 [V]; 4 semanas en Arroyo y Valladares 2016 [V].
- **plan semanal (PTS, plan de trabajo semanal)**: compromisos de la semana por tarea, responsable y cantidad. Fuente: Ballard 2000; Botero y Álvarez 2005 (sigla PTS) [V].
- **reunión semanal (de planificación o de coordinación)**: revisa el PPC y las CNC, analiza restricciones, asigna responsables y toma nuevos compromisos. En un caso chileno bajó de 2 h a 45 min. Fuente: Arroyo y Valladares 2016 [V].
- **coordinación diaria (daily huddle)**: reunión corta del día para ajustar y avisar bloqueos. En obra chilena suele ir pegada a la charla de 5 minutos. [I].

## Restricciones y preparación del trabajo
- **restricción**: condición que impide ejecutar una tarea en la fecha prevista, por ejemplo diseño, materiales, mano de obra, equipos, subcontrato, permiso, prerrequisito, espacio o seguridad. Se identifica *antes* de la ejecución. Fuente: Ballard 2000 §3.4.1 [V].
- **análisis de restricciones**: revisión de cada tarea del lookahead para listar lo que falta, con su responsable y fecha de liberación. Fuente: Ballard 2000; Alarcón et al. 2014 [V].
- **liberación de restricciones (make ready)**: gestión activa para eliminar la restricción antes de que la tarea llegue al plan semanal. Fuente: Ballard 2000 §3.4 [V].
- **tarea ejecutable / sana (sound)**: tarea con todos los prerrequisitos listos y todos los recursos disponibles. Es la única que puede comprometerse. Fuente: Ballard 2000 p. 3-3 [V].
- **inventario de trabajo ejecutable (workable backlog)**: reserva de tareas ya liberadas, que protege a las cuadrillas si algo falla. Fuente: Ballard 2000; Lagos et al. 2020 [V].
- **blindaje de la producción (shielding)**: proteger a las cuadrillas comprometiendo solo trabajo ejecutable. Fuente: Ballard y Howell 1998, citado en Alarcón et al. 2008 [V de la cita].

## Indicadores
- **PCR (porcentaje de cumplimiento o de liberación de restricciones)**: restricciones liberadas ÷ restricciones por liberar en el período. Lo usan IMPERA y la escuela UC. En edificación, las obras exitosas superan 35 % desde el 10 % de avance (muestra de 2014). Fuente: Masterclass UC 2025; Alarcón et al. 2014 [V].
- **IRR («índice de restricciones resueltas»)**: nombre no estándar en Chile. Equivale en la práctica al PCR. [I].
- **IRL (índice de restricciones liberadas)**: variante del nombre que usan tesis peruanas. Mismo cálculo que el PCR. [I, resultado de búsqueda, sin leer el texto].
- **restricciones por 100 tareas**: número de restricciones gestionadas a la semana normalizado por tareas. Las obras industriales chilenas exitosas tuvieron 8,4, contra 4,1 en las atrasadas. Mide la cobertura del análisis. Fuente: Lagos et al. 2020 tabla 4 [V].
- **TMR (Tasks Made Ready)**: tareas del inventario ejecutable ÷ tareas del lookahead previstas para la semana siguiente. Fuente: Lagos et al. 2020, citando a Hamzeh y Aridi 2013 [V].
- **PAC (porcentaje de asignaciones completadas)**: nombre colombiano del PPC. Fuente: Botero y Álvarez 2005 [V].
- **CNC (causa de no cumplimiento) / RNC / RoN**: causa estandarizada que se registra por cada compromiso no cumplido. Es *ex post*, a diferencia de la restricción. Fuente: Lagos et al. 2020; Ballard 2000 [V].
- **CNC interna / externa**: interna = controlable por la obra (coordinación, recursos); externa = clima, accidentes, terceros, regulación. Fuente: Lagos et al. 2020 tabla 2 [V].
- **CNC por parte (contratista principal / mandante / terceros)**: clasificación según quién originó el problema. Sobre 60 % de CNC del contratista principal es el perfil de las obras chilenas atrasadas. Fuente: Lagos et al. 2020 tabla 5 [V].
- **QRII (índice cuantitativo de importancia relativa)**: frecuencia × impacto medio de una categoría de CNC ÷ promedio de todas las categorías. Fuente: Lagos et al. 2020 tabla 3 [V].
- **SPI (índice de desempeño del programa)**: avance real ÷ avance programado. Se correlaciona positivamente con el PPC semana a semana. Fuente: Alarcón et al. 2014 [V].
- **PRI / PPI**: índice de confiabilidad de procesos e índice de productividad del proyecto, propuestos con datos de una obra chilena de viviendas. Fuente: González, Alarcón y Mundaca 2008 (resumen) [V].
- **RCM (Reliable Commitment Model)**: modelo estadístico para pronosticar compromisos semanales confiables a partir de trabajadores, buffers y planes. Fuente: González et al. 2010 (resumen) [V].

## Lean, flujo y organizaciones
- **lean construction**: aplicación de los principios de producción de Toyota a la construcción: eliminar pérdidas, estabilizar el flujo y trabajar con producción pull. Fuente: Botero y Álvarez 2005; Alarcón et al. 2008 [V].
- **pull (producción tirada)**: se prepara y ejecuta lo que pide la etapa siguiente, no lo que «empuja» el programa. Fuente: Ballard 2000 §3.4 [V].
- **takt / takt time**: unidad de tiempo en la que debe producirse una unidad de producción para igualar la tasa de demanda; marca el ritmo del tren de trabajo. Fuente: Binninger et al. 2017 [V].
- **área takt**: zona de obra dimensionada para que cada paquete de trabajo se termine en un takt. Fuente: Binninger et al. 2017 [V].
- **tren de trabajo (takt train)**: secuencia de paquetes de trabajo, como vagones, que avanzan de área en área a ritmo constante. Fuente: Binninger et al. 2017 [V].
- **PSD (diseño del sistema de producción)**: decisiones iniciales sobre secuencia, capacidad, flujos, estrategia de ejecución, layout y procesos críticos, antes de planificar. Fuente: Barth et al. 2020 [V].
- **WIP (trabajo en curso)**: unidades empezadas y no terminadas. Mucho WIP esconde atrasos. Fuente: Barth et al. 2020 [V].
- **VDC (Virtual Design and Construction)**: marco de CIFE (Stanford) que integra BIM, ICE, métricas y gestión de producción lean. Fuente: Mandujano et al. 2016 [V].
- **ICE (ingeniería concurrente integrada)**: sesiones de trabajo con todos los actores del proyecto para resolver decisiones en conjunto. Fuente: Mandujano et al. 2016 [V].
- **GEPUC**: Centro de Excelencia en Gestión de Producción de la Pontificia Universidad Católica de Chile. Impulsa la implementación colaborativa del LPS desde 2001. Fuente: Alarcón et al. 2008; Alarcón et al. 2014 [V].
- **IMPERA**: software LPS desarrollado por la UC desde 2003. Según la UC, lo han usado más de 1.500 proyectos de más de 130 empresas, y tiene app móvil para restricciones y CNC. Fuente: Masterclass UC 2025 (T2); impera.cl (vendedor) [V].
- **Plan Control**: prototipo de software LPS de GEPUC, antecesor de IMPERA. Fuente: Alarcón et al. 2008 §3 [V].
- **contrato colaborativo / IPD**: contrato en el que mandante, diseñadores y constructor comparten riesgos y beneficios. Solo el 14 % de los profesionales chilenos encuestados había participado en uno. Fuente: Sepúlveda, Alarcón y Mesa 2024 [V].
