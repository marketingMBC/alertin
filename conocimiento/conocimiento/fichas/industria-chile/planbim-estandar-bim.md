# Planbim (Corfo) y el Estándar BIM para Proyectos Públicos de Chile: documentos, exigencia real, adopción y qué significa para la constructora que licita
Área: industria-chile · Fecha: 2026-11-27 · Confianza: alta (Estándar, Observatorio y Encuesta leídos en PDF) / media (estado institucional 2026)

Autoría: investigación openBIM asistida por IA, para Alertín. Convención: **[V]** leído en la fuente primaria, con página y fecha de consulta; **[I]** inferido o tomado de fuente secundaria.

## En una frase
Chile tiene desde junio de 2019 un **Estándar BIM para Proyectos Públicos** (v1.1 de junio de 2021, hecho por Planbim/Corfo) que ordena cómo el mandante pide información (**SDI BIM**) y cómo el proveedor responde (**PEB de Oferta y Definitivo**); **no existe ley ni decreto que obligue BIM en todas las licitaciones**: lo exige cada institución en sus bases, el programa Planbim terminó su ciclo y hoy la política sigue por el MOP, el MINVU y la Hoja de Ruta BIM (CChC), con el Estándar en actualización desde septiembre de 2026 para alinearlo a ISO 19650.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Planbim** fue un programa Corfo a 10 años (2016-2025), dentro de Construye 2025, con dos metas: BIM en proyectos públicos de edificación e infraestructura **al 2020** y requisito BIM en proyectos **privados al 2025 integrado con DOM en Línea** [V, Observatorio BIM, Planbim 2022, p. 10, consultado 27-nov-2026]. La meta privada no se cumplió: no hay exigencia BIM en el permiso de edificación [I, ver ficha `permiso-edificacion-dom`].
2. **«Mandato» ≠ ley.** Lo de 2016 fue un convenio público-privado (MOP, Corfo, MINVU, Economía, Hacienda, CChC, Instituto de la Construcción) [I, tesis UDD/UChile vía búsqueda 27-nov-2026]. Blogs comerciales dicen «obligatorio en MOP desde 2020 y en todas las instituciones desde 2025»: eran **metas**, no norma [V, Observatorio p. 10; research previo 19-oct-2026 §c.1].
3. **El documento que manda en tu licitación es la SDI BIM de las bases**, no el Estándar en abstracto. El Estándar es la plantilla de cómo se escribe esa SDI y cómo respondés con el PEB.
4. **Lo que pide el Estándar al proveedor:** modelos en **IFC 2x3 como mínimo** (más LandXML si aplica y el nativo), exportados con la MVD de la etapa [V, Estándar v1.1 §5.3.3, p. 46]; un **PEB de Oferta** con la propuesta y un **PEB Definitivo** tras adjudicar (plantillas en Anexos IV y V) [V, §4.6, pp. 35-36].
5. **Cómo se dimensiona la información:** cuatro conceptos, **Usos BIM** (25, Penn State), **EAIM** (9 estados de avance), **TDI** (15 tipos de información, A a O) y **NDI** (6 niveles, base AIA/BIMForum LOD) [V, §5.2.1, p. 42; §5.5-5.7].
6. **Adopción (Encuesta Nacional BIM 2025, U. de Chile):** 46 % de usuarios regulares; **constructores, 32 %, el más bajo**, con un cuarto sin contacto con BIM [V, Informe 2025, pp. 3-4]. En proyectos públicos, **91 %** de los usuarios usó BIM porque el mandante lo pidió [V, p. 13].
7. **Estado 2026:** MOP con Plan BIM 2025-2028; MINVU con Estrategia 2026-2035 y Plan 2026-2028 **por oficializar**, SDI BIM en DS 19, DS 49, DS 27 y Espacios Públicos y observaciones por **BCF**; CDT convocó el 16-sep-2026 a consultoras para **actualizar el Estándar** (ISO 19650, nuevos usos) [V, minvu.gob.cl y rutabim.cl, 27-nov-2026].
8. **Ojo con planbim.cl:** el dominio hoy (27-nov-2026) sirve un sitio de contenidos genérico «PlanBIM — Tecnología, construcción y BIM» sin firma de Corfo [V, GET 200 a https://planbim.cl, 27-nov-2026]. **No es fuente oficial.** Los documentos de Planbim viven en **construye2025.cl** (wp-content) y en minvu.gob.cl.

## Detalle técnico

### a. Historia y gobernanza
| Año | Hito | Fuente |
|---|---|---|
| 2013 | Primeras licitaciones públicas con BIM (MOP, antes de Planbim) | [V, Observatorio p. 8] |
| 2016 | Corfo formaliza Planbim dentro del Programa Estratégico Construye 2025; convenio público-privado | [V, Observatorio p. 10] |
| 2016→2018 | Licitaciones con BIM se duplican de 2016 a 2017 y otra vez hacia 2018 | [V, Observatorio p. 8] |
| jun-2019 | Estándar BIM para Proyectos Públicos, 1.ª edición | [V, Estándar v1.1, créditos] |
| jun-2021 | Versión 1.1: solo correcciones editoriales (BS 1192, ISO 19650, nomenclatura pp. 69-70, siglas, tablas TDI) | [V, Estándar v1.1, créditos] |
| abr-2022 | Observatorio BIM, 1.er reporte 2013-2020 (1.990 licitaciones) | [V, Observatorio p. 8] |
| dic-2023 | Planbim en receso por falta de financiamiento | [I, research previo 11-sep-2026; sin documento Corfo encontrado el 27-nov-2026] |
| 2024 | Hoja de Ruta BIM liderada por la CChC, 17 organismos, meta 70 % de adopción al 2028 | [I, UChile/Portal Innova vía búsqueda 27-nov-2026; research previo 19-oct §c.1] |
| 1-sep-2025 | MOP lanza Plan de Implementación BIM 2025-2028 (Aeropuertos, Arquitectura, Obras Hidráulicas, Obras Portuarias, Vialidad) | [V extracto, DGOP-MOP, consultado 19-oct-2026] |
| dic-2025 | Hoja de Ruta: 50 % de sus acciones terminadas (7 de 14) | [V extracto, rutabim.cl 10-dic-2025, consultado 19-oct-2026] |
| ago-2025 | Chile vuelve a la Red BIM de Gobiernos Latinoamericanos (la noticia DGOP es del 23-jul-2026; corregido 27-nov, ficha mop-plan-bim-2025-2028) | [V extracto, DGOP-MOP, consultado 19-oct-2026] |
| 16-sep-2026 | CDT, vía subcomité de la Hoja de Ruta, abre convocatoria a consultoras para actualizar el Estándar | [V, rutabim.cl/2026/09/16/convocatoria, 27-nov-2026] |
| 23-oct-2026 | ChileValora y CDT impulsan perfil de competencias «Gestión Digital de Obra» | [V, titular en rutabim.cl, 27-nov-2026] |

La convocatoria dice textual que el Estándar, «a más de cinco años de su publicación», debe actualizarse por «la incorporación de nuevas normativas internacionales —como la familia de estándares ISO 19650—, el desarrollo de nuevos usos BIM y la experiencia acumulada», y advierte que sin estándar actualizado las instituciones harían «versiones propias» y habría fragmentación [V, rutabim.cl, 27-nov-2026]. **Al 27-nov-2026 no encontré adjudicación ni borrador público** [V, búsqueda 27-nov-2026].

### b. El Estándar BIM para Proyectos Públicos v1.1 (estructura)
Título completo: «Estándar BIM para Proyectos Públicos. Intercambio de Información entre Solicitante y Proveedores», v1.1, jun-2021, licencia CC BY-NC 4.0 [V, PDF construye2025.cl, 27-nov-2026].

| Capítulo / anexo | Qué trae | Pág. |
|---|---|---|
| 4.4 COBie y MEI | Parámetros COBie como set mínimo de datos para operación; Manual Básico de Entrega de Información (12 pasos) | 34 |
| 4.5 SDI BIM | Lo que escribe el **Solicitante** (mandante): objetivos, entregables, modelos, EAIM, usos, TDI/NDI, colaboración, organización | 35 |
| 4.6 PEB | Respuesta del **Proveedor**: PEB de Oferta (con la oferta) y PEB Definitivo (tras adjudicar) | 35-36 |
| 5.3 Modelos | 9 tipos: Sitio, Volumétrico, Arquitectura o Diseño de Infraestructura, Estructura, MEP, Coordinación, Construcción, As-Built, Operación. Coordinación = federado de al menos ARQ/infra + EST + MEP | 43-46 |
| 5.5 EAIM | 9 estados: DC, DA, DB, DD (diseño), CC, CM, AB (construcción), PM, GM (operación). Una entrega puede mezclar modelos en estados distintos | 48-51 |
| 5.6 + Anexo I | 25 usos BIM con ficha (p. ej. 2 Estimación de cantidades y costos, 6 Coordinación 3D, 16 Planificación de obra, 19 Control de obra, 20 As-built, 21 Gestión de activos) | 52-103 |
| 5.7 TDI / NDI | 15 TDI (A metadata … F costo, L fases y calendarización, M logística, N comisionamiento, O gestión de activos); 6 NDI por entidad, no por modelo | 56-66 |
| 5.8 Colaboración | CDE con 4 estados (trabajo en progreso, compartido, publicado, archivado, citando ISO 19650-1/-2); BCF para observaciones; reuniones | 67-68 |
| 5.9 Organización | Nomenclatura de archivos (Proyecto-Organización-Disciplina-Zona-Nivel-Tipo-Número…, base BS 1192) y clasificación | 69-74 |
| Anexo II | Matriz de Roles BIM: Revisión, Modelación, Coordinación, Gestión y Dirección en BIM | 104-117 |
| Anexos III-V | MEI; plantillas PEB de Oferta (formularios A-D) y PEB Definitivo (agrega sección E) | 118-150 |

**Base normativa declarada** (Tabla 01, p. 21): ISO 29481 (IDM), ISO 16739-1:2018 (IFC), BCF, ISO 12006-3 (IFD/bSDD), MVD, BS 1192-4 (COBie), **ISO 19650-1 y -2:2018**, AIA G202-2013 y BIMForum LOD, Penn State 2.1, VA BIM Guide, BS 1192:2007+A2 [V, p. 21].

**Relación con ISO 19650 (lectural especialista openBIM):** el Estándar **cita** ISO 19650 pero su vocabulario es propio: SDI BIM ≈ EIR/requisitos de intercambio de información; PEB de Oferta ≈ BEP pre-designación; PEB Definitivo ≈ BEP post-designación; NDI ≈ LOD de la AIA, **no** LOIN de ISO 7817-1:2024; EAIM ≈ hitos de entrega [I, comparación del especialista openBIM]. La actualización 2026 apunta justamente a cerrar esa brecha [V, convocatoria].

### c. Exigencia en licitaciones públicas: lo que hay y lo que no
- **Observatorio BIM 2013-2020** (Planbim, abr-2022): 1.990 licitaciones de la Dirección de Arquitectura, Aeropuertos y Concesiones del MOP, la Corporación Administrativa del Poder Judicial y la Subsecretaría de Redes Asistenciales (MINSAL); **131 con BIM (≈7 %)**, pero **70 % de la inversión** licitada incluía BIM: BIM se pide en los proyectos grandes [V, Observatorio p. 8].
- Al 2020, «la gran mayoría» de las licitaciones con BIM ya pedía aspectos estandarizados mínimos; el estudio pide apoyo a **MINSAL y MINEDUC**, que no tenían requisito estandarizado [V, Observatorio pp. 8-9].
- **MOP:** la Dirección de Arquitectura arma sus TDR BIM con el Estándar: objetivos y usos, estado del proyecto + NDI + TDI, entregables PEB + modelos + documentos + formatos, roles BIM [V, «Nuevos Requerimientos BIM», DA-MOP, PDF nov-2024, 27-nov-2026]. Plan BIM MOP 2025-2028 en curso [V extracto].
- **MINVU:** pilotos desde 2020 (sobre todo DS 19); SDI BIM publicadas para **DS 19, DS 49, DS 27 y Espacios Públicos**; MINVU prepara la SDI, Serviu la entrega en el llamado, la entidad desarrolladora responde con el PEB y las observaciones van por **BCF** (sin versión indicada); promueve openBIM e IFC; Mesa Técnica BIM activa en 2026 [V, minvu.gob.cl/ditec/bim-en-minvu, 27-nov-2026]. Ejemplo: SDI DS 49 v1.4 (2022) separa PEB de oferta y definitivo [V extracto, PDF MINVU].
- **Salud / concesiones hospitalarias:** piden BIM en bases propias [I; sin cifra vigente verificada]. Codelco pide BIM + AWP en el 100 % de sus licitaciones de ingeniería [V extracto, rutabim 10-dic-2025, vía research 19-oct].
- **Mercado Público:** las licitaciones de obra MOP/MINVU entraron a mercadopublico.cl el 12-dic-2025 (rigen por DS 75/2004) [I, research previo 19-oct §c.1]. El requisito BIM aparece en las **bases técnicas o TDR adjuntos**, no como campo del portal [I].
- **No hay** ley, decreto ni resolución general que haga obligatorio BIM [V, búsqueda sin hallazgos 19-oct y 27-nov-2026].

### d. Adopción: Encuesta Nacional BIM (U. de Chile, Mauricio Loyola)
La encuesta **no es de Planbim**: la hace el Departamento de Arquitectura de la U. de Chile «por mandato propio y con financiamiento interno»; MOP (Registro de Consultores y Contratistas), CChC, colegios, AOA, ADI, CDT e IC solo distribuyeron [V, Informe 2025 p. 17]. La Hoja de Ruta la oficializó como instrumento único de medición [V extracto, FAU 19-dic-2025].

| Edición | Usuario regular | Ocasional | Indirecto | No usuario |
|---|---|---|---|---|
| 2013 | 23 % | 14 % | 2 % | 61 % |
| 2016 | 22 % | 27 % | 4 % | 47 % |
| 2019 | 34 % | 29 % | 6 % | 31 % |
| 2022 | 41 % | 31 % | 8 % | 20 % |
| 2025 | **46 %** | 26 % | 11 % | 17 % |
[V, Informe 2025, gráfico p. 3; lectura de barras apiladas, cada año suma 100]

- **2025 por disciplina (regulares):** Arquitectura 54 %, Ing. estructural 51 %, Ing. MEP 39 %, **Construcción 32 %** (25 % sin contacto, 17 % indirecto). El constructor de hoy está donde el arquitecto estaba en 2016 [V, p. 4].
- **Por zona:** Metropolitana 53 %, Sur 40 %, Austral 34 %, Centro 32 %, Norte 23 % [V, p. 4].
- **Usos en obra, rezagados:** frecuencia «siempre/frecuente» de estimación de costos 18 %, programación de obras 14 %, control e inspección de obras 14 % (contra 49 % revisión de diseño) [V, p. 5].
- **Motivación:** 43 % usó BIM solo por requerimiento del cliente; **91 %** en proyectos públicos por exigencia del mandante [V, p. 13].
- **Muestra:** 1.251 respuestas válidas de 1.607, 24-sep a 15-oct-2025, no probabilística, **sesgo al alza declarado** [V, p. 17]. Citar siempre «de los profesionales encuestados».

### e. Edificación privada
No existe un estándar oficial de entrega BIM para edificación privada ni exigencia BIM en el permiso DOM: la meta Planbim «privados al 2025 vía DOM en Línea» no se materializó [I, Observatorio p. 10 + ausencia de norma en LGUC/OGUC, ver fichas normativas]. Los privados usan el Estándar público como referencia voluntaria o guías propias de la empresa o del gremio [I].

## Cómo lo usa Alertín en obra
- **«Nos llegó una licitación MOP/Serviu con BIM, ¿qué hacemos?»** → buscar la SDI BIM en las bases; listar modelos, EAIM por entrega, usos y TDI/NDI; armar el PEB de Oferta con las plantillas del Anexo IV; confirmar formato IFC (2x3 mínimo) y MVD; preguntar si las observaciones vienen por BCF.
- **Alerta de alcance:** si la SDI pide Uso 2 (cantidades y costos) o 19 (control de obra), el modelo debe traer cantidades: Alertín avisa que eso se valida con IDS sobre el IFC antes de comprometer cubicación (el especialista openBIM lo corre).
- **Traducción de jerga:** «EAIM CM» = modelo de construcción/montaje; «NDI 6» = datos de garantía y mantención (no existen en diseño, Estándar §5.7.2).
- **Responder con cifras correctas:** «46 % de los profesionales encuestados es usuario regular (2025), constructores 32 %».
- **Corregir mitos:** «BIM es obligatorio por ley desde 2020» → falso; lo exigen las bases de cada institución.

## Errores comunes y trampas
1. Citar **planbim.cl** como fuente oficial: hoy es otro sitio. Usar construye2025.cl, minvu.gob.cl, rutabim.cl.
2. Decir «Encuesta de Planbim»: es de la U. de Chile.
3. Confundir **NDI** (AIA LOD, 6 niveles) con LOIN ISO 7817-1; pedir «LOD 300» en un PEB chileno no corresponde: se habla de NDI por TDI y EAIM.
4. Asumir que el Estándar ya es ISO 19650: lo cita, pero la actualización recién se convocó (sep-2026).
5. Creer que «7 % de licitaciones con BIM» significa poca exigencia: es el 70 % del monto.
6. Prometer en el PEB usos de obra (4D/5D, control de obra) sin capacidad real: el PEB de Oferta pide recursos y experiencia por uso (formulario B.3) y se evalúa.
7. Entregar solo nativo (.rvt): el Estándar exige IFC además del nativo.
8. Decir «Planbim cerró y el Estado abandonó BIM»: el programa entró en receso, pero MOP, MINVU y la Hoja de Ruta siguen.

## Fuentes (URL, fecha de consulta)
- Planbim, «Estándar BIM para Proyectos Públicos» v1.1 (jun-2021), https://construye2025.cl/wp-content/uploads/2022/07/Estandar-BIM.pdf — leído 27-nov-2026.
- Planbim Corfo, «Observatorio BIM: Estudio de Licitaciones Públicas con BIM en Chile 2013-2020» v1.1 (2022), https://construye2025.cl/wp-content/uploads/2025/01/Observatorio_BIM_Licitaciones_Publicas_en_Chile_V1.1_vertical.pdf — leído 27-nov-2026.
- Loyola, M., «Encuesta Nacional BIM 2025: Informe de resultados» (dic-2025), https://fau.uchile.cl/dam/jcr:a81836e4-ba1a-4d39-8a14-4f6287aa5cb4/Encuesta%20Nacional%20BIM%202025%20-%20Informe%20de%20resultados.pdf — leído 27-nov-2026.
- CDT / Hoja de Ruta BIM, «Convocatoria empresas para actualización del Estándar BIM para Proyectos Públicos» (16-sep-2026), https://www.rutabim.cl/2026/09/16/convocatoria/ — leído 27-nov-2026.
- MINVU, «BIM en Minvu», https://www.minvu.gob.cl/ditec/bim-en-minvu/ — leído 27-nov-2026.
- MINVU, SDI BIM DS 49 v1.4, https://www.minvu.gob.cl/wp-content/uploads/2023/07/minvu-bim-pro-ds49-sdi.pdf — extracto vía búsqueda 27-nov-2026.
- Dirección de Arquitectura MOP, «Nuevos Requerimientos BIM», https://arquitectura.mop.gob.cl/uploads/sites/6/2024/11/Requerimientos_BIM.pdf — leído 27-nov-2026.
- DGOP-MOP, Plan BIM 2025-2028 (1-sep-2025) y Red BIM Gob Latam (23-jul-2026) — extractos (consultado 19-oct-2026).
- https://planbim.cl — GET 27-nov-2026: sitio de contenidos no oficial.

## Temas nuevos que abrió esta ficha (para el backlog)
- sdi-peb-como-responder — Cómo leer una SDI BIM y armar el PEB de Oferta en una licitación pública (formularios A-E).
- minvu-bim-ds19-ds49 — BIM en programas MINVU (DS 19, DS 49, DS 27): SDI, Serviu, BCF y qué cambia para la entidad desarrolladora.
- hoja-de-ruta-bim-cchc — Hoja de Ruta BIM (CChC/CDT): 14 acciones, gobernanza, meta 70 % al 2028.
- mop-plan-bim-2025-2028 — Plan BIM MOP 2025-2028 por Dirección y requisitos en TDR.
- ndi-vs-loin-iso-7817 — NDI/TDI del Estándar chileno frente a LOIN ISO 7817-1 e IDS.
- competencias-gestion-digital-obra — Perfil ChileValora «Gestión Digital de Obra» y roles BIM en obra.
