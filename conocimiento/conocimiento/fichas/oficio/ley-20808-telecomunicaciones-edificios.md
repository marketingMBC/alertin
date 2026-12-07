# Ley 20.808 («ley de ductos»): red interna de telecomunicaciones (RIT) en edificios nuevos, RPI de Subtel, informe favorable y recepción DOM, y por qué no sirve como red de faena
Área: oficio · Fecha: 2026-11-28 · Confianza: alta en el marco legal y el trámite (ley, DS 167 vigente y Res. Ex. 766 leídos en LeyChile; OGUC 5.1.6, 5.2.6 y 5.9.7 leídos en el corpus); media en las dimensiones (las tablas de la norma son imagen en LeyChile y se tomaron del resumen oficial de Subtel de 2018); baja en repetidores celulares (norma técnica solo en borrador) · Autor: Investigación asistida por IA · Sirve a: Alertín (alertas de recepción y de red de faena), especialista openBIM (coordinación de especialidades), revisión legal (repetidores)

Convención: [V] = leído en la fuente el 28-nov-2026 · [I] = inferido, práctica de obra o fuente sin confirmar.

**No se repite** lo que ya está en otras fichas: el cuadro general de especialidades y su certificado de recepción (`oficio/instalaciones-especialidades.md` §5, que ya cita OGUC 5.9.7 y dejaba la Ley 20.808 «no leída»: esta ficha la cierra); la prohibición de que el primer reglamento de copropiedad impida el acceso de operadores o que la inmobiliaria reciba aportes de una operadora (`normativa/ley-copropiedad-21442.md`, art. 9 inc. 3); bandas de radio de uso libre y walkie-talkies (`oficio/radio-obra-puente-voz.md`); los modelos de conectividad, GB/mes y costos de la torre de 22 pisos (`research/09-dispositivos-conectividad-presupuesto.md` §3). Acá va el delta: qué exige la RIT, el trámite RPI → permiso → informe favorable → recepción, quién fiscaliza, errores de obra y la respuesta a «¿la RIT le sirve a la red de faena de Alertín?».

## En una frase
Desde el 3-sep-2018 todo edificio o loteo nuevo con varias unidades vendibles que tenga cualquier instalación de telecomunicaciones debe inscribirse en el Registro de Proyectos Inmobiliarios (RPI) de Subtel, presentar a la DOM un proyecto de telecomunicaciones firmado por un proyectista y construir una red interna (RIT: cámara de acceso, ductos, salas SOTI/SOTS, montantes y cajas en cada unidad) para que entren varios operadores. Para la recepción final hacen falta el certificado RPI y el informe favorable del proyectista con las mediciones. La RIT es de uso exclusivo de los operadores y llega tarde en la obra, así que **no sirve como red de faena**.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Qué dice la ley.** La Ley 20.808 (DO 28-ene-2015) agregó los arts. 7.º ter y 7.º quáter a la Ley General de Telecomunicaciones 18.168. Todo proyecto de loteo o edificación «conformado por varias unidades enajenables o de dominio exclusivo» debe tener la capacidad para que varios operadores den servicio «en condiciones competitivas». El titular lo inscribe en un registro público de Subtel y ese cumplimiento «deberá verificarse para efectos de la recepción definitiva de las obras» [V, Ley 20.808 art. 1.º].
2. **Cuándo rige.** Rige para los proyectos cuyo permiso se solicitó desde el **3-sep-2018** (90 días hábiles después de la publicación del DS 167 el 23-abr-2018). Los edificios con permiso solicitado antes son «existentes» y les aplica el Título VI (acceso de un segundo operador), sin importar cuándo se recepcionen [V, DS 167 art. 5 y art. 1.º transitorio; Subtel Q&A preg. 2].
3. **Las tres piezas del trámite** (el detalle está en §2):
   - **RPI**, el registro en el portal `tramites.subtel.gob.cl/RPI`;
   - **proyecto de telecomunicaciones**, que va con el permiso de edificación (OGUC 5.1.6 n.º 15);
   - **informe favorable de telecomunicaciones (IFT)** del proyectista, con el registro de mediciones del instalador, que va con la recepción definitiva (OGUC 5.2.6 n.º 4).
   [V]
4. **Lo que construye la constructora** (RIT física y la parte troncal y lateral): cámara de acceso en BNUP, canalización externa y de enlace, salas SOTI/SOTS (o SOTU), montante troncal, cajas de distribución por piso, canalización lateral, caja de terminación de red con su PAU en cada unidad, ductos interiores y cajas de conexión con tapa ciega. También el cableado troncal y lateral, los paneles de salida y la cadena de TV abierta (antenas, cabecera y red) [V, DS 167 arts. 27, 28, 31 y 34; Subtel Q&A preg. 20].
5. **Lo que ponen los operadores**: su red de planta externa hasta la cámara de acceso, el cable desde la cámara hasta la SOTI, los paneles de entrada y las cruzadas, y el cableado dentro de la unidad cuando alguien contrata (cambian la tapa ciega por la toma) [V, DS 167 art. 31].
6. **La RIT es exclusiva para telecomunicaciones.** No se pueden alojar en ella «otro tipo de servicios o instalaciones, sean estos públicos o de uso interno del respectivo proyecto». Subtel lo aplica incluso a la citofonía [V, DS 167 art. 16; Subtel Q&A pregs. 10 y 26].
7. **Quién fiscaliza** (no existe un «certificado Subtel» de la obra terminada):
   - la **DOM**, el registro RPI y el cumplimiento del proyecto al recibir la obra;
   - **Subtel**, los conflictos técnicos entre operadores;
   - el **juzgado de policía local**, los conflictos por obras en bienes comunes.
   El proyectista no necesita inscribirse en ningún registro: lo verifica el titular [V, Subtel Q&A pregs. 15 y 29; Minuta ejecutiva Subtel].
8. **A qué no se aplica**: viviendas unifamiliares aisladas, hoteles y apart hoteles, **hospitales y clínicas**, establecimientos educacionales, edificios corporativos que no arriendan unidades y malls de un solo dueño (dictamen CGR E98707/2021). En estacionamientos y bodegas dentro de un condominio el titular decide libremente [V, Subtel Q&A pregs. 17-19; DS 167 art. 3]. El hospital de un mandante público normalmente queda fuera [I, por la Q&A].

## Detalle técnico

### 1. Normas que mandan
| Norma | Qué fija | Estado |
|---|---|---|
| Ley 20.808 (LeyChile idNorma 1074272) | Arts. 7.º ter y 7.º quáter de la Ley 18.168, más cambios a la ley de copropiedad (hoy los recoge la Ley 21.442) | Versión única desde 28-ene-2015 [V] |
| DS 167/2016 MTT-MINVU, Reglamento (idNorma 1117769) | RPI, proyecto, IFT, RIT y edificios existentes | DO 23-abr-2018. Lo modificaron el DS 177/2019 (DO 3-ago-2020) y el **DS 181 (DO 21-oct-2022)**; la versión vigente es desde el 21-oct-2022 [V] |
| Res. Ex. Subtel 766/2018, Norma Técnica (idNorma 1117914) | Dimensiones, materiales, cableado coaxial y de fibra, seguridad eléctrica, etiquetado, Anexo I (proyecto) y Anexo II (IFT) | DO 27-abr-2018. La modificó la Res. Ex. 12 (DO 12-ene-2019) en el art. 4 letras f) e i) [V] |
| OGUC 1.1.2, 3.1.5, 5.1.6 n.º 15, 5.2.6 n.º 4 y 5.9.7 | Definición del RPI, proyecto con el permiso, certificado RPI + IFT + mediciones con la recepción, y obligación de cumplir el reglamento | [V, corpus OGUC versión 2-oct-2026] |

### 2. Trámite RPI vigente (DS 167 art. 9 desde el DS 181/2022)
1. Inscribir al titular como usuario del portal RPI. Subtel acepta o rechaza en **10 días** [V, art. 8].
2. **Con el permiso ya otorgado**, solicitar el registro del proyecto adjuntando: copia del permiso (número y fecha), planos con la ubicación de las cámaras de acceso, dirección, rol SII, destino, número de unidades y pisos, y número de etapas. Hay que dar un correo y un teléfono habilitados hasta la recepción definitiva [V, art. 9].
3. Subtel coteja la solicitud con el permiso y el registro queda «perfeccionado». Desde ese momento los operadores ven el proyecto [V].
4. **30 días** (hábiles, art. 57) después de perfeccionado, el proyecto se vuelve público y se puede emitir el **Certificado de Registro** que va con la recepción definitiva [V, art. 9 inc. 5].
5. Si cambia el destino, el número de lotes o unidades o el número de pisos, se **modifica el registro** con el mismo procedimiento. La recepción exige también el certificado de modificación [V, art. 9 final; OGUC 5.2.6 n.º 4].

Ojo: la versión 2020-2022 del art. 9 era en **dos pasos**: se pedía el registro antes del permiso y se subía el permiso dentro de 90 días; si no, el certificado no se podía imprimir. La **Q&A de Subtel** (modificada el 27-ene-2026) todavía describe ese flujo y habla de acompañar el comprobante «CRPI/S-1» a la solicitud de permiso. Ver la tabla adversarial.

### 3. Proyecto de telecomunicaciones e IFT
- El proyecto tiene memoria, planos (preferentemente a escala 1:50, formatos de la serie A, NCh 13), especificaciones, cubicación con marca, modelo, cantidad y precio, y presupuesto (formato del Anexo I) [V, DS 167 art. 6 g); Res. 766 arts. 26-29].
- Lo firma el **proyectista de telecomunicaciones**: un ingeniero o técnico especializado. Para Subtel, el técnico debe venir de una carrera de al menos 8 semestres o equivalente, con ramos de telecomunicaciones o experiencia demostrable [V, DS 167 art. 6 f); Q&A preg. 14].
- El **instalador** ejecuta la obra y registra mediciones de **cada punto instalado** [V, DS 167 art. 13]. La fibra se comprueba en continuidad, atenuación y correspondencia con las etiquetas [V, Res. 766 art. 14].
- El proyectista verifica la obra terminada (además de las verificaciones parciales) y emite el **IFT** (Anexo II) con los planos finales que muestren las modificaciones [V, DS 167 art. 14].

### 4. RIT física: dimensiones mínimas para un edificio en altura
Fuente de la tabla: resumen oficial de Subtel «Dimensionamiento RIT Física según Norma 766» (jul-2018). En LeyChile las tablas de la norma son imagen. La Res. Ex. 12/2019 modificó después la canalización troncal y la caja de terminación, así que se reconfirman en la norma vigente antes de usarlas en un plano [V resumen Subtel / I vigencia exacta de cada cifra].

| Elemento | Mínimo |
|---|---|
| Cámara de acceso (en BNUP, sin logo de operadora, rotulada «RIT: código-n/N») | ≤ 10 unidades: 600×600×800 mm · > 10 unidades: 600×1200×800 mm |
| Canalización externa | Ductos cerrados soterrados **Ø 110 mm** [V, Res. 766 art. 4 b)]: 4 ductos hasta 48 unidades, 5 sobre 48 |
| Pasada de fachada | Nicho o caja de 400×600×200 mm con tapa y cierre [V, art. 4 c)] |
| Cámaras y cajas de paso | Soterradas cada 30 m y en cada cambio de dirección; no soterradas cada 15 m; máximo dos curvas de 90° entre cajas [V, art. 4 c)] |
| Canalización de enlace superior | 3 ductos Ø 40 mm hasta la azotea [V, art. 4 d)] |
| SOTI, SOTS y SOTU | Hasta 20 unidades: 2×1×0,5 m · 21-48: 2×2×0,5 m · más de 48: 2,3×2×2 m. SOTU única solo en edificios de hasta 5 pisos y 20 unidades [V art. 4 e) para la SOTU; dimensiones según el resumen] |
| Condiciones de la sala [V, art. 4 e)] | Drenaje si está bajo el nivel del suelo · ventilación · puerta metálica que abre hacia afuera, con la llave en poder de la administración · bandejas en todo el contorno si es un recinto · tablero propio · 2 enchufes con tierra · 300 lux + alumbrado de emergencia · gabinetes con IP55/IK10 en exterior e IP33/IK7 en interior |
| Alimentación eléctrica | Desde el lugar de los medidores salen al menos 2 canalizaciones a la SOTI (o SOTU) y 1 a la SOTS, todas de ≥ 32 mm, más espacio para medidores de las operadoras [V, art. 4 e)] |
| Canalización troncal | Ductos de Ø 50 mm de pared interior lisa: 4 hasta 20 unidades, 5 entre 21 y 48, cálculo propio sobre 48. Con bandeja: 4 compartimentos (uno por tipo de cable y uno de reserva) [V art. 4 f) la regla; cifras según el resumen] |
| Cajas de distribución por piso | 500×400×200 (≤ 4 unidades y ≤ 5 pisos) · 500×700×200 (≤ 48 unidades) · 600×1000×250 (> 48 unidades), con llave en poder de la administración [resumen] |
| Canalización lateral | Menos de 6 unidades por piso: 3 ductos de Ø 25 mm por unidad (coaxial SOTS, coaxial SOTI y fibra) [V, art. 4 h)] |
| Caja de terminación de red (dentro de la unidad, cerca de la puerta) | 500×600×80 mm con 2 enchufes; 300×400×80 si hay ≤ 4 conexiones [V, art. 4 i)] |
| Interior de la unidad | Ductos Ø 20 mm en estrella. Cajas de conexión de máximo 124×80×45 mm con enchufe a ≤ 500 mm: 2 en living y 2 en el dormitorio principal, 1 en cada otro recinto (salvo baños y bodegas) y 1 junto a la caja de terminación [V, art. 4 j)-k)] |
| Oficinas sin distribución definida | No requieren canalización interior ni cajas hasta el proyecto de habilitación [V, art. 4 j)] |

Otras exigencias:
- **Cortafuego**: las pasadas de canalizaciones mantienen la resistencia al fuego del elemento que atraviesan (OGUC 4.3) [V, Res. 766 art. 21].
- **Seguridad eléctrica**: NCh Elec. 4/2003, acometidas de telecomunicaciones y eléctrica independientes, equipotencialidad conectada a la tierra del edificio, y pararrayos (SPDA) en los mástiles de la azotea [V, art. 20].
- **Etiquetado**: fibra en amarillo, coaxial alámbrico en rojo y coaxial inalámbrico en azul. Placa de 200×200 mm resistente al fuego en cada sala («SOTI: código-1/2»), cajas rotuladas «CD1/12» y PAU con el número de la unidad («PAU807») [V, art. 25].
- **Bitácora**: el titular la entrega al administrador junto con la recepción. Registra cada intervención en la RIT: fecha y hora, técnico, empresa, unidad y trabajo hecho [V, art. 23].
- **Reserva**: los ductos y cables de holgura no se usan sin autorización de quien administra la RIT [V, art. 24].

### 5. La «RIT inalámbrica» no es cobertura celular
En el DS 167 lo «inalámbrico» es la **captación de TV abierta y satelital**: antenas en la azotea, red de enlace superior, cabecera en la SOTS y cable coaxial a cada unidad. La constructora deja cableada la TV abierta hasta las tomas [V, DS 167 arts. 32-34; Q&A preg. 20 c)]. **Ni la ley ni el reglamento exigen cobertura móvil interior** (antenas interiores, repetidores o DAS) en subterráneos ni en pisos [V: «móvil» y «celular» no aparecen en el DS 167 ni en la Res. 766 como servicio a garantizar, búsqueda de texto completo 28-nov].

### 6. Repetidores celulares: hoy sin norma técnica aprobada
- Subtel sometió a consulta ciudadana un borrador de «Norma técnica para la instalación y uso de amplificadores o repetidores que se conectan a las redes públicas de telefonía móvil» (RE 624/2026, 9-mar-2026, 30 días corridos). La razón: equipos sin control automático de ganancia que interfieren las radiobases y las llamadas de emergencia [V, RE 624/2026 considerandos b)-d)].
- El borrador exige:
  - operar solo en las bandas chilenas (700, 850, 900, 1900, AWS, AWS-E, 2600 y 3500);
  - potencia de subida de 17 dBm por cada 5 MHz (30 dBm por cada 50 MHz en 3,5 GHz);
  - control automático de ganancia (AGC), ganancia ≤ 100 dB, reposo automático, anti-oscilación y figura de ruido ≤ 7 dB;
  - verificar el cumplimiento antes de operar;
  - si un concesionario detecta interferencia, debe apagar el equipo y reportarlo.
  [V, Propuesta de norma, arts. 1-4]
- En las respuestas a la consulta (Claro-VTR, IDICAM) se lee que hoy solo pueden instalarlos los concesionarios o quienes ellos autoricen [I, posiciones de la industria, no texto legal].
- **No encontré la versión final publicada** [I, 28-nov-2026].

## Cómo lo usa Alertín en obra

### ¿La infraestructura de la Ley 20.808 sirve para la red de faena (router 4G, repetidores en subterráneos)?
**No. Se diseña una red de faena aparte.** Son tres razones independientes:

| Razón | Detalle | Marca |
|---|---|---|
| **Jurídica** | La RIT es «exclusivamente» para servicios de telecomunicaciones de los operadores. No puede alojar instalaciones «de uso interno del respectivo proyecto». Subtel no permite compartirla ni con la citofonía, y los ductos de reserva no se usan sin autorización. Un cable de faena, un router o un repetidor de la constructora dentro de la troncal, la SOTI o la SOTS cae en esa prohibición | [V, DS 167 art. 16; Res. 766 art. 24; Q&A pregs. 10 y 26] |
| **De calendario** | La SOTI (casi siempre en el subterráneo) y la troncal se construyen con la obra gruesa y las terminaciones. Los operadores solo ven el proyecto cuando el registro RPI se perfecciona (con el permiso) y tienden su fibra cuando hay clientes, al final. En excavación y subterráneos, que es cuando Alertín más necesita señal abajo, no hay RIT ni servicio en ella | [V el trámite; I la secuencia de obra] |
| **De riesgo para la recepción** | El IFT exige medir **cada punto** y verificar etiquetas, continuidad y atenuación. Un ducto obstruido o un cable dañado por uso de faena se descubre en la medición final y traba la recepción definitiva (OGUC 5.2.6 n.º 4) | [V la exigencia; I el riesgo] |

**Lo que sí sirve de la Ley 20.808 para la faena** [I]:
- **El RPI como aviso temprano.** Con el registro perfeccionado los operadores ya conocen la dirección. Es un buen momento para que la constructora contrate fibra **para la oficina de faena** como servicio aparte, por la acometida provisoria y no por la cámara de acceso de la RIT, que es solo para el proyecto.
- **El plano de la RIT como mapa.** Muestra dónde va el shaft de comunicaciones. Sirve para no perforar donde después irá la troncal y para coordinar con especialista openBIM la pasada de una canalización **de faena** independiente, que se retira antes del IFT.
- **La SOTS en la azotea.** Recién al final de la obra gruesa es un buen punto para antenas, pero sigue siendo RIT. La antena 4G de faena va en un mástil propio, con su propio pararrayos si está en altura (por analogía con art. 20 d), [I]).

**Arquitectura recomendada para los subterráneos** (calza con research/09 §3, modelo «siempre encendido») [I]:
- router 4G/5G con antena exterior en la superficie o en la oficina de faena;
- desde ahí, **cable Ethernet o fibra de faena** por la escalera o la rampa hasta un punto de acceso WiFi o una malla por nivel de subterráneo;
- los sensores a pila siguen por LoRaWAN (penetra mejor que el WiFi).

**No comprar un repetidor celular de marketplace** para los subterráneos mientras no haya norma técnica publicada. Si se necesita cobertura móvil de voz abajo, se le pide al operador una solución propia o una autorización escrita. Lo valida revisión legal [I, por el borrador RE 624/2026].

### Preguntas que podrá responder
- «¿Este edificio necesita proyecto de telecomunicaciones?» Sí, si tiene varias unidades vendibles y algún elemento de telecomunicaciones (Subtel dice que en la práctica son todos). No, si es hotel, clínica, colegio o corporativo sin arriendo.
- «¿Qué me pide la DOM para la recepción en telecomunicaciones?» El certificado de registro RPI (y el de modificación, si hubo), el IFT y el registro de mediciones del instalador.
- «¿Cuánto mide la SOTI de 120 departamentos?» Mínimo 2,3×2×2 m con drenaje si está en el subterráneo (reconfirmar en la norma vigente).
- «¿Puedo pasar el cable del CCTV de faena por el shaft de telecomunicaciones?» No: art. 16.

### Alertas que podrá dar
- Cambió el número de unidades o de pisos (modificación de permiso) y no hay modificación del RPI → la recepción se traba.
- Permiso otorgado hace más de 30 días hábiles y nadie descargó el certificado RPI.
- SOTI o SOTU bajo el nivel del suelo sin drenaje en el plano o en obra.
- Pasada de la troncal por una losa o muro con resistencia al fuego sin sello cortafuego.
- Cable ajeno (citofonía, CCTV o faena) en la troncal o en la SOTI.
- Faltan las canalizaciones de 32 mm desde los medidores a las salas.
- Cámara de acceso con logo de una operadora.
- No está la bitácora para la entrega al administrador.
- Pedido de compra de un «repetidor celular» o «amplificador 4G» para la obra → derivar a revisión legal.

## Errores comunes y trampas
- **Seguir la Q&A de Subtel al pie de la letra en el orden del RPI.** La Q&A describe el flujo de 2018-2022 (comprobante S-1 con la solicitud de permiso y luego 90 días para subir el permiso). Desde el DS 181 (DO 21-oct-2022) el registro se pide con el permiso ya otorgado y el certificado sale 30 días después de perfeccionado [V].
- **Creer que el informe favorable lo emite Subtel.** Lo firma el proyectista de telecomunicaciones contratado por el titular. No hay registro de proyectistas [V, Q&A preg. 15].
- **Dejar la «RIT» a la operadora a cambio de exclusividad o de un aporte.** Está prohibido: el titular no puede recibir prestaciones de las operadoras para financiar la red, y los pactos de exclusividad son inoponibles [V, Ley 20.808 art. 2 n.º 3; hoy en la Ley 21.442, ver la ficha de copropiedad].
- **Usar la RIT para servicios del edificio** (citofonía, CCTV, control de acceso o BMS) o para la faena [V, art. 16].
- **SOTI sin drenaje** en el subterráneo, o sin ventilación ni tablero propio [V, art. 4 e)].
- **Pasadas sin sello cortafuego** y **acometidas eléctrica y de telecomunicaciones juntas** [V, arts. 20 b) y 21].
- **Omitir la TV abierta**: la constructora debe dejarla cableada hasta las tomas [V, Q&A preg. 20].
- **Saltarse cajas de conexión** en recintos: hay mínimos por recinto. La cocina se puede omitir solo si el living-comedor-cocina es un solo recinto [V, Q&A preg. 12].
- **Aplicarla a un hospital o un colegio** y gastar en un proyecto que la DOM no debe exigir [V, Q&A preg. 17]. Ojo: en un proyecto mixto, la parte con unidades vendibles sí se rige por la ley [I].
- **Tomar las dimensiones del resumen de 2018 como finales.** La troncal y la caja de terminación las tocó la Res. Ex. 12/2019 [V la modificación; I el alcance numérico].
- **Confundir «RIT inalámbrica» con cobertura celular** [V, §5].

## Verificación adversarial
| Conclusión | Fuente que la contradice | Resolución |
|---|---|---|
| El registro RPI se pide con el permiso ya otorgado y el certificado sale 30 días después | Subtel Q&A (mod. 27-ene-2026), pregs. 6-7: comprobante CRPI/S-1 con la solicitud de permiso, luego 90 días para subir el permiso. Res. 766 art. 1 (CRPI «para efectos de la presentación de la solicitud de permiso») | Manda el DS 167 art. 9 en su versión vigente (DS 181, DO 21-oct-2022), un decreto de rango superior a la Q&A y a la resolución. La OGUC 5.1.6 n.º 15 solo pide el **proyecto** con el permiso, no el certificado. Igual conviene preguntar a la DOM de la comuna si todavía pide un comprobante RPI con el permiso [I] |
| La RIT no sirve para la red de faena | Ninguna norma habla de la faena | Inferido del art. 16 («uso interno del proyecto»), del art. 24 y de la secuencia de obra. Si alguien quiere usarla, que lo consulte con revisión legal y con el proyectista |
| No hay norma técnica vigente de repetidores celulares | Pudo publicarse entre abril y noviembre de 2026 sin que la encontrara | Marcado [I]. Reverificar en subtel.gob.cl/normas-tecnicas antes de responder «no hay norma» |
| Hospitales y colegios quedan fuera | La ley habla de «varias unidades enajenables» sin enumerar destinos | La lista viene de la Q&A de Subtel, que se apoya en dictámenes de la CGR (9064N20 y E98707). Coherente con la ley [V Q&A; dictámenes no leídos directamente] |

## Fuentes (URL, fecha de consulta)
1. Ley 20.808, LeyChile idNorma 1074272 (JSON `nuevo.leychile.cl/servicios/Navegar/get_norma_json?idLey=20808`). https://www.bcn.cl/leychile/navegar?idNorma=1074272 (28-nov-2026)
2. DS 167/2016 MTT, Reglamento Ley 20.808, versión vigente desde 21-oct-2022 (DS 181) y versión intermedia 2020-08-03 (DS 177), LeyChile idNorma 1117769. https://www.bcn.cl/leychile/navegar?idNorma=1117769 (28-nov-2026)
3. Res. Ex. Subtel 766/2018, Norma Técnica, versión vigente desde 12-ene-2019 (Res. Ex. 12), LeyChile idNorma 1117914. https://www.bcn.cl/leychile/navegar?idNorma=1117914 (28-nov-2026)
4. OGUC (DS 47/1992) arts. 1.1.2, 3.1.5, 5.1.6, 5.2.6 y 5.9.7, versión 2-oct-2026, corpus `conocimiento/corpus-legal/articulos/oguc-ds-47.jsonl`. https://www.bcn.cl/leychile/navegar?idNorma=8201 (28-nov-2026)
5. Subtel, «Q&A Ley de Ductos» (modificada 27-ene-2026), vía wp-json. https://www.subtel.gob.cl/qa-ley-de-ductos/ (28-nov-2026)
6. Subtel, «Todo lo que necesitas saber del Reglamento de Ductos» (con anexos). https://www.subtel.gob.cl/todo-lo-que-necesitas-saber-del-reglamento-de-ductos/ (28-nov-2026)
7. Subtel, «Resumen Libre Elección» (24-jul-2018), lámina «Dimensionamiento RIT Física según Norma 766». https://www.subtel.gob.cl/wp-content/uploads/2019/07/RESUMEN_LibreEleccion_24072018_v2.pdf (28-nov-2026)
8. Subtel, Minuta ejecutiva Ley de Ductos (2018). https://www.subtel.gob.cl/wp-content/uploads/2018/04/MINUTA_EJECUTIVA_LEY_DE_DUCTOS.pdf (28-nov-2026)
9. Subtel, nota «Entra en vigencia reglamento…» (23-abr-2018). https://www.subtel.gob.cl/entra-en-vigencia-reglamento-que-pone-fin-a-exclusividad-de-servicios-de-telecomunicaciones-en-edificios-y-condominios/ (28-nov-2026)
10. Subtel, RE 624/2026, convoca consulta ciudadana sobre repetidores (9-mar-2026). https://www.subtel.gob.cl/wp-content/uploads/2026/03/RE_N624_2026_Convoca_Consulta_Ciudadana_Instalacion_y_uso_Amp_y_Rep_Celulares_090326.pdf (28-nov-2026)
11. Subtel, Propuesta de Norma Técnica para amplificadores o repetidores (borrador, mar-2026). https://www.subtel.gob.cl/wp-content/uploads/2026/03/Propuesta_de_Norma_Tecnica_instalacion_y_el_uso_de_amplificadores_o_repetidores.pdf (28-nov-2026)
12. Respuestas a la consulta (Claro-VTR, IDICAM, Entel, Movistar, WOM, GrupoIFC), solo títulos y resumen de buscador, no leídas completas. https://www.subtel.gob.cl/wp-content/uploads/2026/04/Resumen_Respuestas_Repetidores_Celulares_Web_Subtel.pdf (28-nov-2026)

robots.txt: subtel.gob.cl solo bloquea /wp-admin/ (leído 28-nov). No se usó el Diario Oficial, Contraloría ni export.arxiv.org.

## Temas nuevos que abrió esta ficha (para el backlog)
- `repetidores-celulares-subterraneos-subtel`: estado final de la norma técnica de amplificadores (RE 624/2026) y qué ofrecen los operadores para dar cobertura indoor en obra y en estacionamientos subterráneos.
- `red-de-faena-conectividad-obra`: tendido de la red provisoria (fibra u Ethernet por escalera o rampa, WiFi por nivel), quién la instala (eléctrico SEC de faena) y cómo convive con las especialidades definitivas.
- `rpi-subtel-tramite-dom-practica`: qué piden hoy las DOM grandes (Santiago, Las Condes, Ñuñoa) en el permiso y en la recepción respecto del RPI después del DS 181/2022.
