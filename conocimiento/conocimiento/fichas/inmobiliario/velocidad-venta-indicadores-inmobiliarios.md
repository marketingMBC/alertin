# Indicadores del negocio inmobiliario: velocidad de venta, meses para agotar, desistimientos, margen y TIR
Área: inmobiliario · Fecha: 2026-11-27 · Confianza: media-alta (fórmulas CChC recalculadas sobre sus propias tablas; indicadores de empresa leídos en EEFF y Memoria de Empresas Socovesa [T1, emisor fiscalizado por la CMF]; preventa exigida por bancos y TIR de referencia: sin fuente pública, [I])

Convención: **[V]** leído en la fuente (PDF CChC, EEFF o Memoria CMF) · **[I]** inferido, cálculo propio o regla de oficio. Las cifras de mercado de Santiago y regiones (ventas, oferta, UF/m², tasas, subsidios) viven en `mercado-inmobiliario-santiago.md`; aquí solo se repiten las que sirven de ejemplo de cálculo. El ciclo del proyecto está en `desarrollo-inmobiliario-ciclo.md` y el crédito de construcción en `financiamiento-proyectos.md`.

## En una frase
El negocio inmobiliario se gobierna con media docena de razones (velocidad de venta, meses para agotar o su inverso la absorción, desistimiento, stock por estado de obra, margen bruto y TIR) que se calculan de forma distinta según quién las publique; la obra las mueve directamente, porque la venta se reconoce y se cobra recién con la **escritura**, que exige **recepción definitiva**: cada mes de atraso de recepción es un mes de ingreso, caja y alzamiento de deuda corrido hacia adelante.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Velocidad de venta** = unidades (o UF) vendidas por mes. La CChC la expresa al revés, como **meses para agotar oferta (MAO) = oferta disponible al cierre / venta mensual promedio del trimestre**. Recalculado con el INI 2T 2026: 99.613 / (10.833 / 3) = **27,6 meses**, igual a la cifra publicada [V, cálculo sobre tabla INI 2T 2026 p. 5]. La CChC usa **ventas brutas** (promesas firmadas, sin restar desistimientos) [V, presentación CChC 3T 2026 separa «ventas brutas» y «ventas netas»].
2. **Equilibrio CChC: 14 a 19 meses** [V, INI 2T 2026 p. 5]. Bajo 14 el mercado está corto de oferta; sobre 19, sobreofertado. Santiago 3T 2026 = 27 meses; país 2T 2026 = 27,6 (detalle en ficha de mercado).
3. **Absorción** (tasa de absorción) = ventas del mes / oferta disponible, en %. Es el inverso de los MAO: 3,9 % mensual ≈ 26 meses. Socovesa reporta absorción móvil de 6 meses en unidades de **5,2 % propia vs 3,9 % del mercado** a dic-2025 [V, Memoria Socovesa 2025, cap. 6.3].
4. **Desistimiento** = promesas que se caen / promesas brutas del período (en unidades o en UF). Socovesa 9M 2026: **8,2 %** consolidado (casas 20,3 %, deptos 4,9 %) vs **24,7 %** en 9M 2025 [V, EEFF Socovesa 30-sep-2026, análisis razonado]. Mercado RM (Toctoc, citado por Socovesa): deptos **18,8 %** y casas **10,8 %** en sep-2026; máximos de la crisis **34,3 %** y **42,0 %** [I, T2 Toctoc vía EEFF Socovesa].
5. **Venta neta = bruta − desistimientos.** Con desistimientos cayendo, la venta neta puede subir aunque la bruta caiga: Toctoc RM ene-sep 2026 netas **+1,7 %** y brutas **−3,0 %** [I, Toctoc vía EEFF Socovesa].
6. **Stock por estado de obra**: «en blanco» (sin iniciar obra), «en verde» (en construcción), «terminado» (con recepción). Santiago 3T 2026 MAO por estado: **terminado 20 · verde 28 · blanco 58** [V, CChC 3T 2026]. El stock terminado es el más caro de cargar: ya tiene todo el crédito girado y paga intereses, contribuciones y mantención sin escriturar.
7. **Preventa exigida por el banco**: existe como condición del crédito de construcción (Socovesa lanza en blanco «de manera de alcanzar la preventa requerida por la banca para entregar el financiamiento de la obra» [V, Memoria Socovesa 2025, proyecto de oficinas y deptos]), pero **ningún banco publica el %** [I]. Rangos que circulan (15-30 % de unidades o del valor de venta) son de oficio y no se citan como dato.
8. **Margen bruto** = (ingresos − costo de venta) / ingresos, reconocido a la **escritura** (no a la promesa). Socovesa: **25,2 %** año 2025; **22,2 %** ene-sep 2026 (25,8 % ene-sep 2025) [V, Memoria 2025 y EEFF 30-sep-2026]. No hay promedio sectorial publicado por la CChC [I].
9. **TIR del proyecto** = tasa que hace cero el VAN de los flujos del proyecto (terreno, obra, ventas, escrituras). Ningún emisor público la publica por proyecto; no hay benchmark chileno citable [I].

## Detalle técnico

### 1. Definiciones y fórmulas (la «hoja de cálculo» de Alertín)
| Indicador | Fórmula | Unidad | Quién lo publica y cómo | Marca |
|---|---|---|---|---|
| Velocidad de venta | Ventas del período / n.º de meses | unid/mes o UF/mes | CChC (brutas), Toctoc (netas), NielsenIQ; empresas en UF netas | [V] definición CChC bruta/neta |
| Meses para agotar oferta (MAO) | Oferta disponible al cierre / velocidad mensual | meses | CChC: trimestral, venta bruta mensual promedio del trimestre | [V] recalculado INI 2T 2026 |
| MAO de empresa | Oferta promedio (UF) / (promesas netas anuales / 12) | meses | Socovesa 2025: oferta prom. MUF 11.843, promesas netas MUF 5.208 → **27,3**, informa **28** | [V] Memoria 2025; cálculo [I] |
| Absorción | Ventas del mes / oferta disponible | % mensual | Socovesa, móvil 6 meses en unidades | [V] |
| Tasa de desistimiento | Promesas desistidas / promesas brutas | % | Socovesa: M$ 15.396.530 / M$ 188.449.848 = **8,2 %** (9M 2026) | [V] recalculado |
| Venta neta | Promesas brutas − desistidas | unid o UF | Toctoc, empresas | [V] |
| Saldo vendido por facturar (*backlog*) | Promesas vigentes aún no escrituradas | UF | Socovesa sep-2026: **MUF 6.966** (5.627 viviendas + 1.339 terrenos), de los cuales MUF 1.963 escriturables en 2026 | [V] |
| % stock terminado con promesa | UF de terminadas promesadas / UF de terminadas | % | Socovesa sep-2026: **51,5 %** | [V] |
| Rotación de inventario | Costo de venta últimos 12 m / (inventario corriente − terrenos) | veces | Socovesa: 0,85x (sep-2026) vs 0,90x (sep-2025) | [V] |
| Permanencia de inventario | Días del período / rotación | días | Socovesa: **428 días** (sep-2026) vs 408 | [V] |
| Precio UF/m² | Precio de promesa (o lista) sin estacionamiento ni bodega / superficie útil OGUC (interior + 50 % terraza; logia 100 %) | UF/m² | CChC | [V] INI 2T 2026 Anexo C |
| Margen bruto | (Ingresos − costo de venta) / ingresos | % | EEFF de inmobiliarias abiertas | [V] |
| Margen EBITDA | EBITDA / ingresos | % | Socovesa 9M 2026: 5,3 % (14,7 % 9M 2025) | [V] |
| Tasa de capitalización de intereses | Intereses activados al costo de obra / gasto financiero total | % | Socovesa: 32,2 % 9M 2026 vs 16,4 % (más obras en ejecución) | [V] |
| TIR del proyecto | VAN(flujos, TIR) = 0, mensual y anualizada | % anual | No publicada | [I] |
| Múltiplo de capital | Flujos devueltos al capital / capital aportado | veces | No publicado | [I] |

### 2. Cómo se reconoce el ingreso y por qué la obra manda
- **Ingreso a la escritura**: «Los ingresos de explotación se reconocen cuando se suscribe la escritura de compraventa de la propiedad vendida» [V, EEFF Socovesa nota 2.17, IFRS 15]. La promesa no es ingreso: es *backlog*.
- **Contabilidad del stock**: obras en ejecución al costo; las viviendas **recepcionadas municipalmente** pasan a «viviendas terminadas» (al costo, con prueba de valor neto realizable) [V, EEFF Socovesa nota 2 y análisis razonado]. Las obras cuya recepción está a más de 12 meses del cierre van a inventario **no corriente** [V, misma nota].
- **El riesgo lo nombra el emisor**: «cualquier retraso en la recepción municipal de proyectos o en la formalización de las escrituras puede impedir el reconocimiento de ingresos y utilidades dentro del ejercicio presupuestado. Esta situación también afecta la recuperación de los flujos de caja (...), incrementando temporalmente el nivel de endeudamiento y el costo financiero» [V, EEFF Socovesa, factores de riesgo internos, «Estacionalidad de las escrituraciones»]. Mitigación declarada: programar obras para repartir escrituras en el año y seguir los trámites de permisos y recepciones [V].
- **Ciclo**: hasta **30 meses** edificios y **14 meses** casas, sin contar terreno ni planificación [V, EEFF Socovesa, «Riesgo de Ciclo de Negocio»]. «La variable crítica de seguimiento es la velocidad de venta frente al stock disponible: una absorción más lenta que la proyectada extiende los plazos de comercialización, inmoviliza capital de trabajo y presiona los costos financieros» [V, ídem].

### 3. Cadena avance de obra → recepción → escrituración → caja (modelo de Alertín) [I, salvo citas]
| Eslabón | Indicador que lo mide | Qué lo atrasa en obra | Efecto en caja |
|---|---|---|---|
| Venta en blanco | Preventa (unid, UF) vs exigida | Permiso, anteproyecto | Sin preventa no hay primer giro del crédito (ficha financiamiento) |
| Obra gruesa / terminaciones | % de avance certificado por ITO del banco | Rendimientos, lluvias, subcontratos | Giros del crédito contra estado de pago |
| Recepción definitiva (LGUC 144) | Fecha real vs programada | Certificados SEC, SAG, ascensores, urbanización, aportes (ver `recepcion-final-checklist-certificados.md`) | Sin recepción no hay escritura ni ingreso |
| Escrituración | Escrituras/mes, % del backlog | Tasación, aprobación hipotecaria del comprador, subsidio no adjudicado | Ingreso contable + pago del hipotecario del comprador |
| Inscripción CBR y alzamiento | Unidades alzadas | Plazos del CBR | El banco del proyecto cobra unidad por unidad; recién ahí baja la deuda |
| Postventa | Reclamos por unidad | Calidad de terminaciones | Retenciones, desistimientos de entregas |

**Ejemplo de cálculo (ilustrativo, supuestos propios, no dato de mercado)** [I]: edificio de 200 deptos de 3.900 UF (precio medio depto nacional 2T 2026 = 3.907 UF [V, INI 2T 2026]); 140 promesados al terminar la obra. Si la recepción se atrasa **3 meses**:
- Ingreso corrido: 140 × 3.900 = **546.000 UF** se reconocen un trimestre después (si cruza el 31-dic, cae fuera del ejercicio, el riesgo que describe Socovesa).
- Costo financiero extra ≈ saldo del crédito × tasa mensual × 3. Con saldo de 400.000 UF y una tasa supuesta de 5 % anual en UF (~0,41 % mensual): ≈ **4.900 UF**, más contribuciones, seguros, guardias y mantención del stock terminado.
- Riesgo de desistimiento: con 8-19 % de tasa de mercado, cada mes de espera es una oportunidad para que el comprador pierda la aprobación de su crédito; si 10 % de 140 desiste, son 14 unidades de vuelta al stock terminado, el que más tarda en venderse fuera del oriente.
- Ventana normativa: la exención de IVA de la Ley 21.850 solo cubre viviendas con recepción anterior al 17-oct-2026 (ver ficha de mercado): un atraso de recepción en 2026 costó, además, el acceso a ese incentivo.

### 4. Últimas cifras de referencia (para comparar un proyecto)
| Indicador | Valor | Ámbito y período | Fuente |
|---|---|---|---|
| MAO total | 27 (deptos 28, casas 20) | Santiago R.M., 3T 2026 | [V] CChC 10-nov-2026 |
| MAO por estado | terminado 20 · verde 28 · blanco 58 | Santiago R.M., 3T 2026 | [V] CChC |
| MAO por precio | < 4.000 UF: 25 · 4.000-6.000: 34 · > 6.000: 32 | Santiago R.M., 3T 2026 | [V] CChC |
| MAO nacional | 27,6 (deptos 29,6 · casas 17,9) | 6 ciudades, 2T 2026 | [V] INI 2T 2026 |
| MAO zona Sur | 20 | Biobío a Magallanes, 1T 2026 | [V] INI 1T 2026 |
| MAO NielsenIQ | 19; 22 % de la oferta de entrega inmediata | Gran Santiago, 3T 2026 | [I] T2 consultora (G5 Noticias 18-nov-2026) |
| Stock terminado | ~43.000 viviendas, 41 % de la oferta | País (INI), 1T 2026 | [V] CChC |
| Demanda por estado (deptos) | terminado 49 % · construcción 33 % · blanco 19 % | País, 2T 2026 | [V] INI 2T 2026 |
| Desistimiento mercado | deptos 18,8 %, casas 10,8 % (sep-2026); peaks 34,3 % / 42,0 % | R.M. | [I] Toctoc (consultora) vía EEFF Socovesa |
| Desistimiento empresa | 8,2 % (9M 2026) vs 24,7 % (9M 2025) | Empresas Socovesa | [V] |
| Absorción mensual | 3,9 % mercado vs 5,2 % Socovesa | móvil 6 meses, dic-2025 | [V] Memoria Socovesa 2025 |
| Margen bruto | 25,2 % (2025); 22,2 % (9M 2026) | Empresas Socovesa | [V] |
| Permanencia inventario | 428 días | Empresas Socovesa, sep-2026 | [V] |
| Precio | depto 72,9 UF/m² · casa 50,3 UF/m² | País, 2T 2026 | [V] INI 2T 2026 |

## Cómo lo usa Alertín en obra
- **«¿Cuántos meses nos quedan para vender lo que queda?»** Unidades disponibles / promesas netas mensuales de los últimos 3 o 6 meses; compara con el MAO CChC del segmento y estado (p. ej. 20 si está terminado en Santiago).
- **«¿Cuánto cuesta un mes de atraso de recepción?»** Aplica el modelo §3 con datos del proyecto: ingreso diferido = promesas vigentes × precio; costo financiero = saldo de crédito × tasa del pagaré; más desistimiento esperado.
- **Alerta temprana**: si el programa de obra corre la recepción a otro trimestre (y en especial a otro año contable), Alertín avisa a gerencia inmobiliaria que mueve escrituraciones y caja, no solo la fecha de entrega.
- **Alerta de desistimiento**: si la tasa de la obra supera la de mercado del segmento (deptos ~19 % sep-2026), pedir revisión de calidad de la cartera de promesas (pre-aprobación hipotecaria, pie pagado).
- **Traducir avance a lenguaje de banco**: % de avance certificado → giro; % de preventa → condición; recepción → alzamientos.
- **Explicar diferencias** entre lo que dice la CChC (venta bruta, Santiago R.M.), Toctoc (neta) y la empresa (UF neta, oferta promedio).

## Errores comunes y trampas
1. **Bruta vs neta**: la CChC calcula MAO con ventas brutas; Toctoc y las empresas, con netas. El mismo proyecto da MAO distintos.
2. **Unidades vs UF**: Socovesa calcula MAO en UF (oferta y promesas en MUF); la CChC en unidades. Un proyecto de precio alto puede vender pocas unidades y mucha UF.
3. **Absorción ≠ MAO**: son inversos; 4 % mensual ≈ 25 meses. No sumarlos ni compararlos directo.
4. **Tasa de desistimiento con base distinta**: sobre promesas brutas del período (Socovesa) o sobre ventas del mes (Toctoc). Decir cuál.
5. **Promesa ≠ venta contable**: el ingreso, el margen y la caja llegan con la escritura; un 100 % «vendido» puede estar 0 % escriturado.
6. **Margen bruto de empresa ≠ margen de proyecto**: el consolidado mezcla marcas, terrenos y productos («recomposición del mix», Socovesa). Para un proyecto, el margen se mide sobre su presupuesto de ventas y costo total (terreno + obra + honorarios + permisos + financiamiento).
7. **Intereses capitalizados**: con más obra en ejecución sube la tasa de capitalización (16,4 % → 32,2 %), el gasto financiero en resultados baja y el costo de la obra sube: no es ahorro.
8. **TIR sin fechas reales**: usar TIR anual sobre flujos mensuales sin convertir, o con escrituras en la fecha de término de obra en vez de recepción + escrituración. Usar TIR.NO.PER (XIRR) con fechas.
9. **Preventa «obligatoria del 30 %»**: no hay norma; es política de cada banco y proyecto. No citar un % como regla.
10. **Fechas de informes**: la API CChC republica informes viejos; citar trimestre del dato, no fecha de subida.

## Fuentes (consultadas 2026-11-27)
1. CChC, Informe Nacional Inmobiliario abril-junio 2026 (pp. 4-5, 8, 16 Anexo C) — https://contenido-api.cchc.cl/api/portal/files/centro-de-informacion/informe-ventas-inmobiliarias/29d7c75b-7829-4714-a7dd-d240105d81bc/informe-nacional-inmobiliario-ini-2do-trimestre-2026.pdf [T1]
2. CChC, Mercado Inmobiliario Santiago R.M. 3er Trimestre 2026 (10-nov-2026) — https://contenido-api.cchc.cl/api/portal/files/centro-de-informacion/informe-ventas-inmobiliarias/eadf4738-591c-4077-8515-bed6c4470f6f/ventas-inmobiliarias-gs-3ro-2026.pdf [T1]
3. Empresas Socovesa S.A., Estados financieros consolidados intermedios y análisis razonado al 30-sep-2026 (notas 2.16-2.17, factores de riesgo, cifras de gestión) — https://www.empresassocovesa.cl/cms/content/files/uploads/2026/11/file_6b0981f1945c66.39756072.pdf [T1, emisor CMF]
4. Empresas Socovesa S.A., Memoria Anual 2025 (cap. 6.3 equilibrios inmobiliarios) — https://www.empresassocovesa.cl/documentos/2026/memoria_anual_2025.pdf [T1, emisor CMF]
5. Toctoc InfoInmobiliario sep-2026: citado dentro de la fuente 3 [T2, consultora; no leído en origen]
6. NielsenIQ 3T 2026 vía G5 Noticias, 18-nov-2026 (ver ficha `mercado-inmobiliario-santiago.md`, fuente 9) [T2, consultora]

### Verificación adversarial
| Conclusión | Fuente que contradice | Resolución |
|---|---|---|
| MAO CChC = oferta / venta mensual bruta del trimestre | La CChC no publica la fórmula | Recalculada sobre sus tablas: 99.613/(10.833/3) = 27,6 = publicado; 2T 2025: 109.705/(10.958/3) = 30,0 = publicado [V] |
| Desistimiento mercado ~19 % deptos | Socovesa 4,9 % deptos | Universos distintos (mercado R.M. mensual vs cartera propia acumulada); ambas se informan |
| Santiago 27 meses (CChC) | NielsenIQ 19 meses; Socovesa «plazos de absorción sobre 20 meses» | Muestra y base distintas; para Alertín manda la CChC atribuida |
| Margen sectorial ~20-35 % (ficha ciclo) | Socovesa 22,2-25,2 % | Un solo emisor no hace promedio sectorial: queda [I] |
| Banco exige preventa | Sin % publicado | Existencia [V] (Memoria Socovesa); umbral [I] |

### Incertidumbres / no verificado
- Umbral de preventa por banco y segmento: sin fuente primaria.
- TIR y margen de proyecto de referencia en Chile: sin fuente pública; no hay benchmark CChC.
- Desistimientos Toctoc leídos de segunda mano (EEFF Socovesa); no se abrió el informe Toctoc original.
- Márgenes de otras inmobiliarias abiertas (Paz, Ingevec, Moller, Manquehue): no leídos (sitios sin PDF accesible por curl).
- Plazo típico recepción → escritura → inscripción CBR: no medido en fuente primaria.

## Temas nuevos que abrió esta ficha (para el backlog)
- `evaluacion-financiera-proyecto-inmobiliario` — Flujo de caja mensual de un proyecto: terreno, obra, crédito, preventa, escrituras; VAN, TIR (XIRR), múltiplo de capital, sensibilidades a velocidad y precio.
- `escrituracion-inscripcion-cbr-plazos` — Proceso y plazos desde recepción definitiva a escritura, firma del banco del comprador, inscripción en el CBR y alzamiento de hipoteca.
- `eeff-inmobiliarias-chile-comparables` — Márgenes, desistimientos, rotación y backlog de Socovesa, Paz, Ingevec, Moller y Manquehue desde sus análisis razonados en CMF.
- `toctoc-nielseniq-metodologias` — Metodología de Toctoc InfoInmobiliario y NielsenIQ (muestra, ventas netas, desistimientos, precios sin subsidio).
