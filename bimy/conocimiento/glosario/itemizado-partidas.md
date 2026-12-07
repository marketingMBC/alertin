# Glosario · Itemizado de partidas y presupuesto de edificación
Fecha: 2026-11-27 · Autor: NIA · Investigador para Bimy · Ficha: `fichas/oficio/itemizado-partidas.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso de obra en Chile sin fuente escrita verificada. No repite términos ya definidos en otros glosarios (partida, itemizado, APU, EETT, cubicar/cubicación, suma alzada, serie de precios unitarios, estado de pago, ITO, retención).

## Estructura del presupuesto
- **título (capítulo)**: agrupación de primer nivel del itemizado (Obras preliminares, Obra gruesa, Terminaciones, Instalaciones, Obras exteriores); su suma es el «precio parcial». [V secundaria] Mineduc, «Cubicación de materiales e insumos», 27-nov-2026.
- **subpartida**: partida hija dentro de otra (ej. 2.5.1 dentro de 2.5); en Metabuild BIM es una fila de `partidas` con `parent_id`. [V] ITC MINVU Res. Ex. 6.624; migración 0008, 27-nov-2026.
- **importe**: cantidad × precio unitario de una partida. [V secundaria] Mineduc, 27-nov-2026.
- **precio parcial**: suma de importes de un título. [V secundaria] Mineduc, 27-nov-2026.
- **costo directo (CD)**: suma de los importes de todas las partidas de obra, antes de gastos generales y utilidades. [V] Res. Ex. 6.624 A.6, LeyChile, 27-nov-2026.
- **gastos generales (GG)**: costos de la empresa y de la obra que no son de una partida (profesionales, administración, garantías, seguros, ensayos, consumos); el MOP exige presentarlos desglosados y aparte de la utilidad. [V] DS 75 MOP art. 76, 27-nov-2026.
- **utilidades**: margen del contratista sobre el costo, se presenta separado de GG. [V] DS 75 art. 76; Res. Ex. 6.624 A.6, 27-nov-2026.
- **neto / subtotal**: CD + GG + utilidades, antes de IVA. [V] Res. Ex. 6.624 A.6, 27-nov-2026.
- **presupuesto oficial**: estudio detallado de cantidades, precios unitarios y precio total que hace el mandante público (MOP), sin IVA. [V] DS 75 art. 4 n.º 24, 27-nov-2026.
- **presupuesto estimativo**: costo preliminar aproximado previsto por el MOP, sin IVA. [V] DS 75 art. 4 n.º 23, 27-nov-2026.
- **presupuesto compensado**: ajuste de los PU de la oferta aplicando a cada partida del presupuesto oficial la razón oferta total / presupuesto oficial. [V] DS 75 art. 4 n.º 32, 27-nov-2026.
- **partidas faltantes u omitidas / no consultadas**: título al final del itemizado con lo que EETT o planos no incluyeron y el cubicador detectó. [V secundaria] Mineduc, 27-nov-2026.
- **cuenta de costo**: código contable de una partida para sumar costos; en el catálogo de Metabuild BIM el código de partida ES la cuenta (ej. C.02), con la letra de la especialidad A-J. [V] `catalogo-clasificador.js`, 27-nov-2026.
- **qty_total**: en Metabuild BIM, la cubicación de contrato de una partida; no es costo. [V] migración 0008, 27-nov-2026.

## Unidades y cubicación
- **ml (metro lineal)**: forma chilena de escribir metro de longitud en itemizados (cañerías, guardapolvos, cierros). [I] uso de obra.
- **gl (global)**: unidad que valoriza una partida como un todo sin cantidad; NCh 353 la trata como restringida porque no permite medir ni cobrar por avance. [V secundaria] Mineduc paráfrasis NCh 353, 27-nov-2026.
- **un / pza / pla**: unidad, pieza, placa. [V secundaria] Mineduc paráfrasis NCh 353, 27-nov-2026.
- **medida en banco**: volumen de excavación medido en terreno natural sin remover. [V secundaria] Mineduc, 27-nov-2026.
- **esponjamiento**: aumento de volumen del suelo al excavarlo (tabla de 10 % a 50 % según terreno); se aplica al retiro de excedentes. [V secundaria] Mineduc paráfrasis NCh 353, 27-nov-2026.
- **pérdida**: porcentaje de material que se desperdicia; va en el APU, nunca en la cubicación. [V secundaria] Mineduc, 27-nov-2026.
- **cuadro de cubicaciones**: planilla de respaldo de las cantidades (fecha, planos, autor, revisor, versión); SERVIU puede pedirlo para movimiento de tierras. [V] Res. Ex. 6.624 A.6; Mineduc, 27-nov-2026.
- **descuento de vanos**: regla de cuánto de un vano se resta según partida y tamaño (pintura, albañilería, cerámica, tabiques). [V secundaria] Mineduc paráfrasis NCh 353, 27-nov-2026.
- **NCh 353 Of2000**: norma «Construcción - Cubicación de obras de edificación - Requisitos»; reemplazó «Mensuras en obras de edificación» de 1963. [V metadatos] Mineduc, 27-nov-2026.
- **NCh 1156**: norma de ordenación y designación de partidas de las especificaciones técnicas (edición 1999, en partes). [V metadatos, secundaria] studylib vía buscador, 27-nov-2026.
- **planilla de fierro**: despiece de armaduras por diámetro y largo de donde sale la enfierradura en kg. [I] uso de obra.
- **obra vendida**: partida subcontratada con suministro y mano de obra a precio cerrado (típico en fierro). [V secundaria] Mineduc, 27-nov-2026.

## Contratos y variaciones
- **aumento o disminución de obras**: cambio de las cantidades de obra que indicó el mandante en la licitación. [V] DS 75 art. 4 n.º 33, 27-nov-2026.
- **obras nuevas o extraordinarias**: obras que se agregan al proyecto para terminarlo mejor; si no hay acuerdo de precio y hay urgencia, MOP paga gastos directos + 30 %, con tope de 30 % del contrato. [V] DS 75 art. 4 n.º 34 y art. 105, 27-nov-2026.
- **ITC (Itemizado Técnico de Construcción)**: instrumento MINVU que fija requisitos técnicos mínimos por partida para proyectos DS 49; no es un presupuesto con precios. [V] Res. Ex. 6.624/2016, 27-nov-2026.
- **itemizado técnico regional**: versión de un ITC aprobada por la SEREMI a pedido del SERVIU, con el mismo formato y correlación del nacional y sin aumentar costos. [V] Res. Ex. 6.624 resuelvo 4, 27-nov-2026.

## BIM e IFC
- **Qto (quantity set)**: conjunto estándar de cantidades base de un elemento IFC (ej. Qto_WallBaseQuantities: Length, Height, NetSideArea, NetVolume, NetWeight). [V] buildingSMART IFC 4.3 psd, 27-nov-2026.
- **NetVolume / GrossVolume**: volumen neto (descontados vanos y aberturas) y bruto de un elemento en IFC; la regla de vanos no coincide con NCh 353. [V] buildingSMART psd; diferencia [I].
- **IfcClassificationReference**: referencia a un sistema de clasificación (o a un código de partida) asociada a elementos o tipos IFC; es la vía estándar para amarrar elemento y partida. [I] esquema IFC, no verificado en esta sesión.
- **cantidad estimada (Metabuild BIM)**: cantidad sacada de la caja envolvente cuando el modelo no trae Qto; no es cubicación. [V] `docs/CATALOGO-MODELO.md`, 27-nov-2026.
- **X.00 «Sin partida (revisar)»**: cuenta del catálogo de Metabuild BIM para elementos que no se pueden clasificar sin adivinar. [V] `catalogo-clasificador.js`, 27-nov-2026.
