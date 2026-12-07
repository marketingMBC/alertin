# Gestión de bodega y materiales en obra (recepción, acopio, stock, mermas y alertas de faltante)
Área: oficio · Fecha: 2026-11-27 · Confianza: media (la guía de despacho está verificada en la Res. Ex. SII 144/2026; las mermas por material vienen de una tesis chilena y de la investigación nacional brasileña FINEP, ambas leídas; las reglas de alerta y los plazos de reposición son práctica de obra y diseño propio [I])

Convención: [V] leído en fuente, con fecha · [I] inferido, práctica de obra o diseño propio sin fuente escrita verificada. Cifras de proveedores marcadas «(vendedor)». Normas NCh solo por metadatos.

## En una frase
La bodega de obra recibe contra **orden de compra y guía de despacho**, acopia según la ficha del fabricante, entrega contra **vale de consumo imputado a una partida**, y su trabajo de verdad es que el material **no falte el día que el programa lo pide**: eso se anticipa comparando el **stock contado** con el **consumo esperado por partida** (cantidad programada × consumo unitario del APU × (1 + pérdida)) y el **plazo de reposición** del proveedor.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
- **Todo material que llega en camión viene amparado por guía de despacho o factura** (LIVS art. 55; Reglamento IVA art. 70). Desde el **1-nov-2026** rige la **Res. Ex. SII 144/2026** (23-oct-2026), que reemplazó a la Res. 154/2025: la guía debe traer origen y destino con dirección y comuna, chofer (nombre y RUT) y RUT del transportista, patente, y descripción con cantidad, peso o volumen y precio unitario; **una guía por traslado y vehículo** [V, sii.cl, leído 27-nov-2026]. Ojo con el **transporte tercerizado** (operador logístico, courier, centros de acopio): la guía original puede traer chofer, patente, RUT del transportista o fecha de salida como «Diferido» o «Sin Dato», y esos datos se completan después en una Guía de Despacho Tercerizada (GDT) que referencia a la original; quienes optan por la GDT o por la interoperabilidad tienen hasta el **1-may-2027** para implementarla [V, Res. 144 resolutivos 2°, 4°, 5° y 18°] [corregido vuelta3: la ficha omitía el régimen de transporte tercerizado y el transitorio].
- **El receptor puede verificar la guía** en sii.cl (Consultas DTE) o con las apps e-Factura / e-Verifica (Res. 144, resolutivo 8°) [V]. Es la defensa contra guías adulteradas o duplicadas.
- **Recepción = contar contra la guía y contra la OC, no firmar a ciegas.** Se anota lo que llegó de verdad (cantidad, estado, lote, fecha de fabricación); diferencias y daños se dejan escritos en la guía antes de firmar [I, práctica de obra].
- **Las pérdidas son grandes y medibles.** En 5 obras en extensión de la RM: ladrillos 12,3 %, cerámicas 19 % (8 puntos por corte) y yeso cartón 24,1 % (10 puntos por corte); ≈ 1 % del costo total de la obra; causas: corte, trabajo mal hecho, **falta de control bodega-terreno** y **mal acopio** [V, Guarda 2008, U. de Chile, resumen leído 27-nov-2026].
- **La bodega gestiona tiempo, no solo cosas.** La tesis de Mellado (2015, U. de Chile) sobre edificación en altura en la RM asocia la demora de bodega a esperas por falta de materiales, herramientas y equipos, y estudia stocks mínimos y bodega central vs. en obra [V, resumen del repositorio, leído 27-nov-2026].
- **Cemento: vida corta.** Cbb pide usarlo antes de **60 días** desde el envasado (menos con humedad alta) y acopiar a **no más de 10 sacos de altura**, aislado del suelo y separado de muros; Polpaico pide **usar primero los sacos más antiguos** [V, fichas de fabricante (vendedor), leídas 27-nov-2026].
- **Aditivos: 12 meses en envase cerrado, entre 5 °C y 35 °C** (ejemplo: Sika ViscoCrete-7000 CL) [V, ficha Sika Chile (vendedor), leída 27-nov-2026]. Cada producto trae su ficha: se lee la del producto exacto.

## Detalle técnico

### 1. Flujo de un material por la bodega [I salvo donde se marca]
| Paso | Documento | Quién | Qué se controla |
|---|---|---|---|
| 1. Solicitud de pedido | Solicitud de materiales (terreno → bodega/adquisiciones) | Capataz, jefe de terreno | Partida, cantidad, fecha requerida en terreno |
| 2. Compra | Orden de compra (OC) | Adquisiciones / oficina técnica | Precio, plazo de entrega, condiciones de despacho |
| 3. Despacho | **Guía de despacho** (DTE) o factura | Proveedor | Requisitos de la Res. Ex. SII 144/2026 [V] |
| 4. Recepción | Guía firmada + registro de ingreso contra OC | Bodeguero | Cantidad contada, estado, lote/fecha, certificado de calidad cuando aplica (fierro, cemento, hormigón) |
| 5. Acopio | Plano de instalación de faena / layout de bodega | Bodeguero, prevención | Ficha del fabricante, separación por tipo y lote, FIFO, sustancias peligrosas aparte |
| 6. Entrega a terreno | **Vale de consumo** o salida de bodega **imputada a partida** | Bodeguero → capataz/subcontrato | Quién retira, para qué partida y piso |
| 7. Traspaso / préstamo | Guía de traslado interno (tipo «traslado interno», no venta) [V, tipos de traslado del SII] | Bodega origen | Origen, destino, sin precio unitario pero con motivo |
| 8. Devolución / sobrante | Vale de devolución | Capataz → bodega | Reingreso al stock |
| 9. Inventario físico | Acta de conteo | Bodeguero + administración | Diferencia contra stock teórico (descuadre) |

### 2. Pérdidas y mermas por material
| Material | Pérdida medida | Fuente y marca | Uso en Alertín |
|---|---|---|---|
| Cerámicas | 19 % promedio (8 pp por corte) | [V] Guarda 2008, 5 obras en extensión RM | Pérdida de referencia alta; formato grande y diagonales suben el corte [I] |
| Yeso cartón | 24,1 % (10 pp por corte) | [V] Guarda 2008 | Pedir planchas dimensionadas reduce corte [I] |
| Ladrillos | 12,3 % | [V] Guarda 2008 | — |
| Bloques | mediana 13 % | [V] FINEP/PCC/ITQC vía Souza et al. 2004 | — |
| Hormigón premezclado | consumo real 1,09 m³ por m³ teórico (9 %) | [V] valores medianos FINEP (Agopyan et al. 1998) citados por Souza et al. 2004 | El exceso del hormigón se **incorpora** (sobreespesores), no sale como escombro: 15 % de la pérdida es entulho |
| Acero de refuerzo | 1,11 kg por kg teórico (11 %) | [V] misma fuente | 70 % de esa pérdida sale como despunte |
| Placas cerámicas piso / fachada | 1,13 a 1,19 m² por m² | [V] misma fuente | Coincide en orden de magnitud con Guarda |
| Cemento en saco | **sin cifra chilena verificada**. Formas de pérdida: sacos rotos, sacos endurecidos («empedrados») | [V cualitativo] Souza et al. 2004; la mediana brasileña de cemento que circula no se pudo leer en la fuente [sin verificar] | Alertín no da porcentaje de merma de cemento como dato |
| Aditivos | sin estudio de merma; la pérdida típica es por **vencimiento** o **congelamiento** | [I] | Alerta por fecha de fabricación + 12 meses |

Definición de pérdida usada por la literatura: **Pérdida % = (QMR − QMT) / QMT × 100**, con QMR la cantidad realmente usada y QMT la teóricamente necesaria; el exceso tiene tres destinos: **robo o extravío, material incorporado de más y escombro** [V, Souza et al. 2004]. En obras grandes con control de recepción el robo «normalmente no es muy elevado» [V, misma fuente].

Ojo con no duplicar: la **cubicación no lleva pérdidas**; la pérdida se pone en el APU (ver `fichas/oficio/itemizado-partidas.md`). La pérdida de diseño del APU (típicamente 3-10 % según material [I]) suele ser **menor** que la medida en terreno: esa brecha es el margen que se va.

### 3. Acopio por material
| Material | Regla de acopio | Marca |
|---|---|---|
| Cemento en saco (25 kg en Chile; Polpaico también vende big bag de 1,5 t y granel en camión de 28 t) | Bodega ventilada y seca, aislado del suelo (pallet), separado de muros, máximo 10 sacos de alto, cubrir con polietileno o carpa en bodegaje prolongado; usar antes de 60 días desde el envasado (reducir con humedad alta); FIFO | [V] fichas Cbb y Polpaico (vendedor), 27-nov-2026 |
| Acero de refuerzo | Sobre durmientes, sin contacto con el suelo, separado por diámetro y grado; identificar con la etiqueta del paquete; las barras laminadas en Chile llevan en relieve la marca del fabricante, el diámetro y el grado | [I] práctica; la marca en relieve, [I] fuente comercial; requisitos del producto en **NCh 204** (oficializada por MINVU, D. Ex. 78/2021) [V vía minuta del Ministerio de Economía] |
| Cerámica | Por **lote, tono y calibre**: no mezclar cajas de distintos lotes en un mismo recinto; revisar antes de instalar (los fabricantes no aceptan reclamos después de colocada) | [V cualitativo] guías de instalación de fabricantes extranjeros (vendedor); la regla chilena equivalente no se leyó [I] |
| Aditivos | Envase original cerrado, bajo techo, sin sol directo, 5-35 °C; en caso de congelamiento, algunos se pueden usar tras descongelar lento a 20 °C y agitar (según ficha del producto) | [V] Sika ViscoCrete-7000 CL (vendedor) |
| Sustancias peligrosas (desmoldantes, solventes, combustibles, algunos aditivos) | Según DS 43/2015 MINSAL y DS 594 art. 42; hoja de datos de seguridad (NCh 2245) disponible | [V] ver `fichas/normativa/ds594-condiciones-sanitarias.md` |

**Rotulado del fierro (en trámite).** El Ministerio de Economía sometió a consulta pública en ago-2024 un reglamento que exige etiqueta visible e indeleble **por bulto** de barras para hormigón armado (tipo de acero, dimensiones, origen), con NCh 204 como parte integrante y fiscalización del SERNAC; regiría 180 días después de su publicación [V, minuta de consulta pública, pac.economia.gob.cl, leída 27-nov-2026]. **No se verificó que esté publicado** en el Diario Oficial [sin verificar]. Contexto: más del 95 % del fierro importado viene de China (dato de ICHA citado en la minuta) [V secundaria].

### 4. Control de stock e inventario [I salvo donde se marca]
- **Stock teórico** = stock inicial + ingresos (guías recibidas) − salidas (vales) ± traspasos. **Stock físico** = conteo. **Descuadre** = físico − teórico; se explica (vale no digitado, guía no regularizada, pérdida, robo) antes de ajustar.
- **Conteo cíclico por clase ABC**: A (alto valor o crítico para el camino crítico: fierro, cerámica, artefactos, cemento en obra gruesa) cada semana; B cada mes; C (fungibles, clavos, alambre) cada trimestre o al cierre. Inventario general al cierre de etapa y al cierre de la obra.
- **Rotación**: FIFO obligatorio en cemento, morteros predosificados, aditivos, adhesivos y siliconas (todos con fecha).
- **Vales sin partida no sirven**: sin imputar a partida no se puede comparar consumo real contra APU ni detectar la pérdida a tiempo.
- **Sistemas usados en Chile**: iConstruye «Bodega» (vendedor) ofrece recepción contra OC, consumo y traspasos entre obras, varias bodegas por obra, recepción en terreno desde el celular con evidencia y geolocalización, recepción de hormigones y «solicitudes de pedido» para avisar quiebres de stock con anticipación [V, brochure iConstruye, leído 27-nov-2026]. El mismo brochure dice que sus clientes bajaron descuadres de inventario de 45-60 % a 2-5 % y que la regularización de guías se atrasa hasta tres días en promedio [V que lo dice; cifra (vendedor), no verificada]. Mellado 2015 analiza iConstruye y Presto entre los sistemas de bodega [I, por resumen de búsqueda]. También se usan ERP (Softland, SAP) y planillas Excel [I].

### 5. Reglas de alerta de faltante (para Alertín y la demo del Hack CChC) [I, diseño propio sobre práctica de obra]
Variables por material *m* y partida *p*:
- **Q_prog(p, t)**: cantidad de la partida programada en la ventana *t* (del programa o del Last Planner de 1-6 semanas; ver `fichas/oficio/last-planner-lean-chile.md`).
- **c(m, p)**: consumo unitario del APU (ej. kg de fierro por m³, m² de cerámica por m², sacos por m² de estuco).
- **k(m)**: pérdida esperada del material (tabla §2 o la del APU de la obra; por defecto la mayor de las dos).
- **Consumo esperado** D(m, t) = Σ_p Q_prog(p, t) × c(m, p) × (1 + k(m)).
- **Stock disponible** S(m) = stock contado por la cámara o el bodeguero − material **comprometido** (reservado para otra partida) − material **no apto** (sacos endurecidos, cerámica de otro lote, aditivo vencido).
- **Pedidos en camino** P(m, t) = OC con fecha de entrega confirmada dentro de la ventana.
- **Plazo de reposición** L(m) en días hábiles (por proveedor; ver tabla de referencia abajo).
- **Cobertura** = S(m) / consumo diario esperado (días).

| # | Regla | Severidad | Mensaje tipo de Alertín |
|---|---|---|---|
| R1 | S + P(t ≤ L) < D(ventana = L + colchón) | 🔴 **Quiebre probable**: aunque se pida hoy no llega a tiempo | «Cerámica 60×60 lote A: hay 180 m², la partida de pisos del 7 y 8 pide 412 m² (con 10 % de pérdida) en 9 días y el proveedor demora 20. Falta 232 m²: el piso 8 se para el día 4.» |
| R2 | Cobertura < L + colchón (colchón por defecto 3 días hábiles o 20 % de L, lo mayor) | 🟠 **Pedir hoy** | «Cemento: 46 sacos, consumo esperado 18 sacos/día (estuco pisos 3-4), cubren 2,5 días; reposición 2 días + 3 de colchón. Emitir OC hoy.» |
| R3 | Cobertura < L + 2 × colchón | 🟡 Vigilar, pedir en la próxima compra | — |
| R4 | Consumo real (vales) > consumo esperado de lo ejecutado × 1,15 durante dos semanas | 🟠 **Pérdida anómala** | «Fierro: salieron 1.150 kg para losas que según APU piden 980 kg (+17 %). Revisar despunte o desvío.» |
| R5 | Descuadre físico − teórico > 2 % del valor del ítem (A) o > 5 % (B, C) | 🟠 Inventario descuadrado | Pide conteo de confirmación y lista vales y guías pendientes |
| R6 | Lotes distintos de cerámica en stock para un mismo recinto, o S del lote < D del recinto | 🟠 Riesgo de diferencia de tono | Sugiere comprar el saldo del mismo lote o asignar el lote por recinto |
| R7 | Cemento con más de 45 días desde el envasado, o aditivo a menos de 30 días de su vencimiento | 🟡 Vence pronto: usar primero (FIFO) | — |
| R8 | Cemento > 60 días, aditivo vencido, sacos endurecidos visibles | 🔴 No apto: sacar del stock disponible y consultar a calidad | No decide usarlo o botarlo: lo deriva al profesional |
| R9 | Material recibido sin guía o con guía cuyos datos no calzan con lo descargado. No cuenta como irregular que chofer o patente vengan «Diferido» o «Sin Dato» si el despacho es tercerizado: ahí se pide la GDT o la guía complementaria [corregido vuelta3: Res. 144 resolutivos 4° y 5°] | 🟠 Recepción irregular | Sugiere no firmar conforme y verificar el DTE en sii.cl |

Plazos de reposición de referencia [I, práctica de obra en la RM; cada obra los reemplaza por los suyos]: cemento y áridos ensacados 1-3 días · hormigón premezclado 1 día (programado con la planta) · fierro en barras de distribuidor 2-5 días; fierro cortado y doblado 1-3 semanas · cerámica nacional en stock 3-10 días; importada o de colección especial 4-12 semanas · aditivos 2-7 días · artefactos, ventanas y quincallería a pedido 4-10 semanas.

Cómo se conecta con la cámara de la demo [I]: la cámara entrega **conteo por clase** (sacos, pallets, paquetes de barras, cajas) con su incertidumbre; Alertín lo convierte a unidad de consumo (saco 25 kg → kg; caja → m² según rótulo; paquete → kg según diámetro y largo) y aplica R1-R9. Si la confianza del conteo es baja, lo dice y pide conteo manual antes de disparar R1.

## Cómo lo usa Alertín en obra
- Responde: «¿alcanza el cemento para el estuco de esta semana?», «¿cuándo tengo que pedir la cerámica del piso 10?», «¿cuánto fierro debería haber salido para la losa del 6?», «¿qué debe traer la guía de despacho?», «¿cómo acopio los sacos?».
- Alerta: quiebre probable (R1), pedir hoy (R2), pérdida anómala (R4), descuadre (R5), lote de cerámica (R6), vencimientos (R7-R8), recepción irregular (R9).
- Explica cada alerta con el cálculo (stock, consumo esperado, plazo) para que el jefe de terreno lo pueda revisar, y nombra la partida y el piso que se paran.
- No hace: emitir OC, firmar recepciones, dar de baja material ni decidir si un cemento vencido se usa (eso es del profesional a cargo y de calidad).

## Errores comunes y trampas
- **Firmar la guía sin contar.** Después no hay cómo reclamar el faltante al proveedor [I].
- **Usar la cubicación neta para pedir.** Sin pérdida, la compra se queda corta; con la pérdida sumada dos veces (cubicación y APU), sobra [I].
- **Stock «disponible» que no lo es**: sacos endurecidos, cerámica de otro lote, material reservado para otro frente. Contarlo como disponible apaga la alerta que más importa [I].
- **Mezclar lotes de cerámica**: el tono se nota después de instalada y no hay reclamo [V cualitativo, guías de fabricantes].
- **Vales sin partida o digitados días después**: el stock teórico miente y el descuadre aparece al cierre [I; el brochure de iConstruye habla de hasta 3 días de atraso en regularizar guías (vendedor)].
- **Usar la mediana brasileña o la de otro país como meta chilena.** Los estudios difieren por método (escombro solo vs. escombro + incorporado) [V, Souza et al. 2004, tabla 1].
- **Creer que el rotulado del fierro por bulto ya es obligatorio**: al 27-nov-2026 solo se verificó la consulta pública de 2024 [sin verificar publicación].
- **Citar la Res. 154/2025 del SII**: quedó sin efecto por la Res. 144/2026 [V].

## Fuentes (URL, fecha de consulta)
1. SII, Res. Ex. N° 144 de 23-oct-2026, requisitos de facturas y guías de despacho que amparan traslados; deja sin efecto la Res. 154/2025; vigente desde 1-nov-2026. https://www.sii.cl/normativa_legislacion/resoluciones/2026/reso144.pdf (T1, 27-nov-2026)
2. SII, Res. Ex. N° 154 de 5-nov-2025 (derogada) y Res. Ex. N° 52 de 2026 (prórroga a 1-nov-2026). https://www.sii.cl/normativa_legislacion/resoluciones/2025/reso154.pdf · https://cnc.cl/wp-content/uploads/2026/04/reso52-1.pdf (T1, 27-nov-2026)
3. Guarda Muñoz, J. M. (2008). Estudio para minimizar las pérdidas de materiales en obras de edificación en extensión. Memoria, U. de Chile (prof. guía H. Hidalgo). https://repositorio.uchile.cl/handle/2250/104976 (T1 académica, resumen, 27-nov-2026)
4. Mellado Loch, B. H. (2015). Análisis del estado actual de gestión de bodega en obras de construcción de edificación en altura. Memoria, U. de Chile. https://repositorio.uchile.cl/handle/2250/137693 (resumen; el PDF devolvió página de verificación de acceso, 27-nov-2026)
5. Souza, Paliari, Agopyan y Andrade (2004). Diagnóstico e combate à geração de resíduos na produção de obras de construção de edifícios. Ambiente Construído 4(4):33-46 (incluye medianas de la investigación FINEP/PCC/ITQC, Agopyan et al. 1998). https://seer.ufrgs.br/ambienteconstruido/article/download/3573/1978/12218 (T1, 27-nov-2026)
6. Formoso, Soibelman, De Cesare e Isatto (2002). Material Waste in Building Industry: Main Causes and Prevention. J. Constr. Eng. Manage. 128(4):316-325. DOI 10.1061/(ASCE)0733-9364(2002)128:4(316) (solo metadatos vía Crossref; texto no accesible, 27-nov-2026)
7. Cbb Cementos, ficha «Cemento Especial» saco 25 kg (vendedor). https://cbb.cl/wp-content/uploads/2023/03/Cbb-Ficha-saco-especial-1.pdf (27-nov-2026)
8. Polpaico, ficha «Cemento Polpaico Especial» (vendedor). https://polpaico2023.azurewebsites.net/wp-content/uploads/2023/05/Ficha_Cemento_Especial.pdf (27-nov-2026)
9. Sika Chile, hoja técnica Sika ViscoCrete-7000 CL (vendedor). https://chl.sika.com/dam/dms/cl01/p/sika-viscocrete-7000cl.pdf (27-nov-2026)
10. iConstruye, brochure «Gestión de Bodega» (vendedor). https://info.iconstruye.com/hubfs/Brochure%20-%20ICONSTRUYE%20-%20Gesti%C3%B3n%20de%20Bodega.pdf (27-nov-2026)
11. Ministerio de Economía, minuta de consulta pública «Reglamento de Rotulación del Acero para Obras de Hormigón Armado» (ago-2024). https://pac.economia.gob.cl/wp-content/uploads/2024/08/Minuta-resumen-reglamento-rotulado-acero-para-obras-de-hormigon.docx (27-nov-2026)
12. CDT, Manual de gestión de residuos, Anexo 2 «Acopio de materiales: yeso cartón y sacos»: enlace en buscador, pero cdt.cl y cms.cdt.cl devuelven HTML y no hay copia en Wayback [no leído, 27-nov-2026].

## Temas nuevos que abrió esta ficha (para el backlog)
- `recepcion-hormigon-premezclado` (guía de la planta, hora de carga, cono, muestras; NCh 1934 por metadatos)
- `nch-204-acero-refuerzo` (requisitos, certificación y trazabilidad del fierro; estado del reglamento de rotulado)
- `fierro-cortado-doblado-planillas` (planillas de enfierradura, despunte, compra dimensionada)
- `cdt-manual-gestion-residuos-rcd` (Manual CDT y anexos de acopio; Ley REP y RCD)
- `abastecimiento-compras-obra` (OC, cotizaciones, plazos de proveedores, convenios marco de constructoras)
- `vision-conteo-materiales` (literatura de conteo de materiales por visión computacional para la demo)
