# Edificación en altura residencial en Chile como tipo de proyecto
Área: proyectos · Fecha: 2026-11-27 · Confianza: media (normativa sísmica, literatura con DOI, tabla MINVU de costos unitarios y caso Estación Central verificados; costos de mercado en UF/m², plazos y riesgos de obra son práctica sin fuente pública primaria y van [I])

Convención: [V] leído en la fuente citada, con fecha de lectura · [I] inferido, práctica de obra o fuente secundaria no reverificada. T1 = fuente primaria (ley, decreto, paper), T2 = prensa o consultora con atribución. Esta ficha NO repite la secuencia constructiva (excavación, socalzado, ciclo de piso, terminaciones): está en `fichas/oficio/secuencia-edificio-hormigon.md`. Tampoco repite la responsabilidad del art. 18 LGUC (ver `fichas/normativa/oguc-titulo-5-construccion.md`).

## En una frase
El edificio residencial chileno típico es una «caja de muros» de hormigón armado (muros de corte en ambas direcciones, del orden de 3 % de área de muro sobre área de planta por dirección), diseñado para sismo con NCh 433 + DS 61 y DS 60; se desarrolla en comunas donde el Plan Regulador permite altura y densidad, casi siempre con 1-4 subterráneos de estacionamientos, y su negocio (venta o renta residencial) se juega en el costo por m², el plazo, los vecinos y la postventa.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Por qué Chile construye con muros** [V, Massone et al. 2012, DOI 10.1193/1.4000046, abstract leído en OpenAlex 27-nov-2026]: los edificios de hormigón armado con muros estructurales son la forma predominante sobre 4 pisos; tienen muchos muros, con razón área de muro / área de planta de **aprox. 3 % en cada dirección principal**. El buen desempeño en el sismo de marzo de 1985 llevó a que, al adoptar en 1996 un código basado en ACI 318-95, se **excluyera el confinamiento con estribos cercanos en los bordes de muros**. Desde 1985 se permisaron **cerca de 10.000 edificios nuevos**; los nuevos tienen área de muro parecida pero **muros más delgados y edificios más altos**, con cargas axiales mayores.
2. **Qué enseñó el 27F (27-feb-2010, Mw 8,8)** [V, Wallace et al. 2012, DOI 10.1193/1.4000047, abstract OpenAlex 27-nov-2026]: el daño se correlacionó con **cargas axiales relativamente altas en muros, bordes de muro sin buen detallamiento (sin confinamiento) y uso común de muros con alas (en T, L, C)**. El daño típico fue aplastamiento del hormigón y pandeo de barras en el borde de muros en los pisos inferiores o bajo discontinuidades (muros «bandera» o cortados en el primer piso o subterráneo) [I, descripción ampliamente documentada en la literatura de 2012; el abstract solo dice «lack of well-detailed wall boundaries»].
3. **La norma cambió tras el 27F** [V, DS 61 (V. y U.) 2011 leído en LeyChile XML idNorma 1034101, 27-nov-2026]: el DS 61 se dicta porque el 27F «produjo un nivel de daños que se considera por sobre lo aceptable» (considerando 4), deroga el DS 117 de 2010 y fija la **clasificación sísmica del suelo por Vs30** (velocidad de onda de corte de los 30 m superiores; suelos A roca a E, y F especiales como licuables), exigiendo evaluar los primeros 30 m en **estructuras de 5 o más pisos** o conjuntos sobre 8.000 m². El DS 60 (V. y U.) 2011 fija diseño y cálculo de hormigón armado [V existencia y objeto, minvu.gob.cl, 27-nov-2026]; el detalle de sus exigencias para muros (elementos de borde, espesores, límites de carga axial) **no se leyó** porque el PDF de MINVU no descargó [I, ver Incertidumbres].
4. **Las alturas no las pone la estructura sino el Plan Regulador Comunal (PRC)**: altura máxima, densidad (hab/ha), coeficiente de constructibilidad, ocupación de suelo, rasantes y distanciamientos definen la cabida [I, ver backlog `cabida-y-normas-urbanisticas`]. Ejemplo duro: **Estación Central** no tuvo PRC propio por décadas; se aplicaban restos de los planes de las comunas que originaron su territorio y se construyeron torres de hasta ~38 pisos («guetos verticales»); su primer PRC (aprobado por el concejo en sep-2024, confirmado jul-2025) fija **12 pisos** como altura máxima para edificios nuevos [V T2, CNN Chile, The Clinic 14-jul-2025, Meganoticias 15-jul-2025, leídos 27-nov-2026].
5. **Subterráneos = riesgo y plazo**: la excavación profunda con socalzado o pilas ancladas, la napa freática y los vecinos son la etapa con mayor riesgo para terceros (detalle en la ficha de secuencia). Cada subterráneo agrega del orden de 1-1,5 meses de obra gruesa más la excavación [I, ficha secuencia].
6. **Costo**: no existe un costo de mercado oficial por m² publicado por CChC ni MINVU que se haya podido leer (búsqueda 27-nov-2026). La única tabla oficial es la **tabla MINVU de costos unitarios para derechos municipales**, que NO es costo de mercado (ver §3). Los costos de mercado se manejan con presupuestos propios, ONDAC u otras bases de precios unitarios.
7. **Negocio**: además del edificio para venta, crece la **renta residencial (multifamily / build-to-rent)**: Colliers contó **183 edificios en operación y 44.020 departamentos** en la RM al cierre de 2025, ocupación 94 % [V T2, g5noticias 12-feb-2026 citando a Colliers, leído 27-nov-2026].
8. **Madera en altura**: es marginal; el referente fue la **Torre Experimental Peñuelas** (MINVU + CIM UC, 2018, seis pisos, ~20 m, módulos prefabricados en entramado ligero), **que ya no existe: se perdió entera el 3-feb-2024 por pavesas del incendio forestal de Valparaíso** [V, nota técnica CIM UC; corregido 27-nov, ver ficha madera-mediana-altura-chile] [V T1/T2, MINVU 6-nov-2018 y nota técnica madera.uc.cl, 27-nov-2026]; el **Edificio Tamango** (Coyhaique, 12 pisos, híbrido CLT/LVL sobre hormigón) aparece como proyecto, sin confirmación de obra terminada al 2026 [I].

## Detalle técnico

### 1. Tipologías de edificio residencial en altura en Chile
| Tipología | Rasgos | Dónde se ve | Marca |
|---|---|---|---|
| **Muros de corte de hormigón armado («edificio chileno»)** | Muros perimetrales y de separación entre departamentos son estructurales; losas planas de 14-18 cm; pocos pilares; densidad de muros ~3 % por dirección | Prácticamente todo residencial sobre 4-5 pisos | Densidad [V] Massone 2012; espesores [I] |
| **Muros + losa con vigas en fachada** | Igual, con vigas de acoplamiento sobre vanos (dinteles) | Torres de 15-30 pisos | [I] |
| **Placa comercial + torre** | Primer piso o placa con comercio y estacionamientos; la torre arriba con planta tipo; posibles transferencias o discontinuidades de muros (punto débil observado en 27F) | Ejes comerciales, centros | [I]; discontinuidades [V] Wallace 2012 |
| **Núcleo + marcos** | Núcleo rígido de hormigón con pilares y vigas | Oficinas; residencial de alto estándar con plantas libres | [I] |
| **Albañilería armada o confinada** | Hasta 4-5 pisos | Vivienda social, media altura | [I] |
| **Madera (entramado, CLT, híbrido)** | Mediana altura, experimental | Peñuelas, proyectos de CIM UC | [V] §8 |

Lo que tiene que retener Alertín: en un edificio chileno de muros **el muro es la estructura**. Picar un muro para pasar un ducto, abrir un vano no proyectado o cortar barras de borde «porque molestan» es tocar el sistema sismorresistente; siempre pasa por el calculista y el Libro de Obras [I, práctica; responsabilidad del calculista en LGUC art. 18, V vía ficha `oguc-titulo-5-construccion`].

### 2. Diseño sísmico: el marco normativo que explica el tipo
| Instrumento | Qué fija | Marca |
|---|---|---|
| **NCh 433 Of.1996 mod. 2009** | Diseño sísmico de edificios; obligatoria por OGUC 5.5.7 (lo dice el considerando 3 del DS 61) | [V] DS 61, LeyChile 27-nov-2026 (solo metadatos de la NCh, no se copia su texto) |
| **DS 117 (V. y U.) 2010** | Reglamento sísmico de emergencia post 27F, con información parcial | [V] considerando 5 del DS 61 |
| **DS 61 (V. y U.) 2011** (DO 2-nov-2011 fecha del decreto) | Reemplaza al DS 117 tras panel de expertos; rige en lo que se contrapone a NCh 433; clasificación de suelos A-F por Vs30; estudio de los 30 m superiores para edificios de 5+ pisos; no aplica a obras civiles ni edificios industriales (art. 2) | [V] LeyChile idNorma 1034101 |
| **DS 60 (V. y U.) 2011** | Requisitos de diseño y cálculo del hormigón armado | [V objeto] minvu.gob.cl; contenido [I] |
| **NCh 433 (2026)** | Hay una actualización registrada en el backlog como `nch433-sismica-metadatos`; no verificada en esta ficha | [I] |

Desempeño en el 27F, lo que dice la literatura (resumen para conversar, no para diseñar):
- Chile adoptó NCh 433.Of96 con enfoque similar a ASCE 7 y un código de hormigón basado en ACI 318-95; por eso el 27F fue un «ensayo a escala real» de edificios diseñados con códigos parecidos a los de EE. UU. [V, Wallace et al. 2012].
- Jünemann et al. (2015) analizaron **43 edificios de muros, 36 con daño estructural**, contra un grupo de 7 sin daño de características casi idénticas, buscando qué parámetros globales se correlacionan con el daño [V T2, abstract vía repositorio UC, 27-nov-2026].
- Lagos et al. (2012) correlacionan demanda de desplazamiento y daño usando el índice **H/T** (altura sobre período) y la deformación unitaria de compresión del hormigón; describen que los terremotos frecuentes en Chile empujan a diseñar hacia un desempeño casi operacional [V T2, resumen en KoreaScience, 27-nov-2026].
- Caso emblemático: el edificio **Alto Río** de Concepción (15 pisos) volcó en el 27F [I, ampliamente reportado; no se leyó fuente primaria en esta ficha].

### 3. Costos: qué cifra existe y cuál no
**Tabla oficial (no es costo de mercado)** [V, Res. Ex. 2.016 MINVU, 30-dic-2025, LeyChile idNorma 1220156, tabla en imagen leída 27-nov-2026; Ord. MINVU 1226 del 21-jul-2026]: MINVU fija costos unitarios por m² para calcular **derechos municipales** de permiso (LGUC arts. 126-127), por **clase** de materialidad (A acero, B hormigón armado o mixto acero-hormigón, C albañilería confinada, … ) y **categoría** 1 Superior a 5 Inferior. Valores 1.er trimestre 2026 (pesos, base enero 2025):

| Clase B (hormigón armado) | 1T-2026 | 3T-2026 (× 1,0265, Ord. 1226) |
|---|---|---|
| B-1 Superior | $541.253/m² | ≈ $555.596/m² |
| B-2 Media superior | $400.365/m² | ≈ $410.975/m² |
| B-3 Media | $296.572/m² | ≈ $304.431/m² |
| B-4 Media inferior | $211.250/m² | ≈ $216.848/m² |
| B-5 Inferior | $113.448/m² | ≈ $116.454/m² |

Los valores 3T son cálculo propio con el coeficiente del oficio, redondeados [V método, cálculo I]. Esta tabla se reajusta cada trimestre y la DOM la usa para el presupuesto oficial del permiso; **subestima el costo real de mercado** de un edificio [I] y no debe usarse para presupuestar.

**Costo de mercado** [I, sin fuente primaria pública encontrada el 27-nov-2026]: como orden de magnitud de conversación, el costo directo de construcción de un residencial de hormigón en altura en Santiago se mueve en el rango de **~20-30 UF/m² en estándar económico-medio y sobre 30-45 UF/m² en estándar medio-alto y alto**, con subterráneos más caros por m² que pisos tipo. Es un rango a validar con presupuesto o base de precios (ONDAC, presupuestos de referencia de la empresa); **no se cita hacia afuera**. Referencia indirecta: el estudio CIM UC para MINVU/Banco Mundial grafica costos netos de vivienda de 1 a 6 pisos en una escala de 0-30 UF/m², con alza promedio de 5 % del costo al pasar de 2 a 3 pisos [V parcial, madera.uc.cl «Los costos que rodean a la construcción con madera», leído 27-nov-2026; los valores exactos están en gráficos].

**Precio de venta (no confundir con costo)** [V T2]: departamentos nuevos en la RM promediaron ~80 UF/m² (CChC, 3T 2024, vía La Tercera) y ~73 UF/m² las «viviendas en altura» (Emol, 3-oct-2026). El costo de construcción es solo una parte del precio (terreno, proyecto, permisos, ventas, financiamiento, utilidad) [I].

Sobre «Bimbo» como fuente de presupuestos de referencia: no se encontró una fuente con ese nombre (búsqueda 27-nov-2026) [I]; posible confusión con ONDAC o con un presupuesto interno.

### 4. Plazos típicos
| Proyecto | Plazo de construcción orientativo | Marca |
|---|---|---|
| 8-12 pisos, 1-2 subterráneos | 16-24 meses | [I] |
| 15-20 pisos, 2-3 subterráneos | 22-32 meses (de la ficha de secuencia) | [I] |
| 25-35 pisos, 3-5 subterráneos | 30-40 meses | [I] |

Lo que alarga: excavación y socalzado con napa o vecinos difíciles, horario restringido por ordenanza municipal de ruidos, ascensores y empalmes al final, recepción definitiva DOM [I]. Plazos de permisos: ver `permiso-edificacion-dom` (Leyes 21.718 y 21.826).

### 5. Densificación y la lección de los «guetos verticales» de Estación Central
| Hecho | Fuente | Marca |
|---|---|---|
| Estación Central (comuna creada en 1985, fecha [I]) operó sin PRC propio; regían restos de los planes de Santiago, Pudahuel, Quinta Normal y Maipú; se aprobaron torres de hasta ~38 pisos con densidades muy altas | CNN Chile, The Clinic jul-2025 | [V T2] |
| Contraloría, dictamen **N° 27.918 de 12-nov-2018**: la edificación continua debe respetar la altura del plan; ordenó a la municipalidad iniciar invalidación de permisos (~50 proyectos según DF) e instruyó sumario | DF, La Tercera, BioBio 2018 | [V T2]; número de dictamen sin leer en contraloria.cl [I] |
| Inmobiliarias recurrieron; la Corte Suprema ratificó la ilegalidad en el caso de una inmobiliaria (Dalmacia) | La Tercera (etiqueta guetos verticales) | [V T2] |
| CIPER (2025): 54 de estas construcciones suman ~24.200 departamentos | ciperchile.cl | [V T2] |
| Primer PRC de Estación Central: aprobado por concejo sep-2024, anunciado vigente jul-2025, altura máxima 12 pisos, condicionada a incentivos normativos (vivienda de interés público, cesión de áreas verdes) | The Clinic, Meganoticias, Pauta jul-2025 | [V T2] |

Lecciones para Alertín [I]: (1) un permiso aprobado no blinda: la Contraloría y los tribunales pueden revisar la legalidad y ordenar invalidar; (2) donde el PRC no fija altura, mandan rasantes, densidad y constructibilidad, y la interpretación puede cambiar; (3) los multifamily se concentraron después en estas mismas comunas (Estación Central es la 2.ª comuna de la RM en stock de renta residencial, 13 %) [V T2 Colliers]; (4) la discusión pública sobre calidad urbana (iluminación, vistas, densidad) es un riesgo reputacional y de permisos para cualquier proyecto de alta densidad.

### 6. Riesgos típicos del tipo de proyecto
| Riesgo | Qué pasa | Qué mira Alertín | Marca |
|---|---|---|---|
| **Napa freática** | Agua en el sello o en la excavación; agotamiento (bombeo) permanente o temporal; subpresión en losa de fundación; descenso de napa que puede afectar a vecinos | Estudio de mecánica de suelos (nivel de napa y época de medición); plan de agotamiento; impermeabilización y drenes de subterráneos | [I]; Vs30 y suelos especiales [V DS 61] |
| **Vecinos y socalzado** | Fisuras o asentamientos en casas vecinas, reclamos, recursos de protección, paralización | Catastro notarial previo con fotos; monitoreo topográfico; seguro de responsabilidad civil | [I]; detalle en ficha de secuencia |
| **Ruido y horarios** | Ordenanzas municipales limitan horario; el DS 38/2011 MMA fija límites de ruido de fuentes fijas (la aplicación a faenas de construcción debe verificarse) | Hormigonados tarde, demoliciones, compresores | [I] |
| **Viento y grúa torre** | Paralizar izajes con viento; colapso de grúa en Coquimbo (jul-2026) con viento fuerte | Anemómetro en pluma; límite del fabricante manda; una guía preventiva chilena atribuye a NCh 2431 la prohibición de maniobras sobre 64 km/h | [V T2] Emol 17-jul-2026; guía Polpaico; norma [I, sin leer] |
| **Discontinuidades estructurales** | Muros que no bajan (placa comercial, estacionamientos) concentran daño sísmico | Vigas de transferencia y muros cortados: control reforzado de enfierradura y hormigón | [V] Wallace 2012 |
| **Ascensores y empalmes al final** | Camino crítico de la recepción | Ver ficha secuencia | [I] |
| **Mercado** | Stock sin vender, tasas, vacancia en renta residencial (Las Condes ~70 % de ocupación en edificios nuevos a fines de 2025) | Ritmo de ventas o absorción | [V T2] Colliers |

### 7. Postventa típica
- Plazos legales (LGUC art. 18, modificado por Ley 20.016 de 2005): 10 años fallas estructurales, 5 años elementos constructivos e instalaciones, 3 años terminaciones [V, ver ficha `oguc-titulo-5-construccion`; SERNAC replica los mismos plazos].
- SERNAC cerró **3.570 reclamos inmobiliarios en 2023**, 56 % de departamentos [V T2, sernac.cl vía búsqueda 27-nov-2026; cifra no reabierta en la página].
- Fallas recurrentes en departamentos [I, práctica de postventa; casos judiciales y prensa]: **filtraciones** (ventanas y sellos de fachada, terrazas sin pendiente o sin cubrejunta, cubiertas, shafts y pasadas), **humedad por condensación** (departamentos pequeños mal ventilados), **fisuras** (retracción en losas y tabiques, encuentros tabique-muro, fisuras en estucos y cerámicos), instalaciones sanitarias (filtración en uniones, desagües), puertas y muebles. Las fisuras de retracción en muros y losas son esperables y en su mayoría no estructurales; las fisuras diagonales en muros o en vigas de acoplamiento después de un sismo se derivan al calculista [I].
- La CChC tiene una **Guía Posventa para Proyectos Inmobiliarios** de su Grupo de Calidad y Posventa [V existencia T2, no leída].

### 8. Multifamily y build-to-rent
| Dato | Valor | Fuente | Marca |
|---|---|---|---|
| Edificios multifamily en operación RM, cierre 2025 | 183 (16 nuevos en 2025) | Colliers vía g5noticias 12-feb-2026 | [V T2] |
| Departamentos en renta | 44.020 (+19 % anual) | ídem | [V T2] |
| Ocupación | 94 % (92 % en 4T-2024) | ídem | [V T2] |
| Comunas principales | Santiago 29,2 %, Estación Central 13 %, La Florida 9,1 %, Independencia 8,2 %, San Miguel 8 % | ídem | [V T2] |
| Arriendo promedio | 0,273 UF/m² mensual | ídem | [V T2] |
| Proyección 2024 (GPS Property) | 38 edificios nuevos, 9.334 unidades | DF | [V T2, otra consultora: no sumar con Colliers] |

Qué cambia en obra para un build-to-rent [I]: un solo dueño que opera el edificio por décadas, por lo que pesa más el costo de mantención (terminaciones durables, ascensores, eficiencia energética), las áreas comunes (lavandería, cowork) y la postventa se vuelve mantención propia; no hay escrituración por unidad ni sala de ventas, y la entrega suele ser por edificio completo.

### 9. Madera en altura (estado en Chile)
- **Torre Experimental Peñuelas** (Valparaíso): MINVU la presentó en nov-2018 como el edificio de madera más alto de América Latina; ~20 m y seis pisos incluyendo terraza; 10 módulos prefabricados de entramado ligero; hubo un siniestro cuyas lecciones analiza CIM UC [V, minvu.gob.cl 6-nov-2018 y nota técnica madera.uc.cl, 27-nov-2026].
- Brecha: entre 3 y 6 pisos la madera pierde competitividad por conectores y exigencias de rigidez sísmica; con procesos semiindustrializados su costo neto supera a otras materialidades en 15-22 % según zona [V, CIM UC, madera.uc.cl].
- **Edificio Tamango** (Coyhaique, Tallwood): 12 pisos, híbrido CLT/LVL sobre hormigón; anunciado como el más alto en madera; estado de obra 2026 no confirmado [I].
- La madera representa ~12,5 % de los permisos de construcción (BID, ene-2026) [V T2, no reabierto].

## Cómo lo usa Alertín en obra
- Responder «¿por qué no podemos picar este muro?» con el argumento del sistema de muros y la lección del 27F.
- Alertar cuando un cambio de arquitectura corta un muro en el primer piso o subterráneo (discontinuidad): pedir revisión del calculista.
- Verificar que el estudio de mecánica de suelos de un edificio de 5+ pisos clasifique el suelo por Vs30 en los 30 m superiores (DS 61).
- Distinguir para un gerente la tabla MINVU de costos unitarios (derechos) del costo real de obra y del precio de venta.
- Leer el PRC antes de hablar de pisos: «¿cuántos pisos se pueden?» depende de la comuna, no del calculista.
- Proponer el checklist de riesgos (napa, vecinos, ruido, viento, ascensores) en el arranque de un proyecto en altura.
- Clasificar reclamos de postventa por plazo legal (10/5/3) y por tipo (filtración, fisura, instalación).

## Errores comunes y trampas
- Usar la tabla MINVU de costos unitarios como presupuesto: es para derechos municipales.
- Confundir precio de venta UF/m² (≈ 73-80) con costo de construcción.
- Creer que «el edificio chileno no falló en el 27F»: el desempeño global fue bueno, pero hubo daño frágil en bordes de muros y al menos un colapso; por eso cambiaron DS 60/61.
- Sumar cifras de multifamily de dos consultoras distintas (GPS y Colliers miden distinto).
- Dar la altura máxima de un terreno sin leer el PRC vigente y sus modificaciones (caso Estación Central).
- Tomar el umbral de 64 km/h como límite de operación de una grúa: manda el manual del fabricante.
- Tratar toda fisura como estructural, o ninguna.

## Verificación adversarial
| Conclusión | Qué la contradice o matiza | Resolución |
|---|---|---|
| Muros ~3 % del área de planta por dirección | Densidad varía por proyecto y bajó en edificios más altos con muros más delgados | Se cita como valor típico de Massone 2012, no como regla |
| El 27F mostró buen desempeño general | Wallace 2012 y Jünemann 2015 documentan daño frágil; DS 61 dice daño «por sobre lo aceptable» | Se reportan ambas: desempeño global bueno, daño local no aceptable que motivó cambios |
| Estación Central: 12 pisos | Notas de 2018 hablaban de propuesta de 12 pisos en la Alameda; el PRC se aprobó en 2024-2025 | Se informa el PRC 2024-2025 como vigente según prensa; confirmar en el DO/MINVU antes de usar en un proyecto |
| Costo de mercado 20-45 UF/m² | No hay fuente primaria; la tabla MINVU B-2 equivale a ~10 UF/m² (con UF ≈ $40.000, I) | Se deja como [I] de conversación; no sale del equipo |

## Incertidumbres / no verificado
- Contenido técnico del DS 60 para muros (elementos de borde, espesor mínimo, límite de carga axial): PDF MINVU devolvió HTML el 27-nov-2026.
- DOI de Lagos et al. 2012 (Int. J. High-Rise Buildings 1(3):181-194): no encontrado en Crossref.
- Estado de NCh 433 (2026) y su relación con DS 61.
- Fuente primaria del costo de mercado UF/m² por estándar.
- Estado de obra del Edificio Tamango.
- Número y texto del dictamen de Contraloría sobre Estación Central (leído solo en prensa).

## Fuentes (URL, fecha de consulta)
1. Massone, L. M., Bonelli, P., Lagos, R., Lüders, C., Moehle, J., Wallace, J. W. (2012). Seismic Design and Construction Practices for RC Structural Wall Buildings. *Earthquake Spectra* 28(S1), 245-256. DOI 10.1193/1.4000046. Crossref + OpenAlex, 27-nov-2026. [T1]
2. Wallace, J. W., Massone, L. M., Bonelli, P., Dragovich, J., Lagos, R., Lüders, C., Moehle, J. (2012). Damage and Implications for Seismic Design of RC Structural Wall Buildings. *Earthquake Spectra* 28(S1), 281-299. DOI 10.1193/1.4000047. Crossref + OpenAlex, 27-nov-2026. [T1]
3. Jünemann, R., de la Llera, J. C., Hube, M. A., Cifuentes, L. A., Kausel, E. (2015). A statistical analysis of reinforced concrete wall buildings damaged during the 2010, Chile earthquake. *Engineering Structures* 82, 168-185. DOI 10.1016/j.engstruct.2014.10.014. Crossref; abstract vía https://repositorio.uc.cl/dspace/items/55d93baa-8dcb-4abf-b0ee-febf820d21da, 27-nov-2026. [T1]
4. Lagos, R., Kupfer, M., Lindenberg, J., Bonelli, P., Saragoni, R., Guendelman, T., Massone, L., Boroschek, R., Yañez, F. (2012). Seismic Performance of High-rise Concrete Buildings in Chile. *Int. J. High-Rise Buildings* 1(3), 181-194. https://koreascience.kr/article/JAKO201208160369056.page (sin DOI verificado), 27-nov-2026. [T1]
5. Boroschek, R., Contreras, V., Kwak, D. Y., Stewart, J. (2012). Strong Ground Motion Attributes of the 2010 Mw 8.8 Maule, Chile, Earthquake. *Earthquake Spectra* 28(S1), 19-38. DOI 10.1193/1.4000045. Crossref, 27-nov-2026. [T1]
6. DS 61 (V. y U.) 2011, Reglamento que fija el diseño sísmico de edificios. LeyChile idNorma 1034101 (XML), 27-nov-2026. [T1]
7. DS 60 (V. y U.) 2011, ficha MINVU: https://www.minvu.gob.cl/elementos-tecnicos/decretos/d-s-n-60-v-y-u-2011/, 27-nov-2026. [T1, solo objeto]
8. Res. Ex. 2.016 MINVU (30-dic-2025), valores unitarios de construcción para derechos municipales: https://www.bcn.cl/leychile/navegar?idNorma=1220156, 27-nov-2026. [T1]
9. Ord. MINVU N° 1226 (21-jul-2026), reajuste 3T-2026 (2,65 %): https://www.minvu.gob.cl/wp-content/uploads/2026/07/OficioN-1226–Reajuste-tabla-de-costos-unitarios-por-metro-cuadrado-de-construccion-3er-trim-2026.pdf, 27-nov-2026. [T1]
10. CIM UC, «Los costos que rodean a la construcción con madera en Chile»: https://madera.uc.cl/images/recursos/costos-construccion.pdf, 27-nov-2026. [T2]
11. MINVU (6-nov-2018), inauguración Torre Peñuelas: https://www.minvu.gob.cl/noticia/minvu-inaugura-el-edificio-de-madera-mas-alto-de-america-latina/ ; nota técnica: https://madera.uc.cl/images/proyectos/Documentos_Torre_experimental_Penuelas/nota-tecnica-torre-penuelas.pdf, 27-nov-2026. [T1/T2]
12. Colliers vía g5noticias (12-feb-2026): https://g5noticias.cl/2026/02/12/mercado-de-multifamily-cerro-2025-con-183-edificios-en-operacion/, 27-nov-2026. [T2]
13. DF, GPS Property renta residencial 2024: https://www.df.cl/empresas/construccion/gps-property-ve-brotes-verdes-en-la-industria-inmobiliaria-a-raiz-de, 27-nov-2026. [T2]
14. Estación Central PRC 12 pisos: https://www.cnnchile.com/pais/estacion-central-primer-plan-regulador-permitira-altura-maxima-12-pisos-edificios-nuevos/ ; https://www.theclinic.cl/2025/07/14/el-fin-de-los-guetos-verticales-en-estacion-central-alcalde-munoz-confirma-nuevo-plan-regulador-que-fija-altura-maxima-de-construccion-en-12-pisos/ , 27-nov-2026. [T2]
15. Contraloría y guetos verticales: https://www.df.cl/empresas/infraestructura-inmobiliaria/inmobiliarias-insisten-en-los-guetos-verticales-van-a-la-justicia-y ; https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2018/11/16/amp/e-central-sufre-reves-con-guetos-verticales-contraloria-declara-ilegal-permisos-de-edificacion.shtml ; https://www.ciperchile.cl/?p=186876 , 27-nov-2026. [T2]
16. Precios de venta: https://www.latercera.com/pulso/noticia/precios-de-viviendas-nuevas-en-la-rm-suben-los-de-departamentos-y-bajan-los-de-las-casas-en-tercer-trimestre/ ; https://www.emol.com/noticias/Economia/2026/10/03/1213134/aumento-precios-viviendas-nuevas.html , 27-nov-2026. [T2]
17. Grúa Coquimbo: https://www.emol.com/noticias/Economia/2026/07/17/1205928/grua-coquimbo-responsabilidades.html ; guía preventiva grúas torre: https://polpaico.azurewebsites.net/wp-content/uploads/Guia-Apoyo-Preventivo-Gruas-Torres-OK.pdf , 27-nov-2026. [T2, vendedor]
18. SERNAC reclamos inmobiliarios: https://www.sernac.cl/portal/604/w3-article-88276.html , 27-nov-2026. [T1, vía búsqueda]
19. Tamango: https://www.semanariolocal.cl/?p=3400 ; https://www.archdaily.com/992878/ , 27-nov-2026. [T2/T3]

## Temas nuevos que abrió esta ficha (para el backlog)
- `ds60-ds61-hormigon-sismico-post-27f` (normativa): qué exige el DS 60 para muros (bordes confinados, espesores, carga axial) y el DS 61 (Vs30, espectro), con texto leído.
- `multifamily-renta-residencial` (inmobiliario): modelo build-to-rent en Chile, actores, cifras Colliers/GPS, diferencias de diseño y operación.
- `madera-mediana-altura-chile` (industria-chile): Peñuelas, Tamango, CLT, normativa de madera estructural e incendio.
- `densificacion-integracion-social-ley-21450` (normativa): incentivos normativos, integración social y la lección de Estación Central.
- `napa-freatica-agotamiento-obra` (oficio): agotamiento, subpresión, impermeabilización de subterráneos, efectos en vecinos.
- `relacion-vecinos-danos-obra` (oficio): catastro notarial, monitoreo, seguros, recursos de protección y ruido.
