# Instalaciones y especialidades en obra (Chile): sanitarias, eléctricas, gas, clima, corrientes débiles, ascensores, incendio y coordinación
Área: oficio · Fecha: 2026-11-27 · Confianza: media (OGUC 4.3 y 5.9, DS 8/2019, DS 92/1983, DS 66/2007 y su modificación DS 13/2026, Res. Ex. SEC 1250/2009, Ley 20.296 y plazos SEC leídos en fuente primaria; el RIDAA DS 50/2002 MOP se leyó en reproducción secundaria de modulor.cl; plazos de obra, duraciones de empalmes y práctica de coordinación son [I])

Convención: [V] leído en la fuente citada, con fecha de lectura · [I] inferido o práctica de obra sin fuente escrita verificada. Complementa, sin repetir, `fichas/oficio/secuencia-edificio-hormigon.md` (etapas 12, 15 y 16) y `fichas/normativa/oguc-titulo-5-construccion.md` (legajo de recepción del art. 5.2.6).

## En una frase
Las especialidades (agua y alcantarillado, electricidad, gas, clima y ventilación, corrientes débiles, ascensores y red contra incendio) se proyectan y declaran cada una ante su propio organismo (empresa sanitaria, SEC, registro MINVU de ascensores, Subtel vía proyecto de telecomunicaciones), la constructora es la responsable de coordinarlas con la obra civil, y sus certificados son parte obligatoria del legajo de recepción definitiva de la DOM: por eso, al final de la obra, suelen ser ellas y no la obra gruesa las que fijan la fecha de recepción.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
- **Cada especialidad tiene su «recepción» antes de la DOM** [V, OGUC arts. 5.2.6 y 5.9.1-5.9.7, LeyChile idNorma 8201, versión 2026-10-02, leído 27-nov-2026]:
  | Especialidad | Qué se lleva a la DOM | Quién lo emite | Norma |
  |---|---|---|---|
  | Agua potable y alcantarillado | **Certificado de instalaciones de agua potable y alcantarillado** | Empresa concesionaria sanitaria (prestador) | OGUC 5.9.1 n.º 1 y 6; RIDAA DS 50/2002 MOP |
  | Aguas grises (si hay reúso) | Autorización de funcionamiento | Autoridad sanitaria regional (Seremi de Salud) | OGUC 5.9.1 n.º 1 |
  | Electricidad | Copia de la **declaración de instalación (TE1)** con acuso de recibo de la SEC | Instalador eléctrico autorizado la declara; SEC la inscribe | OGUC 5.9.2; DS 8/2019 Energía art. 16 |
  | Gas | Copia de la inscripción de la **declaración (TC6)** con acuso de recibo de la SEC | Instalador de gas la declara, previa certificación por Entidad de Certificación | OGUC 5.9.3; DS 66/2007; Res. Ex. SEC 1250/2009 |
  | Ascensores, montacargas, escaleras mecánicas | Inscripción vigente del instalador, 3 declaraciones juradas, TE1 de ascensores, informe técnico Anexo C NCh 440, planos y EETT | Instalador inscrito en el Registro de la Ley 20.296 (MINVU) | OGUC 5.9.5; LGUC art. 159 bis |
  | Telecomunicaciones | Registro en el Registro de Proyectos Inmobiliarios + informe del proyectista con mediciones (según 5.2.6) | Proyectista de telecomunicaciones | OGUC 5.9.7; Ley 18.168 art. 7 quáter |
  | Calefacción, agua caliente y climatización | Declaración (según 5.2.6) | Propietario/proyectista | OGUC 5.2.6, 5.9.4 |
- **La constructora coordina** [V, DS 66/2007 art. 21, LeyChile idNorma 263058, versión 2026-09-09, leído 27-nov-2026]: «Las empresas constructoras son responsables de la coordinación entre los proyectos y la ejecución de las obras civiles y especialidades, tales como instalaciones eléctricas, sanitarias, de gas y de comunicaciones». Y deben cuidar que otras faenas no dañen la hermeticidad de las tuberías de gas ni los conductos de evacuación (art. 22). Es el único reglamento de especialidad que lo dice tan explícito; en la práctica aplica a todas [I].
- **Las pruebas se hacen antes de tapar** [V secundaria, RIDAA arts. 103 y 105 vía modulor.cl, leído 27-nov-2026]: agua potable a 10 kg/cm² por 10 minutos sin variación del manómetro; alcantarillado con prueba hidráulica, de bola o luz, segunda prueba tras el relleno y prueba de humo con artefactos instalados. Una cañería embutida en losa sin protocolo de prueba es un riesgo de postventa de 5 años (LGUC art. 18, instalaciones) [V vía ficha `ley-20016-responsabilidad-calidad`].
- **Plazos fijos de los organismos al final** [V]: SEC responde TE1 y TC6 por e-Declarador en **10 días hábiles** (ChileAtiende ficha 2656, actualizada 19-feb-2026); la energización de una instalación nueva se comunica a la SEC con **al menos 15 días** de anticipación (DS 8/2019 art. 17); la sanitaria tiene **10 días** (prorrogables 3) desde la solicitud escrita para la recepción final y el certificado (RIDAA art. 24, vía modulor.cl). Si cualquiera se observa, el reloj vuelve a correr.
- **Ruta crítica real** [I, práctica de obra]: ascensores (fabricación o importación + montaje + ensayos), empalme eléctrico definitivo de la distribuidora y obras de arranque/unión domiciliaria o extensiones de red de la sanitaria. Se piden con meses de anticipación, no cuando la obra está terminada. Ver también `secuencia-edificio-hormigon` §Ruta crítica.

## Detalle técnico

### 1. Sanitarias (agua potable, alcantarillado, aguas lluvias)
- **Marco**: RIDAA, DS 50/2002 del MOP (promulgado 25-ene-2002; modificado por DS MOP 752/2003 y 130/2004 según la copia consolidada citada por StudyLib) [V secundaria, modulor.cl y studylib.es, 27-nov-2026; versión vigente en LeyChile no leída, el idNorma no se pudo confirmar]. Fiscaliza la **SISS**; recibe el **prestador** (empresa sanitaria de la concesión: Aguas Andinas, Esval, Essbio, etc. [I]).
- **Factibilidad** (RIDAA arts. 13-16): se pide al prestador **antes de proyectar**; solo puede negarse si el predio está fuera del territorio operacional; trae datos de red, condiciones técnicas especiales, número único y vigencia; los reclamos van a la SISS [V secundaria, modulor.cl Parte 1 Título IV]. La OGUC exige factibilidad sanitaria en la solicitud de permiso de obra nueva (art. 5.1.6) [V vía ficha `oguc-titulo-5-construccion`].
- **Proyecto** (arts. 17-18): el proyectista entrega el proyecto «informativo» firmado; sin observaciones el prestador lo archiva en **20 días**; con observaciones el total es de 27 días (el plazo se suspende mientras se corrige) [V secundaria, mismo texto; el texto no dice si son días hábiles o corridos].
- **Arranque provisorio de faena** (art. 32): hasta seis meses prorrogables, solo con factibilidad favorable [V secundaria].
- **Conexión y recepción** (arts. 22-24): se entregan el proyecto **as built** firmado (original + 2 copias), certificado de número municipal y datos del contratista; el prestador fija día y hora de conexión; recibida la solicitud escrita de recepción tiene **10 días** (más 3 justificados) para recibir, hacerse cargo del arranque y la unión domiciliaria y emitir el **Certificado de Instalaciones de Agua Potable y Alcantarillado** (inmueble, n.º de cliente, medidor, lectura inicial, caudal comprometido) [V secundaria].
- **Reglas de diseño que se ven en obra** [V, OGUC 5.9.1]: estanque auxiliar en subterráneo; estanque de regulación del máximo horario en edificios colectivos, con bomba elevadora cuando la altura lo exija; elevación automática de aguas servidas para pisos bajo la cota del colector, con válvula de retención.
- **Pruebas** (RIDAA Segunda Parte Título XII) [V secundaria, modulor.cl, 27-nov-2026]:
  | Red | Prueba | Valor |
  |---|---|---|
  | Agua potable (art. 103) | Presión hidráulica, por tramos | ≥ 10 kg/cm² en el punto más alto del tramo, 10 min, sin variación del manómetro; equipos (bombas, estanques) 2 h de funcionamiento. No se pone en servicio sin aprobar |
  | Alcantarillado (art. 105 a) | Hidráulica | 1,60 m de columna de agua sobre la entrada más alta del tramo, ≥ 15 min; tramos de más de dos pisos se dividen |
  | Alcantarillado (art. 105 b-c) | Bola (≤ 150 mm, tolerancia 3 mm) o luz (> 150 mm) | Sin obstrucciones |
  | Alcantarillado (art. 105 d-e) | Asentamiento y pendiente antes de rellenar; **segunda prueba** hidráulica y de bola/luz después del relleno | — |
  | Alcantarillado (art. 105 f) | Humo, con pavimentos, guardapolvos y artefactos instalados | Sin escape por 5 min; sifones con 3 cm de alza |
  | Cámaras (art. 105 g) | Hidráulica a la profundidad de la cámara | Nivel constante ≥ 5 min |

### 2. Electricidad (SEC)
- **Reglamento**: **DS 8/2019 del Ministerio de Energía**, «Reglamento de seguridad de las instalaciones de consumo de energía eléctrica», fechado 31-ene-2019, publicado en el DO el 5-mar-2020 [V, LeyChile idNorma 1143069, versión 2020-03-05, leído 27-nov-2026]. Reemplaza el régimen de la antigua NCh Elec. 4/2003 para instalaciones declaradas después de la vigencia de cada pliego [V, artículo único transitorio; que la norma anterior sea NCh Elec 4/2003 es I].
- **Pliegos Técnicos Normativos RIC N.º 1 a 19**: dictados por **Res. Ex. SEC 33.877** del 30-dic-2020, publicada en el DO el **12-ene-2021**; rigen **180 días corridos** después de esa publicación (≈ 11-jul-2021, cálculo propio) [V, DO n.º 42.852, CVE 1877968, leído 27-nov-2026]. Lista: RIC 01 Empalmes · 02 Tableros · 03 Alimentadores y demanda · 04 Conductores, materiales y canalización · 05 Protección contra tensiones peligrosas · 06 Puesta a tierra y enlace equipotencial · 07 Instalaciones de equipos · 08 Sistemas de emergencia · 09 Autogeneración · 10 Instalaciones de uso general · 11 Instalaciones especiales · 12 Ambientes explosivos · 13 Subestaciones y salas eléctricas · 14 Eficiencia energética para edificios · 15 Infraestructura para recarga de vehículos eléctricos · 16 Subsistemas de distribución · 17 Operación y mantenimiento · 18 Presentación de proyectos · 19 Puesta en servicio [V].
- **Transición** [V, DS 8 artículo único transitorio]: obras nuevas con **permiso de edificación anterior** a la vigencia de los pliegos pueden seguir con la norma anterior; las modificaciones posteriores quedan bajo los pliegos vigentes. La SEC emitió circulares sobre la vigencia de ese permiso (Of. Circ. 89.015 de 30-sep-2021 y Circular 120076 de 7-jul-2022) [I, citadas por vLex en buscador, no leídas].
- **Quién proyecta, ejecuta y declara** [V, DS 8 arts. 8 y 16; DS 92/1983 Economía arts. 6, 7 y 9, LeyChile idNorma 9058, versión 2002-02-07, leído 27-nov-2026]:
  | Tipo de instalación (DS 92 art. 6) | Alcance | Licencia que la habilita (art. 7) |
  |---|---|---|
  | A | Alta y baja tensión, sin límite de potencia | Clase A (o ingeniero civil / de ejecución electricista) |
  | B | Baja tensión hasta 500 kW | Clase A o B |
  | C1 / C2 | Riesgo de explosión o incendio, espectáculos públicos; C1 AT y BT sin límite, C2 BT hasta 500 kW | C1: clase A · C2: A o B |
  | D | Alumbrado BT hasta 100 kW; alimentadores ≤ 10 kW por fase y 100 m | A, B o C |
  | E | Calefacción y fuerza BT hasta 50 kW; alimentadores ≤ 10 kW por fase y 100 m | A, B o C |
  | F | Alumbrado BT hasta 10 kW, sin alimentadores | A, B, C o D |
  | G | Calefacción y fuerza BT hasta 5 kW, sin alimentadores | A, B, C o D |
  Un edificio residencial en altura con subestación o empalme en media tensión cae normalmente en tipo A [I]. El Ministerio de Energía tuvo en consulta pública un reglamento nuevo de instaladores que reemplazaría el DS 92; su estado no se verificó [I].
- **Declaración TE1** [V, ChileAtiende ficha 2656 (SEC), actualizada 19-feb-2026, leída 27-nov-2026]: «Declaración de instalaciones eléctrica interior, código TE1», por **e-Declarador** (Res. Ex. SEC 1.234/2006), sin costo; respuesta en **10 días hábiles** (provisorias: 1 día hábil); si hay observaciones queda en la carpeta «por corregir». La declaración de **instalaciones provisorias de faena** también es obligatoria (DS 8 art. 16) [V].
- **Energización** [V, DS 8 art. 17]: el propietario comunica a la SEC con **≥ 15 días** de anticipación la energización de instalaciones nuevas. Plazos y antecedentes de la puesta en servicio: RIC 19 [V que existe; contenido no leído].
- **Empalme definitivo con la distribuidora** (Enel, CGE, etc.): se solicita con el TE1 inscrito y el proyecto de empalme según RIC 01; su plazo depende de la distribuidora y de si exige obras de extensión de red o un transformador nuevo [I; plazos legales de conexión de la LGSE no leídos]. Es una de las causas típicas de edificio terminado sin recepción [I].
- **OGUC 4.3.10-4.3.11** [V]: edificios de 7 o más pisos y locales de reunión, comercio o industria deben tener un espacio para los empalmes con resistencia al fuego **F-120** y desconexión fácil; alumbrado de emergencia automático en edificios de 7+ pisos con canalizaciones F-60; en edificios de **16 o más pisos**, red eléctrica seca («sin tensión») de uso exclusivo de Bomberos, con toma en fachada del piso de acceso, una salida por piso a ≤ 40 m de cualquier punto y canalización F-120.

### 3. Gas (SEC)
- **Reglamento**: **DS 66/2007 del (entonces) Ministerio de Economía**, «Reglamento de instalaciones interiores y medidores de gas», fechado 2-feb-2007 (DO 19-jul-2007 según Justia, I), que reemplazó al DS 222/1995 [V, LeyChile idNorma 263058, versión 2026-09-09, leído 27-nov-2026]. **Modificado por DS 13/2026 de Energía** (DO 10-ago-2026, rige 30 días corridos después): incorpora **tuberías multicapa** con capa de aluminio (arts. 45.4-45.4.2: mismo fabricante, herramientas del manual, se pueden empotrar en losa o radier con uniones si la materialidad lo resiste, vaina al cruzar muros o elementos estructurales, no sirven como conexión a artefactos) [V, DO n.º 44.521, CVE 2851196, leído 27-nov-2026].
- **Instalador de gas** proyecta y ejecuta según la clase de su licencia SEC (art. 11); si hay gas de red, verifica antes el **certificado de factibilidad de suministro** de la empresa de gas (art. 12, DS 67/2004); debe considerar los proyectos eléctrico, sanitario y de comunicaciones (art. 13); lleva **Libro de Obras** de la instalación de gas (art. 16) [V].
- **Hermeticidad**: los tramos enterrados se prueban antes de tapar la zanja, según el procedimiento de certificación de la SEC; recubrimiento ≥ 60 cm (≥ 80 cm bajo calles con tránsito) [V, DS 66 texto vigente]. Valores de presión y tiempo de la prueba: están en el procedimiento de la SEC y en el texto del reglamento, no extraídos aquí [I].
- **Certificación y sello** [V, Res. Ex. SEC 1250/2009 (10-jul-2009), LeyChile idNorma 1004657, versión 2021-01-29, leído 27-nov-2026]: las instalaciones **nuevas** se certifican por una **Entidad de Certificación de Instalaciones de Gas** autorizada por la SEC **una vez terminadas y antes de su declaración** (art. 1-4 a); las instalaciones en uso se inspeccionan cada **2 años**, y cada **4 años** si obtienen **dos sellos verdes consecutivos** (art. 1-4 b). Calificación: **sello verde** sin defectos; **amarillo** sin defectos críticos pero con mayores o menores; **rojo** con uno o más defectos críticos (arts. 5-3 a 5-5), considerando el sistema colectivo de evacuación de gases. Con rojo o amarillo, la entidad informa a usuarios, administrador y comité la obligación de reparar con instalador registrado y reinspeccionar (art. 3-16).
- **Declaración TC6** («Declaración de instalaciones interiores de gas») por e-Declarador, 10 días hábiles [V, ChileAtiende 2656]. Con ella va la DOM (OGUC 5.9.3) [V].
- Con carga de ocupación ≥ 100, el propietario entrega a Bomberos plano con grifos, accesos, vías de evacuación y **artefactos a gas** (OGUC 5.2.10) [V vía ficha `oguc-titulo-5-construccion`].

### 4. Climatización, calefacción y ventilación
- La OGUC regula salas de calderas y calefacción central en el art. 5.9.4 (sala de calderas con resistencia al fuego tipo c y muros cortafuego, ventilación directa al exterior, una salida por cada 30 m²; doble llave entre agua potable y red de calefacción; cañería de expansión de 25,4 mm; pasos entubados para cañerías en cruces de losas y muros) [V, OGUC 5.9.4].
- **Presurización de escaleras**: obligatoria en las zonas verticales de seguridad de edificios de 7+ pisos; los ductos de toma de aire de presurización con F-60 en toda su extensión; la zona vertical de seguridad no puede contener ductos de aire acondicionado, gas, electricidad ni gabinetes de red húmeda o seca [V, OGUC 4.3.7 n.º 3, 6 y 8].
- Eficiencia energética eléctrica de edificios: RIC 14 [V que existe]. Ventilación de recintos con artefactos a gas y evacuación de gases: DS 66 (contenido no extraído) [I]. Chile no tiene un reglamento único de climatización tipo RITE español; el proyecto HVAC se rige por EETT, normas extranjeras (ASHRAE) y las exigencias anteriores [I].

### 5. Corrientes débiles y telecomunicaciones
- OGUC 5.9.7: las edificaciones que deban contar con **proyecto de telecomunicaciones** según el reglamento del art. 7 quáter de la **Ley 18.168** (General de Telecomunicaciones) cumplen sus especificaciones técnicas [V]. El proyecto de telecomunicaciones es antecedente del permiso de obra nueva (OGUC 5.1.6) y el informe del proyectista con mediciones va a la recepción (5.2.6) [V vía ficha `oguc-titulo-5-construccion`]. El origen es la Ley 20.808 de 2015 (libre elección de proveedor en edificios) y su reglamento de Subtel [I, no leídos].
- Detección y alarma de incendio: obligatoria en edificios de **5 o más pisos con carga de ocupación > 200 personas**, automática, progresiva y zonificada [V, OGUC 4.3.8]. Citofonía, CCTV, control de acceso y BMS son especialidad contractual sin reglamento propio de recepción [I].

### 6. Ascensores (Ley 20.296)
- **Ley 20.296** (DO 23-oct-2008) agregó el **art. 159 bis a la LGUC**: instalación y mantención según fabricante y OGUC; instaladores, mantenedores y certificadores con inscripción vigente en el **Registro Nacional del MINVU**; mantención a cargo del propietario; certificación periódica ingresada a la DOM; multa al propietario de hasta **150 UF** [V, LeyChile idNorma 280149, versión 2022-09-29, leído 27-nov-2026].
- **En obra** (OGUC 5.9.5 n.º 2) [V]: instala solo un inscrito en la especialidad «Instaladores»; no se pueden poner en el pozo elementos ajenos; para recepción: (a) certificado de inscripción, (b) DJ de cumplimiento de NCh y fabricante, (c) DJ de **ensayos previos a la puesta en servicio** (Anexo D de NCh 440/1 o 440/2), (d) DJ de cumplimiento del **Estudio de Ascensores**, (e) **TE1 de los ascensores** inscrito en la SEC, (f) informe técnico Anexo C de NCh 440, (g) planos y EETT. Normas citadas: NCh 440/1, 440/2, 3344/1-2, **3362 (ascensores frente a sismos)**, 3365, 3395.
- **Plano General** con número único por equipo: región + comuna SII + rol + n.º de dos dígitos + letra (A electromecánico, H hidráulico, E escalera, R rampa, M montacargas, I inclinado, F funicular, S especial) [V].
- **Después**: mantención mínima mensual con cuadro anual en la cabina; **primera certificación** a los 2 años de la recepción definitiva en vivienda (equipamiento: 1 año; otros destinos: 1 o 2 años según capacidad de transporte) [V, OGUC 5.9.5 n.º 3-4].

### 7. Red húmeda, red seca y protección contra incendio
- OGUC 4.3.9: las redes de incendio (húmeda y seca) y sus estanques se rigen por el **RIDAA** [V]. OGUC 5.9.1 n.º 5: los grifos pueden derivarse de la matriz doméstica solo si es ≥ 100 mm, o de una cañería independiente ≥ 100 mm [V].
- **Red húmeda** (RIDAA art. 53 a): edificios de **3 o más pisos** y de reunión de personas; boca de **25 mm** mínimo por piso; ningún punto a más de **25 m** de una boca; manguera semirrígida que resista 80 °C y nunca sometida a más de **70 m.c.a.**; diseño para operación simultánea de dos o más bocas [V secundaria, modulor.cl].
- **Red seca** (art. 53 b): edificios de **5 o más pisos**; uso exclusivo de Bomberos, independiente del agua de consumo, acero galvanizado ≥ **100 mm**; verificada para **24 l/s** con **50 m.c.a.** en la boca más desfavorable; dos bocas de entrada de 75 mm a 1 m de altura junto al acceso (la «siamesa», con uniones Storz); bocas en todos los pisos (incluidos subterráneos) a ≤ 40 m de cualquier punto, unión Storz de 52 mm; ventosa arriba y purga abajo; no comparte espacio común con conductores eléctricos [V secundaria].
- **Edificios de 10+ pisos**: conexiones de red seca y húmeda en cada piso dentro de un **vestíbulo** contiguo a la escalera presurizada (≥ 1,10 × 1,60 m, muros con la resistencia de la escalera, puerta F-60 de cierre automático) [V, OGUC 4.3.7 n.º 7].
- **Rociadores**: no son exigencia general de la OGUC para vivienda; aparecen como alternativa (con Estudio de Seguridad) que permite, por ejemplo, alargar recorridos de evacuación de 40 a 60 m (art. 4.2.13) o eximir dinteles en muro cortina (4.3.6). Normas de referencia: NCh 2095/1-6 [V, OGUC]. Si el proyecto los incluye, su recepción la define NCh 2095/6 [V título; contenido INN no leído].

### 8. Coordinación de especialidades (interferencias, shafts, pasadas, BIM)
- **Base legal**: DS 66 art. 21 (constructora coordina) y art. 13 (el instalador de gas considera los otros proyectos) [V]. LGUC/OGUC no tienen un artículo general equivalente leído aquí [I].
- **Pasadas en losas y muros** [I, práctica]: se dejan con camisas (tubos de PVC o acero) antes de hormigonar, según plano de pasadas visado por el calculista; un pique posterior en un elemento estructural requiere autorización del calculista y queda en el Libro de Obras. La OGUC pide pasos entubados para cañerías de calefacción en cruces de losas y muros (5.9.4 n.º 10) y el DS 66 vaina en cruces de tuberías multicapa (45.4.2 b) [V].
- **Shafts** [I]: se asignan por especialidad (sanitario, eléctrico, gas, corrientes débiles, evacuación de gases) con registros por piso; los sellos cortafuego en pasadas de shafts entre sectores deben mantener la resistencia al fuego del elemento que atraviesan (OGUC 4.3 en general) [I sobre el detalle; resistencias de la tabla 4.3.3 no extraídas].
- **BIM y clash detection** [I]: el modelo federado (arquitectura + estructura + MEP) se revisa con detección de colisiones (Navisworks, Solibri, BIMcollab, herramientas IFC/BCF) antes de construir; los conflictos se registran como incidencias BCF con responsable y fecha. La exigencia en obra pública está en el Estándar BIM de Planbim (ver ficha `planbim-estandar-bim`); para validar requisitos de información, un validador IDS (p. ej. IfcTester).
- **Secuencia típica por piso** [I]: instalaciones embutidas en muros y losas dentro del ciclo de obra gruesa (ver `secuencia-edificio-hormigon` §2) → pruebas de presión de embutidos antes de hormigonar o tapar → matrices y alimentadores en shafts → tabiquería → pruebas de redes por piso → artefactos, tableros y prueba de humo → certificaciones.

### 9. Efecto en el plazo de recepción final [I salvo lo marcado]
| Hito | Plazo fijo del organismo | Qué suele demorar en la práctica |
|---|---|---|
| TE1 (e-Declarador) | 10 días hábiles [V] | Observaciones del revisor SEC, as built eléctrico incompleto |
| Aviso de energización | ≥ 15 días antes [V] | — |
| Empalme definitivo | Depende de la distribuidora | Obras de red, transformador, servidumbres: meses |
| Certificación gas + TC6 | TC6 10 días hábiles [V] | Coordinar Entidad de Certificación con artefactos instalados y ductos de evacuación terminados |
| Recepción sanitaria | 10 + 3 días desde la solicitud [V secundaria] | Obras de arranque y unión domiciliaria, extensiones de red del prestador, as built |
| Ascensores | Sin plazo de organismo | Fabricación/importación + montaje + ensayos + TE1 de ascensores |
| DOM | Plazos de la Ley 21.826 (ver `permiso-edificacion-dom`) | Falta de uno solo de los certificados del 5.2.6 |
Regla de obra: **pedir los certificados en paralelo y a lo menos 60-90 días antes** de la fecha meta de recepción, con un responsable por especialidad [I].

## Cómo lo usa Alertín en obra
- «¿Qué me falta para pedir la recepción?» → tabla de §Lo esencial cruzada con el art. 5.2.6; marca qué certificado está pendiente y quién lo emite.
- «¿Podemos tapar la shaft del piso 12?» → pregunta si hay protocolo de prueba de presión del agua potable (10 kg/cm², 10 min) y del alcantarillado (hidráulica 1,60 m, 15 min) firmados.
- «El eléctrico es clase C, ¿puede hacer el edificio?» → no si el edificio tiene media tensión o más de 100 kW de alumbrado / 50 kW de fuerza en sus tipos; necesita clase A o B según potencia (DS 92 arts. 6-7).
- «¿Qué sello quedó en el gas?» → explica verde, amarillo y rojo y la periodicidad 2/4 años.
- Alertas: ascensores sin orden de compra al pasar la mitad de la obra gruesa; empalme definitivo sin solicitud a 6 meses de la recepción; prueba de embutidos no registrada antes de hormigonar; pique en losa o muro sin autorización del calculista; ductos ajenos dentro de la caja de escalera presurizada; red seca sin bocas en subterráneos; TE1 de ascensores olvidado.

## Errores comunes y trampas
- **Confundir el certificado de la sanitaria con la factibilidad**: la factibilidad es al inicio; a la DOM va el certificado de instalaciones del final.
- **Creer que el TE1 inscrito habilita a energizar**: además hay que comunicar la energización con 15 días y tener el empalme de la distribuidora.
- **Usar el instalador de clase equivocada** para el tipo de instalación: la SEC rechaza la declaración.
- **Mezclar redes**: la red seca es exclusiva de Bomberos e independiente del agua de consumo; no se derivan llaves de ella.
- **Gabinetes de red húmeda o ductos dentro de la escalera presurizada**: lo prohíbe el 4.3.7 n.º 6.
- **Dañar instalaciones ya probadas** con faenas posteriores (pique de tabiques, fijaciones): la constructora responde (DS 66 art. 22) y la prueba hay que repetirla.
- **Citar la NCh Elec 4/2003 como vigente** para obras con permiso posterior a los pliegos RIC.
- **Asumir que el «sello verde» es un trámite del edificio nuevo**: lo es de la certificación de la instalación de gas; la periodicidad corre desde ahí.

## Fuentes (consultadas el 27-nov-2026)
1. OGUC, DS 47/1992 MINVU, texto vigente (versión 2026-10-02), arts. 4.2.13, 4.3.6-4.3.11, 5.9.1-5.9.7: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=8201 · https://www.bcn.cl/leychile/navegar?idNorma=8201
2. DS 8/2019 Energía, Reglamento de seguridad de instalaciones de consumo de energía eléctrica: https://www.bcn.cl/leychile/navegar?idNorma=1143069
3. Res. Ex. SEC 33.877/2020, DO 12-ene-2021 (dicta RIC 1-19): https://www.achs.cl/doc-noticia/Documents/mailing/achs-2709/REx_33877_30122020_SEC_Dicta_Pliegos_tecnicos.pdf
4. DS 92/1983 Economía, Reglamento de instaladores eléctricos: https://www.bcn.cl/leychile/navegar?idNorma=9058
5. ChileAtiende (SEC), Declaración de instalaciones a través de e-Declarador (TE1, TC6; plazos), act. 19-feb-2026: https://www.chileatiende.gob.cl/fichas/2656
6. ChileAtiende (SEC), Declaración presencial de instalaciones de electricidad, gas y combustibles: https://www.chileatiende.gob.cl/fichas/2686
7. DS 66/2007 Economía, Reglamento de instalaciones interiores y medidores de gas (versión 2026-09-09), arts. 11-16, 21-22: https://www.bcn.cl/leychile/navegar?idNorma=263058
8. DS 13/2026 Energía, modifica DS 66 (multicapa), DO 10-ago-2026: https://www.diariooficial.interior.gob.cl/publicaciones/2026/08/10/44521/01/2851196.pdf
9. Res. Ex. SEC 1250/2009, certificación e inspección de instalaciones interiores de gas (sellos): https://www.bcn.cl/leychile/navegar?idNorma=1004657
10. Ley 20.296 (LGUC art. 159 bis): https://www.bcn.cl/leychile/navegar?idNorma=280149
11. RIDAA DS 50/2002 MOP, reproducción de modulor.cl (secundaria): Parte 1 Título IV https://modulor.cl/especialidades/sanitarias/parte-1-titulo-04-tramitacion-proyectos-y-obras/ · Parte 2 Título IV https://modulor.cl/especialidades/sanitarias/parte-2-titulo-04-red-de-incendio/ · Título XII https://modulor.cl/especialidades/sanitarias/parte-2-titulo-12-construccion-y-pruebas/
12. Copia consolidada RIDAA con modificaciones (secundaria): https://studylib.es/doc/9518186/decreto-50-mop

## Temas nuevos que abrió esta ficha (para el backlog)
- `ridaa-texto-vigente-siss` — leer el RIDAA vigente en LeyChile/SISS (modificaciones posteriores a 2004, días hábiles o corridos, aguas grises) y contrastar con modulor.
- `empalme-electrico-distribuidora-plazos` — solicitud de empalme y extensión de red con Enel/CGE, plazos de la LGSE y RIC 01/19.
- `ric-19-puesta-en-servicio` — contenido del RIC 19 y RIC 18: antecedentes y plazos de la declaración y energización.
- `ley-20808-telecomunicaciones-edificios` — proyecto de telecomunicaciones, reglamento Subtel y recepción.
- `seguridad-incendio-oguc-4-3-estudio-seguridad` — resistencias al fuego (tabla 4.3.3), sectorización, sellos de pasadas, rociadores NCh 2095 y estudio de seguridad.
- `coordinacion-bim-mep-clash-detection` — método de coordinación MEP con modelo federado, BCF e indicadores de interferencias en obras chilenas.

> [28-nov, ficha ridaa-texto-vigente-siss] Desde el 10-feb-2009 todos los plazos del RIDAA son días hábiles (art. 108): los 10 + 3 días de la recepción sanitaria son hábiles. El documento se llama «Certificado de Instalaciones de Agua Potable y de Alcantarillado» (no «certificado de dotación»).
