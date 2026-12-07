# Gastos generales, utilidades e imprevistos: desglose, pago y mayor permanencia
Área: oficio · Fecha: 2026-11-27 · Confianza: media (alta en las reglas MOP y SERVIU leídas en la fuente; baja en los rangos «típicos» de mercado, que no tienen fuente primaria)

Convención: [V] leído en la fuente, con fecha · [I] inferido, cálculo propio o práctica de obra sin fuente escrita verificada. No repite lo que ya está en `fichas/oficio/itemizado-partidas.md` (estructura del itemizado, APU, columnas, totalización), `fichas/oficio/estados-de-pago-ito.md` (mecánica del EP, multas, retenciones), `fichas/inmobiliario/contratos-construccion-suma-alzada-codigo-civil.md` (suma alzada, CC 2003, aumentos 35 %) ni `costos-construccion-indices.md` (reajuste, IPC, polinómico): acá se enlazan.

## En una frase
El precio de una obra en Chile se arma como **costo directo (CD) + gastos generales (GG) + utilidades = neto, + IVA 19 % = total**; los GG son el costo de mantener la obra y la empresa andando mientras dure el contrato, por eso **dependen del plazo** y son lo primero que se pierde cuando la obra se alarga, y la ley pública los indemniza con reglas muy distintas según el mandante: **MOP 12 % prorrata del plazo** (si las bases callan) y **SERVIU 0,5 por mil diario del monto inicial**.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Qué es GG.** SERVIU lo define como «aquellos gastos directos de obra no imputables a partidas específicas de la construcción» (DS 236/2002 V. y U., art. 2) [V, MINVU texto actualizado, leído 27-nov-2026]. La literatura chilena los parte en **GG de obra** (administración en terreno) y **GG de oficina central** (la parte proporcional de la empresa), y en **fijos** (no dependen del plazo: estudio de la propuesta, compra única de andamios) y **variables** (dependen del plazo: sueldos del staff, arriendos, garantías y seguros que se renuevan) [V T2, Jara 2019, memoria USM, cap. 2].
2. **Utilidad** es el margen de la constructora; MOP exige que la oferta traiga **GG desglosados detalladamente y utilidades por separado** (DS 75 MOP, art. 76 n.º 2) [V, LeyChile idNorma 233103, versión 27-feb-2026].
3. **Imprevistos** no son una categoría reglamentaria: no aparecen ni en DS 75 ni en DS 236 ni en las Bases CChC 1999 como partida [V búsqueda en los tres textos, 27-nov-2026]. En privado se suelen cargar como % dentro de GG o como reserva de la constructora [I]. En obra pública lo imprevisto se paga por aumentos de obra u obras extraordinarias, no por una partida de imprevistos [I con base en DS 75 arts. 105-106].
4. **IVA**: los contratos generales de construcción están gravados (DL 825, art. 8 letra e) con tasa 19 % (art. 14) [V, LeyChile idNorma 6369, versión 5-feb-2026]; va **encima** de CD + GG + utilidad. Exención para vivienda financiada con subsidio MINVU (art. 12 letra F) [V]. El crédito especial a constructoras (CEEC) está en su propia ficha.
5. **Cómo se cobran los GG.** Lo habitual es que se carguen en cada estado de pago **en proporción al costo directo avanzado** [V T2, Jara 2019, resumen]. En MOP y SERVIU el EP valora obra ejecutada con los precios del contrato (presupuesto compensado), así que GG y utilidad viajan dentro de esos precios y se pagan **según avance físico, no según tiempo** [V: DS 236 art. 114; DS 75 art. 4 n.º 32 y art. 154; la inferencia de que GG «viajan» dentro del precio es [I]]. Consecuencia: si la obra se atrasa, el gasto mensual en GG sigue y el cobro baja. Ese es el «hoyo de GG».
6. **Mayor permanencia en obra = mayores GG por aumento de plazo**, y el derecho depende de **por qué** se alargó la obra:
   - **MOP**: solo por materiales fiscales que llegan tarde (art. 145) o modificación del programa ordenada por la Dirección (art. 146); se indemnizan «los mayores gastos generales proporcionales al aumento de plazo» y, **en el silencio de las bases, la partida GG = 12 % del valor total de la propuesta**, proporcional al aumento sobre el plazo inicial, reajustado por art. 108 (art. 147) [V]. No procede cuando el aumento de plazo viene de otras causales del reglamento (art. 146 inc. final) [V].
   - **SERVIU**: por materiales del SERVIU, modificación del programa o falta de entrega de terreno o planos (arts. 88, 89, 92) se paga **0,5 por mil del monto inicial del contrato por cada día de mayor plazo**, actualizado por UF (art. 90) [V, iura.cl con fuente BCN, leído 27-nov-2026]. Las **ampliaciones de plazo por aumento de obras dan reajuste pero no mayores GG** (art. 82 inc. final) [V].
   - **Privado**: lo que diga el contrato. Las Bases CChC 1999 suman al precio los costos de prórrogas por causas del mandante (cl. 6.4, 40.2, 42.1) y ajustan GG y utilidad cuando el saldo neto de modificaciones supera el 10 % del precio efectivo (cl. 52.3) [V T2, texto en Law Insider; no hay versión vigente en cchc.cl].
7. **El reclamo se pierde por plazo, no por fondo.** SERVIU: atrasos parciales > 5 % del programa por fuerza mayor o caso fortuito se justifican por escrito **antes de 30 días** desde el atraso, «transcurrido dicho plazo no se aceptará justificación alguna» (DS 236 art. 82) [V]. En todos los regímenes, si el hecho no está en el libro de obra a tiempo, no existe [I].

## Detalle técnico

### 1. Estructura del precio y de los GG
| Capa | Qué incluye | Fuente |
|---|---|---|
| Costo directo | Materiales, mano de obra directa (obreros), equipos y subcontratos imputables a partidas | [V T2, Jara 2019: «los pagos al personal obrero constituyen el costo directo»] |
| GG de obra (variables) | Sueldos y leyes sociales del staff de terreno: administrador de obra, jefe de terreno, oficina técnica, calidad, prevencionista, topógrafo, capataces, bodeguero, administrativo; consumos (luz, agua, internet, teléfono); baños químicos, duchas, transporte de personal, alimentación; equipos de uso general (grúa, alzaprimas, topografía, herramientas menores) | [V T2, Jara 2019, §2.2] |
| GG financieros | Costo de boletas de garantía y pólizas (fiel cumplimiento, anticipo), intereses, seguros de obra | [V T2, Jara 2019, §2.2 y 2.4.2.3] |
| GG de oficina central | Proporción de gerencia, compras, contabilidad, legal, estudio de propuestas | [V T2, Jara 2019, §2.2] |
| Utilidad | Margen; se informa aparte | DS 75 art. 76 [V] |
| IVA 19 % | Sobre el neto | DL 825 arts. 8 e) y 14 [V] |

Listas contractuales de GG en bases de servicios de salud (citadas por Jara 2019, §5.3): intereses de capital; sueldos y leyes sociales del personal administrativo; consumos; amortización de herramientas y maquinaria; movilización, pasajes y viáticos; fletes, repuestos, reparaciones, **ensayos**, hurtos o extravío de materiales; **parte proporcional de oficina central**; derechos municipales del permiso de edificación; y la exigencia de **adjuntar la justificación de los GG ofertados** junto a los APU [V T2]. Esto muestra que «ensayos», «hurtos» y «permiso de edificación» pueden ser GG o partida según las bases: hay que leerlas.

Costos que el reglamento fija y que terminan en GG:
| Concepto | MOP (DS 75) | SERVIU (DS 236) |
|---|---|---|
| Garantía de fiel cumplimiento | 3 % del contrato (obras mayores, vigencia plazo + 24 meses) o 5 % (obras menores, plazo + 18 meses), en UF (art. 96) [V] | Boleta 3 % a 5 % del contrato según bases, vigencia plazo + 30 días (art. 50) [V] |
| Responsabilidad a terceros | — | Póliza 3 % del contrato hasta recepción (art. 51) [V] |
| Garantía por oferta baja | — | Boleta adicional si la oferta está > 15 % bajo el presupuesto oficial, por la diferencia (art. 52) [V] |
| Seguro de obra | Si las bases lo piden, cubrir permanentemente ≥ 80 % del valor; puede exigir la póliza para cursar el EP (art. 150) [V] | Según bases [I] |
| Ensayos | Según bases [I] | Ensayos pedidos por la ITO a otro laboratorio: de cargo del contratista hasta 0,5 % del valor de la oferta; sobre eso, del SERVIU salvo mala ejecución (art. 84) [V] |
| Garantía de anticipo | Anticipo ≤ 50 % del contrato sin pro forma, caucionado con vigencia plazo + 6 meses (art. 157) [V] | Según bases [I] |

Con aumento de plazo, las garantías deben extenderse a la nueva fecha y renovarse antes de 30 días de su vencimiento, o la Dirección puede hacerlas efectivas (DS 75 art. 96) [V]: es un GG variable que crece con la permanencia.

### 2. Porcentajes «típicos»
- **Única cifra reglamentaria**: MOP presume **GG = 12 % del valor total de la propuesta** cuando las bases callan, solo para calcular la indemnización del art. 147 [V]. No es un tope ni un piso para la oferta.
- **Obras extraordinarias MOP sin acuerdo de precio**: gastos directos comprobados + **30 % por GG y utilidad juntos**, con tope del 30 % del contrato inicial (art. 105) [V]. Da una idea del orden de magnitud que el MOP considera razonable para GG + utilidad sobre el directo [I].
- **SERVIU 0,5 ‰ diario** equivale a ~1,5 % del monto inicial por mes de mayor plazo, ~18 % por año [I, cálculo propio].
- **Rangos de mercado por tipo de obra (edificación, vivienda social, obras civiles)**: **no encontré fuente primaria ni de la CChC con rangos publicados** (búsqueda del 27-nov-2026 cortada por cupo; OpenAlex sin cupo). Como referencia de práctica, en edificación privada chilena se ven GG del orden de 10-20 % del CD y utilidades de 5-10 % [I, sin fuente: no usar hacia afuera]. Alertín debe responder «depende del plazo y la dotación; revise el desglose del oferente» antes que dar un número.

### 3. Cálculo de la indemnización por mayor permanencia
| | MOP (DS 75 art. 147) | SERVIU (DS 236 art. 90) |
|---|---|---|
| Causales | Art. 145 (materiales fiscales), art. 146 (modificación del programa por la Dirección); también paralización ordenada por la Dirección (art. 148) | Art. 88 (materiales SERVIU), 89 (modificación del programa por circunstancias especiales, sin culpa del contratista), 92 (terreno o planos no entregados); paralización ≤ 2 meses (art. 91) |
| Base | Valor total de la propuesta × % GG de las bases (12 % si callan) | Monto inicial del contrato |
| Fórmula | GG × (días de aumento / plazo inicial) | 0,0005 × monto inicial × días de aumento |
| Actualización | Reajuste art. 108 entre el mes anterior a la apertura y el mes anterior al EP de la indemnización | Variación UF hasta el pago |
| Por etapas | — | Sobre el valor de la etapa o sector |
| No procede | Aumentos por otras causales del reglamento (art. 146) | Ampliación por aumento de obras (art. 82); caso fortuito puro (dictamen 30.962/2018) |

Ejemplo [I, cálculo propio]: contrato $1.000 MM neto, plazo 300 días, aumento de 60 días por causa del mandante. MOP con bases mudas: 12 % × 1.000 × 60/300 = **$24 MM** + reajuste. SERVIU: 0,0005 × 1.000 × 60 = **$30 MM** en UF. Con plazo de 120 días, el MOP pagaría 12 % × 1.000 × 60/120 = $60 MM y el SERVIU seguiría en $30 MM: la regla MOP favorece obras cortas, la SERVIU obras largas.

Jurisprudencia:
- **CGR dictamen 30.966 de 14-dic-2018** (fecha del índice; el cuerpo dice «13-XII-2018») (SERVIU O'Higgins, Constructora Larraín Prieto Risopatrón, edificio SERVIU-SEREMI; aumento de 104 días) [corregido vuelta5: precisión de fecha y caso, texto leído 27-nov-2026]: la base del 0,5 ‰ es el monto inicial **excluido IVA y valores pro forma**, pero **incluye GG y utilidades** ofertados; el SERVIU no puede calcularlo sobre el costo directo. La regla MOP del % de GG no se aplica a SERVIU [V, contraloria.cl ficha del dictamen, leído 27-nov-2026; texto en Jara 2019 §6.1].
- **CGR dictamen 30.962 de 14-dic-2018** (Fapisa, pavimentos participativos): un hallazgo arqueológico es caso fortuito y da plazo **sin** GG; pero la **demora del SERVIU** en obtener la autorización del Consejo de Monumentos Nacionales no es caso fortuito y sí da mayores GG por ese lapso (arts. 89-90) [V, contraloria.cl, leído 27-nov-2026].
- **Corte Suprema rol 33.634-2015** (OHL, Hospital Militar, MOP, suma alzada): que el contrato sea a suma alzada no obliga al contratista a absorber mayores costos por incumplimientos del mandante; rige la reparación integral con el límite del CC art. 1558; plazo extendido 69 % (586 días) por cinco convenios; se condenó al Fisco a **251.824,49 UF** por mayores GG de construcción y de equipamiento y costos financieros. Las renuncias en los convenios cubrían precios y cubicaciones, **no** sobrestadía, porque el contratista dejó reserva expresa [V T2, transcrito en Jara 2019 §6.3; no leído en pjud].

### 4. Término y disminuciones (relación con GG y utilidad)
- **MOP término anticipado por conveniencia**: indemnización única de P % del valor líquido de la disminución, P = 15 − 12 × (VLD/VC), sin valores pro forma (art. 148) [V]. Compensa GG y utilidad no percibidos [I].
- **SERVIU supresiones**: si el contrato actualizado se reduce más de 20 %, se paga 10 % del exceso sobre ese 20 % (art. 103) [V].
- **SERVIU aumentos de obra**: hasta 10 % (Director), 20 % (Seremi) o 35 % (Ministro/Subsecretario), a precios unitarios compensados, con **plazo proporcional** y reprogramación financiera en 7 días hábiles (art. 103) [V]. El plazo proporcional ya trae los GG dentro del precio unitario: por eso el art. 82 niega GG extra [I].

## Cómo lo usa Alertín en obra
Preguntas que podrá responder:
- «¿Qué entra en gastos generales?» → tabla §1, con aviso de leer las bases (ensayos, permiso, aseo pueden ser partida o GG).
- «Nos alargaron 45 días por planos atrasados del SERVIU, ¿cuánto cobramos?» → 0,0005 × monto inicial (con GG y utilidad, sin IVA ni pro forma) × 45, en UF (art. 90-92, dictamen 30.966).
- «El MOP nos dio 60 días por aumento de obras, ¿pedimos GG?» → Por art. 147 no (solo causales 145-146); el plazo por aumento va con el precio de esa obra. Si hubo además modificación del programa ordenada por la Dirección, separar los días por causal.
- «¿El hallazgo arqueológico da GG?» → El hallazgo no (caso fortuito); la demora del mandante en destrabarlo sí (dictamen 30.962).

Alertas que podrá dar (con datos de avance, plazo y costos):
1. **Hoyo de GG**: avance físico acumulado < avance de plazo transcurrido. Si los GG se cobran prorrata del CD, el GG cobrado = %GG × CD avanzado y el gastado ≈ GG mensual × meses. Alerta si (gastado − cobrado) > 10 % del GG presupuestado [I, umbral propuesto].
2. **Burn rate de GG**: GG mensual real vs GG ofertado / meses de plazo. Si al 50 % del plazo se gastó > 60 % del GG total, alerta [I].
3. **Plazo de reclamo**: al registrar un atraso por causa del mandante o fuerza mayor en un contrato SERVIU, cuenta regresiva de 30 días para la justificación escrita (art. 82) y recordatorio de anotarlo en el libro de obra.
4. **Garantías y pólizas por vencer**: con aumento de plazo, fecha nueva de vigencia de boletas (DS 75 art. 96: renovar antes de 30 días del vencimiento o la Dirección puede cobrarla) [V].
5. **Separación por causal**: si una misma ampliación mezcla aumento de obras y causa del mandante, pedir que la resolución separe los días, porque solo una parte da GG.
6. **Base de cálculo mal hecha**: si el mandante SERVIU calcula sobre el costo directo, citar dictamen 30.966.
7. **Dotación vs oferta**: staff en planilla de obra vs organigrama ofertado; un staff menor puede ser causal de observación, uno mayor es GG no cobrado [I].

## Errores comunes y trampas
- **Creer que toda ampliación de plazo paga GG.** SERVIU: aumento de obras, no (art. 82). MOP: solo causales 145-146 y paralización (art. 148). Caso fortuito puro: plazo sí, plata no.
- **Usar la regla MOP en un contrato SERVIU o al revés.** La CGR lo dijo expresamente en 30.966/2018.
- **Calcular el 0,5 ‰ sobre el costo directo.** La base incluye GG y utilidad; solo se excluyen IVA y pro forma.
- **El 12 % MOP no es «el GG normal»**: es un supuesto supletorio para indemnizar si las bases no fijan otro.
- **Firmar el convenio modificatorio con renuncia amplia.** En OHL la reserva expresa de sobrestadía salvó el reclamo; sin reserva se puede perder [I a partir del caso].
- **Confundir «imprevistos» con GG.** No hay partida reglamentaria de imprevistos; meterlos como GG infla el GG que después se usa como base de indemnización o se ve como sobreprecio [I].
- **Instalación de faena**: si va como partida global, se cobra adelante con el avance; si va dentro de GG, se cobra prorrata y financia la constructora [I].
- **Reclamar sin libro de obra ni plazo**: la justificación tardía (> 30 días SERVIU) es inadmisible.
- **Rango «típico» sin fuente**: no hay cifra pública chilena de GG por tipo de obra; no inventar una.

## Fuentes (URL, fecha de consulta)
1. DS 75/2004 MOP, Reglamento para Contratos de Obras Públicas, arts. 4, 76, 96, 105, 106, 108, 145-148, 150, 154, 157. LeyChile idNorma 233103, versión 27-feb-2026. https://www.bcn.cl/leychile/navegar?idNorma=233103 (XML obtxml, 27-nov-2026) [T1].
2. DS 236/2002 V. y U., Bases Generales Reglamentarias de Contratación de Obras para los SERVIU, arts. 2, 50-52, 82, 84, 86, 88-92, 103, 114. Texto actualizado MINVU (24-abr-2009) https://www.minvu.gob.cl/wp-content/uploads/2019/05/DS_236_02_ACT_24_04_09.pdf y arts. 50-52, 82, 90, 103, 114 contrastados en https://iura.cl/dto-236-minvu/90 (fuente BCN), 27-nov-2026 [T1; iura es espejo].
3. DL 825, Ley sobre Impuesto a las Ventas y Servicios, arts. 8 e), 12 F, 14. LeyChile idNorma 6369, versión 5-feb-2026, 27-nov-2026 [T1].
4. Contraloría General, dictámenes 030966N18 y 030962N18, 14-dic-2018. https://www.contraloria.cl/pdfbuscador/dictamenes/030966N18/html y /030962N18/html, 27-nov-2026 [T1].
5. Jara Valenzuela, V. (2019). «Análisis de los criterios utilizados para el pago de mayores gastos generales en contratos de construcción». Memoria de Constructor Civil, UTFSM. https://repositorio.usm.cl/bitstreams/504a401f-43db-4e46-843c-6ac27f6dcc93/download, 27-nov-2026 [T2; transcribe bases de servicios de salud, dictámenes y CS rol 33.634-2015].
6. Cámara Chilena de la Construcción (1999). Bases Generales de Contratación para Obras de Construcción y Montajes, cl. 1.1, 6.4, 40.2, 42.1, 52.3, 57, 60. https://www.lawinsider.com/es/contracts/bJKFSnK3eqK, 27-nov-2026 [T2, copia de terceros].

No verificado: rangos de GG y utilidad por tipo de obra; sentencia CS 33.634-2015 en pjud.cl; vigencia de las Bases CChC 1999; si existe modificación del DS 236 posterior a 2009 que toque arts. 82 o 90 (iura los marca «sin modificaciones», pero usa «FTO» en vez de «I.T.O.», señal de alguna modificación de vocabulario).

## Temas nuevos que abrió esta ficha (para el backlog)
- `ampliacion-plazo-reclamo-libro-obra` — cómo se documenta y tramita una ampliación de plazo (MOP, SERVIU, privado), plazos de aviso y separación por causal.
- `convenios-modificatorios-renuncias-reservas` — renuncias y reservas de derechos en convenios MOP/SERVIU (caso OHL).
- `garantias-boletas-polizas-obra` — boletas, pólizas de caución, vigencias y renovaciones por tipo de mandante.
- `termino-anticipado-indemnizacion-obra-publica` — fórmula P del art. 148 DS 75 y art. 103 DS 236.
- `ds236-serviu-bases-generales` — ficha del reglamento SERVIU completo y sus modificaciones posteriores a 2009.
