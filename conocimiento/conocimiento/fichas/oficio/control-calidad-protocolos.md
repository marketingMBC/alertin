# Control de calidad en obra en Chile: plan de calidad, PIE, protocolos por partida, no conformidades, laboratorios MINVU, tolerancias CDT, ITO y evidencia digital ligada a IFC/BCF
Área: oficio · Fecha: 2026-11-27 · Confianza: media-alta (marco legal LGUC 143 y OGUC 1.2.7-1.2.9, 1.3.2, 5.2.6 y 5.5.1 leído en LeyChile; Registro de Laboratorios, Manual de Control de Calidad de Obra MINVU 2018, Manual ITO MINVU 2007, Código de Pavimentación MINVU 2018 y Manual de Tolerancias CDT 2018 leídos en PDF oficial; BCF 3.0 leído en el esquema de buildingSMART. Van [I]: estructura típica del PIE y puntos H/W, flujo de no conformidades ISO 9001, soldadura, adopción de ISO 9001 en constructoras y apps de terreno)

Convención: [V] leído en la fuente citada el 27-nov-2026 · [I] inferido, práctica de obra o conocimiento técnico sin fuente escrita leída hoy · «(vendedor)» = afirmación de proveedor. Normas NCh: solo número, título y lo que repiten documentos públicos MINVU/CDT; no se copia texto del INN.
No repite: probetas, cono, curado y aceptación de hormigón (`fichas/oficio/moldajes-y-hormigon.md`); responsabilidad 10/5/3 años y repetición (`fichas/normativa/ley-20016-responsabilidad-calidad.md`); estados de pago y rol contractual del ITO (`fichas/oficio/estados-de-pago-ito.md`).

## En una frase
En Chile el control de calidad de una obra es una obligación legal del constructor (LGUC art. 143, OGUC 1.2.9) que se materializa en un documento de «medidas de gestión y control de calidad» guardado en obra, un plan de ensayos hecho por laboratorios inscritos en el registro del MINVU (OGUC 5.5.1), protocolos o cartillas por partida firmados por quien ejecuta y por quien recibe, y un registro de no conformidades cerrado con evidencia; todo eso es la prueba con que la constructora se defiende durante 10 años.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El plan de calidad es obligatorio por ley, aunque la ley no lo llame así** [V, LGUC art. 143, LeyChile idNorma 13560, leído 27-nov-2026]: el constructor debe velar por que se adopten «medidas de gestión y control de calidad», registradas en un documento que se mantiene en la obra «a disposición de los profesionales competentes, del inspector técnico de obra (ITO) y de los inspectores de la DOM»; al terminar presenta una **declaración jurada** de que se aplicaron. Contenido mínimo legal: medidas técnicas y de seguridad para construcción, demolición y excavación; **ensayes y certificaciones obligatorios**; autorizaciones especiales; mitigación de ruido y polvo; lugares de acopio; aseo de obra y espacio público; programa de trabajo y horarios.
2. **Quién responde** [V, OGUC 1.2.8 y 1.2.9, LeyChile idNorma 8201, versión 2026-10-02]: el constructor (o la empresa o profesional distinto contratado por el propietario) adopta las medidas y al final **informa y certifica** a la DOM que se cumplieron; la persona jurídica que preste ese servicio responde **solidariamente** con el constructor. El ITO fiscaliza que la obra se ejecute conforme a normas y permiso, debe ser **independiente del constructor** y responde **subsidiariamente**.
3. **Sin el informe de calidad no hay recepción** [V, OGUC 5.2.6 n.º 1]: la recepción definitiva exige el «informe del constructor [...] en que se detallen las medidas de gestión y de control de calidad adoptadas durante la obra y la certificación de su cumplimiento», incluidas las exigencias de faenas del art. 5.8.3. Durante toda la obra, el legajo de antecedentes, el Libro de Obras y el documento de medidas de gestión y control de calidad se mantienen **en la obra** a disposición de profesionales e inspectores DOM (OGUC 5.1.16); al cierre, Libro de Obras y medidas de calidad se presentan a la DOM (OGUC 1.6.7 y 5.1.8, según el procedimiento) [V].
4. **Los ensayos de materiales los hace un laboratorio inscrito en el MINVU, no cualquiera** [V, OGUC 5.5.1]: «El control de calidad de los materiales [...] será obligatorio y lo efectuarán los Laboratorios de Control Técnico de Calidad de Construcción que estén inscritos en el Registro Oficial [...] del MINVU, según el decreto N.º 10 [...] del 15.01.02». Para inscribirse el laboratorio debe estar **acreditado por el INN** bajo NCh-ISO 17025 en todos los ensayos mínimos del área [V, folleto MINVU Registro de Laboratorios, ene-2023].
5. **ITO independiente obligatorio en edificios de uso público** [V, LGUC art. 143 inc. final; OGUC 1.3.2 n.º 8]: debe estar inscrito en el Registro de ITO del MINVU (creado por la **Ley 20.703**, D.O. 5-nov-2013); la Circular DDU 273 (25-ago-2014) dice que la contratación es obligatoria aunque el reglamento del registro no esté operativo [V, portal Proveedores Técnicos MINVU, leído 27-nov-2026]. La falta de ITO o de revisor independiente en uso público es infracción sancionable con multa (OGUC 1.3.2 n.º 8).
6. **El método oficial de inspección es autocontrol fiscalizado** [V, MINVU Manual de Inspección Técnica de Obras, 2.ª ed. nov-2007, sección 6.2.1]: el contratista llena una **cartilla de control** por partida (autocontrol) y la ITO hace **inspección selectiva** sobre unidades distintas cada vez; resultado: recepción conforme, rechazada o con observaciones; en obras MINVU/SERVIU la solicitud y respuesta van por el **Libro de Inspección** [corregido 28-nov, ver manual-ito-minvu-autocontrol-cartillas].
7. **Tolerancias de referencia: Manual de Tolerancias para Edificaciones de la CDT** (Documento Técnico N.º 42, 3.ª ed., mayo 2018) [V]; **las EETT del proyecto prevalecen** sobre el manual, y conviene acordar tolerancia y método de medición antes de ejecutar.
8. **La defensa es documental**: protocolo firmado + foto fechada y ubicada + informe de laboratorio + no conformidad cerrada. Sin eso, el defecto que aparece en postventa se presume de ejecución (ver ficha Ley 20.016) [I].

## Detalle técnico

### 1. Arquitectura del sistema de calidad de una obra (cómo se arma en la práctica)

| Pieza | Qué es | Base | Quién la hace / firma |
|---|---|---|---|
| Documento de medidas de gestión y control de calidad («plan de calidad de la obra», PAC o PCO según la empresa) | Plan con organización de calidad, partidas a controlar, ensayos, procedimientos, registros, control de documentos y planos vigentes, gestión de proveedores y subcontratos | LGUC 143; OGUC 1.2.9 [V] · nombres PAC/PCO [I] | Constructor a cargo (profesional de obra o jefe de calidad); se deja en obra |
| Programa de control de calidad (P.8) + lista de actividades de autocontrol | Lista de partidas con cartilla | Manual ITO MINVU, 5.3.2.8 y 6.2.1 [V] | ITO lo configura con el proyecto; el contratista lo aplica |
| **PIE / plan de inspección y ensayo** (en inglés ITP) | Matriz por partida: qué se verifica, criterio de aceptación, método, frecuencia, registro y punto de control (H, W, R) | [I] práctica de obra industrial y minera chilena; el equivalente MINVU para ensayos es el **Plan de Ensayos de Laboratorio P.6** [V] | Calidad de la constructora; lo aprueba el mandante o ITO |
| Plan de ensayos de laboratorio (P.6) | Material o elemento, tipo de ensayo, norma NCh, frecuencia, observaciones; los materiales con sello de calidad o certificado no requieren ensayo probatorio | Manual ITO MINVU 5.3.2.6 [V] | ITO con el contratista si las bases no lo definen |
| Protocolo / cartilla de control por partida | Checklist con casilleros de cumplimiento, responsable, firma, y casilleros exclusivos de la ITO | Manual ITO 6.2.1.1 [V]; Manual de Control de Calidad MINVU 2018 introducción [V] | Ejecuta y firma el contratista (capataz o supervisor y encargado de obra); recibe y firma la ITO con fecha |
| Registro de no conformidades (RNC) y acciones correctivas | Desviación, causa, disposición (reparar, aceptar con concesión, demoler), acción correctiva, verificación de cierre | [I] ISO 9001:2015 cl. 8.7 y 10.2; el Manual ITO usa «no conformidad» = casillero vacío hasta cumplir [V] | Jefe de calidad abre; el responsable de la partida corrige; el profesional o ITO cierra |
| Cuadro resumen de controles | Matriz unidad × partida con lo recibido y lo inspeccionado selectivamente | Manual ITO 6.2.1.1 h) [V] | ITO |
| Dossier o carpeta de calidad final | Protocolos, certificados de materiales, informes de laboratorio, RNC cerradas, planos as-built | OGUC 5.2.6 n.º 1 (informe y certificación) [V]; contenido del dossier [I] | Constructor; respalda la declaración jurada |

**Puntos de control del PIE** [I, práctica]: **H (hold, punto de detención)**: no se avanza sin liberación firmada (ej.: enfierradura antes de hormigonar, prueba de presión antes de tapar); **W (witness, punto de presencia)**: se avisa con anticipación y se ejecuta aunque la ITO no llegue; **R (revisión documental)**: certificados, informes; **S (supervisión)** por muestreo. El Manual ITO MINVU expresa lo mismo sin siglas: la ITO recibe una partida «para autorizar de este modo la iniciación de la siguiente actividad» [V, 6.2.1.1 f)].

### 2. Quién firma qué (cadena típica en edificación privada) [I, práctica, salvo lo marcado]

| Nivel | Rol | Firma |
|---|---|---|
| 1. Ejecución | Capataz o jefe de cuadrilla del subcontrato | Autocontrol de su partida (marca casilleros, «Vº Bº») |
| 2. Verificación | Supervisor o jefe de terreno de la constructora; en obras grandes, **jefe o encargado de calidad** independiente de producción | Revisa en terreno, mide, saca foto, firma el protocolo como constructor |
| 3. Liberación | **ITO** (del mandante o inmobiliaria; en uso público, inscrito y obligatorio) | Inspección selectiva; firma con **fecha**, anota en Libro de Obras [V, Manual ITO 6.2.1.1 g)] |
| 4. Especialistas | Calculista, mecánico de suelos, proyectistas MEP | Visan lo que la EETT les reserva: sello de excavación, cambios de armadura, reparación de hormigón defectuoso («pedir procedimiento al ingeniero proyectista») [V, Manual Control de Calidad MINVU 2018, 3.2.9] |
| 5. Laboratorio | Laboratorio inscrito MINVU | Informe de ensayo con número de rol, área y norma [V OGUC 5.5.1; I formato] |

Regla del Manual ITO [V, 6.2.1.1 e)]: al pedir la recepción por **Libro de Inspección** (no por el Libro de Obras) [corregido 28-nov, ver manual-ito-minvu-autocontrol-cartillas], la cartilla va con número de hoja, nombre del responsable que verificó y firma del encargado de obra, **sin fecha**; la fecha la pone la ITO al recibir. Si en recepciones futuras se repiten las mismas observaciones, la ITO rechaza de plano.

### 3. Protocolos por partida: qué se revisa (hormigón armado, según el Manual de Control de Calidad de Obra MINVU 2018)
[V, MINVU-DITEC, «Manual de Control de Calidad de Obra», Serie 3 vol. 3, feb-2018, elaborado con el Instituto de la Construcción, CChC, ITEC A.G. e Idiem, entre otros; leído 27-nov-2026]

**Acero de refuerzo (recepción)**
- Guía de despacho concordante con orden de compra y EETT.
- **Certificado de conformidad NCh 204** emitido por organismo certificador **acreditado ante el INN**; ensayos en laboratorios **inscritos en el MINVU**; verificar que coladas y diámetros del certificado calcen con lo que entra a obra. Si se mezclan procedencias, avisar al calculista.
- Marcas en relieve (fabricante, grado A630-420H o A440-280H, diámetro).
- Oxidación: grados A y B sin restricción; grado C exige limpieza y verificar que sigue cumpliendo NCh 204.
- Barras enderezadas desde rollo con resaltes dañados: 3 muestras del diámetro, ensayo NCh 204; si no cumple, al calculista.

**Enfierradura (fabricación e instalación)**: dimensiones, diámetros de doblado y largos según **NCh 211**; tarjeta de identificación (cliente, elemento destino, figura, calidad, diámetro, cantidad, fabricante, código de trazabilidad); en instalación: posición, diámetro y largo de barras, amarras y trabas, estribos, trabas por m² en muros, longitud y ubicación de empalmes por traslapo, anclajes en cambios de espesor, ganchos estándar y sísmicos, separación de capas en vigas, conectores mecánicos.

**Antes de hormigonar** (lista de verificación previa): recepción de moldajes (limpieza, plomo, puntales, alzaprimas), recepción de enfierradura, insertos y pasadas coordinados con instalaciones y aprobados por el calculista, recubrimientos y separadores, compactación de rellenos bajo radier según mecánica de suelos, juntas de construcción picadas, limpias y humedecidas sin apozamiento.

**Durante el hormigonado** (valores del manual):

| Control | Valor de referencia |
|---|---|
| Canaleta de descarga | largo ≤ 7 m; pendiente máx. 1V/2H con cono < 8 cm y 1V/3H con cono ≥ 8 cm |
| Cinta transportadora | pendiente ≤ 20 %, embudo ≥ 50 cm |
| Tiempo de transporte interno | ≤ 30 min desde el mezclador a la colocación (ampliable si el diseño de mezcla lo permite) |
| Mezclado antes de descargar | > 1,5 min |
| Capas | horizontales de 50 cm o 2/3 de la botella del vibrador |
| Velocidad de llenado de muros | < 1,5 m de altura por hora (más, verificar presión sobre el moldaje) |
| Temperatura de colocación | entre 5 °C y 35 °C |
| Vibrador de inmersión | ≥ 8.000 rpm, ideal 12.000 rpm, botella vertical, sin arrastrar hormigón ni tocar el moldaje |
| Muestreo | por laboratorio acreditado, ≤ 15 min entre primera y última porción, sin el primer ni el último 10 % de la descarga |
| Resultado individual | promedio de al menos 2 probetas gemelas de la misma muestra; evaluación estadística según **NCh 1998** con muestras consecutivas; si incumple, informar al calculista |

**Moldajes**: limpieza, desmoldante, trazado, separadores, huinchas de sacrificio en losas, pasadas; alineamiento y verticalidad antes y después de hormigonar; nivel de losa con contraflecha; distancia entre vigas secundarias < 60 cm; estanqueidad. **Descimbre**: consultar registro de fechas de hormigonado, pedir autorización al profesional, reapuntalamiento con distancia máxima de 2 m entre puntales, anotar hormigones defectuosos.

**Otras partidas con protocolo habitual** [I, práctica; base en Manual de Control de Calidad MINVU para albañilería y madera, CDT para terminaciones]: trazado y niveles; excavación y sello de fundación (visado por mecánico de suelos); rellenos compactados; albañilería (unidades NCh 169/NCh 181, mortero, escantillón, plomo); impermeabilización con **prueba de inundación** (24-72 h según EETT); redes de agua con **prueba hidráulica** a presión; alcantarillado con prueba de estanqueidad; gas con prueba de hermeticidad por instalador SEC; electricidad con mediciones de aislación y TE1; ventanas con prueba de agua; terminaciones contra manual de tolerancias; entrega de vivienda con los «Protocolos de Inspección para la Vivienda Terminada» (CChC-CDT, v2 oct-2019, 20 fichas con elemento, ítem, dónde mirar y criterio o tolerancia) [V existencia y estructura, cms.cdt.cl].

### 4. Tolerancias típicas (Manual de Tolerancias para Edificaciones, CDT 2018)
[V, CDT Documento Técnico N.º 42, 3.ª ed., mayo 2018, ISBN 978-956-7911-26-4, 26 fichas, elaborado con el Grupo de Calidad y Postventa de la CChC; leído 27-nov-2026. Primera edición ene-2009, segunda 2013.] **Prevalecen las EETT y las tolerancias fijadas por escrito por los proyectistas.** Los grados de terminación del hormigón g1 a g6 vienen de la ET 004-06 del ICH.

**Muros de hormigón armado** (planeidad según altura h; resaltes; variación respecto a ejes; vanos), en mm:

| Grado | h ≤ 1,5 m | h ≤ 3 m | 3 < h ≤ 6 m | h > 6 m | Resaltes | Ejes | Vanos |
|---|---|---|---|---|---|---|---|
| G1 hormigón arquitectónico a la vista | ±4 | ±6 | ±10 | ±25 | 3 | ±5 | ±5 |
| G2 para empastar, pintar o maquillar | ±5 | ±7 | ±12 | ±30 | 5 | ±6 | ±5 |
| G3 a la vista, apariencia secundaria | ±7 | ±12 | ±18 | ±30 | 5 | ±10 | ±5 |
| G4 obra gruesa que recibe estuco u otra terminación | ±8 | ±15 | ±20 | ±30 | 8 | ±15 | ±10 |

- Espesor de muro: e ≤ 30 cm +10/−6 mm; 30 < e ≤ 60 cm +13/−10 mm; e > 60 cm +25/−19 mm (respetando el recubrimiento especificado).
- Cuadratura: muro-losa (cielo) 2 mm; muro-muro 3 mm; muro-losa (piso) 2 mm.
- Medición: hasta 3 m de altura, regla de 1,2 m o más en distintas direcciones y lainas o galgas.

**Losas**: planeidad de piso G5 ±3/±5/±7/±10 mm y G6 ±4/±7/±10/±15 mm para L ≤ 1,5 m / ≤ 3 m / ≤ 6 m / > 6 m, resaltes 2 y 3 mm; planeidad de cielo G1 ±6/±10/±15/±20 mm, G2 ±7/±12/±18/±22, G3 ±8/±14/±20/±25; **espesor de losa −6 mm**; **pendiente ±0,5 %** respecto de lo especificado. Radieres: mismas cifras de piso G5/G6.

**Albañilería de ladrillo**: cantería 10-15 mm −1/+3 mm, 15-20 mm ±3 mm; linealidad de junta ±4 mm en 3 m; verticalidad 0,2 % de h (h ≤ 3 m), 0,15 % (3-6 m), 0,1 % (6-12 m); planeidad ±3 mm por lado alineado; hilada superior ±6 mm en 3 m; máximo 2 % de unidades fisuradas por paño (unidades según NCh 169).

### 5. Laboratorios: el Registro Oficial del MINVU y la acreditación INN

| Aspecto | Dato | Fuente |
|---|---|---|
| Norma | **DS 10/2002 (V. y U.)**, del 15-ene-2002, y modificaciones; exigido por OGUC 5.5.1 | [V OGUC; folleto MINVU v. ene-2023] |
| Administra | Departamento de Gestión de Proveedores y Registros Técnicos, DITEC, MINVU | [V nómina MINVU] |
| Quién se inscribe | Personas jurídicas (sociedades, universidades, fundaciones, corporaciones) cuyo objeto incluya control técnico de calidad de materiales de construcción | [V folleto] |
| Áreas (7) | Mecánica de Suelos; Hormigón y Morteros; Asfalto y Mezclas Asfálticas; Elementos y Componentes; Metales; Maderas; Acondicionamiento Ambiental, cada una con especialidades y subespecialidades y **Resoluciones de Ensayos Mínimos** | [V portal Proveedores Técnicos MINVU] |
| Requisito técnico central | Acreditación del **INN** (designado por Res. Ex. 8513/2008 V. y U.) con certificado vigente para todos los ensayos mínimos del área, bajo NCh-ISO 17025 | [V folleto] |
| Profesional responsable de área | ≥ 2 años de experiencia, declaración de independencia de otros laboratorios, máximo 2 áreas por profesional | [V folleto] |
| Cambios | Se informan a DITEC dentro de 30 días | [V folleto, art. 10 DS 10] |
| Certificado de inscripción | Se descarga en el portal; vigencia **90 días** | [V folleto] |
| Tamaño | La nómina actualizada al **02-11-2026** lista ≈ 87 sedes con rol (conteo propio de filas; un mismo laboratorio aparece por sede y región), concentradas en Hormigón (obras de edificación y pavimentación) y Asfalto; Metales tiene pocas sedes (acero estructural y acero para hormigón armado) | [V nómina PDF; I conteo] |

**Cómo se consulta** [V, 27-nov-2026]: portal **proveedores-tecnicos.minvu.gob.cl** → Registros técnicos → Laboratorios → «Nóminas de registros» → «Nómina de laboratorios» (PDF por región con rol, razón social, dirección, comuna, área, especialidad y subespecialidad); también «Consultar estado de vigencia». Para el alcance acreditado ensayo por ensayo: **directorio.inn.cl** (filtros por esquema, área, referencia normativa, región y estado vigente/suspendido/cancelado). Chequeo de Alertín: (1) el laboratorio está en la nómina vigente, (2) en el **área y subespecialidad** del ensayo pedido, (3) el ensayo está en su alcance INN vigente a la fecha del informe.

### 6. Ensayos típicos y frecuencias de referencia

| Material | Ensayo | Norma (número y título público) | Criterio o frecuencia | Fuente |
|---|---|---|---|---|
| Hormigón fresco | Docilidad (cono de Abrams) | NCh 1019 | Según EETT; ver ficha moldajes | [V Manual CC MINVU] |
| Hormigón | Muestreo; confección y curado de probetas; compresión | NCh 171, NCh 1017, NCh 1037 | f'c a 28 días en cilindro 150×300 | [V Manual CC MINVU] |
| Hormigón | Evaluación estadística | NCh 1998 | Muestras consecutivas; detalle en tema `control-hormigon-ensayos-nch` | [V] |
| Suelos, rellenos y bases | Proctor modificado (densidad máxima compactada seca, DMCS) | NCh 1534/2 | Compactar a **≥ 95 % de la DMCS**, o **≥ 80 % de densidad relativa** (NCh 1726) en suelos granulares sin finos | [V Código de Pavimentación MINVU 2018, arts. 2.5-3.3] |
| Suelos | Densidad in situ | NCh 1516 | En pavimentación: 1 ensayo cada **350 m² por capa** o cada 50 m lineales de calle (subbase: alternativa 75 m) | [V Código de Pavimentación] |
| Suelos | CBR | NCh 1852 | Sobre muestra saturada compactada al 95 % DMCS, a 0,2" de penetración | [V Código de Pavimentación] |
| Rellenos | Espesor de capa | s/n | Máximo 0,20 m por capa compactada (cartilla de rellenos) | [V Manual ITO MINVU, cartilla pavimentación] |
| Acero para hormigón | Tracción, doblado, geometría de resaltes | NCh 204 | Certificado de conformidad por colada; ensayo de contraste si hay duda o daño | [V Manual CC MINVU] |
| Soldadura estructural | Calificación de procedimiento (WPS/PQR) y soldador; inspección visual; tintas penetrantes, partículas magnéticas, ultrasonido | AWS D1.1 (acero estructural), AWS D1.4 (barras de refuerzo), NCh 427 (estructuras de acero) | Porcentaje de END según EETT y categoría de la junta | [I, no leído hoy] |
| Albañilería | Unidades (dimensiones, resistencia, absorción) | NCh 167, NCh 168, NCh 169; bloques NCh 181 | Según NCh 1928 o NCh 2123 | [V lista de normas Manual CC MINVU] |

Para edificación (rellenos bajo radier, sello de fundación) el porcentaje de compactación y la frecuencia los fija el **informe de mecánica de suelos y las EETT**; el 95 % Proctor modificado es el valor de referencia más usado y coincide con el Código de Pavimentación [I por analogía].

### 7. No conformidades y acciones correctivas [I, ISO 9001:2015 cl. 8.7 y 10.2 y práctica, salvo lo marcado]
Flujo mínimo que Alertín debe exigir:
1. **Detectar y registrar**: qué, dónde (eje, nivel, unidad, elemento IFC), cuándo, quién detectó, contra qué requisito (plano, EETT, norma, tolerancia CDT), foto.
2. **Contener**: detener la partida si es punto H; marcar el elemento; no tapar.
3. **Disposición**: reparar según procedimiento, rehacer o demoler, o **aceptar con concesión** (desviación aceptada por escrito por el proyectista o el mandante). En estructura, la disposición la decide el **calculista** [V Manual CC MINVU 3.2.9 para hormigón defectuoso].
4. **Causa raíz**: 5 porqués o Ishikawa (mano de obra, método, material, máquina, medición, medio).
5. **Acción correctiva** sobre la causa (capacitación, cambio de método, cambio de proveedor), con responsable y plazo.
6. **Verificar y cerrar** con evidencia (foto de la reparación, nuevo protocolo, ensayo).
7. **Indicadores** [I]: NC abiertas por partida y subcontrato, días promedio de cierre, NC repetidas, % de protocolos liberados a la primera.
El Manual ITO MINVU trata la no conformidad como el casillero que «queda vacío hasta que se cumpla el requerimiento» y usa la calificación del contratista con la carpeta de cartillas como respaldo ante futuros problemas de calidad [V, 6.2.1.1 d) e i)].

### 8. ISO 9001 en constructoras chilenas [I salvo lo marcado]
- La norma vigente es **ISO 9001:2015** (en Chile, NCh-ISO 9001), con enmienda de 2024 sobre cambio climático; su revisión está en curso a nov-2026 y la fecha de la nueva edición **no se verificó hoy**.
- Certifican organismos acreditados; el INN acredita organismos de certificación de sistemas (esquema visible en inn.cl) [V existencia del esquema, inn.cl, 27-nov-2026]; también operan certificadoras con acreditación extranjera [I].
- Cláusulas que más se ven en obra: 7.1.5 (instrumentos de medición calibrados: niveles, estación total, huinchas, conos), 7.5 (información documentada: control de planos vigentes), 8.4 (control de proveedores y subcontratos), 8.5.1 (producción controlada: protocolos), 8.6 (liberación), 8.7 (salidas no conformes), 9.2 (auditoría interna), 10.2 (acción correctiva).
- Certificar ISO 9001 no reemplaza la obligación legal de LGUC 143 ni la inscripción del laboratorio; es un sistema de gestión de la empresa, la ley exige medidas por obra.
- **No hay fuente pública consolidada leída hoy** sobre cuántas constructoras chilenas están certificadas.

### 9. Inspección técnica independiente
- **ITO legal** (LGUC 143, OGUC 1.2.8, Ley 20.703): fiscaliza conformidad con normas y permiso; obligatorio en uso público; puede requerir muestras y solicitar demoliciones parciales; responde subsidiariamente [V, resumen MINVU de la Ley 20.703].
- **ITO contractual** del mandante privado o de Serviu: además controla plazos, estados de pago y calidad (Manual ITO MINVU 2007, para obras Serviu, con fichas P de planificación y M de medición) [V].
- **Empresas de inspección y de «recepción de vivienda»** para compradores: existen y participaron en los protocolos CChC-CDT 2019 [V]; su informe no tiene valor legal especial [I].
- **Revisor independiente** (arquitectura, LGUC 116 bis) y **revisor de cálculo estructural** (LGUC 116 bis A) revisan el proyecto, no la ejecución [V resumen MINVU Ley 20.703]; se tratan en el tema `revisores-independientes-20703`.

### 10. Digitalizar protocolos y ligarlos al modelo IFC (cómo lo hace Alertín)
**Qué debe tener un protocolo digital para valer como evidencia** [I, salvo lo marcado]:
- Identificación de obra, partida, ubicación (eje, nivel, departamento) y **GlobalId del elemento IFC**.
- Checklist con requisito, valor medido, tolerancia aplicada y fuente (EETT, CDT 2018 tabla X).
- **Foto con metadatos**: fecha y hora del dispositivo, coordenadas GPS (en interiores de edificio en altura el GPS falla: registrar nivel y eje a mano o por código QR en el muro), autor; guardar la foto original sin recomprimir y su hash.
- **Firmas** de quien ejecuta, verifica y libera, con fecha y hora. La Ley 19.799 da a la firma electrónica el mismo valor que la escrita en papel para actos y contratos, salvo solemnidades o concurrencia personal exigidas por ley; la firma electrónica **avanzada** (certificada por prestador acreditado) permite detectar modificaciones posteriores [V, Ley 19.799 arts. 2 y 3, LeyChile].
- Registro inmutable de cambios (quién editó y cuándo).
- **El Libro de Obras legal sigue siendo el del art. 1.2.7 OGUC** (hojas originales numeradas con dos copias) [V]; en la OGUC vigente (versión 2026-10-02) no se encontró una mención a Libro de Obras digital [V búsqueda propia en el texto]. El protocolo digital complementa y se referencia desde el Libro de Obras.

**Apps de terreno usadas en Chile** [I, (vendedor) en sus capacidades]: plataformas de checklist y calidad de obra locales e internacionales (p. ej., soluciones tipo Procore, Autodesk Construction Cloud, Dalux, y apps chilenas de protocolos); sirven si exportan PDF firmado, foto original con metadatos y un identificador de elemento.

**Modelo de datos para BCF** [V esquema BCF 3.0, repositorio buildingSMART/BCF-XML rama release_3_0, leído 27-nov-2026]: un archivo BCF tiene **Topic** (Guid, TopicType, TopicStatus, Title, Priority, Labels, AssignedTo, DueDate, Stage, CreationAuthor/Date, ModifiedAuthor/Date), **Comments**, **DocumentReferences**, **RelatedTopics** y **Viewpoints**; cada viewpoint (visinfo) lleva cámara, cortes, **Components/Selection/Component con IfcGuid** y un snapshot. BCF **no trae campos de geolocalización ni de firma**: Alertín guarda esos datos en el comentario o en un documento referenciado.
Mapeo que propone Alertín [I, diseño]:

| Calidad en obra | BCF 3.0 |
|---|---|
| No conformidad | Topic con TopicType = «No conformidad» |
| Protocolo liberado | Topic TopicType = «Protocolo», TopicStatus = «Liberado» |
| Estado NC (abierta, en corrección, cerrada) | TopicStatus |
| Gravedad | Priority |
| Partida, subcontrato, piso | Labels |
| Responsable y plazo | AssignedTo, DueDate |
| Etapa (obra gruesa, terminaciones, postventa) | Stage |
| Elemento afectado | Viewpoint → Components → Selection → Component IfcGuid |
| Foto de terreno con metadatos, informe de laboratorio, PDF firmado | DocumentReference (con hash en la descripción) y Snapshot |
| Firma, liberación, cierre | Comment con autor y fecha; firma avanzada en el PDF referenciado |
En sentido inverso, Alertín puede escribir en el elemento IFC un conjunto de propiedades propio (p. ej. «Alertin_Calidad»: estado de protocolo, fecha de liberación, n.º de NC, resultado de ensayo) para pintar el modelo por estado [I].

## Cómo lo usa Alertín en obra
- «¿Puedo hormigonar la losa del piso 9?» → revisa que estén liberados (H) moldaje, enfierradura, instalaciones embutidas y recubrimientos; que haya laboratorio inscrito agendado para muestreo; pronóstico de temperatura dentro de 5-35 °C; si falta uno, responde «no, falta X» con el protocolo pendiente.
- «El laboratorio X, ¿sirve para la densidad in situ?» → verifica en la nómina MINVU vigente que tenga **Mecánica de Suelos** y en directorio.inn.cl que NCh 1516 esté en su alcance acreditado vigente.
- «Este muro tiene 9 mm de desplome en 2,4 m, ¿lo rechazo?» → ojo: el Manual de Tolerancias CDT (DT N.º 42, 3.ª ed. 2018) **no fija desplome** de muros de hormigón; su tabla de muros es de **planeidad con regla** (G2 ±7 mm para h ≤ 3 m). Alertín pregunta qué fijan las EETT o el calculista para desplome (eso manda) y no compara desplome contra la tabla de planeidad [corregido 28-nov, ver manual-tolerancias-cdt-edificaciones].
- Alertas: protocolo de punto H sin firma de ITO y partida siguiente ya iniciada; NC estructurales abiertas > 7 días [I umbral]; el mismo subcontrato con NC repetidas en 3 pisos; informe de laboratorio de un rol que no aparece en la nómina o con área distinta; certificado de acero cuya colada no calza con la tarjeta de la enfierradura; foto de protocolo sin metadatos o tomada después de la fecha de firma; recepción final pedida sin informe de medidas de gestión y control de calidad (OGUC 5.2.6).
- En postventa: cruza el reclamo (unidad, recinto) con los Topics BCF y protocolos del elemento IFC para mostrar qué se inspeccionó, quién firmó y con qué foto.
- Reporte semanal al jefe de obra: protocolos liberados vs programados, NC abiertas por partida y subcontrato, ensayos pendientes de resultado.

## Errores comunes y trampas
- **Llamar «plan de calidad» a una carpeta de formularios vacíos**: la ley exige medidas aplicadas y una declaración jurada al final; un documento genérico sin registros no defiende a nadie.
- **Usar un laboratorio no inscrito o inscrito en otra área**: el ensayo no cumple OGUC 5.5.1 aunque el resultado sea bueno. Revisar área y subespecialidad, no solo el nombre.
- **Confundir acreditación INN con inscripción MINVU**: la acreditación es requisito para inscribirse; el registro MINVU es lo que exige la OGUC.
- **Tomar el Manual CDT como norma**: es referencia técnica de consenso; prevalecen EETT y lo escrito por los proyectistas. Tampoco aplicar la tolerancia de G4 a un hormigón a la vista G1.
- **Medir planeidad con una regla corta en un paño alto**: el manual define regla de 1,2 m o más y lainas; para alturas sobre 3 m, plomo o instrumento topográfico.
- **Fechar la cartilla antes de que la ITO reciba**: en el método MINVU la fecha la pone la ITO al recibir.
- **Inconsistencia en la temperatura de curado inicial de probetas**: el Manual de Control de Calidad MINVU 2018 dice 15-27 °C en un párrafo y 16-27 °C en el siguiente; el Manual de Ensayos MINVU 2025 usa 16-27 °C. Usar 16-27 °C.
- **Creer que una ISO 9001 reemplaza al ITO o al laboratorio**: son obligaciones distintas.
- **Cerrar una NC sin evidencia** o cerrarla quien la causó sin verificación de un tercero.
- **Confiar en la geolocalización de la foto dentro del edificio**: el GPS en interiores puede errar decenas de metros [I]; la ubicación útil es eje, nivel y elemento.
- **Suponer que el protocolo digital reemplaza el Libro de Obras**: la OGUC mantiene el libro físico de hojas numeradas.

## Fuentes (URL, fecha de consulta)
1. LGUC (DFL 458/1975), art. 143, LeyChile XML idNorma 13560: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=13560 (27-nov-2026)
2. OGUC (DS 47/1992), arts. 1.2.7, 1.2.8, 1.2.9, 1.3.2, 1.6.7, 5.1.16, 5.2.6, 5.5.1, 5.8.3, LeyChile XML idNorma 8201, versión 2026-10-02: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=8201 (27-nov-2026)
3. MINVU, «Guía de inscripción Registro de Laboratorios de Control Técnico de Calidad de Construcción, D.S. N.º 10/2002 (V. y U.)», v. ene-2023: https://www.minvu.gob.cl/wp-content/uploads/2023/01/folleto-GUIA-DE-INSCRIPCION-REGISTRO-DE-LABORATORIOS-DE-CONTROL-TECNICO-DE-CALIDAD-2023.pdf (27-nov-2026)
4. MINVU, Portal Proveedores Técnicos, Registro de Laboratorios: https://proveedorestecnicos.minvu.gob.cl/registro-de-laboratorios-2/ (27-nov-2026)
5. MINVU-DITEC, «Nómina de inscritos en el Registro Nacional de Laboratorios de Control Técnico de Calidad de Construcción», actualizada 02-11-2026: https://proveedores-tecnicos.minvu.gob.cl/wp-content/uploads/2020/11/Reporte-Laboratorio-02.11.2026.pdf (27-nov-2026)
6. MINVU, Portal Proveedores Técnicos, «Ley Registro de ITO y Registro de Revisores de Proyectos de Cálculo Estructural» (Ley 20.703; Circular DDU 273): https://proveedores-tecnicos.minvu.gob.cl/ley-registro-de-inspectores-tecnicos-de-obra-ito-y-registro-de-revisores-de-proyectos-calculo-estructural/ (27-nov-2026)
7. MINVU-DITEC, «Manual de Control de Calidad de Obra», Serie 3 Estándares Técnicos de Construcción vol. 3, feb-2018 (CC BY-NC-ND): https://csustentable.minvu.gob.cl/wp-content/uploads/2018/04/MANUAL-DE-CONTROL-DE-CALIDAD-DE-OBRA.pdf (27-nov-2026)
8. MINVU-DITEC, «Manual de Inspección Técnica de Obras», 2.ª ed. nov-2007, publicación N.º 308: https://www.minvu.gob.cl/wp-content/uploads/2019/05/DS_N_85_Manual_ITO_2007.pdf (27-nov-2026)
9. MINVU-DITEC, «Código de Normas y Especificaciones Técnicas de Obras de Pavimentación», Serie 3 vol. 1, feb-2018: https://csustentable.minvu.gob.cl/wp-content/uploads/2019/01/normas_pavimentacion.pdf (27-nov-2026)
10. CDT-CChC, «Manual de Tolerancias para Edificaciones», Documento Técnico N.º 42, 3.ª ed., mayo 2018: https://cms.cdt.cl/wp-content/uploads/2026/11/27_Manualtolerancias2018.pdf (ficha: https://www.cdt.cl/bibliotecatecnica/manual-de-tolerancias-para-edificaciones-tercera-edicion) (27-nov-2026)
11. CChC Grupo Calidad y Postventa y CDT, «Protocolos de Inspección para la Vivienda Terminada», v2 oct-2019: https://cms.cdt.cl/wp-content/uploads/2026/11/43_PROY-25-CChC-Diseno-Documento.pdf (27-nov-2026)
12. INN, Servicio de Acreditación y Directorio de Acreditados: https://www.inn.cl/servicio-acreditacion/ y https://directorio.inn.cl/ (27-nov-2026)
13. Ley 19.799 sobre documentos electrónicos y firma electrónica, LeyChile XML idLey 19799: https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=19799 (27-nov-2026)
14. buildingSMART, BCF-XML 3.0, esquemas markup.xsd y visinfo.xsd: https://github.com/buildingSMART/BCF-XML/tree/release_3_0/Schemas (27-nov-2026)
15. MINVU-ICH, «Manual de Buenas Prácticas de Ensayos de Hormigón», ene-2025 (para la temperatura de curado de probetas; ya usado en la ficha de moldajes): https://www.minvu.gob.cl/wp-content/uploads/2025/03/MANUAL-ENSAYOS-DE-HORMIGON-2025.pdf (27-nov-2026)

No verificado hoy (presupuesto de búsqueda web agotado en la sesión): texto íntegro del DS 10/2002 en LeyChile, resoluciones de ensayos mínimos por área, estado operativo del Registro de ITO, adopción de ISO 9001 en constructoras chilenas, NCh 427 y AWS D1.1/D1.4 para soldadura.

## Temas nuevos que abrió esta ficha (para el backlog)
- `registro-laboratorios-minvu-ds10` — texto del DS 10/2002, resoluciones de ensayos mínimos por área, sanciones y cómo auditar un informe de laboratorio.
- `manual-ito-minvu-autocontrol-cartillas` — Manual ITO MINVU 2007: fichas P y M, cartillas por partida, muestreo selectivo y calificación del contratista en obras Serviu.
- `soldadura-estructuras-acero-inspeccion` — WPS/PQR, calificación de soldadores, AWS D1.1/D1.4, NCh 427, END y quién certifica en Chile.
- `compactacion-rellenos-edificacion` — Proctor, densidad in situ y CBR aplicados a rellenos bajo radier y sello de fundación en edificación (no pavimentos), con frecuencias.
- `iso-9001-constructoras-chile` — certificación, cláusulas aplicadas a obra, certificadoras acreditadas INN y revisión 2026 de la norma.
- `evidencia-digital-protocolos-bcf` — modelo de datos de protocolo digital (foto, hash, firma Ley 19.799, IfcGuid, BCF 3.0) para Alertín.
