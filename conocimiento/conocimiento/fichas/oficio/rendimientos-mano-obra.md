# Rendimientos de mano de obra y APU en Chile: HH por partida, cuadrillas, leyes sociales, costo HH, tratos y detección de desviaciones
Área: oficio · Fecha: 2026-11-27 · Confianza: media (alta en el marco legal de costos laborales: Código del Trabajo, Ley 19.728, Ley 16.744 y aporte del empleador de la Ley 21.735, leídos en LeyChile y ChileAtiende; media en rendimientos, porque vienen de memorias universitarias chilenas de una o dos obras cada una; baja en albañilería y yeso, sin tabla chilena verificada) · Autor: Investigación asistida por IA · Sirve a: Alertín (control de mano de obra y costos), pitch del equipo (no prometer «rendimientos estándar» que no existen)

Convención: [V] leído en la fuente, con fecha de consulta · [I] inferido, cálculo propio o práctica de obra sin fuente escrita verificada. Todas las lecturas son del 27-nov-2026 salvo que se indique otra fecha.

## En una frase
Un rendimiento es la relación entre mano de obra y obra ejecutada (HH/unidad o, al revés, unidad/HH o unidad/día-hombre); en Chile no existe una tabla oficial única de rendimientos, así que cada constructora usa su historia, Ondac o tesis, y el rendimiento entra al **APU** multiplicado por el **costo de la hora-hombre**, que es el sueldo más las **leyes sociales** dividido por las horas efectivas; Alertín lo controla cruzando las HH del registro de asistencia (repartidas por partida en el parte diario) con el avance medido.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Dos formas de escribir lo mismo.** HH/unidad (insumo de mano de obra: menor es mejor; es lo que usa el APU) y unidad/HH o unidad/DH (producción: mayor es mejor; es lo que usa terreno). Ejemplo: 0,072 HH/kg equivale a unos 14 kg/HH, o 111 kg por día-hombre de 8 h [V, Caulef, USM, cuadro 5.2]. Confundirlas invierte la alerta.
2. **Rendimiento contra productividad.** En el vocabulario CChC/CDT, «rendimiento» se mide con la obra en curso y «productividad» (IPLC, m²/persona-día) solo con la obra terminada; ver `fichas/industria-chile/productividad-construccion-chile.md` [V, Manual IPLC CDT dic-2025, pp. 12, 27 y 31, ya verificado en esa ficha].
3. **No hay tabla oficial chilena de rendimientos.** El MINVU publica **precios** unitarios referenciales por región (tablas SERVIU), no rendimientos [V, Res. Ex. 1054/2026 SEREMI/SERVIU Biobío, tabla DS 27]. La CDT midió rendimientos de hormigón, moldaje y enfierradura 2005-2013 (servicio CALIBRE), pero el PDF ya no está en línea (cdt.cl/download/132812 devuelve 404 el 27-nov-2026) [V del 404; contenido conocido solo por cita en Caldera 2015]. **Ondac** existe desde 1978 como «Manual de Precios Unitarios» y hoy vende software con APU y rendimientos [V, ondac.com, vendedor].
4. **Orden de magnitud medido en Chile (obra gruesa, edificio en altura):** enfierradura 0,06-0,07 HH/kg (≈ 111-129 kg/DH); moldaje 0,71 HH/m² en losa y 0,81 HH/m² en muro (PERI Domino con grúa); hormigonado de muros ≈ 1,4 HH/m³ [V, Caulef (USM) y Caldera (USM 2015); detalle en §2]. Son datos de una o dos obras: sirven para chequear órdenes de magnitud, no como estándar.
5. **El tiempo productivo ronda la mitad de la jornada.** La CDT midió en 2024 en una obra in situ del Biobío 48 % de tiempo que agrega valor, 28 % de soporte, 3 % de detención autorizada y 21 % que no agrega valor; en una planta industrializada, 54/22/24 [V, CDT, «Medición de productividad: empresa industrializada v/s construcción in situ», jun-2025]. Mejorar el rendimiento suele pasar por logística y abastecimiento, no por «apurar» a la cuadrilla.
6. **Leyes sociales de cargo del empleador en una obra (contrato por obra o faena), noviembre 2026:** cotizaciones ≈ 10 % (cesantía 3,0 %, accidentes ≈ 3,48 %, aporte del empleador a pensiones 3,5 %) más provisiones legales ≈ 14 % (indemnización por obra 2,5 días por mes = 8,33 %, feriado ≈ 6 %) ≈ **24-25 % sobre la remuneración imponible**, antes de gratificación, colación, movilización, EPP y bonos [V componentes legales; I la suma y el feriado]. Los «factores de leyes sociales» de 1,45-1,65 que circulan en internet incluyen otras cosas y no tienen fuente primaria [I, T3].
7. **Desde agosto de 2026 subió el costo empresa.** El aporte del empleador a pensiones pasó a 3,5 % (0,1 % cuenta individual, 0,9 % CRP, SIS 1,79 % + 0,71 % compensación por expectativa de vida [precisado 27-nov, Previred nov-2026]) y sube cada agosto hasta 8,5 % en 2033 [V, ChileAtiende ficha 130987, act. 4-ago-2026]. Un APU armado antes de agosto de 2026 subestima la mano de obra.
8. **El trato no elimina las leyes sociales.** El trato es remuneración variable: es imponible, genera **semana corrida** (domingos y festivos pagados sobre el promedio de la parte variable, CdT art. 45) y entra en la base de la indemnización por obra [V, CdT art. 45 y 163].

## Detalle técnico

### 1. Qué es un rendimiento y cómo se convierte
| Expresión | Fórmula | Uso típico | Ejemplo |
|---|---|---|---|
| HH/unidad (insumo) | HH gastadas ÷ cantidad ejecutada | APU, presupuesto, control de costos | 0,71 HH/m² moldaje de losa [V, Caulef] |
| unidad/HH | cantidad ÷ HH | terreno, comparación entre cuadrillas | 1/0,71 = 1,41 m²/HH [I, cálculo] |
| unidad/DH (día-hombre) | cantidad ÷ (personas × días) | CDT/CALIBRE, memorias, trato | 129 kg/DH enfierradura [V, Caldera 2015, tabla 46] |
| unidad/día-cuadrilla | cantidad ÷ días de la cuadrilla completa | programación (Gantt) | 1 maestro + 1 ayudante = 2 DH por día-cuadrilla [I] |

Conversión DH ↔ HH: Caldera (2015) supone **8 horas útiles por día** aunque la jornada pagada era de 9 [V, Caldera, §4, línea «jornada laboral útil es de 8 horas, a pesar de las 9»]. Con la jornada legal de 42 h semanales vigente desde el 26-abr-2026 (ver `fichas/normativa/asistencia-dt-res38.md`) un día de 5 jornadas son 8,4 h pagadas [I]. Al comparar con tesis antiguas (jornada de 45-48 h), convertir siempre a HH, no a días.

### 2. Rendimientos medidos en Chile (tesis y estudios con tabla)
| Partida | Rendimiento | Condiciones | Fuente |
|---|---|---|---|
| Enfierradura (global: corte, doblado e instalación) | 0,072 HH/kg (≈ 111 kg/DH) | Edificio en altura, V Región, subcontrato de 15 enfierradores; variación < 5 % en todo el período | [V] Caulef Muñoz, T. O., *Sistema de control de Horas Hombre y Productividad en un Proyecto de Edificación*, memoria Constructor Civil, UTFSM, c. 2005 [año I: el texto narra un curso de agosto de 2004], cuadro 5.2 |
| Enfierradura, instalación | 228 kg/DH (Espacio 3, Santiago) · 167 kg/DH (Parque Magnolio, Valparaíso) | 513 y 355 mediciones en 3 meses | [V] Caldera Le Clercq, F. T., *Propuesta y Estudio de Método de Medición de Productividad para Obras Civiles*, memoria Ing. Civil, UTFSM, oct-2015, tabla 46 |
| Enfierradura, doblado y corte | 351 kg/DH · 912 kg/DH | ídem (la segunda con máquina) | [V] Caldera 2015, tabla 46 |
| Enfierradura, global | 129,0 kg/DH · 128,4 kg/DH (≈ 0,062 HH/kg a 8 h) | ambas obras convergen; óptima 149-152 kg/DH si se eliminan tiempos no contributivos | [V] Caldera 2015, tablas 46-47; conversión a HH [I] |
| Moldaje de muros | 0,81 HH/m² | PERI Domino, con grúa torre | [V] Caulef, cuadro 5.3 |
| Moldaje de losa | 0,71 HH/m² | ídem | [V] Caulef, cuadro 5.3 |
| Descimbre, transporte y apoyo de moldaje | 1,46 HH/m² (según el cuadro) | ídem; el valor es alto frente a la colocación y la unidad de referencia no está clara en el OCR | [V] Caulef, cuadro 5.3 (leer con cautela) |
| Montaje de paneles de moldaje, 1.er piso | 29,72 m²/hombre-día (productividad **óptima**, no promedio) | vivienda de hormigón armado; método «2 frentes» | [V] Tsutsumi Concha, Y. G. (prof. guía A. Holmberg), *Evaluación de una nueva metodología para la medición y evaluación de la productividad de la mano de obra*, memoria Ing. Civil, U. de Chile, 2017, resumen |
| Hormigonado de muros (colocación) | 1,38 → 1,40 HH/m³ | cuadrilla propia; tiempo productivo subió de 55 % a 69 % en 12 semanas sin cambiar HH/m³ | [V] Caulef, cuadro 5.1 |
| Cerámica | 0,52 → 0,48 HH/m² | subcontrato, 6 semanas de control | [V] Caulef, cuadro 5.4 |
| Tabique (Volcometal) | 1,40 → 1,19 HH/m² | subcontrato de carpintería de terminaciones | [V] Caulef, cuadro 5.5 |
| Puertas · guardapolvos · cornisas | 0,92→0,90 HH/un · 0,11→0,07 · 0,08→0,06 HH/ml [unidad I] | ídem | [V] Caulef, cuadro 5.5 |
| Pintura: descarachado · lijado · empaste · pintado | 0,22 · 0,23-0,25 · 0,51-0,55 · 0,09-0,11 HH/m² | subcontrato; tiempo productivo solo 20-25 % | [V] Caulef, cuadro 5.6 |
| Albañilería de ladrillo | **sin tabla chilena verificada**; orden de magnitud 1,5-2,5 HH/m² (maestro + ayudante) | — | [I] práctica; los únicos números encontrados son de blogs comerciales (T3) y de manuales mexicanos |
| Yeso (enlucido) | **sin tabla chilena verificada**; orden de magnitud 0,3-0,6 HH/m² | — | [I] |

Cómo leer la tabla: el empaste rinde 0,5 HH/m² y el pintado 0,1 HH/m²; en pintura la preparación del muro se lleva más del 80 % de la mano de obra [I, cálculo sobre Caulef]. En hormigonado, el rendimiento no subió aunque bajaron los tiempos muertos: la cuadrilla estaba limitada por el ritmo del camión o la bomba [I, interpretación].

### 3. Cuadrillas tipo por partida [I, práctica de obra salvo donde se indica]
| Partida | Cuadrilla típica | Unidad de control | Observación |
|---|---|---|---|
| Enfierradura | maestro enfierrador + ayudante (1:1), cancha de corte y doblado aparte | kg | casi siempre subcontrato a trato por kg |
| Moldaje | carpintero moldajero + ayudante | m² | depende del sistema (PERI, Unispan, Doka, Efco, Outinord) y de la grúa |
| Hormigonado | capataz + 4-8 concreteros + vibradorista + operador de bomba | m³ | limitado por el suministro de camiones |
| Albañilería | maestro albañil + ayudante (2:1 o 1:1) | m² | el ayudante prepara mortero y acarrea |
| Tabiquería | maestro tabiquero + ayudante | m² (por cara o por tabique, aclarar) | |
| Yeso / enlucido | yesero + ayudante | m² | |
| Pintura | pintor + ayudante; empaste y pintura suelen ser cuadrillas distintas | m² | |
| Cerámica | ceramista + ayudante | m² | |

Mezcla real de un edificio de 12 pisos en Concepción (simulación con sueldos CChC, I semestre 2017): 18 enfierradores, 8 moldajeros, 8 carpinteros de obra gruesa, 14 concreteros, 17 jornaleros, 11 maestros de primera y segunda, 4 capataces, 110 personas en total [V, Cares Sepúlveda, Bustamante Laissle y Poblete Benavente, *Propuesta de indicador de costos en la construcción…*, Simposio de Habilitación Profesional, Ing. Civil UCSC, ago-2017, tabla 3].

### 4. Estructura de un APU chileno
```
APU de la partida X (por unidad: m², m³, kg, ml, un)
A. Materiales     = Σ (cantidad por unidad × (1 + % pérdida) × precio puesto en obra)
B. Mano de obra   = Σ (HH por unidad de cada oficio × costo HH del oficio)
                    costo HH = remuneración imponible × (1 + leyes sociales) ÷ horas pagadas
C. Equipos y herramientas = arriendo o depreciación por unidad (o % de B, p. ej. 3-5 %) [I]
D. Subcontratos   = precio unitario del subcontratista (ya incluye su MO, leyes sociales y utilidad)
Costo directo unitario = A + B + C + D
```
- **Pérdidas en el APU, no en la cubicación** (la cubicación es neta) [V, paráfrasis NCh 353 vía Mineduc; ver `fichas/oficio/itemizado-partidas.md`].
- **Gastos generales y utilidades** se agregan sobre el costo directo total del presupuesto, no dentro de cada APU; el DS 75 MOP exige GG desglosados y utilidades aparte [V, ya verificado en `itemizado-partidas.md`, DS 75 art. 76].
- El MINVU reconoce que la mano de obra cuesta más lejos de los centros urbanos: la tabla 2026 del Biobío aplica incrementos de 0 %, 9 % y 17 % por zona, y la justifica con movilización, alojamiento y un «Bono de Faena por Distancia/Aislamiento» que sube la tarifa horaria [V, Res. Ex. 1054, 27-mar-2026, SERVIU/SEREMI Biobío, considerandos y tabla DS 27; UF de referencia $39.700,94].

### 5. Leyes sociales de cargo del empleador (trabajador con contrato por obra o faena, nov-2026)
| Componente | % sobre imponible | Fuente |
|---|---|---|
| Seguro de cesantía (obra o faena / plazo fijo) | 3,0 % (indefinido: 2,4 %) | [V] Ley 19.728 art. 5 b) |
| Seguro Ley 16.744: cotización básica | 0,90 % (+ 0,03 % Ley SANNA, según la práctica de Previred) | [V] Ley 16.744 art. 15 a) · [I] el 0,03 % |
| Seguro Ley 16.744: adicional diferenciada «construcción» | 2,55 % (puede bajar o subir hasta el doble según siniestralidad, DS 67) | [V] SUSESO, Dictamen 7640/1986 (DS 110/1968) · [V] Ley 16.744 arts. 15 b) (tope 3,4 %) y 16 (rebaja o recargo hasta 100 %) · [I] vigencia exacta de la tasa para cada CIIU |
| Aporte del empleador a pensiones (Ley 21.735) | 3,5 % desde rem. de agosto de 2026 (4,25 % desde agosto de 2027; 8,5 % en 2033) | [V] ChileAtiende ficha 130987, act. 4-ago-2026 |
| **Subtotal cotizaciones** | **≈ 9,95 %** | [I] suma |
| Indemnización por término de obra o faena | 2,5 días por mes trabajado = 8,33 % (si el contrato duró ≥ 1 mes; se descuenta lo aportado por el empleador a la cuenta individual de cesantía) | [V] CdT art. 163 (inciso sobre obra o faena) y Ley 19.728 art. 13 inc. 2 |
| Feriado (15 días hábiles por año, proporcional) | ≈ 6 % | [V] CdT art. 67 · [I] el % |
| **Total legal antes de gratificación y beneficios** | **≈ 24-25 %** — [corregido 27-nov: ≈ 20-22 %; a la indemnización por obra hay que descontarle lo ya aportado a la cuenta de cesantía (2,8 %, CT art. 163 y Ley 19.728 art. 13). Ver ficha leyes-sociales-costo-empresa: ejemplo maestro 1.ª = 163 % del sueldo base] | [I] |
| Gratificación (art. 50: 25 % de lo devengado con tope 4,75 IMM al año) | con IMM $553.553 el tope es $2.629.377 al año ≈ $219.115 al mes [I cálculo] | [V] CdT art. 50 · [V] Ley 21.830 art. 1 (IMM desde 1-may-2026) |
| Colación, movilización, EPP, herramientas, bonos de producción, viáticos | según contrato o convenio; no imponibles en su mayoría | [I] |

Trampa: los porcentajes de AFP (10 %), salud (7 %) y cesantía del trabajador (0,6 %) los paga el trabajador desde su bruto; **no son leyes sociales de cargo de la empresa**. Sumarlos al costo empresa infla el APU entre 15 y 18 puntos [I, cálculo].

### 6. Costo HH por oficio
- **Fuente gremial:** la CChC publica un «Informe de Remuneraciones del Sector de la Construcción» (semestral en 2017). Con datos del I semestre 2017, costo empresa en UF/mes: jornalero 15, ayudante 19, concretero 18, carpintero de obra gruesa 23, maestro de primera y segunda 26, pintor 26, enfierrador 27, moldajero 28, trazador 28, ceramista 29, capataz 41 [V secundaria: tabla 3 de Cares et al. 2017, que dice que esos valores ya incluyen leyes sociales; no leí el informe CChC original].
- **Conversión a HH [I]:** con la jornada de 45 h de 2017 (≈ 195 h/mes), un enfierrador costaba ≈ 0,14 UF/HH y un jornalero ≈ 0,08 UF/HH en UF de 2017. Con 42 h (≈ 182 h/mes) y el mismo costo mensual, la HH sube ≈ 7 %.
- **Dato de prensa 2024 (T2):** jornal y ayudante $630.000-670.000, maestro $800.000-1.000.000, capataz $1.000.000-1.200.000, operador de maquinaria $800.000-850.000; el artículo no dice si es líquido, bruto o costo empresa [V del artículo, Meganoticias 19-mar-2024, que cita el informe CChC con ≈ 7.100 trabajadores encuestados].
- **Piso legal [I, cálculo]:** con el IMM de $553.553 y ≈ 25 % de leyes sociales, una hora de 42 h semanales cuesta al menos ≈ $3.800 a la empresa, sin gratificación ni beneficios.
- **Para un APU real:** usar la planilla de remuneraciones de la propia obra o la cotización del subcontratista; nunca un promedio nacional.

### 7. Tratos
- **Qué es:** remuneración por unidad producida (kg, m², ml, un) pactada con un trabajador o una cuadrilla; el CdT permite fijar la remuneración «por pieza, medida u obra» (art. 44), pero el sueldo mensual no puede ser inferior al IMM [V, CdT art. 44].
- **Semana corrida:** quien gana trato (sueldo base + variable) tiene derecho a domingos y festivos pagados sobre el promedio de la parte variable [V, CdT art. 45]. Un APU que paga el trato por unidad y olvida la semana corrida subestima la MO [I].
- **Efecto en rendimiento:** Caldera (2015) anota que el trato busca eliminar tiempos no contributivos, pero exige abastecimiento sin fallas (si falta material baja el ingreso del trabajador y sube el conflicto), descuida calidad y castiga sacar al tratista para contingencias [V, Caldera 2015, conclusiones]. En la práctica Ondac vende un módulo «Gestión de Tratos» con cuadrillas semanales [V, ondac.com FAQ, vendedor].
- **Control:** el trato se paga contra cantidad **recibida por calidad**, no contra cantidad declarada [I].

### 8. Cómo detectar desviaciones de rendimiento (método Alertín) [I, salvo donde se indica]
1. **HH pagadas** por persona y día desde el registro de asistencia autorizado por la DT (Res. Ex. 38/2024), sin marcas propias de Alertín [V, ya verificado en `fichas/normativa/asistencia-dt-res38.md`].
2. **HH por partida**: el capataz o jefe de terreno reparte las HH de cada cuadrilla entre partidas en el parte diario o la tarja (a nivel cuadrilla, nunca vigilando a la persona) [I, mismo método que la ficha de asistencia].
3. **Cantidad ejecutada** del período por partida: protocolo de avance, estado de pago o modelo (plataforma BIM de la obra).
4. **Rendimiento real** = HH de la partida ÷ cantidad ejecutada; **HH ganadas** = cantidad ejecutada × HH/unidad del APU.
5. **Índice de rendimiento** IR = HH ganadas ÷ HH reales (1,00 = como el presupuesto; < 1 = peor). Caulef reporta un índice de 1,05 en sentido inverso (se gastó 5 % más HH de las proyectadas) [V, Caulef §5.1.1].
6. **Alerta** si IR < 0,90 en dos semanas seguidas o si el acumulado cae bajo 0,95 con más de 20 % de avance; usar media móvil de 2-3 semanas, porque una semana sola es ruido (lluvia, hormigonado grande, feriados) [I, umbral propuesto, calibrar por obra].
7. **Antes de culpar a la cuadrilla**, revisar las causas típicas que mide la CDT: espera de material, traslados, coordinación, retrabajo [V, CDT jun-2025]. Separar también efecto curva de aprendizaje (primeros pisos) y efecto «cancha» (frente bloqueado).
8. **Variabilidad esperable:** una memoria de la U. de Chile mide la variabilidad de rendimientos como |rendimiento observado − media| ÷ media, con datos del sostenimiento de túneles de Línea 6 del Metro, y concluye que es similar a la variabilidad de las duraciones [V, resumen de González Arriagada, F. C., *Análisis de las desviaciones en rendimientos de actividades en proyectos de ingeniería civil*, memoria Ing. Civil, U. de Chile, 2024; no pude bajar el PDF].

## Cómo lo usa Alertín en obra
- **Responde:** «¿cuántas HH tiene una losa de 400 m² de moldaje?» → 400 × 0,71 ≈ 284 HH con PERI y grúa (dato de una obra, USM) y pregunta por el rendimiento propio de la empresa.
- **Calcula:** costo HH de un oficio desde la planilla de la obra, con el desglose de leyes sociales vigente (3,5 % de pensiones desde ago-2026).
- **Alerta:** «Enfierradura P7: 0,085 HH/kg en dos semanas contra 0,070 del APU (IR 0,82). Revisá abastecimiento de fierro cortado y si la cuadrilla estuvo en otra partida sin anotarse en el parte».
- **Alerta de APU viejo:** «Tu APU de mano de obra es de mayo de 2026: no incluye el alza del aporte del empleador de agosto (de 1 % a 3,5 %)».
- **Traduce:** «kg/DH» de terreno a «HH/kg» del presupuesto y avisa si comparan tesis con jornada de 45 h contra la de 42 h.
- **No hace:** dar un rendimiento como «estándar chileno»; evaluar personas individualmente.

## Errores comunes y trampas
- **Invertir la unidad** (HH/m² vs m²/HH) y alertar al revés.
- **Sumar al costo empresa las cotizaciones del trabajador** (AFP 10 %, salud 7 %): ya están en el bruto.
- **Usar 2,4 % de cesantía** para trabajadores por obra o faena: es 3,0 % [V, Ley 19.728 art. 5].
- **Olvidar la indemnización por obra (8,33 %)** y la semana corrida de los tratos.
- **Copiar rendimientos de manuales extranjeros** (México, Colombia, Perú) o de blogs comerciales: otra jornada, otra tecnología, otra mezcla de oficios.
- **Medir rendimiento con HH pagadas sin repartir por partida**: mezcla charla, espera y traslado; eso es IPLC, no rendimiento de partida.
- **Comparar subcontratos a trato con cuadrillas propias sin ajustar** por supervisión, tiempo de soporte y calidad recibida.
- **Tomar el rendimiento «óptimo» de una tesis (p. ej. 29,72 m²/HD de Tsutsumi 2017) como promedio.**
- **Leyes sociales «45-65 %» sin desglose**: preguntar qué incluye (gratificación, colación, EPP, bonos).

## Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| El aporte del empleador a pensiones es 3,5 % desde ago-2026 | Una presentación del Ministerio de Previsión Social asigna 1,5 % al SIS dentro del 3,5 % (según resumen del buscador) | ChileAtiende (IPS, act. 4-ago-2026) dice 2,5 % para SIS + compensación por expectativa de vida y que el 1,5 % es el SIS «actual» previo; el total 3,5 % coincide en ambas. Para APU basta el total |
| Construcción paga 2,55 % de adicional | El DS 67 rebaja o recarga según siniestralidad; algunas actividades CIIU de construcción podrían tener otra tasa | Usar la tasa que informa la mutualidad de la empresa; 2,55 % es solo referencia |
| Enfierradura ≈ 0,06-0,07 HH/kg | Solo tres obras (Caulef c. 2005; Caldera 2015 ×2), V Región y Santiago | Orden de magnitud; la CDT/CALIBRE midió una caída fuerte en 2011 por escasez de mano de obra (cita en Caldera) |
| Leyes sociales ≈ 24-25 % | Fuentes comerciales hablan de factores 1,45-1,65 | Ellas incluyen gratificación y beneficios; sin fuente primaria, quedan T3 |

## Incertidumbres / no verificado
- Año exacto de la memoria de Caulef (USM): inferido c. 2005.
- Tabla CDT/CALIBRE 2005-2013 con valores: el PDF de cdt.cl da 404 (27-nov-2026).
- Rendimientos chilenos de albañilería y yeso: no encontré tabla con fuente verificable.
- Informe de Remuneraciones CChC vigente (2025-2026): no lo encontré publicado; solo la cita 2017 (Cares) y la nota de prensa 2024.
- Tasa adicional de accidentes por código CIIU de construcción: el clasificador del ISL devolvió HTML, no el PDF.

## Fuentes (URL, fecha de consulta 27-nov-2026)
1. Caulef Muñoz, T. O., *Sistema de control de Horas Hombre y Productividad en un Proyecto de Edificación*, memoria Constructor Civil, UTFSM (prof. guía A. Aguilar), c. 2005. https://repositorio.usm.cl/bitstreams/4f83be63-df84-41b5-84ad-1a5f06d61a9c/download (T1 académica)
2. Caldera Le Clercq, F. T., *Propuesta y Estudio de Método de Medición de Productividad para Obras Civiles*, memoria Ing. Civil, UTFSM (prof. guía R. Galindo), oct-2015. https://repositorio.usm.cl/bitstreams/cd422e5e-8260-4d07-b25f-cad6d94b6f85/download (T1 académica)
3. Tsutsumi Concha, Y. G., *Evaluación de una nueva metodología para la medición y evaluación de la productividad de la mano de obra*, memoria Ing. Civil, U. de Chile, 2017. https://repositorio.uchile.cl/handle/2250/148353 (resumen)
4. González Arriagada, F. C., *Análisis de las desviaciones en rendimientos de actividades en proyectos de ingeniería civil*, memoria Ing. Civil, U. de Chile, 2024. https://repositorio.uchile.cl/handle/2250/200809 (resumen)
5. Cares Sepúlveda, D., Bustamante Laissle, G. y Poblete Benavente, D., *Propuesta de indicador de costos en la construcción y el efecto que tienen nuevas normativas para edificaciones en altura del Gran Concepción*, Simposio de Habilitación Profesional, Ing. Civil UCSC, ago-2017. https://tesis.ucsc.cl/bitstreams/88a9838c-c79a-414b-93a6-ee7f08ccab28/download
6. CDT, *Reporte: Medición de productividad: empresa industrializada v/s construcción in situ*, jun-2025. https://cms.cdt.cl/wp-content/uploads/2025/09/2-Informe-Tecnico_-REPORTE-MEDICION-DE-PRODUCTIVIDAD-EMPRESA-INDUSTRIALIZADA-VS-CONSTRUCCION-IN-SITU.pdf (T1 gremial)
7. CDT, *Productividad en obras de edificación en Chile*, abr-2013: https://cdt.cl/download/132812 (404 al 27-nov-2026; citado en [2])
8. Código del Trabajo, arts. 44, 45, 50, 67, 163 (DFL 1/2002), LeyChile XML idNorma 207436. https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=207436 (T1)
9. Ley 19.728, art. 5 y 13. https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=19728 (T1)
10. Ley 16.744, arts. 15-16. https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=16744 (T1)
11. SUSESO, Dictamen 7640/1986 (construcción, adicional 2,55 %). https://www.suseso.gob.cl/612/w3-article-25963.html (T1)
12. ChileAtiende / IPS, ficha 130987 «Aportes del empleador al Sistema de Pensiones», act. 4-ago-2026. https://www.chileatiende.gob.cl/fichas/130987-aportes-del-empleador-al-sistema-de-pensiones (T1; leída en su versión PDF)
13. Ley 21.830 (IMM $553.553 desde 1-may-2026), LeyChile. https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=21830 (T1)
14. SEREMI/SERVIU Región del Biobío, Res. Ex. 1054, 27-mar-2026, tabla de valores referenciales DS 27 (zonificación 08R). https://www.minvu.gob.cl/wp-content/uploads/2026/06/Resolucion-08R-2026.pdf (T1)
15. ONDAC by Accumin, «Quiénes somos» y «FAQ Gestión de Tratos». https://www.ondac.com/quienes-somos/ · https://www.ondac.com/faq-gestion-de-tratos/ (vendedor)
16. Meganoticias, «Sueldos trabajadores de la construcción», 19-mar-2024 (cita el Informe de Remuneraciones CChC). https://www.meganoticias.cl/dato-util/442747-sueldos-trabajadores-de-la-construccion-cuanto-ganan-ofertas-laborales-pdp-19-3-2024.html (T2)

## Temas nuevos que abrió esta ficha (para el backlog)
- `leyes-sociales-costo-empresa` — costo empresa completo de un trabajador de obra (cotizaciones, provisiones, gratificación, beneficios) y su calendario 2026-2033 por la Ley 21.735.
- `tratos-y-semana-corrida` — tratos en obra: pacto, liquidación, semana corrida, recepción por calidad y conflictos típicos ante la DT.
- `cchc-informe-remuneraciones` — ubicar y leer el Informe de Remuneraciones CChC vigente (oficios, costo empresa, regiones).
- `minvu-tablas-precios-referenciales` — tablas SERVIU de precios unitarios por región (DS 27, DS 49), zonificación y cómo usarlas como referencia de APU.
- `metodo-cdt-niveles-actividad` — método CDT de niveles de actividad (agrega valor, soporte, detención autorizada, no agrega valor): instructivo, tamaño de muestra y cómo replicarlo con Alertín.

> [27-nov] Remuneraciones por oficio actualizadas (Índice de Remuneraciones CChC, encuesta abr-2026): ver ficha cchc-informe-remuneraciones; prevalece sobre las cifras 2024 vía prensa de §6.
