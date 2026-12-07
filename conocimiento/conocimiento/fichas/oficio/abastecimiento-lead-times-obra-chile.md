# Abastecimiento y plazos de entrega (lead times) en obra chilena: de la solicitud de pedido a la factura, y cuándo pedir cada cosa
Área: oficio · Fecha: 2026-11-27 · Confianza: media (el flujo documental está verificado en la documentación pública de las APIs de iConstruye y en condiciones de venta de un proveedor; los riesgos de 2026 (paros de camioneros y portuario, dólar) están verificados en prensa T2 y en el SII; **casi todos los plazos de entrega por insumo son práctica de obra [I]**: no existe estadística pública chilena de lead times y cada obra debe reemplazarlos por los que comprometa su proveedor en la OC)

Convención: [V] leído en fuente, con fecha · [I] inferido, práctica de obra o diseño propio sin fuente escrita verificada. Cifras de proveedores marcadas «(vendedor)».
Ficha hermana, sin repetir: `bodega-y-materiales` (recepción con guía según Res. Ex. SII 144/2026, acopio, stock, mermas, reglas de quiebre de stock R1-R9). `last-planner-lean-chile` (lookahead y liberación de restricciones). `secuencia-edificio-hormigon` (fases y plazos de montaje de ascensores). `research/08-mapa-contech-integraciones.md` (estado de las APIs de iConstruye para el hack).

## En una frase
Comprar en obra es una cadena de seis documentos (**solicitud de pedido → cotización → orden de compra → despacho con guía → recepción → factura**) y el riesgo no está en la cadena sino en el calendario: cada insumo tiene un **plazo de entrega** distinto (de un día para el hormigón a varios meses para ascensores o equipos importados), así que la fecha en que hay que **emitir la OC** se calcula hacia atrás desde la fecha en que el programa, **corregido por el avance real**, lo va a necesitar.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **La fecha que manda es la «fecha requerida en obra», no la fecha de compra.** Fecha límite de pedido = fecha requerida en obra − (aprobación interna + cotización y adjudicación + plazo del proveedor + transporte/internación + recepción e inspección + colchón). Si esa fecha ya pasó, la partida está en riesgo hoy, aunque falten meses para instalarla [I, método de obra; Ballard 2000 fija el largo del lookahead «según los lead times», ya citado en `last-planner-lean-chile`].
2. **El programa de obra miente si no se corrige con el avance medido.** Si la obra gruesa va más rápido que el programa, la fecha requerida de ventanas, tabiques y artefactos se adelanta y los pedidos que «estaban a tiempo» quedan atrasados; si va más lento, el material llega antes y se acopia (costo de bodega, daño, robo) [I].
3. **Tres familias de plazo** [I]:
   - **Contra stock** (cemento ensacado, áridos, fierro en barra de distribuidor, aditivos en stock, ferretería): días.
   - **A pedido o fabricación nacional** (fierro cortado y doblado, ventanas a medida, muebles, puertas, moldaje especial): semanas, y casi siempre después de **planos de taller aprobados** o **medidas tomadas en obra**.
   - **Importado o de ingeniería** (ascensores, equipos de clima y bombas, generadores, tableros, cerámica de colección, artefactos de línea especial): meses, con tránsito marítimo, aduana y riesgo cambiario.
4. **Las condiciones de venta ya traen esta clasificación.** Un proveedor químico de construcción publica sus productos como **MTS** (contra stock, entrega 48 a 96 horas hábiles después de aceptada la OC) o **MTO** (a pedido: hasta 30, 60 o 90 días), con monto mínimo por pedido, y factura lo cotizado en dólares al **dólar observado del día de ingreso de la OC** [V, Sika S.A. Chile, Condiciones Generales de Venta Concepción, jun-2023, §3, §4 y §4.1 (vendedor), leído 27-nov-2026]. Leer la condición de venta antes de prometer una fecha.
5. **El hormigón premezclado se programa, no se compra a última hora.** En una de las cuatro mayores hormigoneras del país los pedidos se arman **la semana anterior** con una **ventana horaria** de entrega por obra; despachaba 300 a 400 viajes al día con 126 camiones y en 2019 llegaba a tiempo ~70 % de los viajes [V, Salas Carrasco 2021, memoria U. de Chile sobre Hormigones Bicentenario, resumen leído 27-nov-2026]. Una hormigonada grande sin confirmar con la planta es una restricción no liberada.
6. **Los quiebres ocurren por choques externos, no solo por mala planificación.** En 2026 hubo dos en tres semanas: paro de camioneros en el puerto de San Antonio (28-oct → 6-nov) y paro nacional de camioneros (10 → 12-nov, con bloqueos residuales) [V, prensa T2]. Y el dólar observado subió de un promedio de $862 en febrero a $984 en noviembre de 2026 [V, SII]. Alertín debe leer estos eventos como riesgo sobre las OC abiertas de insumos importados o con flete largo.

## Detalle técnico

### 1. Flujo de compras y quién firma qué
| Paso | Documento | Quién lo emite | Qué trae que le sirve a Alertín | Fuente |
|---|---|---|---|---|
| 1. Requerimiento | **Solicitud de pedido / pedido de materiales (PM)** | Obra (jefe de terreno, oficina técnica, bodega) | Ítem, cantidad, unidad, **partida**, **fecha de despacho requerida por línea**, marca de urgente, dirección de despacho | [V] En iConstruye el PM lleva por línea `FechaDespacho` (obligatoria) e `idPartida`, y en la cabecera `urgente` y `recibirOfertas`; al enviarse queda en estado 2 si requiere aprobación u 8 si queda listo para administración; acciones: verificar, enviar, aprobar, rechazar (developers.iconstruye.com, API Pedidos de Materiales v1.0, leído 27-nov-2026) (vendedor) |
| 2. Aprobación | Visto bueno del PM | Administrador de obra o visitador según monto [I] | Monto contra presupuesto de la partida | [V existencia del estado «requiere aprobación»]; umbrales por empresa [I] |
| 3. Cotización | **Solicitud de cotización** y ofertas; **cuadro comparativo** | Adquisiciones | Precio, **fecha de entrega ofertada**, forma de pago, método de despacho, moneda | [V] La API Cotizaciones trae `fechaEntrega`, `fechaOferta`, `fechaCierre`, forma de pago, moneda, y un paso de **adjudicación que genera borradores de OC** (vendedor) |
| 4. Compra | **Orden de compra (OC)** aceptada por el proveedor | Adquisiciones / gerencia | Precio y **fecha de despacho comprometida**; estado (guardada, en proceso, enviada) | [V] API Compra v2: `FechaDespacho`, `FechaEnvio`, `FechaRecepcion`, estados «OC Guardada», «OC En Proceso» (vendedor). La OC aceptada es la que fija precio y condiciones (Sika, cond. 2 (vendedor)) |
| 5. Despacho | **Guía de despacho electrónica** (o factura que ampara el traslado) | Proveedor | Cantidad, patente, chofer, origen y destino | Res. Ex. SII 144/2026: ver `bodega-y-materiales` (no se repite aquí) |
| 6. Recepción | Registro de ingreso contra OC y guía | Bodega | Cantidad real, parcial o total, fecha real | [V] API Recepción: documento de referencia «Guía de despacho Electrónica», estado «Bodega Documento Aprobado», fecha de movimiento (vendedor) |
| 7. Factura y pago | Factura electrónica; cuadratura OC-guía-factura (**3 vías**) | Proveedor → contabilidad | Monto a pagar; plazo de pago | Plazo legal de pago de facturas: Ley 19.983, ver ficha `estado-de-pago-subcontratos` [I, referencia cruzada] |

Para Alertín el dato operativo es la **diferencia entre la fecha comprometida en la OC y la fecha requerida por el programa**, y después entre la fecha comprometida y la **fecha real de recepción** (cumplimiento del proveedor).

### 2. Plazos de entrega de referencia por insumo (RM, edificación en altura) [I salvo donde se indica]
Los plazos se cuentan **desde la OC aceptada** (o desde la liberación por piso con medidas), hasta el material en obra. Son valores de partida para que Alertín alerte; cada obra los reemplaza por los de su OC. Donde se superponen, son coherentes con la tabla de reposición de `bodega-y-materiales`.

| Insumo | Plazo típico | De qué depende | Qué tiene que existir antes | Marca |
|---|---|---|---|---|
| Hormigón premezclado | Programar con la planta la semana anterior; confirmar el día hábil previo | Capacidad de la planta, ventana horaria, bomba | Dosificación aprobada, bomba y ensayos coordinados | [V] programación semanal con ventana horaria en HBSA (Salas 2021); «confirmar el día previo» [I] |
| Aditivos y productos químicos | 48-96 h hábiles en stock (MTS); 30-90 días a pedido (MTO) | Si el producto está en stock | OC aceptada y crédito aprobado | [V, Sika Concepción jun-2023 (vendedor)] |
| Fierro en barras (distribuidor) | 2-5 días | Stock por diámetro | — | [I] |
| Fierro cortado y doblado | 1-3 semanas | Cola de la planta de corte, despiece | **Planilla de despiece / planos de enfierradura aprobados** | [I] |
| Moldaje arrendado estándar (losa, muro) | 1-2 semanas | Stock del arrendador en la región | Plano de modulación del arrendador | [I] |
| Moldaje especial (trepante, autotrepante, túnel) | 4-10 semanas | Ingeniería y, a veces, importación de piezas | Ingeniería de moldaje aprobada | [I] |
| Ventanas de aluminio o PVC a medida | 6-12 semanas | Perfiles y termopanel (DVH), cola del taller | **Medidas de vanos tomadas en obra** (el piso debe estar hormigonado) y planos de taller aprobados | [I]; el aluminio de perfiles es mayoritariamente importado [I, por resumen de búsqueda de una memoria U. de Chile, no leída] |
| Cerámica y porcelanato nacional o en stock | 3-10 días | Stock del mismo lote y tono | Muestra aprobada | [I] |
| Cerámica o porcelanato importado / de colección | 8-16 semanas | Fabricación en origen, **tránsito marítimo Asia-Chile ~25-45 días**, aduana y retiro en puerto | Muestra aprobada, cantidad con pérdida incluida y **un solo lote** | [I]; tránsito: agentes de carga (vendedor, T3) |
| Artefactos sanitarios y grifería de línea | 1-3 semanas | Stock | Modelo definido por arquitectura | [I] |
| Artefactos de línea especial o importados | 8-14 semanas | Igual que cerámica importada | Modelo aprobado por el mandante | [I] |
| Puertas, quincallería, muebles a medida | 4-10 semanas | Taller | Medidas en obra y muestra aprobada | [I] |
| Ascensores | Fabricación o importación 4-8 meses antes del montaje; montaje 2-4 meses | Fabricante, cantidad de equipos | Estudio y carpeta de ascensores, OC con planos de obra civil del fabricante | [I], ya consignado en `secuencia-edificio-hormigon` y `ascensores-ley-20296-obra` |
| Equipos (generador, bombas, clima, tableros, transformador) | 8-26 semanas | Importación, ingeniería del proveedor | Proyecto de especialidad aprobado | [I] |

**Insumos críticos de largo plazo** (los que Alertín debe vigilar desde el primer mes de obra) [I]: ascensores; equipos de especialidades (grupo electrógeno, bombas de agua potable y de incendio, equipos de clima, tableros generales); ventanas y muro cortina; cerámica y artefactos importados; moldaje especial; cualquier ítem «de colección» definido por el mandante o la sala de ventas. Los **empalmes** a la red no son compra pero se comportan igual: van al camino crítico (ver `secuencia-edificio-hormigon`).

### 3. Riesgos de abastecimiento con evidencia
| Riesgo | Evidencia | Qué le hace a la obra |
|---|---|---|
| **Paro portuario de camioneros** | San Antonio, 28-oct al 6-nov-2026: el gremio estimó más de 3.000 contenedores sin ingresar y una salida similar; la Asociación Logística de Chile advirtió que **cinco días de demora en retirar un contenedor importado pueden costar cerca de 10 veces la tarifa portuaria normal**; se resolvió con los porteadores como contratistas directos de seis operadores [V, Emol 6-nov-2026, leído 27-nov-2026] | Importados (cerámica, artefactos, equipos) llegan tarde y con sobrecostos de almacenaje |
| **Paro nacional de camioneros** | 10 al 12-nov-2026 (Confederación Centro-Sur y Fuerza del Norte): acuerdo con rebaja de $142 por litro al diésel y congelamiento de alzas hasta el 31-mar-2027 [V, Cooperativa 12-nov-2026]; Ruta 5 y Ruta 68 concentraron los problemas y algunos operadores logísticos reportaron más del 30 % de camiones despachados sin llegar [V, Emol 12-nov-2026, citando a la CCS]; bloqueos residuales en la RM el 13-nov [V, búsqueda Emol 13-nov-2026] | Hormigón, fierro y áridos también se cortan: es riesgo para la obra gruesa, no solo para importados. Antecedente: paro de nov-2022 de seis días [V, prensa T2] |
| **Tipo de cambio** | Dólar observado, promedio mensual 2026: febrero $862,02 · junio $903,38 · septiembre $947,27 · octubre $982,28 · noviembre $984,43 (**+14,2 % febrero → noviembre**) [V, sii.cl/valores_y_fechas/dolar/dolar2026.htm, leído 27-nov-2026] | Lo cotizado en USD se factura al dólar del día de ingreso de la OC (Sika (vendedor)): demorar la OC de un importado cambia el costo. Cruce con `costos-construccion-indices` y el futuro `reajuste-polinomico-contratos-obra` |
| **Escasez y quiebres de stock** | En 2020 la proporción de OC con **recepción parcial** subió de 7 % en enero a 14 % en diciembre, con madera dimensionada, tableros y perfiles de fierro como los más escasos [V que lo dice, DF 5-abr-2021 citando a iConstruye (vendedor)]; alzas de materiales de ~30 % frente a 2019 [misma fuente] | Recepciones parciales: Alertín debe mirar el **saldo pendiente** de cada OC, no solo si «llegó» |

### 4. Cómo Alertín cruza programa + avance medido + plazos (el motor de alerta)
Datos de entrada:
- **Programa** (Gantt o plan de fases) con la partida que consume el insumo y su piso o sector.
- **Avance medido** (protocolos, reporte diario, visión de obra): ritmo real de la actividad que antecede (ej. ciclo real de losa por piso).
- **Plazos** por insumo: de la OC (`FechaDespacho` comprometida) si existe; si no, de la tabla §2 marcada [I].
- **Estado de compra**: PM, cotización, OC y recepción (iConstruye por API con credencial del cliente, o export Excel).

Cálculo [I, diseño propio]:
1. **Fecha requerida corregida** = fecha del programa ajustada por el ritmo real: si la actividad predecesora va `d` días adelantada o atrasada y la holgura entre ambas no la absorbe, la fecha requerida se mueve `d`.
2. **Fecha límite de OC** = fecha requerida corregida − (plazo del proveedor + transporte/aduana + 3 a 5 días hábiles de recepción e inspección + colchón). Colchón por defecto: 20 % del plazo o 1 semana, lo mayor.
3. **Fecha límite de solicitud de pedido** = fecha límite de OC − tiempo de cotización y aprobación de la empresa (por defecto 1-2 semanas para a pedido; se reemplaza por el promedio real que se mida en su historial).
4. Semáforo: 🟢 OC emitida con fecha comprometida ≤ fecha requerida − colchón · 🟡 faltan ≤ 2 semanas para la fecha límite de OC · 🟠 **pedir esta semana** · 🔴 la fecha límite ya pasó o la OC comprometida llega después de la fecha requerida (escalar: acelerar, cambiar proveedor, resecuenciar).

Ejemplo («pedir ventanas del piso 12 esta semana») [I, cifras ilustrativas]:
- Programa: ventanas piso 12 se instalan la semana 30. Hoy: semana 21.
- Avance medido: la obra gruesa va en el piso 15 con un ciclo real de 5,5 días hábiles contra 6 programados: las terminaciones vienen **adelantadas ~1 semana**, así que la fecha requerida corregida es la semana 29.
- Plazo de ventanas: 6 semanas de fabricación desde medidas y planos aprobados + 1 semana de medición y aprobación + 1 semana de despacho y recepción + colchón 1 semana = 9 semanas.
- Fecha límite = semana 29 − 9 = **semana 20, ya pasó por una semana** → 🔴 en vez de 🟠. Con el programa sin corregir habría salido 🟠 «pedir esta semana»: el avance medido cambió la alerta.
- Condición física: el piso 12 ya está hormigonado (la obra gruesa va en el 15), así que **se pueden tomar medidas de vanos hoy**. Mensaje de Alertín: «Ventanas piso 12: liberá la orden de fabricación esta semana; con el ritmo real de obra gruesa se necesitan la semana 29 y el plazo total es 9 semanas. Vanos del 12 ya disponibles para medir. Riesgo: 1 semana de atraso; preguntá al proveedor si puede comprimir la fabricación o resecuenciá pisos 12-13.»

Integración: los PM de iConstruye traen `idPartida` y `FechaDespacho` por línea, y las OC su `FechaDespacho` comprometida y `FechaRecepcion`: con eso Alertín puede comparar comprometido contra requerido y contra real sin digitación nueva [V campos; integración real **no probada**, requiere credencial OAuth2 del cliente; ver `research/08` §3.2] (vendedor).

## Cómo lo usa Alertín en obra
- Responde: «¿cuándo tengo que pedir las ventanas del piso 12?», «¿qué compras de largo plazo tengo en riesgo este mes?», «¿cuánto le queda a la OC de cerámica?», «¿qué OC tienen recepción parcial?», «¿cuánto me pega el dólar en los artefactos importados si atraso la OC dos semanas?», «¿qué hay que tener aprobado antes de pedir el fierro cortado?».
- Alertas: lista semanal de **compras que vencen** (fecha límite de OC en las próximas 2-4 semanas), **OC cuya fecha comprometida es posterior a la fecha requerida corregida**, **recepciones parciales con saldo pendiente**, y **eventos externos** (paro de camioneros, paro portuario) cruzados con las OC abiertas de insumos que viajan por ruta o puerto.
- En el **lookahead** del Last Planner, convierte cada compra pendiente en una **restricción con responsable y fecha** (adquisiciones) y la marca liberada solo con recepción en bodega, no con la OC emitida.
- Siempre muestra el cálculo (fecha requerida, ritmo real, plazo usado y su origen: OC [V] o tabla [I]) para que el jefe de terreno lo pueda corregir.

## Errores comunes y trampas
- **Planificar compras contra el programa original** sin corregir por avance: el pedido «a tiempo» se atrasa cuando la obra acelera [I].
- **Contar el plazo desde la OC cuando el proveedor lo cuenta desde los planos de taller o las medidas aprobadas** (ventanas, muebles, fierro cortado y doblado): el reloj real parte más tarde [I].
- **Dar la compra por liberada al emitir la OC**: la restricción se libera con la **recepción**; y una recepción parcial no libera nada [I; recepciones parciales de 7 % a 14 % en 2020, iConstruye vía DF (vendedor)].
- **Pedir cerámica importada en dos partidas**: segundo lote, otro tono (ver `bodega-y-materiales`); pedir de una vez con la pérdida incluida [I].
- **Olvidar el tránsito y la aduana** en importados: 25-45 días de mar Asia-Chile más retiro y desaduanaje, y un paro portuario puede sumar semanas y sobreestadía [I; San Antonio 2026 V].
- **Tratar el hormigón como insumo «de un día»**: la planta programa la semana anterior; un vaciado grande se negocia antes [V Salas 2021].
- **Asumir que el plazo de la tabla vale**: los plazos de §2 son referencias [I]. El que vale es el de la OC aceptada; si el proveedor no compromete fecha por escrito, Alertín lo debe marcar como riesgo.
- **Citar cifras de iConstruye como estadística de la industria**: son del vendedor.

## Fuentes (URL, fecha de consulta)
1. iConstruye Dev Portal: API Pedidos de Materiales v1.0, Cotizaciones v1.0, Compra v2, Recepción v1.0 (esquemas OpenAPI embebidos en la página). https://developers.iconstruye.com/docs/api-pedidos-de-materiales · /docs/cotizaciones-scm · /docs/api-compra · /docs/api-recepcin-apificado (vendedor, T1 para los campos, 27-nov-2026)
2. Sika S.A. Chile, Condiciones Generales de Venta Concepción, junio 2023, §2-4.2. https://chl.sika.com/dam/media/cl/heros/Condiciones_Generales_de_Venta_Concepción_Jun_2023.pdf (vendedor, 27-nov-2026)
3. Salas Carrasco, C. D. (2021). Optimización en la asignación de pedidos a plantas en Hormigones BSA. Memoria, U. de Chile. https://repositorio.uchile.cl/handle/2250/181197 (T1 académica, resumen, 27-nov-2026)
4. SII, Dólar observado 2026, promedios mensuales. https://www.sii.cl/valores_y_fechas/dolar/dolar2026.htm (T1, 27-nov-2026)
5. Emol, «Camioneros de San Antonio deponen paro», 6-nov-2026. https://www.emol.com/noticias/Economia/2026/11/06/1216381/camioneros-san-antonio-deponen-paro.html (T2, 27-nov-2026)
6. Cooperativa, «Gobierno logró desactivar el paro de los camioneros en su tercer día», 12-nov-2026. https://cooperativa.cl/noticias/site/artic/20261112/pags-amp/20261112193106.html (T2, 27-nov-2026)
7. Emol, alerta de la CNC y la CCS por abastecimiento durante el paro, 12-nov-2026. https://www.emol.com/noticias/Economia/2026/11/12/1216939/comercio-abastecimiento-paro.html (T2, 27-nov-2026)
8. Emol, bloqueos residuales Ruta 68 y Ruta 5 Sur, 13-nov-2026. https://www.emol.com/noticias/Nacional/2026/11/13/1217035/paro-camioneros-rutas-autopistas.html (T2, por resumen de búsqueda, 27-nov-2026)
9. Diario Financiero, «Una "tormenta perfecta" intensifica la escasez de materiales para la construcción», 5-abr-2021. https://www.df.cl/empresas/construccion/una-tormenta-perfecta-intensifica-la-escasez-de-materiales-para-la (T2 citando a iConstruye (vendedor), 27-nov-2026)
10. El Mostrador, paro de camioneros nov-2022, 26-nov-2022. https://www.elmostrador.cl/destacado/2022/11/26/crecen-alertas-por-desabastecimiento-ante-paro-de-camioneros-que-cumple-seis-dias/ (T2, por resumen de búsqueda, 27-nov-2026)
11. Tiempos de tránsito Asia-San Antonio (25-45 días): iContainers, Chilat, Tonlexing (agentes de carga, vendedor/T3, por resumen de búsqueda, 27-nov-2026). https://www.icontainers.com/es/enviar-contenedor/chile/
12. Ballard, G. (2000), The Last Planner System of Production Control, tesis U. de Birmingham: largo del lookahead según lead times (ya leído y citado en `last-planner-lean-chile`).

No verificado: plazos de ascensores, ventanas, moldaje, fierro cortado y doblado, cerámica y artefactos (no hay fuente pública chilena; se buscó en licitaciones, prensa y proveedores el 27-nov-2026 sin éxito); participación china en artefactos sanitarios importados (OEC no mostró las cifras).

## Temas nuevos que abrió esta ficha (para el backlog)
- `importacion-materiales-aduana-obra` (Incoterms, agente de aduana, desaduanaje, sobreestadía de contenedor, seguro de carga, cuándo conviene importar directo)
- `planos-de-taller-aprobaciones-obra` (submittals: planos de taller, muestras, fichas técnicas, quién aprueba y en cuántos días; el reloj real de los lead times)
- `cumplimiento-proveedores-otif-obra` (medir entregas a tiempo y completas por proveedor con OC vs recepción; evaluación y homologación de proveedores)
- `riesgo-logistico-paros-rutas-puertos` (monitoreo de paros de camioneros y portuarios, fuentes de alerta MOP/Vialidad, planes de contingencia de hormigón y áridos)
