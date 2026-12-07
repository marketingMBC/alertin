# Glosario · Abastecimiento y plazos de entrega en obra
Fecha: 2026-11-27 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/oficio/abastecimiento-lead-times-obra-chile.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso de obra en Chile sin fuente escrita verificada. No repite términos ya definidos en otros glosarios (orden de compra, solicitud de pedido, plazo de reposición / lead time, quiebre de stock, cobertura, guía de despacho, DTE, restricción, lookahead).

- **adquisiciones (área de)**: equipo de la constructora, en oficina central o en obra, que cotiza, negocia y emite las OC a partir de los pedidos de obra (contexto chileno). [I]
- **cotización / solicitud de cotización**: pedido formal de precio y plazo a varios proveedores sobre los ítems de un pedido; en iConstruye trae fecha de entrega ofertada, fecha de cierre, forma de pago y moneda. [V, developers.iconstruye.com, 27-nov-2026] (vendedor)
- **cuadro comparativo**: planilla que pone lado a lado las ofertas (precio, plazo, condiciones) para adjudicar; en obras públicas y privadas suele exigirse con al menos tres cotizaciones. [I]
- **adjudicación**: decisión de a qué proveedor se compra cada línea; en iConstruye la adjudicación de una cotización genera borradores de OC. [V, API Cotizaciones] (vendedor)
- **OC aceptada (conforme)**: orden de compra que el proveedor confirma; recién ahí quedan fijos precio, condiciones y fecha de despacho. [V, Sika cond. generales de venta jun-2023 §2] (vendedor)
- **fecha requerida en obra**: día en que el material debe estar en bodega para que la partida parta según el programa; en inglés *required on site date* (ROS). [I]
- **fecha requerida corregida**: la fecha requerida recalculada con el ritmo real medido de la obra (adelanto o atraso de la actividad que antecede). Término de Alertín. [I]
- **fecha límite de compra (de OC)**: fecha requerida corregida menos plazo del proveedor, transporte, recepción y colchón; si ya pasó, la partida está en riesgo. [I]
- **programa de adquisiciones**: lista de compras de la obra ordenada por fecha límite, derivada del programa de obra; se revisa en la reunión semanal. [I]
- **MTS / MTO**: *make to stock* (contra stock, entrega en días) y *make to order* (a pedido, semanas o meses); un proveedor chileno publica MTS en 48-96 h hábiles y MTO en tramos de hasta 30, 60 y 90 días. [V, Sika Concepción jun-2023 §4] (vendedor)
- **monto mínimo de pedido**: valor bajo el cual el proveedor no despacha o cobra flete; ej. $125.000 + IVA en una condición de venta de 2023. [V, Sika §4] (vendedor)
- **recepción parcial**: llegada de una parte de lo pedido en la OC; deja saldo pendiente y no libera la restricción. [V concepto, DF 5-abr-2021 citando a iConstruye] (vendedor)
- **cuadratura de 3 vías**: control de que OC, recepción (guía) y factura coincidan en cantidad y precio antes de pagar. [I]
- **planos de taller**: planos de fabricación del proveedor (ventanas, muebles, estructuras metálicas, enfierradura) que la obra o la arquitectura aprueba antes de fabricar; marcan el inicio real del plazo. [I]
- **medidas en obra (toma de medidas de vanos)**: medición de vanos ya hormigonados para fabricar ventanas, puertas o muebles a medida; obliga a que la obra gruesa del piso esté terminada. [I]
- **planilla de despiece**: lista de barras con diámetro, largo y forma de doblado que se envía a la planta de corte y doblado de fierro. [I]
- **ventana horaria (hormigón)**: rango de horas en que la planta se compromete a llegar con el camión a una obra; los pedidos se programan la semana anterior. [V, Salas Carrasco 2021, memoria U. de Chile]
- **insumo de largo plazo (long lead item)**: material o equipo cuyo plazo de entrega supera el horizonte del lookahead (ascensores, equipos, ventanas, importados) y se compra desde el inicio de obra. [I]
- **dólar observado**: tipo de cambio oficial publicado por el Banco Central y difundido por el SII; promedio de noviembre de 2026: $984,43. [V, sii.cl, 27-nov-2026]
- **porteador**: camionero que mueve contenedores entre el terminal portuario y los depósitos o la bodega del importador; su paro en San Antonio (oct-nov 2026) detuvo más de 3.000 contenedores. [V, Emol 6-nov-2026]
- **sobreestadía (demurrage) y almacenaje portuario**: cobros por dejar el contenedor más días de los libres en el puerto o con la naviera; cinco días de demora pueden costar ~10 veces la tarifa normal según la Asociación Logística de Chile. [V, Emol 6-nov-2026]
