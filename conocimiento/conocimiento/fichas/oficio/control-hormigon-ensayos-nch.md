# Control del hormigón en obra: recepción del premezclado, probetas, aceptación de resistencia y qué hacer si falla
Área: oficio · Fecha: 2026-11-27 · Confianza: media (marco legal OGUC 1.2.7, 5.2.6, 5.5.1, 5.5.5 y 5.5.6 leído en el corpus LeyChile versión 2026-10-02; manual MINVU-ICH 2025 leído en PDF; estructura del método de NCh 1998 y uso de NCh 1171 y NCh 1565 leídos en fuente académica secundaria; criterios ACI leídos en ACI y NRMCA; los valores numéricos de las tablas de NCh 1998 y el texto de NCh 1934 y NCh 170:2016 no se leyeron y no se reproducen)

Convención: [V] leído en la fuente citada, con fecha · [I] inferido, práctica de obra o fuente no leída hoy. «(vendedor)» = documento de proveedor. Normas NCh del INN: solo número, título, año y explicación propia; **no se copian textos ni tablas**.

**No repite** (leer allá): moldajes, vibrado, curado del elemento, patologías, tiempo frío y caluroso y juntas de hormigonado en detalle → `fichas/oficio/moldajes-y-hormigon.md` §§ 5-8; plan de calidad, PIE, Registro de Laboratorios MINVU y acreditación INN → `fichas/oficio/control-calidad-protocolos.md` §§ 1-5. Esta ficha agrega el **flujo de decisión**: qué se revisa al llegar el camión, qué se registra, cómo se decide si el hormigón cumple y qué se hace cuando no.

## En una frase
El hormigón se acepta con papeles, no con la vista: guía de despacho revisada antes de descargar, muestras tomadas y curadas según NCh 171 y NCh 1017 por un laboratorio inscrito en el MINVU, resultados evaluados con el criterio que fijen las EETT (NCh 1998 o ACI 318 vía DS 60) y, si un resultado falla, una investigación ordenada (revisar el ensayo, esclerómetro como orientación, testigos NCh 1171, calculista) que termina en el informe de calidad y los certificados de ensaye que la DOM pide para la recepción definitiva (OGUC 5.2.6 n.º 7).

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Los certificados de ensaye son requisito de recepción definitiva** [V, OGUC art. 5.2.6 n.º 7, corpus LeyChile idNorma 8201, versión 2026-10-02, leído 27-nov-2026]: junto a la solicitud se acompañan los «certificados de ensaye de los hormigones empleados en la obra, de acuerdo con las normas oficiales, cuando proceda», además del informe del constructor sobre medidas de gestión y control de calidad (n.º 1). Si falta un lote de ensayos, la recepción se traba.
2. **Solo vale el laboratorio inscrito** [V, OGUC 5.5.1]: el control de calidad de materiales es obligatorio y lo hacen los laboratorios inscritos en el Registro Oficial del MINVU (DS 10/2002). El MINVU-ICH 2025 recuerda que esos laboratorios están acreditados bajo NCh-ISO 17025 [V, Manual de Ensayos 2025, p. 14]. Detalle de cómo verificar rol y área en `control-calidad-protocolos.md` §5.
3. **La DOM puede ordenar ensayes y hay sanción** [V, OGUC 5.5.5 y 5.5.6]: el Director de Obras puede disponer ensayes a cargo del fabricante, constructor o propietario; usar materiales que no cumplen la Ordenanza queda sujeto a multa, sin perjuicio de que el juez ordene paralización o demolición.
4. **Todo va al Libro de Obras** [V, OGUC 1.2.7]: libro de hojas originales con dos copias, numeración correlativa, anotaciones firmadas, fechadas e individualizadas; el original se entrega a la DOM con la recepción definitiva. Las no conformidades del hormigón (camión rechazado, resultado bajo, testigos, decisión del calculista) se anotan ahí [I práctica; la obligación de mantener el libro es V].
5. **La resistencia que se acepta es la potencial, la de la probeta curada en condiciones normalizadas** [V, Manual MINVU 2025, prólogo y secciones NCh 1017-NCh 1037; NRMCA 2024: las probetas curadas en obra sirven para descimbre y no para aceptar el hormigón]. Las probetas «de obra» (curadas junto al elemento) son adicionales, no reemplazan a las normalizadas.
6. **Un resultado bajo no es un hormigón malo hasta que se investiga**: el manual MINVU documenta un caso con cilindros congelados en obra que dieron 17,8 MPa a 9 días, mientras los testigos de la misma viga dieron 47,8 MPa; no hubo que reforzar ni demoler [V, Manual MINVU 2025, pp. 60-61].
7. **El esclerómetro no acepta ni rechaza** [V secundaria: Vergara, Oyarzo y Maureira, UCSC 2017, que parafrasean NCh 1565:1979]: el índice esclerométrico sirve para estimar y comparar zonas, solo con calibración contra testigos.

## Detalle técnico

### 1. Recepción del camión: orden de revisión y decisión
Lo que ya está en `moldajes-y-hormigon.md` §5 (guía, 30 min de responsabilidad del proveedor por el cono, ajuste único con agua antes de descargar en ≤ 15 min, temperatura con sensor ≥ 75 mm, muestreo NCh 171) no se repite. Aquí el **árbol de decisión** que Alertín puede aplicar [I salvo marca]:

| Paso | Qué se verifica | Si no cumple |
|---|---|---|
| 1. Antes de que gire para descargar | Guía de despacho: obra, elemento, **grado G**, tamaño máx. del árido, cono pedido, aditivos, m³, **hora de carga**, n.º de camión y sello de descarga intacto [I; sellos como control de transporte: V Polpaico/Pétreos (vendedor)] | Grado o mezcla distinta a la pedida: **no se descarga**; se anota en la guía y en el Libro de Obras y se avisa a la planta |
| 2. Tiempo | Hora de carga vs. hora de llegada; referencia ASTM C94 ~90 min desde el contacto agua-cemento salvo pacto con retardador [I, no leído en NCh 1934] | Pasado el plazo pactado: se consulta a la planta y al profesional antes de aceptar; se deja constancia |
| 3. Cono a la llegada | NCh 1019; tolerancia según lo pactado | Bajo: un ajuste por el proveedor antes de descargar [V MINVU 2025 citando NCh 1934]. Alto: no se puede «quitar» agua; se rechaza o se consulta [I] |
| 4. Temperatura del hormigón fresco | Dentro del rango de las EETT y del plan de tiempo frío o caluroso | Fuera de rango: no descargar sin decisión del profesional [I] |
| 5. Muestreo | El laboratorio toma la muestra de la porción central de la descarga y moldea probetas | Si el laboratorio no llegó: no se hormigona un elemento estructural sin muestras, o se deja constancia y se agenda plan de testigos [I] |
| 6. Durante la descarga | Nadie agrega agua; ni la cuadrilla ni el chofer | Agua agregada después de iniciar la descarga: se registra el camión como no conforme y se informa al calculista [I] |
| 7. Fin | Hora de término, m³ recibidos y elemento exacto donde quedó (eje y nivel) | Sin trazabilidad camión-elemento no se puede acotar después dónde sacar testigos [I] |

**Volumen**: el volumen entregado es el de hormigón **fresco**; NCh 1934 (citada por el proveedor, edición Of. 1992) dice que no se calcula por cubicación del hormigón colocado o endurecido, porque las pérdidas (derrames, moldajes deformados, sobreespesores, restos en la bomba) no son del suministrador [V, Pétreos/Polpaico «Volumen de hormigón en obra» (vendedor), leído 27-nov-2026]. El mismo documento cita un sobreespesor geométrico promedio de ~7 % medido en más de 50 testigos de 14 constructoras (ICH, «Hormigón al Día» n.º 16, 2006) y hasta ~40 % en pilas de socalzado contra terreno [V (vendedor citando ICH)]. Para Alertín: el sobreconsumo se controla en obra registrando dónde va cada camión.

### 2. Probetas: cuántas, cuándo y quién
| Tema | Contenido | Marca |
|---|---|---|
| Cadena de normas | NCh 171 (muestreo) → NCh 1019 (cono) → NCh 1017 (confección y curado en obra) → NCh 1172 (refrentado) → NCh 1037 (compresión) | [V, Manual MINVU 2025, prólogo] |
| Probeta normal | Cilindro 150 × 300 mm; resultado de ensayo = promedio de al menos 2 probetas gemelas a la misma edad | [V MINVU 2025; V Manual Control de Calidad MINVU 2018 vía ficha control-calidad] |
| Curado | Inicial en obra 16-27 °C sin pérdida de humedad, desmolde después de 20 h; en laboratorio sumergidas; del retiro del curado al ensayo < 3 h y ensayo en condición húmeda | [V MINVU 2025, pp. 56-76] |
| Refrentado | Mal refrentado (una sola cara, espesor excesivo) concentra tensiones y baja el resultado; aplica también a testigos | [V MINVU 2025, p. 75-76] |
| Edades | 28 días define f'c; 7 días es alerta temprana, no criterio de aceptación; edades adicionales para descimbre o tensado | [V 28 d MINVU; I el resto] |
| Frecuencia | La fijan las EETT. Referencia ACI 318 (adoptado por DS 60): al menos una muestra por día por clase de hormigón, una por cada ~110 m³ y una por cada ~460 m² de losa o muro | [I, cifras de ACI no leídas en el código hoy] |
| Probetas de obra (curadas junto al elemento) | Para decidir descimbre o tensado; **no** para aceptar el hormigón; se hacen además de las normalizadas | [V NRMCA FAQ 2024] |

### 3. Cómo se decide si el hormigón cumple
**Grado y especificación.** El hormigón se especifica por grado G (f'c a 28 días en cilindro) y, cuando se usa el enfoque chileno, por una **fracción defectuosa** aceptada (la proporción de resultados que se tolera bajo f'c). Ver `moldajes-y-hormigon.md` para G vs. H.

**Dos familias de criterio; cuál rige lo dicen las EETT** [I]:

| Criterio | Cómo funciona (explicación propia) | Fuente |
|---|---|---|
| **NCh 1998:1989** «Hormigón - Evaluación estadística de la resistencia mecánica» | Se agrupan resultados (todo el lote o grupos de muestras consecutivas). Se exigen dos condiciones a la vez: (a) la **media** del grupo debe superar f'c más un margen proporcional a la desviación estándar del grupo, con un factor estadístico que depende de la fracción defectuosa y del número de muestras; (b) **ningún resultado individual** puede quedar bajo f'c menos una constante que depende del grado y de la fracción defectuosa. Los factores vienen en tablas de la norma, que no se reproducen aquí | [V estructura, Vergara-Oyarzo-Maureira UCSC 2017, §5; V año y título; valores no reproducidos] |
| **ACI 318** (DS 60 adopta ACI 318S-08) | Cumple si (1) cada promedio de **3 ensayos consecutivos** ≥ f'c y (2) ningún ensayo individual queda bajo f'c − 3,5 MPa cuando f'c ≤ 35 MPa, o bajo 0,90 f'c cuando f'c > 35 MPa | [V ACI FAQ (ACI 318-19 §26.12.3.1); V NRMCA FAQ 2024; I que el texto de ACI 318S-08 §5.6.3.3 sea igual y cómo lo adecúa el DS 60, porque sus adecuaciones están como imágenes en LeyChile] |

**Qué significa cada incumplimiento** [V NRMCA 2024 sobre ACI 318]: si falla la condición del promedio móvil, se corrige la mezcla hacia adelante (subir resistencia), no se investiga la estructura por eso solo; si falla un resultado individual bajo el límite, se abre **investigación de baja resistencia**. Un resultado bajo f'c pero dentro del límite individual no gatilla investigación, aunque conviene avisar a la planta.

**Los resultados deben llegar a la planta**: ACI 318 y ASTM C94 piden distribuir los resultados al productor para que corrija a tiempo [V NRMCA 2024].

### 4. Qué hacer cuando una probeta falla (secuencia)
| Paso | Acción | Fuente |
|---|---|---|
| 1 | **Revisar el ensayo antes que la estructura**: ¿muestreo de la porción central?, ¿probetas al sol, a la helada o movidas antes de 20 h?, ¿refrentado?, ¿tiempo del curado al ensayo?, ¿rol y área del laboratorio vigentes? | [V MINVU 2025; V NRMCA 2024] |
| 2 | Avisar al calculista y al ITO; anotar en el Libro de Obras; ubicar con la trazabilidad camión-elemento qué elementos representa ese resultado | [V Manual CC MINVU 2018 3.2.9 vía ficha control-calidad: «pedir procedimiento al ingeniero proyectista»; I resto] |
| 3 | El calculista evalúa si con la resistencia obtenida el elemento sigue cumpliendo | [V NRMCA 2024] |
| 4 | **Esclerometría** (NCh 1565:1979, índice esclerométrico) o ensayos no destructivos para comparar la zona dudosa con una zona buena y decidir dónde extraer; nunca como prueba de aceptación | [V secundaria UCSC 2017; V NRMCA 2024] |
| 5 | **Testigos** según NCh 1171:2001 «Testigos de hormigón endurecido - Extracción y ensayo»: diámetro y esbeltez se corrigen para referirlos al cilindro normal 150 × 300; el laboratorio inscrito informa la resistencia corregida. Referencia ACI: 3 testigos por cada ensayo bajo el límite; cumple si el promedio de los 3 ≥ 0,85 f'c y ninguno < 0,75 f'c; se ensayan entre 5 y 7 días después de extraídos y sellados | [V NCh 1171 uso de corrección por esbeltez, UCSC 2017; V criterio 85/75 y número de testigos, NRMCA 2024; I aplicación en Chile según EETT] |
| 6 | Si los testigos no alcanzan: prueba de carga o refuerzo, según el calculista; en el peor caso, demolición del elemento | [V NRMCA 2024 (prueba de carga); I resto] |
| 7 | Cerrar la no conformidad con informe del calculista, informes de laboratorio y anotación en el Libro de Obras; todo entra al informe del constructor de OGUC 5.2.6 n.º 1 | [V OGUC 5.2.6; I flujo] |

**Ojo con los testigos** [I; tema analizado en Holmgren 2002, RIC UC 17(3), que distingue resistencia real (testigo) y potencial (probeta) y trata la madurez y la esbeltez]: el testigo mide el hormigón tal como quedó (con su curado real, microfisuras de la extracción y la dirección de extracción), por eso el umbral es menor que f'c. Extraer debilita el elemento: la ubicación la aprueba el calculista, evitando armaduras (con detector) y zonas críticas; los agujeros se rellenan con mortero de reparación.

### 5. Hormigonado en frío y en calor y juntas (resumen; detalle en `moldajes-y-hormigon.md` §§ 5-6)
- Tiempo frío según NCh 170:2016 se decide mirando los 3 días previos; el hormigón se coloca a > 5 °C [V secundaria Melón 2023, ya en la otra ficha]. **Para el control**: las probetas también sufren la helada; protegerlas con caja térmica y registro de mínima-máxima (caso MINVU 2025) [V].
- Tiempo caluroso: control de temperatura del hormigón fresco al llegar y curado inmediato; las probetas no se dejan al sol [I; V riesgo de curado inicial no normalizado, MINVU 2025].
- Juntas de hormigonado: ubicación la define el calculista; junta fría no planificada (por demora entre camiones) se registra como no conformidad, con hora de los camiones en la guía como evidencia [I].

### 6. Registro mínimo por hormigonado (lo que Alertín pide o arma)
Fecha, elemento (eje/nivel), grado G pedido, proveedor, n.º de guía por camión, hora de carga, llegada, inicio y fin de descarga, cono y temperatura medidos, ajuste de agua (sí/no, quién, cuánto), m³, laboratorio (rol MINVU), n.º de muestra y probetas, clima (mín./máx.), anotación en Libro de Obras (folio), resultados a 7 y 28 días, evaluación según criterio de las EETT, no conformidades abiertas y cerradas [I propuesta, basada en OGUC 1.2.7, 5.2.6 y manual MINVU].

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «Llegó un camión con G25 y pedimos G30, ¿lo descargo?» → No; se anota en la guía y en el Libro de Obras y se llama a la planta.
- «Las probetas a 28 días dieron 23,2 MPa en un G25» → con criterio ACI: 25 − 3,5 = 21,5, el resultado individual está sobre el límite; revisar el promedio de 3 consecutivos. Con NCh 1998: depende de la fracción defectuosa y del grupo; pedir al laboratorio la evaluación estadística.
- «¿Puedo usar el esclerómetro para aceptar la losa?» → No; sirve para orientar dónde extraer testigos.
- «¿Qué le falta al legajo para la recepción definitiva?» → certificados de ensaye de todos los hormigones (OGUC 5.2.6 n.º 7) e informe de control de calidad (n.º 1).
- Alertas: hormigonado de un elemento estructural sin muestra registrada; resultado individual bajo el límite del criterio de las EETT (abrir no conformidad y avisar al calculista el mismo día); laboratorio cuyo rol no aparece en la nómina MINVU vigente; probetas sin curado inicial protegido con pronóstico bajo 0 °C o sobre 30 °C; guía sin hora de carga; cubicación vs. m³ recibidos con diferencia mayor a la histórica de la obra.

## Errores comunes y trampas
- **Aceptar con la probeta de obra** o con la de 7 días: la aceptación es con probetas normalizadas a 28 días (o la edad especificada).
- **Mandar a extraer testigos antes de revisar el ensayo**: el caso MINVU mostró que el problema eran las probetas, no la viga.
- **Usar el esclerómetro como prueba**: NCh 1565 lo limita a estimación.
- **Confundir los dos criterios**: el «f'c − 3,5 MPa» es ACI; NCh 1998 trabaja con fracción defectuosa y constantes tabuladas. Leer las EETT.
- **Reclamar volumen por cubicación**: NCh 1934 mide el volumen en fresco; el sobreconsumo por moldajes y derrames es de la obra.
- **Laboratorio inscrito en otra área** o con inscripción vencida: el certificado no sirve para la DOM.
- **No anotar en el Libro de Obras** el rechazo de un camión o la decisión del calculista: en un reclamo posterior no hay evidencia.
- **Copiar tablas de NCh 1998 o NCh 170 en documentos de la obra**: son normas con derechos del INN; se cita número y se usa la copia comprada.

## Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| «El agua agregada está prohibida» (encargo) | MINVU 2025 citando NCh 1934: un ajuste antes de iniciar la descarga | Prohibida después de iniciar la descarga o por terceros; el ajuste único del proveedor es normativo |
| Criterio de aceptación = ACI 318 | DS 60 adopta ACI 318S-08 con adecuaciones (art. 3.º, imágenes no leídas); práctica chilena y manual MINVU 2018 usan NCh 1998 | Rige lo que digan las EETT; Alertín pregunta cuál antes de evaluar |
| Testigos: 85 % promedio / 75 % individual | Es el criterio ACI (NRMCA); NCh 1171 se lee en secundaria solo para la corrección por esbeltez | Se presenta como referencia ACI; en Chile lo valida el calculista |
| Probeta baja = hormigón malo | Caso MINVU 2025 (17,8 vs 47,8 MPa) | Primero se revisa el ensayo |
| Tiempo máximo del camión 90 min | No leído en NCh 1934; es ASTM C94 | Queda [I] |

## Incertidumbres / no verificado
- Texto y valores de NCh 1998:1989 (factores t y k), NCh 1171:2001 (factores de esbeltez), NCh 1934 (tiempo máximo), NCh 170:2016 (curado, tiempo frío): normas pagadas del INN; vigencia de las ediciones citadas no verificada en el catálogo INN hoy.
- Adecuaciones del DS 60 al capítulo 5 de ACI 318S-08 (en LeyChile como imágenes).
- Frecuencia mínima de muestreo de ACI 318-08 (110 m³ / 460 m²): no leída en el código.

## Fuentes (URL, fecha de consulta)
1. OGUC (DS 47/1992), arts. 1.2.7, 1.2.8, 5.2.6, 5.5.1, 5.5.5, 5.5.6; corpus `conocimiento/corpus-legal/articulos/oguc-ds-47.jsonl`, versión 2026-10-02; LeyChile https://www.bcn.cl/leychile/navegar?idNorma=8201&idParte=100008997 (5.2.6) (27-nov-2026)
2. MINVU-ICH, «Manual de Buenas Prácticas de Ensayos de Hormigón», ene-2025: https://www.minvu.gob.cl/wp-content/uploads/2025/03/MANUAL-ENSAYOS-DE-HORMIGON-2025.pdf (27-nov-2026; pp. 13-14, 56-76)
3. Vergara L., Oyarzo C., Maureira N. (2017). «Caracterización de las propiedades mecánicas del hormigón de un edificio habitacional», Simposio de Habilitación Profesional, UCSC: https://tesis.ucsc.cl/bitstreams/fbe0d61e-7bd8-4536-8032-a36eead5c2b2/download (27-nov-2026; usado para estructura de NCh 1998, NCh 1171 y alcance de NCh 1565; tablas no reproducidas)
4. ACI, Frequently Asked Questions, «acceptance criteria» (ACI 318-19 §26.12.3.1): https://www.concrete.org/frequentlyaskedquestions.aspx?faqid=13 (27-nov-2026)
5. NRMCA, «FAQ Concrete Materials» (K. Obla, dic-2024): https://nrmca.org/wp-content/uploads/FAQ_Concrete_Materials2024.pdf (27-nov-2026)
6. Pétreos/Polpaico, «Volumen de hormigón en obra» (vendedor): https://polpaico2023.azurewebsites.net/wp-content/uploads/2023/05/VOL-OBRA-HORMIGON.pdf (27-nov-2026)
7. Holmgren A. (2002). «Análisis sobre la norma chilena para testigos de hormigón NCh 1171.Of 2001», Revista Ingeniería de Construcción 17(3), 171-178: https://revistaschilenas.uchile.cl/handle/2250/82696 (27-nov-2026; solo resumen)
8. DS 60 (V. y U.) 2011, LeyChile idNorma 1034100 (normas de referencia NCh 1934 y otras): https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=1034100 (27-nov-2026)

## Temas nuevos que abrió esta ficha (para el backlog)
- `investigacion-baja-resistencia-hormigon` — protocolo completo: testigos (NCh 1171), ultrasonido, prueba de carga, refuerzo; casos chilenos y quién paga.
- `sobreconsumo-hormigon-cubicacion` — control de volumen fresco vs. cubicación, pérdidas típicas por elemento, reclamos a la planta.
- `trazabilidad-camion-elemento-digital` — registro de guías, horas y elemento en BIM/IFC para acotar testigos y alimentar el informe de 5.2.6.
- `catalogo-inn-vigencia-normas-hormigon` — verificar en el catálogo INN qué ediciones de NCh 170, 171, 1017, 1019, 1037, 1171, 1565, 1934, 1998 están vigentes.
