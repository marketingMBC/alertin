# Riesgo eléctrico en obra: líneas aéreas (RPTD N.º 07 y N.º 15), grúa y camión pluma, andamios, instalación provisional de faena (RIC N.º 11 §16) y lo que Alertín puede alertar
Área: oficio · Fecha: 2026-11-27 · Confianza: media-alta (RPTD N.º 07 versión 2022, RPTD N.º 15 y N.º 13, RIC N.º 11 §7 y §16, Res. Ex. SEC 33.277/2020 con su derogación de la NSEG 5, DS 109/2017 en LeyChile, OSHA 29 CFR 1926.1408 y fichas ACHS leídos en fuente primaria el 27-nov-2026; la regla de 5 m es recomendación de la ACHS, no norma; NCh 350 y NCh 2437 solo por metadatos INN; no hay estadística pública de electrocuciones **solo de construcción**; procedimientos de las distribuidoras no leídos: el sitio de Enel bloquea clientes automáticos) · Autor: Investigación asistida por IA · Sirve a: Alertín (preguntas de obra y alertas), especialista openBIM (reglas de chequeo sobre modelo y layout de faena)

Convención: [V] leído en la fuente citada el 27-nov-2026 · [V-sec] leído en una fuente secundaria que cita la primaria · [I] inferido, cálculo propio, práctica de obra o fuente no leída.

**No repite** (leer allá): la regla operativa de 5 m, el caso del andamio de la Ficha 29 y la fila «línea aérea» de la tabla de alertas → `fichas/oficio/prevencion-riesgos-obra.md` §F; marco legal de grúa torre, NCh 2431/2437, Ord. DT 2438/2014 (3,05 vs 4,60 m), viento y caídas 2026 → `fichas/oficio/grua-torre-regulacion-operacion.md`; DS 8/2019, lista de los 19 RIC, TE1, e-Declarador, plazos SEC y empalme definitivo → `fichas/oficio/instalaciones-especialidades.md` §2; electricidad de hospital (RIC 11 §3) → `fichas/proyectos/instalaciones-electricas-hospital.md`; barandas, redes y andamios de fachada → `fichas/oficio/proteccion-borde-barandas-redes-chile.md`; tasas de fatales por mecanismo → `fichas/industria-chile/accidentabilidad-construccion.md`. Esta ficha agrega el delta: **qué norma reemplazó a la NSEG 5 y qué dice**, las tablas vigentes de distancia, la instalación provisional de faena según el RIC 11, la zona de trabajo de una grúa frente a una línea y la regla de chequeo para Alertín.

## En una frase
La NSEG 5 E.n.71 está derogada desde 2021: hoy la franja y las distancias de seguridad de las líneas las fija el **Pliego RPTD N.º 07** (DS 109/2017), que **prohíbe estacionar o maniobrar dentro de la franja** grúas de brazo extensible, bombas de hormigón y camiones tolva; las distancias de aproximación para trabajar las fija el **RPTD N.º 15** (3,0 m para conductores móviles hasta 36 kV, de la NFPA 70E), y en obra se aplica además el criterio ACHS de **5 m para maquinaria, andamios y escalas metálicas**; el tablero de faena se rige por el **RIC N.º 11 §16**: todo circuito con diferencial (≤ 30 mA en enchufes ≤ 32 A), parada de emergencia en tableros móviles, IP45 a la intemperie y empalme provisional por 18 meses renovables una vez.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **La NSEG 5 ya no rige.** La Res. Ex. SEC 33.277 (10-sep-2020, DO 17-sep-2020) dictó los pliegos RPTD N.º 1 a 16 y en su resolutivo 2.º **derogó la NSEG 5 E.n.71 «Instalaciones eléctricas de corrientes fuertes» y la NSEG 6 E.n.71 «Cruces y paralelismos»**, con vigencia 180 días después de su publicación [V, Res. Ex. 33.277, copia SEC, OCR de p. 3-4; copia DO SEC p. 1], es decir desde el **16-mar-2021** [I, cálculo]. El manual eléctrico de la ACHS y muchos procedimientos de obra todavía citan la NSEG 5: hay que actualizar la cita.
2. **RPTD N.º 07 «Franja y distancias de seguridad»** (versión vigente: Res. Ex. 33.277/2020 modificada por Res. Ex. 11.682 del 7-abr-2022) [V, encabezado del pliego; DS 109 en LeyChile con nota de la Res. 11.682 publicada el 25-abr-2022]. La SEC no publica una modificación posterior en su página del DS 109 [V, página sec.cl leída 27-nov-2026].
3. **Dentro de la franja de seguridad de una línea aérea no se puede** (RPTD 07 §4.13) [V]: (a) excavar ni rellenar si afecta la estabilidad de las estructuras o reduce alturas y distancias; (b) almacenar, manipular o trasvasijar combustibles; (c) poner riego por aspersión de gran alcance; (d) **«estacionar o maniobrar maquinaria móvil de gran altura, tales como cosechadoras, grúas con brazo extensible, sistemas telescópicos de escaleras u hormigonadoras, camiones tolva, entre otros»**, si disminuyen las distancias de seguridad al punto de poner en riesgo a personas e instalaciones. Tampoco edificios, construcciones ni obras que perturben la operación de la línea (§4.9) [V].
4. **Distancia de aproximación para trabajar** (RPTD 15 §7.5-7.7, Tabla 1, «de acuerdo a los lineamientos de NFPA 70E») [V]: de 751 V a 15 kV, **3,0 m** de frontera limitada para conductores móviles, 1,5 m para partes fijas y **0,7 m de frontera prohibida**; de 15,1 a 36 kV, 3,0 / 1,8 / 0,8 m. Dentro de la frontera prohibida solo trabaja personal calificado con EPP para trabajo con tensión, según el RPTD 17 [V]. **La tabla t.03 del manual ACHS es esta misma tabla**: no es «origen extranjero sin declarar», está incorporada al RPTD 15.
5. **Regla de obra: 5 m.** La ACHS recomienda que grúas, camiones pluma, camiones capacho, andamios y escalas de aluminio queden a **cinco metros como mínimo** de la línea, más si una estructura provisoria puede caer sobre ella, y medir con telémetro, láser o topografía, **nunca acercando un objeto** [V, ACHS «Manual de prevención de riesgos eléctricos», recomendaciones A-F, p. 34]. Es una recomendación de la mutualidad, más exigente que la tabla del RPTD 15; en Chile **ningún reglamento fija 5 m** [V por ausencia en RPTD 07, 13 y 15; I en el alcance].
6. **Si no se puede cumplir la distancia: se pide a la distribuidora** que desenergice o aísle los conductores (ACHS Ficha 29, lección 4) [V], y se le pide autorización y orientación antes de trabajar en las inmediaciones (manual ACHS, recomendación A) [V]. La coordinación es con la empresa dueña de la línea; el trámite concreto (plazo, costo, mantas o cubrelíneas) depende de cada distribuidora [I, no leído].
7. **Grúa frente a una línea: la zona de trabajo es el círculo completo.** La OSHA define la zona de trabajo como el área de **360° alrededor del equipo hasta su radio máximo de trabajo** (salvo que se limite con topes o dispositivos de control de giro) y exige un plan si cualquier parte del equipo, la carga o los accesorios **podría** quedar a menos de **20 pies (6,1 m)** de una línea; las opciones son desenergizar y poner a tierra, mantener 20 pies, o la Tabla A según tensión (**10 pies = 3,05 m hasta 50 kV**; 15 pies = 4,6 m sobre 50 hasta 200 kV) [V, 29 CFR 1926.1408(a), eCFR]. Esos 3,05 y 4,60 m son los dos criterios que discutían las certificadoras chilenas en el Ord. DT 2438/2014 (ver ficha grúa torre) [I, coincidencia numérica].
8. **Instalación provisional de faena = RIC N.º 11 §16** (no la NCh Elec. 4/2003): proyecto técnicamente concebido; empalme provisional por **18 meses renovables una vez**; **todos los circuitos con protector diferencial**; enchufes y equipos portátiles ≤ 32 A con diferencial **≤ 30 mA**; enchufes > 32 A con ≤ 300 mA; tableros móviles con **parada de emergencia en la tapa**; equipos a la intemperie **IP45 mínimo**; tendido aéreo en catenaria a **2,50 m mínimo**; cables 450/750 V con cubierta de policloropreno; sin cables cruzando pasos de peatones o vehículos salvo protección «muy fuerte» [V, RIC 11 §16.3-16.4]. Toda instalación provisoria se declara a la SEC (DS 8 art. 16; detalle en `instalaciones-especialidades` §2).
9. **Las muertes eléctricas en obra son de dos tipos:** contacto con la línea de distribución desde un equipo o estructura (andamio de 12 kV en la Ficha 29; poste de acero levantado a mano contra media tensión en la Ficha 10, junio 2022) y falla de la instalación provisional (carpintero con esmeril en una cámara, tablero **sin diferencial**, instalación hecha por personal no autorizado por la SEC y extensión hechiza por el suelo, ficha ACHS 130) [V, fichas ACHS]. La ACHS dice que construcción está entre los sectores que lideran el número de accidentes eléctricos y que los graves y fatales son de obreros o personal no electricista, «principalmente en líneas eléctricas de distribución cercanas a las instalaciones de faenas» [V, manual ACHS p. 3, sin año de los datos].

## Detalle técnico (cifras, artículos, procedimientos)

### A. Qué norma rige qué (mapa al 27-nov-2026)
| Tema | Norma vigente | Lo que reemplazó | Fuente |
|---|---|---|---|
| Reglamento de seguridad de líneas y redes (transporte y distribución) | **DS 109/2017 Energía** (DO 12-jun-2018, vigente desde 9-dic-2018; LeyChile idNorma 1119451, última versión 25-abr-2022) | — | [V, LeyChile JSON] |
| Franja y distancias de seguridad | **RPTD N.º 07** (Res. Ex. 33.277/2020 mod. Res. Ex. 11.682/2022) | NSEG 5 E.n.71 | [V] |
| Operación, mantenimiento y distancias de aproximación | **RPTD N.º 15** (Res. Ex. 33.277/2020) | — | [V] |
| Líneas de media y baja tensión | **RPTD N.º 13** | NSEG 5 en lo pertinente | [V; I en la equivalencia] |
| Señalización de instalaciones | **RPTD N.º 09** (remite a NCh 1410, NCh 1411/1-4 o ISO 3864) | — | [V] |
| Cruces y paralelismos | RPTD (los pliegos que corresponda) | NSEG 6 E.n.71 | [V derogación; I en qué pliego la reemplaza] |
| Instalación interior y provisional de faena | **DS 8/2019 + RIC N.º 11 §16** (Res. Ex. 33.877/2020, DO 12-ene-2021) | NCh Elec. 4/2003 | [V, encabezado RIC 11; `instalaciones-especialidades`] |
| Instalación eléctrica de grúas | **RIC N.º 11 §7** | — | [V] |
| Condiciones del lugar de trabajo | DS 594 art. 39: instalaciones eléctricas «construidas, instaladas, protegidas y mantenidas» según la autoridad competente | — | [V, corpus-legal] |
| Instalaciones provisionales en construcción (norma técnica) | NCh 350:2000 «Construcción - Seguridad - Instalaciones eléctricas provisionales - Requisitos», **Vigente** | — | [V, metadatos catálogo INN; texto no leído] |
| Grúa torre, condiciones de operación (distancias a líneas según tensión) | NCh 2437:1999, **Vigente** | — | [V, metadatos INN; contenido I] |

### B. RPTD N.º 07: lo que sirve en obra
- **Definiciones (§3)** [V]: *distancia de seguridad* = distancia a un conductor energizado que minimiza el riesgo de accidente por acercamiento o descarga; *franja de seguridad* = área de exclusión de la línea respecto de edificios, construcciones o plantaciones, para su operación y mantención; *flecha* = distancia entre la recta que une los apoyos y la tangente al conductor paralela a ella.
- **Ancho de la franja (§4.2)** [V]: DeL = dE + df + dC + dS, a cada lado del eje (distancia del eje al conductor más externo + desviación de la flecha por viento + desviación de la cadena de aisladores + distancia de seguridad). La franja no es un número fijo: depende de la estructura, el vano y el viento.
- **Distancia de seguridad dS para calcular la franja (Tabla 3, extracto; la tabla sigue hasta 800 kV = 11,40 m)** [V]:

| Tensión máxima de la línea | dS |
|---|---|
| Hasta 1 kV | 1,50 m |
| Sobre 1 y hasta 36 kV (incluye 12, 13,2 y 23 kV) | 2,00 m |
| Sobre 36 y hasta 52 kV | 2,48 m |
| Sobre 52 y hasta 72,5 kV | 2,63 m |
| Sobre 72,5 y hasta 123 kV | 3,10 m |
| Sobre 123 y hasta 145 kV | 3,30 m |
| Sobre 170 y hasta 245 kV | 4,10 m |
| Sobre 420 y hasta 550 kV | 7,00 m |

  Corrección por altitud sobre 1.000 m s.n.m.: +3 % cada 300 m (§4.6 y §5.6) [V]. **Ojo:** dS es un sumando de la franja medida desde el conductor **desviado por el viento**, no la distancia de trabajo de una grúa.
- **Viento de diseño (Tabla 1)** [V]: zona II 50 kg/m² a 5 °C; zona III 40 kg/m² a 10 °C; reducción por vano (1,0 < 250 m; 0,9 de 250 a 500 m; 0,8 > 500 m). El conductor se mueve: la línea que hoy está a 4 m del borde de la losa puede estar a 3 m con viento [I].
- **Altura mínima de conductores sobre el suelo, líneas ≤ 23 kV, regiones transitables (Tabla 8)** [V]: 5 m tirantes y neutros; 5 m BT aislados; 5,5 m BT desnudos y protegidos; **6 m MT aislados; 6,5 m MT desnudos y protegidos**; en regiones poco transitables 4,6 / 4,6 / 5 / 5,5 / 6 m. Para > 23 kV: 6,50 m + 0,006 m por kV en zonas transitables (Tabla 5) [V]. Se mide en el punto más bajo de la catenaria con flecha máxima a 15 °C. **Útil para obra:** un camión tolva levantado, una pluma recogida mal o un poste de 6 m llevado vertical alcanzan esas alturas [I].
- **Árboles bajo la línea (§4.10)**: 2,00 m verticales a la copa para BT y MT [V]. Es el único lugar del pliego con una distancia vertical libre «a un objeto» para MT; no aplica a obras.
- **Lo que el RPTD 07 no tiene:** una tabla de distancia horizontal de líneas ≤ 23 kV a fachadas, balcones o andamios (la antigua NSEG 5 sí tenía distancias a edificios) [V por ausencia en RPTD 07 y 13; I sobre el contenido de la NSEG 5, no leída]. Para un edificio nuevo junto a una línea, la referencia es la franja (§4.2 + §4.9) y la coordinación con la distribuidora.
- **RPTD 13 §6.11** [V]: dentro de la franja de líneas aéreas de servicio público no debe haber anuncios, obstáculos ni construcciones; se exceptúan los obstáculos necesarios para servicios públicos si quedan a la distancia vertical de la columna «exposición a conductores móviles» del RPTD 15 (3,0 m hasta 36 kV).

### C. RPTD N.º 15 §7: distancias de aproximación (Tabla 1, corriente alterna) [V]
| Tensión nominal | Frontera limitada, conductores móviles | Frontera limitada, partes fijas | Frontera prohibida |
|---|---|---|---|
| 51-300 V | 3,0 m | 1,0 m | evitar el contacto |
| 301-750 V | 3,0 m | 1,0 m | 0,3 m |
| 751 V - 15 kV | **3,0 m** | 1,5 m | **0,7 m** |
| 15,1-36 kV | **3,0 m** | 1,8 m | 0,8 m |
| 46,1-72,5 kV | 3,0 m | 2,5 m | 1,0 m |
| 72,6-121 kV | 3,3 m | 2,5 m | 1,0 m |
| 230-242 kV | 4,0 m | 4,0 m | 1,7 m |
| 500-550 kV | 5,8 m | 5,8 m | 3,6 m |

La distancia se mide desde cualquier parte del cuerpo **incluidas herramientas e instrumentos** (§7.5) [V]. La frontera limitada solo la cruza personal calificado (§4.11) [V]. Para un maestro de obra o un operador de grúa, que **no** son personal calificado eléctrico, la frontera limitada es el límite absoluto [I].

### D. Grúa torre, camión pluma, bomba de hormigón
- **Prohibido dentro de la franja** si reduce las distancias de seguridad: grúas de brazo extensible, hormigonadoras (bombas pluma), camiones tolva y escaleras telescópicas (RPTD 07 §4.13 d) [V].
- **Grúa torre:** el RIC 11 §7 regula solo su instalación eléctrica: canalizaciones, cables con conductor de tierra aislado, medio de desconexión bloqueable en posición abierta y operable desde el piso [V]. Las distancias de la grúa a líneas no están en un reglamento chileno leído; NCh 2437 trae distancias por tensión (contenido no leído) [V-sec, ficha grúa torre].
- **Método OSHA aplicable como buena práctica** [V, 29 CFR 1926.1408]: (1) definir la zona de trabajo (360° al radio máximo, o limitada con topes de giro o dispositivos de control de rango); (2) si algo **podría** llegar a menos de 20 pies (6,1 m), elegir: desenergizar y poner a tierra visible, mantener 20 pies o aplicar la Tabla A; (3) con las opciones 2 o 3: reunión de planificación con operador y cuadrilla, vientos guía no conductores, **línea de advertencia elevada con banderas** a la distancia elegida, y al menos uno de: alarma de proximidad, **señalero dedicado** en contacto continuo, limitador automático de rango o eslabón aislante bajo el gancho; (4) **bajo la línea no pasa ninguna parte del equipo ni de la carga** salvo línea desenergizada y puesta a tierra, con excepciones acotadas (§1926.1408(d)).
- **Camión pluma:** el riesgo típico es instalarlo junto a la acera con la línea de distribución encima (la acometida provisional misma va a 4,5-5 m sobre la calzada según el manual ACHS) [V, manual ACHS p. 31]. Si al levantar la pluma la punta pasa a menos de 5 m, no se instala ahí [I + criterio ACHS].
- **Andamio de fachada:** el andamio metálico es conductor y crece con la obra; la distancia se mide desde el **borde exterior del andamio y de lo que se manipula sobre él** (barras de fierro, perfiles, tubos de 6 m), no desde la fachada [I]. Andamio armado no se traslada bajo la línea (Ficha 29) [V].

### E. Instalación provisional de faena (RIC N.º 11 §16, Res. Ex. 33.877/2020) [V]
| Requisito | Valor | Punto |
|---|---|---|
| Alcance | Construcción, remodelación o demolición de edificios o estructuras, montaje o desmontaje de equipos; no faenas mineras | §16.1 |
| Período | «No superior a 18 meses» (definición) | §16.2.1 |
| Tipos | Con **empalme provisional** propio, o colgada de una instalación permanente con empalme definitivo | §16.3.1 |
| Vigencia del empalme provisional | **18 meses, renovable una vez por el mismo plazo**; puede pasar a definitivo con la inscripción definitiva en la SEC | §16.3.2 |
| Proyecto | Toda instalación provisional, «de acuerdo con un proyecto técnicamente concebido» | §16.3.3 |
| Iluminación de emergencia | Según el tipo de obra, para evacuar si falla la normal | §16.3.4 |
| Grado de protección a la intemperie | **IP45** mínimo | §16.3.5 |
| Varias fuentes (red + generador) | Identificadas; con dispositivos que impidan interconectarlas | §16.4.1 |
| Tableros | Cumplen RIC 02; accesibles solo a personal calificado; **tablero móvil con parada de emergencia en la tapa** | §16.4.2 |
| Colgarse del tablero de la instalación definitiva | Solo si sobra potencia y espacio y no altera su seguridad; si no, tablero exclusivo | §16.4.2.2 |
| Contacto directo | Aislamiento o envolventes; **no se aceptan obstáculos ni «puesta fuera de alcance»** | §16.4.3.1-2 |
| Esquema TT | Tensión límite convencional **24 V CA** (60 V CC) | §16.4.3.3 |
| Diferenciales | **Todos los circuitos**; enchufes y portátiles ≤ 32 A: **≤ 30 mA**; enchufes > 32 A: ≤ 300 mA | §16.4.3.4-6 |
| Seccionamiento por sector | Corte omnipolar en carga, **bloqueable en abierto** (enclavamiento o envolvente con llave) | §16.4.3.7-8 |
| Canalización | A la vista (RIC 04 §7); aéreo en catenaria de acero a **≥ 2,50 m**; cables 450/750 V con cubierta de policloropreno, aptos para servicio móvil | §16.4.4.1-3 |
| Cruces de paso | Evitar; si es inevitable, protección con resistencia a compresión e impacto «muy fuerte» | §16.4.4.5 |

- **Trampa de plazo:** el manual ACHS dice que la NCh Elec. 4/2003 fijaba **11 meses** renovables una vez [V, manual ACHS p. 20]; hoy son **18 meses** (RIC 11) [V].
- **Lo que pide la ACHS además** (no es norma) [V, alerta ACHS 130]: tableros según NCh 350 con gabinete normado, contrafondo aislante, diferencial y disyuntor por circuito, puerta con bloqueo, altura de instalación **1,2 a 1,5 m**; encargado de mantención eléctrica autorizado por la SEC; extensiones por vía aérea en soportes aislados; conectores industriales macho-hembra; código de colores de revisión vigente. La ficha de prevención ya cita «borde superior a menos de 1,8 m» (otra fuente ACHS): son recomendaciones distintas de la misma mutualidad [V ambas; I en la diferencia].
- **Puesta a tierra:** la tensión límite de 24 V en TT (§16.4.3.3) obliga a una resistencia de tierra baja coordinada con el diferencial; el valor se calcula por RIC 06 (no leído en esta vuelta: su URL en sec.cl da error) [I].

### F. Accidentes con fuente
| Caso | Qué pasó | Causa clave | Fuente |
|---|---|---|---|
| Ficha ACHS 29 | 4 trabajadores trasladan andamio metálico de 3 cuerpos sin desarmar; contacto con MT 12.000 V; 1 muerto | No advertir la línea; mover estructura metálica cerca | [V] |
| Ficha ACHS 10 (jun-2022) | Dos personas levantan a mano un poste de acero galvanizado (telemetría); toca MT; 1 muerto, 1 lesionada | Sin procedimiento ni distancia de seguridad a líneas | [V] |
| Ficha ACHS 44 | Trabajador tira piola de acero cuesta arriba bajo tendido; arco; muere | Sin análisis del entorno | [V] |
| Alerta ACHS 130 | Carpintero con esmeril en cámara de alcantarillado (descimbre); muere | Tablero **sin diferencial**, instalación provisoria hecha por personal no autorizado SEC, extensión hechiza por el suelo, esmeril intervenido | [V] |
| Ficha ACHS 19 (dic-2022) | Liniero contratista muere en mantención de MT | Instrucciones de desenergización solo verbales; supervisor ausente | [V] (no es obra de edificación) |
| Escala | 10 % de los 131 fatales del trabajo sin vehículo de 2025 fue contacto eléctrico, todos los sectores (≈ 13 personas) | — | [V-sec, ficha `accidentabilidad-construccion`, que cita SUSESO SST 2025 p. 54; el ≈ 13 es cálculo propio] |

No hay serie pública SUSESO de electrocuciones **solo de construcción** [V por ausencia en SUSESO 2025, Mansilla 2022 y Bachelet 2015]. El dato de la ACHS («construcción entre los que lideran el ranking») no trae año ni cifra en el texto [V].

## Cómo lo usa Alertín en obra

**Preguntas que podrá responder**
- «¿Qué distancia tengo que dejar entre la grúa y la línea de 12 kV de la calle?» → regla ACHS 5 m; mínimo normativo de aproximación 3,0 m (RPTD 15) solo para personal calificado; dentro de la franja no se maniobra (RPTD 07 §4.13 d); si no se cumple, desenergizar o aislar con la distribuidora.
- «¿La NSEG 5 sigue vigente?» → No, derogada por la Res. Ex. 33.277/2020 desde mar-2021; rige el RPTD 07.
- «¿Puedo poner la bomba de hormigón bajo el tendido?» → No, si reduce las distancias de seguridad (RPTD 07 §4.13 d lo nombra: «hormigonadoras»).
- «¿Cuánto dura el empalme provisorio?» → 18 meses, renovable una vez (RIC 11 §16.3.2).
- «¿Qué diferencial va en el tablero de faena?» → todos los circuitos con diferencial; enchufes ≤ 32 A con ≤ 30 mA; > 32 A con ≤ 300 mA.
- «¿A qué altura cuelgo el cable provisorio?» → catenaria de acero a 2,50 m como mínimo (RIC 11 §16.4.4.2), y fuera de pasos de vehículos.

**Alertas que podrá dar (de condición, nunca de persona)**
| Alerta | Regla | Datos que necesita | Ejemplo de mensaje |
|---|---|---|---|
| **Círculo de grúa cruza zona de exclusión** | Distancia mínima 3D entre la envolvente de la grúa (radio de pluma + longitud de cable y carga + oscilación) y la línea con buffer de 5 m (o el que fije el plan) < 0 | Línea modelada en el BIM o en el plano de faena como polilínea 3D con tensión y altura medida en la flecha (topografía); posición, altura y radio de la grúa | «El giro completo de la GT-1 (radio 50 m) pasa a 2,8 m de la línea MT de calle Los Olmos: definir topes de giro o pedir corte a la distribuidora antes del montaje» |
| **Pluma o bomba en franja** | Punto de estacionamiento de camión pluma o bomba dentro del buffer de la línea | Layout de faena por etapa | «La posición de la bomba para el hormigonado del piso 3 queda bajo la línea: RPTD 07 §4.13 d» |
| **Andamio de fachada cerca de línea** | Borde exterior del andamio + 2 m de manipulación < 5 m de la línea | Modelo de andamio por fachada y altura | «Andamio fachada norte, cuerpos 6-9, a 3,5 m de la BT: cubrir la línea o desarmar por tramos» |
| **Paso bajo línea** | Ruta de grúa móvil o camión tolva cruza bajo una línea con altura libre < altura del equipo + margen | Rutas internas y gálibo de equipos | «Camión tolva levantado (7,2 m) bajo línea medida a 6,4 m en el acceso 2» |
| **Empalme provisional por vencer** | Fecha de conexión + 18 meses (y + 36 con la renovación) frente a la fecha de recepción del programa | Fechas de TE1 provisorio y programa | «El empalme provisional vence el 15-mar; la recepción está programada para mayo: tramitar renovación» |
| **Tablero sin registro de prueba** | Sin registro de prueba del botón del diferencial en la frecuencia que fije el plan | Checklist de inspección | «Tablero T-4 sin prueba de diferencial registrada en 30 días» |

Cómo se dibuja la zona en el modelo [I, propuesta de diseño]: la línea como objeto 3D con propiedades `tension_kV`, `altura_medida_m`, `fecha_medicion`, `fuente` (topografía, distribuidora, estimada) y un sólido de exclusión = barrido de la polilínea con radio = 5 m (o el del plan) + margen por flecha y viento; la grúa como cilindro de radio máximo y altura de gancho; el chequeo es una intersección de volúmenes por etapa del programa (4D). Si la tensión es desconocida, Alertín asume la mayor del tramo de la distribuidora y lo dice. Una cámara puede confirmar la condición (pluma levantada junto a la línea) pero no identifica a nadie (ver `normativa/videovigilancia-laboral-dt-ley21719.md`).

## Errores comunes y trampas
1. **Citar la NSEG 5 E.n.71 o la NCh Elec. 4/2003 como vigentes** (los citan el manual ACHS y muchos procedimientos): derogada y reemplazada, respectivamente.
2. **Usar la dS del RPTD 07 (2,00 m para 1-36 kV) como distancia de trabajo de una grúa.** Es un sumando para calcular la franja desde el conductor desviado por el viento; la distancia de aproximación está en el RPTD 15 y la práctica de obra es 5 m.
3. **Creer que los 5 m son ley.** Son recomendación ACHS (y la cifra que repiten mutualidades); la norma da 3,0 m para conductores móviles hasta 36 kV y prohíbe maniobrar dentro de la franja. Decirlo como «norma SEC» es falso; usarlo como estándar de obra es correcto.
4. **Medir la distancia en reposo y de día frío.** Con calor la flecha aumenta y el conductor baja; con viento se desplaza (RPTD 07 Tabla 1). El plano de faena necesita margen [I].
5. **Medir acercando un objeto** (huincha, tubo, la propia pluma): prohibido por la ACHS; telémetro láser o topografía [V].
6. **Mirar solo la posición de trabajo de la grúa, no el círculo completo.** La OSHA exige considerar los 360° hasta el radio máximo salvo que haya topes físicos o electrónicos [V].
7. **Suponer que una línea «de la calle» es baja tensión.** Las líneas de distribución de media tensión de 12 kV son las de los casos fatales chilenos (Ficha 29) [V]. Sin dato de la distribuidora, tratar como MT [I].
8. **Confiar en que el conductor «protegido» está aislado.** El RPTD 07 distingue conductor protegido de aislado (Tabla 8: alturas distintas) [V]; el protegido no garantiza aislación ante contacto [I].
9. **Tablero colgado del tablero definitivo sin capacidad** o tablero móvil sin parada de emergencia: incumple el RIC 11 §16.4.2.
10. **Diferencial puenteado porque «salta mucho»**: el RIC 11 exige diferencial en todos los circuitos; lo que salta indica fuga (cable dañado, herramienta intervenida, como en la alerta 130) [V + I].
11. **Instruir un corte de energía de palabra.** La Ficha 19 muestra un muerto con instrucciones de desenergización verbales [V]; pedir y recibir por escrito el corte y la puesta a tierra, y verificar ausencia de tensión [I].

## Fuentes (URL, fecha de consulta)
1. SEC, Pliego Técnico Normativo **RPTD N.º 07** «Franja y distancias de seguridad», Res. Ex. 33.277 (10-sep-2020) mod. Res. Ex. 11.682 (7-abr-2022), PDF 14 pp. https://www.sec.cl/sitio-web/wp-content/uploads/2022/04/Pliego-Tecnico-Normativo-RPTD-N07-Franja-y-distancia-seguridad_Modificacion-_Final_300322_PublicarSEC.pdf · 27-nov-2026 · T1 (§3, 4.2-4.16, 5.6-5.7, 6.1-6.3, Tablas 1-3, 5, 8, 9).
2. SEC, **RPTD N.º 15** «Operación y mantenimiento», PDF 10 pp. https://www.sec.cl/sitio-web/wp-content/uploads/2020/09/Pliego-Técnico-Normativo-RPTD-N°15-Operación-y-mantenimiento.pdf · 27-nov-2026 · T1 (§4.11-4.12, §7, Tabla 1).
3. SEC, **RPTD N.º 13** «Líneas eléctricas de media y baja tensión», https://www.sec.cl/sitio-web/wp-content/uploads/2020/09/Pliego-Técnico-Normativo-RPTD-N°13-Líneas-eléctricas-de-media-y-baja-tensión.pdf · 27-nov-2026 · T1 (§6.6, §6.11).
4. SEC, **RPTD N.º 09** «Señalización de seguridad de instalaciones», https://www.sec.cl/sitio-web/wp-content/uploads/2020/09/Pliego-Técnico-Normativo-RPTD-N°09-Señalización-de-Seguridad-de-Instalaciones.pdf · 27-nov-2026 · T1.
5. SEC, **Res. Ex. 33.277** (10-sep-2020), resolutivos 1.º-3.º (derogación NSEG 5 y NSEG 6, vigencia a 180 días), https://www.sec.cl/sitio-web/wp-content/uploads/2020/09/Res-33277-10092020-1.pdf (OCR) y copia del DO n.º 42.759, 17-sep-2020, CVE 1817009, https://www.sec.cl/sitio-web/wp-content/uploads/2020/09/RE33277_del-DiarioOficial-1.pdf · 27-nov-2026 · T1.
6. SEC, página «Decreto N.º 109 aprueba reglamento de seguridad de las instalaciones eléctricas» (lista de pliegos y modificaciones), https://www.sec.cl/decreto-n109-aprueba-reglamento-de-seguridad-de-las-instalaciones-electricas/ · 27-nov-2026 · T1.
7. **DS 109/2017 Energía**, LeyChile idNorma 1119451 (JSON `nuevo.leychile.cl/servicios/Navegar/get_norma_json?idNorma=1119451`), arts. 1, 4, 5, 8, 10 y transitorio · 27-nov-2026 · T1.
8. SEC, **RIC N.º 11** «Instalaciones especiales», Res. Ex. 33.877 (30-dic-2020), §2, §7 y §16, https://www.sec.cl/sitio-web/wp-content/uploads/2021/01/RIC-N11-Instalaciones-Especiales.pdf · 27-nov-2026 · T1.
9. **DS 594 MINSAL** art. 39, corpus-legal `ds-594-minsal.jsonl` (versión 2026-01-16) · 27-nov-2026 · T1.
10. OSHA, **29 CFR 1926.1408** «Power line safety (up to 350 kV) - equipment operations», eCFR API versioner (texto vigente) https://www.ecfr.gov/current/title-29/section-1926.1408 · 27-nov-2026 · T1 (EE. UU., referencia de buena práctica).
11. ACHS, «Manual de prevención de riesgos eléctricos» (sin fecha; cita NSEG 5 y NCh Elec. 4/2003), https://achs.cl/docs/librariesprovider2/empresa/centro-de-fichas/documentos-esenciales/manual-prevencion-riesgos-electricos.pdf · 27-nov-2026 · T2 (p. 3, 20, 31, 34).
12. ACHS, Ficha 29, Ficha 44, Ficha alerta fatal 10 (jun-2022), Ficha alerta fatal 19 (dic-2022), Alerta fatal 130 «Golpe eléctrico en trabajos de descimbre-moldajes», https://achs.cl/docs/librariesprovider2/empresa/centro-de-fichas/ (trabajadores/ficha-29.pdf, trabajadores/ficha-44.pdf, alerta-graves-y-fatales/10-ficha_accidente_fatal.pdf, alerta-graves-y-fatales/fichas_accidente_fatal_n19.pdf, alerta-graves-y-fatales/130-alerta-fatal-golpe-electrico-en-trabajos-de-descimbre-moldajes.pdf) · 27-nov-2026 · T2.
13. INN, catálogo: NCh350:2000 (/nch350200041541) y NCh2437:1999 (/nch2437199941394), estado «Vigente», https://ecommerce.inn.cl/search?q=NCh350 · 27-nov-2026 · T1 metadatos (texto no leído por derechos).
14. SUSESO, Bachelet 2015 (articles-672273) y Mansilla 2022 (articles-722792): revisados sin encontrar apertura de electrocuciones en construcción · 27-nov-2026 · T1.
15. No leído: Manual de Empalmes Eléctricos Enel (oct-2025), https://www.enel.cl/content/dam/enel-cl/es/empresas/regulado/proyectos-inmobiliarios/ (el sitio responde con verificación anti-bot; no se forzó).

## Temas nuevos que abrió esta ficha (para el backlog)
- `distribuidoras-trabajos-cerca-de-redes` (oficio): procedimiento de Enel, CGE, Chilquinta, Saesa para pedir corte programado, cubrelíneas o mantas aislantes junto a una obra; plazos y costos; quién paga.
- `rptd-13-lineas-mt-bt-detalle` (normativa): qué pasó con las distancias de la NSEG 5 a edificios, balcones y ventanas para un edificio nuevo junto a una línea ≤ 23 kV; si la SEC emitió un oficio circular interpretativo.
- `ric-06-puesta-a-tierra-faena` (normativa): valores de resistencia de tierra y coordinación con diferencial para el tablero de faena (RIC 06; la URL directa en sec.cl falla).
- `ric-02-tableros-obra` (oficio): requisitos del RIC 02 aplicables al tablero de faena y diferencias con la recomendación ACHS (1,2-1,5 m vs 1,8 m).
- `grua-limitador-de-giro-zonas` (oficio): limitadores de zona y anticolisión de grúa torre (zoning) como control frente a líneas y vecinos; qué fabricantes lo traen y cómo leerlo por telemetría.
