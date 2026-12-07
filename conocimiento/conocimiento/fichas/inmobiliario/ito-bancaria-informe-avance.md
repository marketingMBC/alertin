# ITO bancaria e informe de avance para el giro del crédito de construcción: qué revisa, cada cuánto, cómo se arma el informe, quién la hace y qué le puede dar Alertín
Área: inmobiliario · Fecha: 2026-11-28 · Confianza: media (mecánica «giro por avance» alta: Ley General de Bancos art. 93 y EEFF Socovesa; formato y alcance del informe alta como estándar internacional, RICS 2015, pero **[I] como práctica chilena**: no hay manual público de un banco chileno; frecuencia y proveedores en Chile baja-media)

Autor: investigación asistida por IA para Alertín. Convención: [V] leído en la fuente indicada (consulta 28-nov-2026 salvo otra fecha) · [I] inferido, práctica de mercado, fuente secundaria o diseño propio. Preparado con IA; no es asesoría financiera ni legal.

**No repite** (ver esas fichas): la pila de capital, condiciones previas al primer giro, tasas, FOGAES, 138 bis y la tabla «qué revisa cada mes» de la ITO bancaria (`fichas/inmobiliario/financiamiento-proyectos.md` §2 y §8); carátula del EP, retenciones, anticipos y factura a 30 días (`fichas/oficio/estados-de-pago-ito.md`); roles, registro y sanciones de la ITO del mandante (`fichas/normativa/oguc-1-2-profesionales-ito-revisor-independiente.md`); FTO del SERVIU, regímenes A-D y honorarios (`fichas/industria-chile/ds49-fondo-solidario-obra.md` §2); curva S, EVM e `IfcWorkSchedule` (`fichas/oficio/curva-s-programacion-financiera.md`). Acá se profundiza en **el informe**: su ciclo mensual, su estructura, cómo se calcula el monto girable y cómo empalma con el registro de avance por elemento de Alertín.

## En una frase
La ITO bancaria (en inglés *lender's independent monitoring surveyor*, IMS) es el inspector que trabaja **para el banco y no para la obra**: una vez al mes recorre la obra, revisa el estado de pago y el gasto contra el presupuesto y el flujo aprobados, estima cuánto falta para terminar (*cost to complete*) y emite un **certificado de giro** más un **informe de avance**; el banco gira sobre ese certificado, no sobre el EP de la constructora, y por eso todo avance que no se pueda verificar es plata que no llega.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El giro por avance tiene base legal en Chile, pero el procedimiento es contractual.** La Ley General de Bancos dispone que el producto de los préstamos en letras de crédito para edificaciones «se entregará por cuotas sucesivas, a medida del avance de las obras» [V, DFL 3/1997 art. 93, LeyChile idNorma 83135, versión 17-dic-2025]. El crédito de construcción corriente (pagarés) sigue la misma lógica por contrato: se gira «contra los estados de pago» [V, Socovesa EEFF 30-sep-2026 nota 3.2, vía ficha de financiamiento]. **No hay norma ni manual público** que fije frecuencia, formato o requisitos de la inspección bancaria: todo eso está en la **carta de aprobación y el contrato de crédito** de cada banco [I].
2. **Una visita al mes, amarrada al EP.** El estándar profesional de referencia (RICS, Reino Unido) describe la fase de construcción como **mensual**: el IMS recibe el informe de la constructora y la solicitud de giro, visita la obra (idealmente el mismo día en que se valoriza el EP), acuerda avance y monto, revisa el gasto del mes contra el presupuesto, evalúa el costo para terminar, emite el **certificado de giro** y el **informe mensual** [V, RICS *Lender's independent monitoring surveyor* 1.ª ed., 2015, etapa 4 y §3.4.2-3.4.3]. En Chile la periodicidad mensual calza con el EP mensual privado [I, ficha EP]; no se encontró fuente chilena que la fije.
3. **El banco mira tres cosas a la vez: avance, gasto y suficiencia.** «El giro del financiamiento de un proyecto inmobiliario no es simplemente el avance de la obra» [T3, Rivera 2002]: antes de cada giro se verifica el avance «mediante un tasador autorizado» y se comprueba que el **saldo no girado cubra el costo por ejecutar**, descontando anticipos [T3, Rivera 2002, Anexo 2]. RICS pide lo mismo: que el saldo de la línea alcance para terminar, que se cumplan los LTV/LTC pactados y que el aporte de capital esté enterado [V, RICS §3.4.2].
4. **La ITO bancaria no valoriza el EP de la constructora.** RICS lo dice explícito: si el IMS valoriza la obra para pagarle al contratista, asume deber de cuidado con el deudor y pierde independencia; su rol es dar al banco la seguridad de haber hecho «chequeos razonables» de la valorización que hizo el mandante o su ITO [V, RICS §3.4.2]. Por eso existen **dos avances** que deben cuadrar: el que visó la ITO del mandante y el que el banco acepta financiar.
5. **Material en cancha, con pinzas.** «Si es posible, el giro debe referirse solo al valor de obra terminada»; si se aceptan materiales en obra o fuera de ella, hay que revisar reserva de dominio, órdenes de compra y facturas, sobre todo ante insolvencia [V, RICS §3.4.2]. En Chile el criterio de acopio está en la carta de crédito [I].
6. **Quién la hace en Chile**: tasadoras con área de seguimiento de obras (Tinsa Chile ofrece «seguimiento de obras en construcción»: «catastro de los avances de cada partida» con «monitoreo de los costos de ejecución» [V, tinsa.cl, (vendedor)]), oficinas de ITO y gerenciamiento, e ingenieros independientes contratados por el banco [I]. No se encontró un listado público de qué empresa atiende a qué banco.
7. **Regla para Alertín:** el registro de avance por elemento IFC (borrador del jefe de terreno) **alimenta** el informe del banco con cantidades, fotos y trazabilidad, pero **no reemplaza** la visita, la independencia, el juicio de costo para terminar ni la firma del inspector. Alertín arma el paquete; la ITO bancaria certifica; el banco gira.

## Detalle técnico

### 1. El ciclo mensual del giro
| Paso | Quién | Qué pasa | Marca |
|---|---|---|---|
| 0. Línea base | IMS antes del primer giro | Due diligence técnica: presupuesto, programa, flujo mes a mes (la «tasación del proyecto» o *development appraisal*), contratos, permisos, seguros; informe inicial con registro de riesgos; se acuerda formato de informe y certificado | [V RICS etapas 2-3]; Chile: «todo proyecto inmobiliario, antes de su aprobación, debe ser analizado por un tasador autorizado del Banco» [T3 Rivera] |
| 1. Corte del EP | Constructora + ITO del mandante | Avance por partida, EP visado (ficha EP) | [I] privado; [V] SERVIU/MOP en ficha EP |
| 2. Información previa | Inmobiliaria (deudor) → IMS | Informe de la constructora, EP, facturas, solicitud de giro, programa actualizado | [V RICS etapa 4] |
| 3. Visita | IMS con la inmobiliaria | Reunión de obra, recorrido, fotos (si se puede, **desde los mismos puntos cada mes**), inspección de elementos clave, comentario de calidad y seguridad sin asumir responsabilidad de diseño ni de cumplimiento | [V RICS §3.4.3] |
| 4. Cálculo | IMS | Gasto neto y acumulado vs presupuesto, variaciones, costo para terminar, flujo real vs proyectado, condiciones del contrato de crédito (LTV, LTC, aportes, IVA) | [V RICS §3.4.2, §3.4.4] |
| 5. Certificado + informe | IMS → banco | Certificado de giro con el monto recomendado; informe mensual con riesgos; revisión de pares con **chequeo aritmético completo** del monto | [V RICS §3.4.2-3.4.3] |
| 6. Giro | Banco | Desembolso contra pagaré (renovable) | [V Socovesa nota 3.2]; mecánica bancaria [I] |
| 7. Pago a la obra | Inmobiliaria → constructora | Paga el EP; el IMS puede pedir prueba de que se pagó a subcontratos con lo girado el mes anterior y de que las retenciones están apartadas | [V RICS §3.4.2] |

### 2. Cómo se calcula el monto girable [I salvo marca]
- **Tope por avance**: % de avance aceptado por la ITO bancaria × monto del crédito − giros anteriores (ficha de financiamiento §2.2).
- **Prueba de suficiencia**: costo por ejecutar (presupuesto vigente − costo incurrido + variaciones aprobadas y probables + reajustes) ≤ saldo del crédito por girar + aporte pendiente; si no cuadra, el banco pide aporte antes del giro [T3 Rivera; V RICS «confirmation that the balance of the facility is sufficient to complete the works»].
- **Tope por flujo**: en proyectos grandes el giro puede quedar limitado al monto del flujo acordado para ese mes, aunque la obra vaya adelantada [V, RICS §3.4.4].
- **Descuentos típicos**: anticipos no amortizados [T3 Rivera], acopios no aceptados, partidas con no conformidad abierta, obras extraordinarias sin aprobación del banco [I].
- **Ojo con la carga temprana** (*front-loading*): precios inflados en partidas tempranas para financiarse con los primeros EP. RICS pide revisarla en la línea base [V, §3.4.4]; la ficha EP la llama «presupuesto desbalanceado».
- **Punto de no retorno**: Rivera describe un monto de financiamiento, según el avance, en que al banco le da lo mismo terminar o cortar; pasado ese punto queda «obligado» a terminar la obra en peores condiciones [T3, Rivera 2002, «PNRI»]. Por eso el banco se pone más exigente en la primera mitad de la obra [I].

### 3. Estructura típica del informe mensual
Referencia: RICS §3.4.1-3.4.4 [V], con adaptación a obra chilena [I].
| Sección | Contenido | Dato chileno que la alimenta [I] |
|---|---|---|
| Portada e introducción | Proyecto, destinatario (solo el banco), limitaciones de responsabilidad y uso por terceros solo con permiso | — |
| Resumen del proyecto | Descripción, partes, plazos e hitos, modalidad de contrato (suma alzada, serie de precios), presupuesto por capítulos, límites LTV/LTC | Permiso DOM, contrato de construcción, itemizado |
| **Resumen ejecutivo con semáforo** (RAG: rojo-ámbar-verde) | Los temas y riesgos clave del mes, breve | — |
| Finanzas | Estado del presupuesto global y de construcción, variaciones y su financiamiento, costo para terminar, seguros | EP, obras extraordinarias, reajuste UF, póliza Todo Riesgo |
| Flujo | Tabla mes a mes de pagos de contrato y giros reales vs flujo proyectado, **gráfico acumulado** (la curva S financiera); se puede ajustar el proyectado, pero **siempre se muestra el original** | Programación financiera |
| Programa | Avance vs programa, riesgos de plazo, probabilidad de cumplir hitos | Programa vigente, Libro de Obras |
| Diseño y permisos | Estado del diseño, permisos y aprobaciones | Modificaciones de permiso DOM, RPCE, revisor independiente |
| Construcción | Entrega técnica, conformidades de quienes tienen el deber de inspeccionar (ITO del mandante, DOM), seguridad | Protocolos, ensayos, anotaciones de la ITO, CPHS/prevención |
| Contrato | Reclamos, disputas, estado de la cuenta final | Libro de Obras, cartas |
| Anexos | Certificado de giro y planilla de giros acumulados, presupuesto marcado con el gasto real, programa maestro marcado, fotos y documentos | — |

Para comparar: el **informe ejecutivo mensual de la ITO del mandante** (formato chileno descrito en una memoria de título USM 2023, T3) trae antecedentes del proyecto, estado de la obra vs período anterior y proyección, resumen de EP y flujo de caja, aumentos y disminuciones de obra, gráficos y curvas de avance, uso de mano de obra y materiales, estado de las RDI, síntesis de reuniones, opinión de la ITO sobre plazo, calidad y prevención, y anexo fotográfico; al final, un informe técnico de cierre [T3, Zamora 2023, USM]. Es más técnico y de calidad; el bancario es más financiero y de riesgo [I].

### 4. Las tres inspecciones que se confunden
| | ITO del mandante | ITO bancaria (IMS) | FTO del SERVIU |
|---|---|---|---|
| Para quién trabaja | Propietario o inmobiliaria | Banco acreedor | SERVIU (Estado), en obras con subsidio DS 49 / DS 10 / DS 27 (y su equivalente en DS 19) |
| Base | LGUC art. 143, OGUC 1.2.8; inscrita en registro MINVU solo en edificios de uso público (Ley 20.703) [V, ficha OGUC 1.2] | Contrato de crédito; giro por avance (LGB art. 93 para letras de crédito) [V]; resto contractual [I] | DS 49 art. 69, Res. Ex. 490/2023 [V/I, ficha DS 49] |
| Presencia | Residente o varias visitas por semana (una memoria USM estima 3 por semana, 12 al mes, ≈ 65 UF/mes en 2023 [T3]) | Típicamente **mensual**, ligada al giro [V RICS; I Chile] | Regímenes de referencia A-D: residente o ≥ 5 visitas/semana hasta ≥ 1 cada 15 días [V texto Res. 1.875, vigencia I, ficha DS 49] |
| Qué firma | Visa el EP; anota en el Libro de Obras; supervisa el plan de calidad | Certificado de giro e informe al banco; **no** valoriza para la constructora | Certifica partidas terminadas para el giro del SERVIU; anota en el Libro |
| Responde ante | Subsidiaria con el constructor; sanciones SEREMI si inscrita [V] | El banco, por contrato (deber de cuidado solo con el banco) [V RICS; I Chile] | SERVIU, por contrato y boleta 5 % [V, ficha DS 49] |
| Toca la calidad | Sí, es su núcleo | Solo como riesgo: comenta, no certifica cumplimiento [V RICS] | Sí, aplica el MITO y su programa de ensayos |
| Independencia | Del constructor (LGUC 143) | Del deudor y de la constructora; no debería ser también el que valoriza o calcula costos del proyecto [V RICS §2.1.5] | La constructora nunca fiscaliza su propia obra [V, ficha DS 49] |

### 5. Quiénes la hacen [I salvo marca]
- **Tasadoras con línea de proyectos**: el banco ya las usa para tasar el terreno y el proyecto; Tinsa Chile declara haber evaluado «más de 1.000 proyectos inmobiliarios en Chile» y ofrece seguimiento de obras por partida [V, tinsa.cl, (vendedor)]. Rivera 2002 habla de «tasador autorizado» del banco [T3].
- **Oficinas de ITO y gerenciamiento de proyectos**: la guía CChC-CDT de inspección técnica lista como colaboradoras a varias oficinas de ITO (Bau, Poch, CTO, DRS, Valenzuela) [I, solo por el resumen del buscador: cdt.cl prohíbe a ClaudeBot en su robots.txt y no se abrió]; no indica si atienden a bancos.
- **Afuera es un oficio con nombre propio**: en España las tasadoras venden *project monitoring* a financieras porque los bancos no tienen equipos internos [V, tinsa.es (vendedor)]; en el Reino Unido existe la guía RICS del IMS (1.ª ed. 2015; según iSurv reeditada en sep-2025, no verificado) y en Canadá la nota RICS GN 116 de *project monitoring* [V existencia].
- **Ojo con los avisos de empleo**: «ITO para proyecto bancario» en chiletrabajos suele ser la obra de una **sucursal** de un banco, no la ITO bancaria de un crédito [I, lectura de los títulos de avisos 28-nov-2026].

## Cómo lo usa Alertín en obra
**Alertín prepara; el jefe de terreno aprueba el borrador; la ITO del mandante visa; la ITO bancaria certifica; el banco gira.** Alertín nunca envía nada al banco ni firma.

**Qué le puede dar el registro de avance por elemento IFC al informe del banco** [I, diseño]:
| Insumo del informe | De dónde sale en Alertín | Por qué le sirve al IMS |
|---|---|---|
| % físico por partida | Elementos IFC marcados ejecutados (borrador aprobado por el jefe de terreno) × cantidad Qto, agrupados por partida del itemizado | Avance medido, no declarado; tope en la cantidad contratada |
| Valor ganado y curva S | Σ precio unitario × cantidad ejecutada; `IfcWorkSchedule` BASELINE vs ACTUAL, `IfcTaskTime.Completion` (ficha curva S) | Alimenta la sección de programa y flujo; deja ver el original vs el real |
| Evidencia por elemento | Foto con fecha y GPS, protocolo cerrado, folio del Libro de Obras (semáforo de la ficha EP) | El IMS puede revisar en escritorio antes de la visita y elegir qué inspeccionar |
| Fotos comparables | Mismos puntos de captura cada mes (ficha `captura-360-protocolo-obra`) | RICS pide fotos desde las mismas perspectivas |
| Diferencias abiertas | % cobrado en el EP vs % del modelo vs % que aceptó el banco el mes anterior | Evita que la diferencia aparezca recién en la visita |
| Trazabilidad | Quién marcó, cuándo, quién aprobó, versión del modelo | Auditoría del giro si después hay disputa o insolvencia |

**Qué no reemplaza** [I, salvo marca]:
- **La visita ni la independencia.** El borrador lo aprueba el jefe de terreno, que es parte interesada en que el giro salga; el IMS existe justamente para dar una mirada independiente al banco [V RICS §2.1.5]. Un dato de Alertín es evidencia que se revisa, no certificación.
- **El juicio de costo para terminar.** El modelo dice cuánto se hizo, no cuánto va a costar lo que falta (variaciones, reclamos, reajustes, subcontratos por adjudicar).
- **La calidad oculta.** Un elemento marcado ejecutado puede estar mal hecho; el IFC no ve armaduras tapadas ni ensayos pendientes. Sin protocolo y ensayo, el semáforo queda amarillo.
- **Lo que no está en el modelo**: instalación de faenas, gastos generales, acopios, permisos, seguros, F30-1, pagos a subcontratos y aportes de capital. Son la mitad del informe bancario.
- **El acopio**: el modelo no prueba propiedad ni factura de material en cancha.
- **La firma**: el certificado de giro lo firma el inspector que el banco contrató.

**Preguntas que podrá responder**: ¿por qué el banco giró menos que el EP? · ¿qué partidas van a quedar fuera del próximo giro por falta de evidencia? · ¿me alcanza el saldo del crédito para terminar con las variaciones de este mes? · ¿la curva S real se está separando del flujo aprobado por el banco? · ¿qué fotos y protocolos le mando al IMS antes de la visita?

**Alertas que podrá dar**:
- Partida con % del EP mayor que el % medido en el modelo (sobrecobro probable).
- Partida que el banco rechazó el mes anterior y vuelve a cobrarse sin evidencia nueva.
- Avance financiero acumulado más de N puntos sobre el físico en las primeras partidas (posible carga temprana).
- Elementos marcados ejecutados sin foto en el punto de captura del mes o sin protocolo.
- Visita de la ITO bancaria en menos de 5 días hábiles y diferencias abiertas sin explicar.
- Fotos del paquete con personas identificables: recortar o difuminar antes de mandarlas a un tercero (ver `videovigilancia-laboral-dt-ley21719`).

## Errores comunes y trampas
- **Creer que hay un formato oficial chileno de informe de ITO bancaria.** No se encontró ninguno público: cada banco o inspector usa el suyo [I]. Lo que existe como estándar escrito es extranjero (RICS).
- **Pedirle a la ITO bancaria que «apruebe el EP».** No es su rol y si lo hace pierde independencia [V RICS].
- **Usar el informe del banco como prueba de calidad.** El IMS no asume responsabilidad de cumplimiento técnico [V RICS §3.4.3]; la responsabilidad sigue en constructor, ITO del mandante y profesionales (LGUC 18, 143).
- **Confundir FTO del SERVIU con ITO bancaria** en obras DS 19: el proyecto puede tener las dos si además hay crédito de construcción [I].
- **Citar LGB art. 93 como regla de todo crédito de construcción**: el artículo habla de préstamos en **letras de crédito**; para el crédito por pagarés la regla es contractual [V texto; I alcance].
- **Mostrar solo el flujo reprogramado**: el banco quiere ver el original al lado [V RICS].
- **Leer «ITO bancaria» en un aviso de empleo como evidencia del oficio**: casi siempre es la obra de una sucursal.

## Verificación adversarial
| Conclusión | Qué la podría contradecir | Resolución |
|---|---|---|
| La ITO bancaria visita una vez al mes | Ninguna fuente chilena lo fija; un banco puede pedir quincenal o por hito | Se sostiene como estándar RICS [V] y como práctica probable en Chile por el EP mensual [I]; confirmar en la carta de crédito |
| El banco gira sobre el certificado de su inspector, no sobre el EP | Socovesa dice «contra los estados de pago» | No se contradicen: el EP es la base y el inspector valida cuánto de él se financia (Rivera: verificar avance antes de cada giro) [V+T3] |
| Las tasadoras hacen la inspección bancaria en Chile | Tinsa es vendedor; puede ser un servicio marginal | Queda «una de las vías» [V existencia, (vendedor)]; no se afirma participación de mercado |
| Formato del informe (§3) | Es del Reino Unido, con contratos y normas distintas | Se usa como estructura de referencia [V]; la columna chilena es [I] |
| La guía RICS de 2015 es la vigente | iSurv dice que se reeditó en sep-2025 | No se leyó la reedición: tratar 2015 como referencia de contenido, no de vigencia [I] |

## Afirmaciones de la base que esta ficha precisa
- `financiamiento-proyectos.md` §8: «sin norma pública» sigue siendo cierto para el procedimiento, pero **sí hay base legal del giro por avance** para préstamos en letras de crédito: LGB art. 93 [V].
- Misma ficha, §8 «Cómo certifica»: se agrega que el inspector bancario **no debe valorizar el EP** para la constructora y que emite **dos documentos** (certificado de giro e informe mensual) [V RICS].

## Incertidumbres / no verificado
- Manual o carta de crédito real de un banco chileno con requisitos de inspección: no hay fuente pública (3 búsquedas; páginas de Banco de Chile bloqueadas por Incapsula).
- Honorarios de una ITO bancaria en Chile: sin dato.
- Guía CChC-CDT de ITO: no abierta (robots de cdt.cl prohíbe ClaudeBot).
- Reedición RICS 2025: no leída.
- Si la CMF exige algo sobre la valoración de garantías en construcción para provisiones: no revisado.

## Fuentes (URL, fecha de consulta)
1. DFL 3/1997, Ley General de Bancos, art. 93, LeyChile idNorma 83135, versión 17-dic-2025 — https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=83135 (28-nov-2026) [T1]
2. RICS, *Lender's independent monitoring surveyor*, guidance note, 1.ª ed. (vigente desde 27-mar-2015), etapas 1-6, §2.1.5, §3.4.1-3.4.4 — https://www.rics.org/content/dam/ricsglobal/documents/standards/lenders_independent_monitoring_surveyor_1st_edition_rics.pdf (28-nov-2026) [T1 internacional, Reino Unido]
3. RICS, *Project monitoring for real estate lending in Canada*, GN 116 (solo existencia) — https://www.rics.org/content/dam/ricsglobal/documents/standards/project-monitoring-real-estate-lending-canada-guidance-note-116.pdf (28-nov-2026) [T1 internacional]
4. Rivera Valladares, J. R. (27-may-2002), «Principios para el financiamiento bancario de proyectos inmobiliarios. Chile», Gestiopolis, Anexos 1-2 y PNRI — https://www.gestiopolis.com/principios-para-financiamiento-bancario-proyectos-inmobiliarios-chile/ (28-nov-2026) [T3, antiguo]
5. Tinsa Chile, «Tasaciones para desarrollos inmobiliarios» (seguimiento de obras en construcción) — https://www.tinsa.cl/tasaciones-para-desarrollos-inmobiliarios/ vía wp-json (28-nov-2026) [T2, vendedor]
6. Tinsa España, *Project Monitoring for companies* — https://www.tinsa.es/corporativo/en/companies/project-monitoring/ (28-nov-2026) [T2, vendedor]
7. Zamora Bernal, A. B. (2023), *Estudio de prefactibilidad técnica-económica para la creación de una empresa especializada en la inspección técnica de obra de proyectos DS19*, memoria de título, USM Viña del Mar — https://repositorio.usm.cl/bitstreams/cba88e3b-6a82-4672-97ba-b419f92d1e93/download (28-nov-2026) [T3]
8. Empresas Socovesa, EEFF intermedios al 30-sep-2026, nota 3.2 (vía `financiamiento-proyectos.md`, leído 27-nov-2026) [T1 para la empresa]
9. Resultados de búsqueda (solo títulos y resúmenes, no leídos): guía CDT-CChC de inspección técnica (https://cdt.cl/download/76543), avisos de ITO en chiletrabajos.cl (28-nov-2026) [I]
10. Fichas internas: `financiamiento-proyectos.md`, `estados-de-pago-ito.md`, `oguc-1-2-profesionales-ito-revisor-independiente.md`, `ds49-fondo-solidario-obra.md`, `curva-s-programacion-financiera.md`, `captura-360-protocolo-obra.md` (28-nov-2026)

## Temas nuevos que abrió esta ficha (para el backlog)
- `carta-credito-construccion-condiciones-giro` — condiciones precedentes y covenants de una carta de aprobación de crédito de construcción chilena (preventa, aportes, acopios, LTV/LTC); requiere un documento real anonimizado.
- `cost-to-complete-suficiencia-credito` — método de cálculo del costo para terminar y la prueba de suficiencia del saldo del crédito, con ejemplo numérico en UF.
- `paquete-evidencia-giro` — especificación del paquete mensual que Alertín entrega al IMS (campos IFC, fotos, semáforo, formato exportable) y cómo se aprueba.
