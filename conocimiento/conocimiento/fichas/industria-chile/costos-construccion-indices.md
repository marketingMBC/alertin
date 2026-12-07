# Índices de costos de construcción en Chile: UF, UTM, IPC, IPMIC, IR/ICL, IPP, polinómico MOP y cómo se reajusta un estado de pago
Área: industria-chile · Fecha: 2026-11-27 · Confianza: alta en UF, UTM, IPC, IR/ICL, polinómico MOP (fuentes primarias leídas); media en el estado del ICE de la CChC y en la publicación vigente del IPMIC por el INE

## En una frase
En Chile un contrato de obra se protege de la inflación de tres maneras: **expresándolo en UF** (lo más común en privado y en SERVIU), **reajustándolo por IPC** (el default del MOP si las bases callan) o con un **polinomio de índices** (mano de obra, materiales, diésel, dólar, IPC) que en el MOP calcula y publica la Dirección de Planeamiento cada mes; la UF sigue al IPC con un mes de rezago, pero los costos reales de obra (sueldos +8,2 % y cemento +13 % a 12 meses) pueden correr bastante más rápido que la UF.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **UF del día (Banco Central).** Del día 10 de cada mes al 9 del siguiente, la UF sube cada día a la tasa geométrica del IPC del mes anterior; el BCCh publica la tabla en el Diario Oficial a más tardar el día 9 [V, BCCh, metodología UF, CNF cap. II.B.3, leído 27-nov-2026]. **UF 27-nov-2026 = $41.419,22**; 30-nov = $41.439,89; 9-dic = $41.501,94 [V, SII uf2026.htm, leído 27-nov-2026].
2. **UTM (SII).** Valor mensual: **noviembre 2026 = $72.440; diciembre 2026 = $72.802** [V, SII utm2026.htm]. La UTM de un mes = UTM del mes anterior × (1 + IPC de dos meses antes) (dic/nov = 1,0050 = IPC oct 0,5 %) [I, cálculo sobre la tabla SII]. En obra sirve para multas MOP (0,5-8 UTM por desobedecer al inspector fiscal, ficha `estados-de-pago-ito`), umbrales del polinómico (150.000 / 250.000 UTM) y el impuesto específico del diésel.
3. **IPC (INE, base 2023 = 100).** Octubre 2026: índice **114,13**, **+0,5 % mensual, +4,5 % acumulado y a 12 meses**; publicado el 6-nov-2026 [V, INE boletín IPC n.º 336]. El de noviembre sale los primeros días de diciembre (agenda INE) [I].
4. **Mano de obra (INE).** El **ICMO dejó de publicarse en 2024** y lo reemplazó el **ICL** (Índice de Costos Laborales), junto al **IR** (Índice de Remuneraciones), base 2023 = 100 [V, MOP Dirplan, Instructivo de cálculo, ago-2025, ítem 2]. Septiembre 2026, sector **Construcción: IR 127,36 (+8,2 % a 12 meses); ICL 129,20 (+8,5 %)**; nacional IR +7,7 %, ICL +8,4 % [V, INE boletín IR-ICL n.º 336, 5-nov-2026].
5. **Materiales.** El **IPMIC** (Índice de Precios de Materiales e Insumos de Construcción) es un índice del **INE** que usa el polinómico MOP de edificación pública [V, Res. DGOP 23/2022, tomada de razón 14-jul-2022]; la CChC lo analiza y difunde. Junio 2026: **IPMIC +4,7 % anual vs UF +3,9 %**; hormigón premezclado +7,3 %, cemento-cal-yeso +13,1 %, productos de hierro y acero −3,4 %, metálicos estructurales −9,3 %, mezclas asfálticas +12,4 % [V, CChC «Evolución reciente de los precios al productor de insumos y materiales», jul-2026]. Cifra más nueva jul-ago 2026: +5 % vs UF 4 % (ver ficha `cchc-informe-mach`).
6. **ICE de la CChC (Índice de Costo de Edificación): histórico.** Era el índice clásico de costo de una vivienda tipo en Santiago (base 1978 = 100); un agregador lo marca **discontinuado, con datos hasta jul-2023** [I, Alphacast, T3, sin confirmación CChC], y el Centro de Información de cchc.cl (27-nov-2026) no lo lista entre sus reportes vigentes [V negativo]. Un contrato viejo que lo cite necesita una cláusula de índice sustituto.
7. **IMACON no es un índice de costos**: mide actividad (sep-2026 −4,1 % anual, ficha `cchc-informe-mach`). No sirve para reajustar nada.
8. **Polinómico MOP «nuevo».** Desde la Res. DGOP 80/2021 (modificada por 23/2022, 34/2022 y 36/2023) el MOP reajusta por **índices por tipo de obra** (vial y portuaria, hidráulica, aeroportuaria, edificación pública), base **dic-2020 = 100**, publicados mensualmente por Dirplan [V]. El «polinómico antiguo» dejó de calcularse en **julio de 2025** [V, Instructivo Dirplan ago-2025]. **Octubre 2026: Edificación Pública 163,18; Vial General 169,26; Hidráulica 209,80** [V, Dirplan, archivo índices n.º 29, nov-2026].

## Detalle técnico (cifras, artículos, procedimientos)

### 1. Tabla de índices y dónde sacarlos
| Índice | Quién lo publica | Periodicidad / rezago | Último dato leído | Uso en contratos |
|---|---|---|---|---|
| UF | BCCh (tabla en D.O.; SII la replica) | Diaria; sigue el IPC del mes anterior | 27-nov-2026: $41.419,22 [V, SII] | Contratos privados y SERVIU en UF (DS 236 arts. 116-117) |
| UTM | SII | Mensual; IPC de dos meses antes | nov $72.440 · dic $72.802 [V, SII] | Multas, umbrales, impuestos |
| IPC base 2023 = 100 | INE | Mensual, ~día 8 del mes siguiente | oct-2026: 114,13; +0,5 % m/m; +4,5 % a/a [V, INE] | Default MOP (DS 75 art. 108), componente del polinomio |
| IR / ICL base 2023 = 100 | INE | Mensual, ~2 meses de rezago | sep-2026 construcción IR 127,36 (+8,2 %), ICL 129,20 (+8,5 %) [V, INE] | Componente mano de obra (MOP: IR del mes i-2) |
| ICMO | INE | **Descontinuado 2024** | — | Reemplazar por ICL [V, Dirplan] |
| IPMIC | INE (lo analiza la CChC) | Mensual | jun-2026 +4,7 % a/a [V, CChC jul-2026]; jul-ago +5 % [V, MACh 70] | Edificación pública MOP: 53 % del polinomio |
| IPP manufactura (cemento, mezclas bituminosas, industrias básicas de hierro y acero) | INE | Mensual (MOP usa mes i-1) | IPP Industrias oct-2026: +2,8 % m/m, +24,0 % a/a, empujado por cobre; IPP manufactura +9,6 % a/a [V, INE boletín IPP 24-nov-2026] | Componentes cemento, asfalto y acero del polinomio vial, portuario, aeroportuario, hidráulico |
| Dólar observado | BCCh | Diario (MOP: último día hábil del mes i) | no leído | Componente US$ |
| Diésel Concón (ENAP) | ENAP vía Dirplan | Mensual | sep-2025 $631.041/m³ sin impuesto [V, Dirplan] | Componente diésel (+1,5 UTM/m³ de impuesto específico) |
| Índices polinómicos MOP (dic-2020 = 100) | MOP Dirplan | Mensual | oct-2026: Edif. Pública 163,18; Vial General 169,26 [V] | Contratos MOP licitados con esa cláusula |
| ICE CChC | CChC | **Discontinuado (I)** | jul-2023 (I) | Contratos antiguos |
| IMACON | CChC | Mensual | sep-2026 −4,1 % | **No** es de costos |

### 2. Cómo se mueve la UF (fórmula práctica)
- UF(día d) = UF(día 9 del mes) × (1 + IPC_mes_anterior)^(n/N), con n = días desde el 9 y N = días del período 10-9 [V, BCCh CNF II.B.3: «tasa promedio geométrica»].
- Comprobación con SII: 9-oct → 9-nov 2026 = ×1,00400 = IPC de septiembre 0,4 %; 10-nov → 9-dic = ×1,00483 ≈ IPC de octubre 0,5 % [V, cálculo sobre la tabla SII].
- Consecuencia: la UF **ya conoce** su valor hasta el 9 del mes siguiente. Al 27-nov-2026 se sabe la UF hasta el 9-dic-2026 ($41.501,94).
- Entre privados que no son bancos, cooperativas ni colocadores masivos, se puede **pactar libremente cualquier forma de reajuste** (Ley 18.010 arts. 3 y 31, según el BCCh) [V, BCCh metodología UF].

### 3. Polinómico MOP (Res. DGOP 80/2021 y modificaciones)
**Ámbito** [V, Res. DGOP 80/2021 y 23/2022]:
- Vial: conservación global y contratos ≥ 18 meses con presupuesto oficial ≥ 150.000 UTM.
- Riego / hidráulica: embalses y canales > 12 meses.
- Aeroportuaria: ≥ 18 meses y ≥ 150.000 UTM, o zonas aisladas.
- Portuaria: originalmente > 18 meses y > 250.000 UTM; la Res. 23/2022 lo amplió a > 6 meses.
- **Edificación pública** (agregada por Res. 23/2022): todo contrato de edificación pública ≥ 6 meses (construcción, conservación, reparación, reposición, mejoramiento, ampliación, restauración, normalización, habilitación, patrimonial, Dirección de Arquitectura y convenios mandato).
- Rige solo para contratos licitados **después** de tramitada la resolución (resuelvo 13); los índices quedan fijados en el Anexo Complementario e **inamovibles** durante el contrato (resuelvo 2).

**Fórmula** (resuelvo 11): índice = Σ (insumo_mes / insumo_base) × factor de incidencia; base dic-2020 = 100 [V].

**Factores de incidencia (extracto)** [V]:
| Insumo | Vial/portuaria General | Intensivo en cemento | Intensivo en acero | Hidráulica | **Edificación pública** |
|---|---|---|---|---|---|
| Mano de obra (IR, mes i-2) | 27 % | 27 % | 22 % | 27,42 % | **45 % (IR)** |
| Asfalto (IPP mezclas bituminosas, i-1) | 11 % | 5 % | 4 % | — | — |
| Cemento (IPP cemento, i-1) | 8 % | 18 % | 8 % | 4,58 % | — |
| Acero (IPP industrias básicas de hierro y acero, i-1; Res. 36/2023) | 7 % | 7 % | 20 % | 2,29 % | — |
| Materiales y maquinaria (IPMIC, mes i) | — | — | — | — | **53 %** |
| IPC (mes i) | 26 % | 22 % | 25 % | 19,99 % | — |
| US$ observado (último día hábil del mes i) | 15 % | 15 % | 15 % | 25,14 % | — |
| Diésel Concón | 6 % | 6 % | 6 % | 20,58 % | **2 %** |

Subtipos viales: intensivo en mano de obra (MO ≥ 30 %), asfalto (≥ 23 %), cemento (≥ 17 %), acero (≥ 19 %) del costo del presupuesto oficial [V].

**Índices publicados (dic-2020 = 100)** [V, Dirplan, archivo n.º 29]:
| Mes | Vial General | Vial int. acero | Hidráulica | Edif. Pública | IPC (2023 = 100) |
|---|---|---|---|---|---|
| oct-2025 | 144,47 | 140,36 | 151,30 | 148,61 | 109,19 |
| feb-2026 | 142,33 | 138,32 | 147,45 | 148,39 | 109,70 |
| mar-2026 | 154,59 | 150,79 | 184,94 | 151,62 | 110,75 |
| oct-2026 | 169,26 | 164,80 | 209,80 | 163,18 | 114,13 |
| **Var. oct-25 → oct-26** | **+17,2 %** | +17,4 % | **+38,7 %** | **+9,8 %** | **+4,5 %** [I, cálculo] |

Lectura: desde marzo 2026 el diésel y el dólar dispararon los índices con mucha maquinaria (hidráulica +38,7 %); edificación pública subió el doble que el IPC [I, inferencia sobre la serie].

**Obras extraordinarias**: el precio de la partida nueva se **deflacta** con FD = índice base (mes anterior a la apertura) / índice actual (mes anterior a la resolución de modificación), para que todo el contrato reajuste con la misma base [V, Res. DGOP 80/2021 resuelvo 5].

**Sustitución de índices**: si un índice deja de emitirse o cambia de base, el MOP puede fijar un sustituto (resuelvo 10) [V]; así pasó con «Manufacturas de hierro o acero no aleado» → «Industrias básicas de hierro y acero» (Res. 36/2023, tomada de razón 7-dic-2023) [V].

**Instructivo Dirplan (ago-2025)** para recalcular a mano: valores con 2 decimales; el archivo informa con **un mes de desfase**; IR = TRUNCAR(ICL_{i-2}/ICL_{i-3}; 15) × IR_{i-1}; diésel con impuesto = Concón × 1,05327007171179 + 1,5 UTM; IPC empalmado base 2023 desde feb-2024 [V].

### 4. Los tres regímenes de reajuste (resumen; el detalle legal está en `estados-de-pago-ito`)
| Régimen | Cómo funciona | Base legal / fuente |
|---|---|---|
| MOP por defecto | IPC del mes anterior al EP vs IPC del mes anterior a la apertura; obra fuera de plazo no se reajusta más allá del mes de vencimiento | DS 75 arts. 108 y 161 [V vía ficha `estados-de-pago-ito`] |
| MOP con polinómico | Índice del tipo/subtipo del Anexo Complementario | Res. DGOP 80/2021 y mod. [V] |
| SERVIU | Contrato en UF; reajustes en EP «R» separados; UF de la fecha de pago | DS 236 arts. 114-118 [V vía ficha `estados-de-pago-ito`] |
| Privado | UF (lo más común en edificación), polinomio pactado, o suma alzada en pesos sin reajuste | Libertad contractual; Ley 18.010 para crédito [I/V] |

### 5. Ejemplos numéricos (ilustrativos, no de una obra real) [I]
- **EP en UF a pesos**: EP neto 3.400 UF facturado el 27-nov-2026 → 3.400 × 41.419,22 = **$140.825.348** neto + IVA 19 % $26.756.816 = **$167.582.164**. Si el contrato dice «UF de la fecha de pago» y se paga el 9-dic, la UF es 41.501,94 → $141.106.596 neto: **+$281.248** por la diferencia de fecha.
- **Polinómico edificación pública**: contrato abierto en nov-2025 (índice base = oct-2025: 148,61); EP de nov-2026 calculado con oct-2026 (163,18) → factor 1,0980; un EP de $100.000.000 a precios base lleva **+$9.804.185** de reajuste. Con IPC habría sido 114,13/109,19 = 1,0452 → +$4.524.224. (Verificar en las bases qué mes de índice aplica al EP.)
- **Pérdida de margen en UF**: si el 45 % del costo es mano de obra que sube 8,2 % y el contrato en UF sube ~4,5 %, solo esa partida le resta ~1,7 puntos al margen del año [I, cálculo 0,45 × (8,2 − 4,5)].

## Cómo lo usa Alertín en obra
**Preguntas que podrá responder**
- «¿Cuánto es el EP 7 en pesos?» → Pide la regla de conversión del contrato (UF de emisión de factura, de aprobación o de pago), toma la UF de esa fecha de la tabla SII/BCCh y calcula neto + IVA.
- «¿Qué índice de reajuste tiene este contrato MOP?» → Lee el punto 7.14.3 del Anexo Complementario (o 7.9.2 en conservación vial) y dice: IPC o índice [subtipo] de [tipo de obra].
- «¿Cuánto me corresponde de reajuste este mes?» → Índice del mes del EP / índice base × monto a precios base, con las salvedades del contrato.
- «¿Qué pasó con el ICMO / el ICE?» → ICMO reemplazado por ICL (2024); ICE CChC discontinuado (sin confirmación oficial).
- «¿El fierro está subiendo?» → Junio 2026: hierro y acero −3,4 % a/a; cemento +13,1 %; hormigón premezclado +7,3 % (CChC sobre INE).

**Alertas que podrá dar**
- Contrato a suma alzada **en pesos sin reajuste** con plazo > 12 meses: riesgo directo (IPMIC +5 %, mano de obra +8 %).
- Contrato en UF intensivo en mano de obra: la UF corre ~4,5 % y los sueldos de construcción ~8 %.
- Contrato que referencia **ICMO o ICE**: índice sin publicación vigente, pedir cláusula de sustituto.
- EP MOP ejecutado fuera de plazo: el reajuste se congela en el mes de vencimiento.
- Obra extraordinaria MOP sin deflactar: se reajustaría dos veces.
- Cotización de un proveedor con validez > 30 días en pesos: anotar el riesgo de precio.

**Procedimiento sugerido para convertir un EP** [I]
1. Leer del contrato: moneda (UF/CLP), fecha de conversión, índice de reajuste e índice base.
2. Tomar la UF o el índice de la fuente primaria (SII/BCCh para UF; INE para IPC/IR/ICL/IPMIC/IPP; Dirplan para MOP) y guardar fecha y URL.
3. Calcular neto, reajuste e IVA por separado; redondear a pesos enteros (y los índices MOP a 2 decimales).
4. Mostrar el cálculo, no solo el resultado, y marcar si un índice aún no se publica (p. ej. IPC de noviembre antes del 8-dic).

## Errores comunes y trampas
- **Usar la UF de hoy cuando el contrato dice otra fecha.** Diferencias de cientos de miles de pesos por EP grande.
- **Confundir IMACON (actividad) con un índice de costos.**
- **Creer que el IPMIC es de la CChC.** La Res. DGOP 23/2022 lo atribuye al INE; la CChC lo analiza. La ficha `cchc-informe-mach` lo presenta en su sección CChC sin decir que el índice es del INE.
- **Seguir usando el ICMO**: se dejó de publicar en 2024 (reemplazo: ICL).
- **Mezclar bases del IPC**: desde ene-2024 la base es 2023 = 100; el MOP exige la serie empalmada para EP desde feb-2024.
- **IPP Industrias +24 % a/a no es «materiales de construcción»**: lo empuja el cobre (minería). Para obra mirar subclases de manufactura (cemento, mezclas bituminosas, hierro y acero) o el IPMIC.
- **Aplicar el polinómico nuevo a un contrato licitado antes de la Res. 80/2021**: rige solo hacia adelante; los contratos viejos usaban el «polinómico antiguo», cuyo cálculo terminó en jul-2025 (hay instructivo para recalcularlo).
- **Olvidar el rezago**: MOP toma IR del mes i-2 e IPP del mes i-1.
- **Calcular el reajuste sobre el monto con IVA**: el reajuste va sobre el neto y el IVA se aplica después [I].

## Verificación adversarial
| Conclusión | Fuente que contradice o matiza | Resolución |
|---|---|---|
| IPMIC es del INE | Ficha `cchc-informe-mach` lo pone bajo CChC; la página INE del IPMIC no mostró contenido al leerla | Res. DGOP 23/2022 (T1, tomada de razón) dice INE; el informe CChC dice «en base a estadísticas del INE». Queda INE como fuente, con [I] sobre la publicación vigente en ine.gob.cl |
| ICE CChC discontinuado | Tesis y prensa lo citan como vigente (datos 2012-2015) | Son datos viejos; agregador lo marca hasta jul-2023 y cchc.cl no lo lista hoy. Queda [I] hasta tener comunicado CChC |
| UF sigue al IPC del mes anterior | IPC oct 0,5 % vs UF 10-nov→9-dic ×1,00483 | El INE redondea a un decimal; la UF usa la variación sin redondear. Coherente |
| Polinómico antiguo terminó | Archivos «polinómico antiguo» aún en el repositorio Dirplan | El instructivo dice que el histórico queda disponible; no se calcula más desde jul-2025 |

## Fuentes (URL, fecha de consulta)
1. SII, «Valores UF 2026»: https://www.sii.cl/valores_y_fechas/uf/uf2026.htm (27-nov-2026) [T1].
2. SII, «UTM-UTA-IPC 2026»: https://www.sii.cl/valores_y_fechas/utm/utm2026.htm (27-nov-2026) [T1].
3. Banco Central, metodología Unidad de Fomento (CNF cap. II.B.3): https://si3.bcentral.cl/estadisticas/Principal1/Metodologias/EMF/UF.pdf (27-nov-2026) [T1].
4. INE, Boletín IPC n.º 336, octubre 2026 (6-nov-2026): https://www.ine.gob.cl/docs/default-source/índice-de-precios-al-consumidor/boletines/español/2026/boletin-índice-de-precios-al-consumidor-octubre-2026.pdf (27-nov-2026) [T1].
5. INE, Boletín IR-ICL n.º 336, septiembre 2026 (5-nov-2026): https://www.ine.gob.cl/docs/default-source/sueldos-y-salarios/boletines/español/ir-icl-base-anual-2023-100/2026/septiembre-2026.pdf (27-nov-2026) [T1].
6. INE, Boletín IPP Industrias n.º 336, octubre 2026 (24-nov-2026): https://www.ine.gob.cl/docs/default-source/indice-de-precios-de-productor/boletines/2026/ (27-nov-2026) [T1].
7. CChC, «Evolución reciente de los precios al productor de insumos y materiales de la construcción», jul-2026 (datos a jun-2026): https://contenido-api.cchc.cl/api/portal/files/centro-de-informacion/sin-categoria/f2dbb441-5233-5bdc-b042-ba2bc71fdcf1/precio-materiales-junio-2026.pdf (27-nov-2026) [T1/T2].
8. MOP Dirplan, «Reajuste polinómico de contratos»: https://planeamiento.mop.gob.cl/reajuste-polinomico-de-contratos/ (27-nov-2026) [T1].
9. MOP, Res. DGOP 80/2021 (19-nov-2021): https://planeamiento.mop.gob.cl/uploads/sites/12/2023/05/Resolucion-DGOP-080-reajuste-polinomico-de-contratos.pdf (27-nov-2026) [T1].
10. MOP, Res. DGOP 23/2022 (tomada de razón 14-jul-2022): https://planeamiento.mop.gob.cl/uploads/sites/12/2023/05/RES.-TR.-Nro-023-TOMADA-RAZON.pdf (27-nov-2026) [T1].
11. MOP, Res. DGOP 36/2023 (tomada de razón 7-dic-2023): https://planeamiento.mop.gob.cl/uploads/sites/12/2023/12/Resolucion_DGOP_036_TOMADA_RAZON.pdf (27-nov-2026) [T1].
12. MOP Dirplan, índices de reajuste polinómico n.º 29 (dic-2020 a oct-2026): https://planeamiento.mop.gob.cl/uploads/sites/12/2024/08/indices-reajuste-polinomico-MOP-29.pdf (27-nov-2026) [T1].
13. MOP Dirplan, «Instructivo de cálculo. Índices y precios para el cálculo del reajuste polinómico», ago-2025: https://planeamiento.mop.gob.cl/uploads/sites/12/2025/09/Instructivo-de-calculo.pdf (27-nov-2026) [T1].
14. Alphacast, «[DISCONTINUED] Chile - CChC - Construction Cost Index»: https://www.alphacast.io/datasets/activity-chile-cchc-construction-cost-index-37340 (27-nov-2026) [T3, solo señal].
15. Cruce interno: `fichas/oficio/estados-de-pago-ito.md` (DS 75 arts. 108, 161; DS 236 arts. 114-118) y `fichas/industria-chile/cchc-informe-mach.md` (IMACON, IPMIC jul-ago).

## Temas nuevos que abrió esta ficha (para el backlog)
- `reajuste-polinomico-contratos-obra` (ya propuesto en `estados-de-pago-ito`): bajar a casos con bases reales MOP/SERVIU y planilla de cálculo; esta ficha cubre el marco y los índices.
- `polinomico-antiguo-mop-contratos-vigentes`: cómo se reajustan los contratos licitados antes de la Res. DGOP 80/2021 ahora que no se publica el informe (ítems 1-42 del instructivo).
- `ipp-subclases-construccion-ine`: series INE de cemento, mezclas bituminosas, hierro y acero, y su descarga (INE.Stat / BCCh BDE).
- `cotizaciones-validez-precio-proveedores`: cláusulas de validez y reajuste en órdenes de compra de acero, hormigón y cemento.
- `ley-21131-pago-30-dias-factoring`: impacto financiero del rezago entre EP, factura y pago.
