# Exigencias BIM en las bases de hospitales públicos en Chile: bases tipo del Segundo Programa de Concesiones de Establecimientos de Salud (MOP-DGC) y la vía sectorial (Servicios de Salud / MINSAL)
Área: proyectos · Fecha: 2026-11-27 · Confianza: alta para concesiones (bases tipo Res. DGC N.º 0014/2019, anexo complementario Red Biobío y 26 circulares aclaratorias leídos en la fuente, por OCR de PDF escaneados, con las tablas clave cotejadas contra la imagen); media para la práctica de fiscalización (dípticos e informes ejecutivos DGC 2022-2026); **baja** para la vía sectorial (no encontré bases de un Servicio de Salud con requisitos BIM)

Autor: investigación asistida por IA para Alertín. Convención: **[V]** leído en la fuente primaria (documento, página, fecha de consulta); **[I]** inferido o práctica. No repite: el modelo concesión vs. sectorial, aislación y puesta en marcha (ver `fichas/proyectos/hospitales-concesiones.md`); cartera, montos y BIM de Calama y Collipulli-Temuco (ver `fichas/industria-chile/concesiones-mop-cartera.md` §7-8); cómo responder una SDI y llenar el PEB formulario por formulario (ver `fichas/industria-chile/sdi-peb-como-responder.md`); el Plan BIM MOP 2025-2028 y las SDI de la Dirección de Arquitectura (ver `fichas/industria-chile/mop-plan-bim-2025-2028.md`). Esta ficha resuelve el pendiente «No verificado» del §5 de la ficha de hospitales: **sí, las bases tipo exigen BIM con niveles de información definidos por entrega.**

## En una frase
Desde 2019 todo hospital concesionado del «Segundo Programa de Concesiones de Establecimientos de Salud» (Red Biobío, Red Los Ríos-Los Lagos, La Serena, Coquimbo, Instituto Nacional del Cáncer, entre otros) se licita con unas **bases tipo** (Res. DGC N.º 0014 de 16-abr-2019) cuyo **artículo 1.8.18 «Sistema BIM»** obliga al concesionario a diseñar con BIM según el **Estándar BIM para Proyectos Públicos** de Corfo/Planbim, a montar una **Unidad BIM (UBIM)** independiente del equipo de diseño, a entregar un **Plan de Implementación BIM / PEB**, un informe mensual **«Estado del Arte de los Usos de BIM»**, modelos en **IFC 2x3 + MVD + nativo**, coordinación en **BCF**, un **modelo de operación** integrado al sistema de mantenimiento (SIC), y a ceder al MOP la propiedad del sistema; el Inspector Fiscal fiscaliza por el Libro de Obra y las faltas se multan entre 40 y 150 UTM, por vez o por día.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Hay bases tipo, y BIM está adentro.** Res. DGC N.º 0014 de 16-abr-2019 (toma de razón jun-2019) «aprueba formato tipo de Bases de Licitación para el Segundo Programa de Concesiones de Establecimientos de Salud»; cada contrato las completa con un **Anexo Complementario** («Tema a especificar por contrato») y circulares aclaratorias [V, PDF DGC, leído 27-nov-2026]. El BIM está en los arts. 1.8.18 a 1.8.18.6, en la definición n.º 79 «Sistema BIM o BIM» y en el art. 2.4 (Proyecto Definitivo) [V].
2. **El Estándar de Planbim entra por contrato.** El anexo complementario de Red Biobío obliga a cumplir el «Estándar BIM para Proyectos Públicos» de CORFO (versión jun-2019, listado entre los antecedentes del art. 1.3.4) en exigencias, procedimientos, formatos del Plan de Implementación y especificaciones del sistema [V, Res. Ex. DGC N.º 1600 de 21-ago-2020, pp. 15, 46-52].
3. **UBIM: 5 cargos en construcción, 2 en explotación.** Dirección, Gestión, Coordinación, Modelación y Revisión en BIM durante la construcción; Coordinación y Modelación durante toda la explotación; profesionales con 3 años de experiencia BIM y participación en coordinación BIM de hospitales de 10.000 a 40.000 m² según cargo; antecedentes al IF en 75 días y UBIM operando en 90 días desde el inicio de la concesión; **jerárquicamente independiente** del equipo que diseña [V, bases tipo art. 1.8.18.2; Circular Aclaratoria N.º 3 Red Biobío, mar-2021, rectificación 15].
4. **Las entregas del Proyecto Definitivo se miden por EAIM.** Tres entregas parciales con tabla de «Estado de avance de la información» por modelo (Sitio, Volumétrico, Arquitectura, Estructura, MEP, Coordinación, Construcción, As-Built, Operación), de DA a DD; en la tercera entrega van las **cubicaciones obtenidas de los modelos**, el modelo de Construcción en DB y el **modelo de Operación** en DA [V, CA N.º 3 Red Biobío, rectificación 43; CA N.º 2 Red Los Ríos-Los Lagos, may-2021].
5. **Formatos y colaboración fijados.** Planos en PDF y DWF/DWFx; planillas en hoja de cálculo y PDF; modelos en **IFC 2x3 + MVD de la etapa + nativo**; informes de coordinación y **RDI apoyados en archivos BCF**, descritos en el PEB [V, anexo complementario Red Biobío, art. 1.8.18.1, pp. 50-51].
6. **Lo que se le reporta al IF todos los meses.** Informe «Estado del Arte de los Usos de BIM» (IEA o IMEA): IF revisa en 10 días, el concesionario responde en 5 días hábiles, se repite hasta aprobar [V, bases tipo art. 1.8.18.1]. En obra se ve así: Buin-Paine anota en el **«LOD BIM»** (Libro de Obra Digital, sección BIM) el «Informe IMEA Usos BIM octubre 2025» (folio 256) y sus respuestas (folios 257-259) [V, informe ejecutivo DGC nov-2025].
7. **El sistema BIM es del MOP.** Art. 1.8.18.5: el sistema y su información son propiedad del MOP, bien afecto a la concesión (art. 15 Ley de Concesiones); los sistemas informáticos desarrollados se entregan **con código fuente**; se inscribe en el Registro de Propiedad Intelectual **a nombre del MOP** dentro de 30 días de aprobado el Plan de Implementación, y se acredita antes de pedir la PSP [V, bases tipo]. Trampa directa para cualquier proveedor de software (ver «Para Alertín»).
8. **Multas BIM (rangos de las bases tipo).** Menos graves, por vez: 80-100 UTM por incumplir 1.8.18.1, 1.8.18.3 o 1.8.18.6; **100-150 UTM** por no constituir u operar la UBIM o por no ser independiente del diseño. Leves: 40-60 UTM **por día** por atrasos en informes, Plan de Implementación, UBIM y licencias, y 40-60 UTM por vez por nombrar o reemplazar Encargados BIM sin aprobación del IF. El IF propone, el DGC resuelve [V, bases tipo, Tabla N.º 1, multas B.92-B.95 y C.8-C.13].

## Detalle técnico

### 1. Dos generaciones de bases tipo de hospitales concesionados
| Bases tipo | Fecha | Qué dicen de BIM | Contratos | Marca |
|---|---|---|---|---|
| Programa de Concesiones de Infraestructura Hospitalaria (bases tipo HSG; también HFB, HRA) | Res. DGC de ene-2012 (según OCR de la portada) | Define BIM como «nueva plataforma computacional»; pide «diseñar e implementar un **sistema de modelación BIM o un sistema similar**» aprobado por el IF para ver en tiempo real el Proyecto Definitivo y alertar interferencias; libre acceso del IF | Hospital del Salvador + Geriatría, Félix Bulnes, Antofagasta | [V, «Bases-Tipo-de-Licitacion-HSG.pdf», pp. 7, 35, 46, 88; fecha [I] por OCR] |
| **Segundo Programa de Concesiones de Establecimientos de Salud** | Res. DGC N.º 0014, 16-abr-2019 | Art. 1.8.18 completo (UBIM, Plan de Implementación, usos, especificaciones, propiedad, licencias), multas específicas, BIM en Proyecto Definitivo (art. 2.4) y en explotación | Red Maule, Buin-Paine, Red Biobío, Red Los Ríos-Los Lagos, La Serena, Coquimbo, Instituto Nacional del Cáncer, Red O'Higgins [I: los dípticos y circulares de estos contratos citan el «formato tipo» del Segundo Programa] | [V, «Resol.-DGC-N°0014-Bases-Tipo-de-Hospitales-6.pdf», 218 pp.] |

La vista considera la Res. MOP (ex.) N.º 283 de 15-feb-2019 que aprueba el acuerdo marco MINSAL-MOP de 12-sep-2018 [V, bases tipo p. 1].

### 2. Artículo 1.8.18, punto por punto (bases tipo 2019)
| Artículo | Obligación | Plazo (Red Biobío) | Multa (rango tipo) | Marca |
|---|---|---|---|---|
| 1.8.18 Sistema BIM | Hacer el Proyecto Definitivo de todas las obras con el Sistema BIM; usarlo **durante todo el contrato** como forma de interacción técnica entre actores | — | — | [V] |
| 1.8.18.1 Obligaciones | Diseñar, desarrollar y explotar los Usos BIM del anexo, **sin poder alegar restricciones de software**; informe mensual «Estado del Arte de los Usos de BIM» | IF revisa 10 días; respuestas 5 días hábiles | B.92: 80-100 UTM por vez; C.8: 40-60 UTM por día de atraso | [V] |
| 1.8.18.2 UBIM | Unidad BIM independiente del diseño, con autoridad en todas las etapas y en las recepciones internas; Encargados nombrados, removidos o reemplazados solo con aprobación del IF (IF responde en 10 días) | Antecedentes 75 días; UBIM operando 90 días | B.93: 100-150 UTM; C.9-C.11: 40-60 UTM | [V] |
| 1.8.18.3 Plan de Implementación BIM | Procesos, flujos de información, tecnología, estándares y recursos para cumplir los usos; elaborado por la UBIM; formato del Estándar Planbim | **135 días** desde el inicio de la concesión; IF revisa 30 días; respuestas 15; revisión 15 | B.94: 80-100 UTM; C.12: 40-60 UTM por día | [V] |
| 1.8.18.4 Especificaciones técnicas | Operar el sistema toda la concesión: soporte, telecomunicaciones, **seguridad contra accesos no autorizados**, datos siempre actualizados; criterios del Estándar Planbim | — | — | [V] |
| 1.8.18.5 Propiedad | Sistema e información del MOP; código fuente; registro de propiedad intelectual a nombre del MOP | 30 días desde aprobado el Plan; certificado antes de la PSP | — | [V] |
| 1.8.18.6 Licencias | Instalar todo el software que pida el IF para los usos (web, escritorio, móvil) y mantener licencias vigentes toda la concesión | 30 días desde aprobado el Plan | B.95: 80-100 UTM; C.13: 40-60 UTM por día | [V] |
Fuentes: bases tipo pp. 37-39 y 53-56; anexo complementario Red Biobío pp. 46-52 [V, leídos 27-nov-2026]. Las multas B son «menos graves» y las C «leves» según la estructura de la Tabla N.º 1 (la categoría A está rotulada «Graves» en el OCR; B y C, [I] por orden). Toda referencia a «día» es día completo o fracción [V].

**PEB vs. Plan de Implementación.** Las bases tipo hablan de «Plan de Implementación BIM» (1.8.18.3); el anexo complementario exige además un «Plan de Ejecución BIM, o PEB» con su contenido mínimo (proceso de modelado en todo el ciclo de vida, intercambio de información y responsables, infraestructura tecnológica y competencias, documentos y productos BIM, usos con TDI y NDI del Estándar) [V, anexo pp. 46-47]. En la práctica los dípticos de Red Maule aplican al **PEB** los plazos y el registro de propiedad intelectual del art. 1.8.18.5, o sea, IF y concesionaria los tratan como el mismo documento [I, Díptico Red Maule may-2022].

### 3. Usos BIM exigidos (art. 1.8.18.1, anexo complementario Red Biobío)
25 usos, cada uno remitido a su ficha del Anexo I del Estándar Planbim: obtención de planos de los proyectos; gestión de datos para infraestructura (levantamiento de condiciones existentes, escáner láser o topografía); **coordinación de especialidades** (planificación previa y detección de interferencias); **obtención de cantidades de obras**; análisis de cumplimiento del programa espacial (zonificación); diseño de especialidades; revisión del diseño; validación de normativa; **planificación de obra**; mantenimiento preventivo; análisis de sistemas; **planificación de fases (4D)**; análisis de ubicación (GIS); análisis estructural, lumínico, energético, mecánico y otros de ingeniería; evaluación de sustentabilidad; diseño de sistemas constructivos; fabricación digital; **control de obra** («monitoreo, análisis, administración y optimización de la construcción… respaldar los estados de avance de la obra»); **gestión de activos** (sistema de gestión vinculado bidireccionalmente a un **modelo BIM as-built**); gestión y seguimiento de espacios; planificación y gestión de emergencias (modelo BIM + SIC) [V, anexo pp. 48-50]. La Circular N.º 5 de Red Biobío (abr-2021) y la N.º 2 de Red Los Ríos-Los Lagos (may-2021) quitaron la separación «Otros usos» de la tabla [V]. Que los 25 nombres calcen uno a uno con los 25 del Estándar es [I] (algunos nombres difieren).

### 4. Entregas del Proyecto Definitivo con EAIM por modelo (Red Biobío, Hospital de Santa Bárbara)
| Modelo BIM | 1.ª entrega (80 días desde inicio) | 2.ª entrega (30 días desde aprobada la 1.ª) | 3.ª entrega (50 días desde aprobada la 2.ª) |
|---|---|---|---|
| Sitio | DD | DD | DD |
| Volumétrico | DB | DD | DD |
| Arquitectura | DA | DB | DD |
| Estructura | DA | DB | DD |
| Mecánico, Eléctrico, Sanitario | DA | DB | DD |
| Coordinación | DA | DB | DD |
| Construcción | N/A | N/A | DB |
| As-Built | N/A | N/A | N/A |
| Operación | N/A | N/A | DA |
[V, CA N.º 3 Red Biobío, rectificación 43, pp. 35-37]. Coronel tiene plazos más largos (100, 50 y 60 días); Nacimiento y Lota copian a Santa Bárbara [V]. La 1.ª entrega incluye levantamiento por **escaneo láser o nube de puntos**; la 3.ª, «las cubicaciones, obtenidas de los modelos BIM» y los «modelos BIM de operación» [V]. Red Los Ríos-Los Lagos usa la misma tabla [V, CA N.º 2]. El as-built no se entrega en diseño: nace en construcción y alimenta la explotación [I, por la tabla y el uso «Gestión de activos»].

### 5. BIM más allá del diseño: obra y explotación
| Dónde | Qué exige | Marca |
|---|---|---|
| Art. 2.4.1 b) | «Sistema de modelación BIM, aprobado por el IF, que permita visualizar en tiempo real el completo desarrollo y avance del Proyecto Definitivo» y alertar interferencias | [V, bases tipo p. 114] |
| Anexo, especialidades | Modelar cada tipo de recinto con trazados, diámetros, equipos, **mobiliario y equipamiento médico**, tableros; coordinación MEP con BIM; especificaciones técnicas incorporadas al modelo | [V, anexo pp. 105, 143, 266] |
| Cálculo estructural | «Deberá estar coordinado con arquitectura, BIM, mecánica de suelos, vulnerabilidad y todas las otras especialidades» | [V, anexo p. 116; repetido en circulares de La Serena, Coquimbo, INC] |
| Programa de obras | Software no inferior a Primavera o Super Planning, «compatible con el sistema BIM» | [V, anexo p. 157] |
| Información periódica (1.8.8.1-2) | En construcción y explotación: «información contenida y gestionada por el Sistema BIM» | [V, anexo p. 39] |
| Libre acceso del IF | Obligación del concesionario de dar libre acceso al sistema BIM | [V, bases tipo pp. 41-42] |
| Mantenimiento (Anexo B) | Monitorear el servicio con un **sistema BIM integrado al SIC**: inventarios georreferenciados, historial de cada elemento, vistas 2D y 3D; toda modificación eléctrica queda en los planos as-built y actualizada en el BIM | [V, anexo pp. 168-169, 197] |
| SIC (Anexo E) | El Sistema de Información de la Concesión se integra al BIM para ubicar dinámicamente inventarios con atributos | [V, bases tipo p. 188] |
| Documentación del Proyecto Definitivo | Incluye «los modelos e información que se generen como resultado del desarrollo del Sistema BIM» | [V, anexo p. 284] |

### 6. Cómo se fiscaliza en la práctica (casos con documento)
| Contrato | Hecho | Fuente |
|---|---|---|
| Red Maule (Cauquenes, Constitución, Parral) | 12-ene-2022: concesionaria entrega **versión F** del PEB; el IF le devuelve 11 observaciones reiteradas desde las versiones A, C y D, con 10 días para subsanar; a los 4 usos de la etapa de construcción les da 30 días más | [V, Díptico DGC Red Maule ene-2022] |
| Red Maule | 4-feb-2022: llega la **versión G**; 25-feb el IF instruye por el folio 06 del Libro de Obra una nueva versión al 7-mar; el 10-feb llegan los Estados del Arte de enero de los 3 hospitales (folios 27-29) y el 18-feb el IF pide una nueva versión del IEA | [V, Díptico Red Maule feb-2022] |
| Red Maule | Inscripción del PEB en el Registro de Propiedad Intelectual iniciada 24-abr-2022 (art. 1.8.18.5); licencias pedidas por el IF instaladas el 12-may-2022 | [V, Díptico Red Maule may-2022] |
| Buin-Paine | Informe IMEA Usos BIM mensual anotado en el «LOD BIM» (folios 256-259, nov-2025), con la obra ya en su tramo final; 5 trabajadores «de BIM» en la dotación | [V, informe ejecutivo nov-2025; díptico ene-2024] |
| Hospital del Salvador, INN, Buin-Paine | Fórmula fija de los informes: «para el desarrollo y revisión del proyecto definitivo, se dispone del modelo BIM que permite la integración tridimensional de arquitectura, estructura y especialidades» | [V, informes ejecutivos 2022-2024] |
| Licitaciones 2020-2021 (Red Biobío, La Serena) | El MOP entregó modelos de anteproyecto **ArchiCAD**; los oferentes pidieron IFC, Revit o DWG y modelos con interior; respuesta: «estése a lo entregado» o «no se dispone»; en Coronel los planos del modelo y los PDF no calzaban y manda el **PMA** | [V, CA N.º 4 Red Biobío, abr-2021; CA N.º 4 La Serena, 5-oct-2021] |
| Oferentes preguntando por la UBIM | ¿Dedicación exclusiva?, ¿puede hacerlo el equipo BIM de la casa matriz?, ¿más de 90 días? Respuesta uniforme: «se mantiene» el art. 1.8.18.2 | [V, CA N.º 4 Red Biobío, CA N.º 4 La Serena, CA N.º 4 Coquimbo (26-dic-2021), CA N.º 6 INC (10-jun-2022)] |
Los informes ejecutivos de sep-2026 de La Serena, Coquimbo, Red Los Ríos-Los Lagos, INC y Red Maule no mencionan BIM [V búsqueda en el texto, 27-nov-2026]: el seguimiento BIM vive en los folios del Libro, no en el resumen público [I]. No encontré una resolución de multa por BIM publicada [V búsqueda sin hallazgos].

### 7. Vía sectorial (Servicio de Salud licita por Ley 19.886 o vía DA)
| Hecho | Marca |
|---|---|
| Hay tres sistemas: concesión (MOP-DGC), **pago contra recepción** por la Dirección de Arquitectura del MOP (DS MOP 108/2009 o DS 75, con convenio mandato) y **compras públicas** de los Servicios de Salud (Ley 19.886, DS 250) con bases administrativas tipo de la Subsecretaría de Redes Asistenciales (Res. N.º 1 de 28-feb-2020 y Res. N.º 5 de 2015) | [V, TDLC Resolución N.º 71/2022, §34] |
| La DA tiene SDI BIM públicas para pago contra recepción (IFC 2x3 + nativo, as-built) | [V, ver ficha mop-plan-bim] · que se usen en hospitales DA es [I] |
| La Guía de Diseño MINSAL para Hospitales de Mediana Complejidad (Div. de Inversiones, Depto. de Arquitectura, rev. 0.1, nov-2019) dedica la sección O a herramientas digitales y **recomienda** BIM en anteproyecto (6 usos: visualización, levantamiento de terreno, estimación de costos, diseño, consolidación del PMA, análisis); **no lo obliga** | [V, capítulo C pp. 97-100, vía Wayback (el sitio original da 404)] |
| MINSAL integra la Mesa de Coordinación BIM del Estado desde ago-2026 | [V, ver ficha mop-plan-bim] |
| Requisitos BIM en las bases tipo de los Servicios de Salud (Res. 1/2020) | **No verificado**: no encontré su texto |

## Cómo lo usa Alertín en obra
- **«¿Este hospital concesionado exige BIM?»** → Si es del Segundo Programa (licitado desde 2019), sí, por el art. 1.8.18; pedir el anexo complementario del contrato para ver plazos y equipo exacto.
- **Checklist de arranque de concesión** (desde el inicio del plazo): antecedentes de Encargados BIM al IF día 75; UBIM operando día 90; Plan de Implementación/PEB día 135 (Red Biobío); licencias para el IF 30 días después de aprobado; registro de propiedad intelectual 30 días después de aprobado; IEA mensual desde el arranque. Alertín avisa cada vencimiento: el atraso cuesta 40-60 UTM **por día**.
- **Alerta de independencia**: si el jefe de la UBIM es el mismo coordinador del proyecto definitivo, riesgo de multa de 100-150 UTM por vez.
- **Entregas del Proyecto Definitivo**: verificar el EAIM de cada modelo contra la tabla del contrato antes de anotar la entrega; la 3.ª entrega exige cubicación desde el modelo y modelo de operación.
- **Interfaz obra-modelo**: toda modificación aprobada (por ejemplo, eléctrica) debe quedar en el as-built y en el sistema BIM; Alertín pregunta «¿se actualizó el modelo?» al cerrar cada cambio.
- **Para Alertín** [I, propuesta de alcance, no verificada con el mandante]:
  - Calza con los usos **Control de obra** (respaldar estados de avance), **Planificación de obra / fases** y **Coordinación de especialidades**: registro de avance por elemento ligado a IFC, incidencias en **BCF** (exigido para RDI e informes de coordinación) y su resumen como insumo del IEA mensual.
  - Calza con el **as-built** y la **gestión de activos**: el contrato quiere el modelo vivo, con inventario georreferenciado integrado al SIC durante 15 años.
  - **Trampa contractual**: si la herramienta pasa a ser parte del «Sistema BIM» del contrato, el art. 1.8.18.5 pide entregar código fuente y registrar el sistema a nombre del MOP, y el 1.8.18.6 pide licencias para el IF durante toda la concesión. Antes de ofrecerla a una concesionaria, pasar por un abogado: posicionarla como herramienta del contratista EPC que exporta IFC/BCF al sistema oficial, no como el sistema oficial.
  - El cliente es la **sociedad concesionaria o su EPC**, no el MOP (DS 900 art. 22, ver ficha de cartera).

## Errores comunes y trampas
1. Decir «el MOP no exige BIM en hospitales porque Concesiones no está en el Plan BIM MOP»: el Plan BIM MOP no lo pide, pero las bases tipo de 2019 sí, por contrato.
2. Hablar de «LOD 300» en una concesión de hospital: las bases miden por **EAIM** (DA/DB/DD) y TDI/NDI del Estándar Planbim.
3. Confundir **LOD** = Libro de Obra Digital («LOD BIM», «LOD COM» en los informes DGC) con Level of Development.
4. Creer que el PEB se entrega a los 60 días como en la cárcel de Calama: en Red Biobío el Plan de Implementación es a los **135 días**; cada anexo complementario fija su plazo.
5. Suponer que el equipo BIM corporativo cumple la UBIM: el MOP pide una unidad dentro de la estructura de la concesionaria, independiente del diseño, con Encargados aprobados por el IF.
6. Pensar que el modelo de licitación sirve como base: el MOP entrega modelos referenciales (ArchiCAD) sin garantía; si difieren, manda el **PMA** y el oferente es responsable de su estudio (art. 1.4.1).
7. Creer que el as-built es un PDF de cierre: en las bases es un modelo que vive en la explotación, integrado al SIC.
8. Ofrecer software «propio» al sistema BIM del contrato sin leer el art. 1.8.18.5 (código fuente y propiedad intelectual del MOP).
9. Afirmar que MINSAL obliga BIM en los hospitales sectoriales: la guía de 2019 solo lo recomienda; las bases tipo de los Servicios de Salud no se verificaron.
10. Citar montos de multa como fijos: las bases tipo dan **rangos**; el monto lo determina el DGC por resolución a propuesta del IF.
11. Leer los números de estas bases sin mirar la imagen: son PDF escaneados y el OCR los deforma (por ejemplo, «1.18.18.2» por 1.8.18.2 en una respuesta oficial).

## Fuentes (fecha de consulta 27-nov-2026)
1. DGC-MOP, Res. DGC N.º 0014 de 16-abr-2019, «Aprueba formato tipo de Bases de Licitación para el Segundo Programa de Concesiones de Establecimientos de Salud» (PDF escaneado, 218 pp., OCR): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/Resol.-DGC-N°0014-Bases-Tipo-de-Hospitales-6.pdf (T1). Listado en https://concesiones.mop.gob.cl/document/precalificacion-segundo-programa-de-concesiones-de-establecimientos-de-salud-documentos-comunes/
2. DGC, Res. Ex. DGC N.º 1600 de 21-ago-2020, Anexos Complementarios Red Biobío (296 pp.): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/RBB-Resolucion-Exenta-DGC-N°1600.pdf (T1).
3. DGC, Circulares Aclaratorias Red Biobío N.º 1-6 (2020-2021), en especial N.º 3 (mar-2021), N.º 4 (21-abr-2021), N.º 5 (abr-2021) y N.º 6 (4-may-2021): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/RBB-Circular-Aclaratoria-N°3.pdf (y N°4, N°5, N°6) (T1).
4. DGC, Circular Aclaratoria N.º 2 Red Los Ríos-Los Lagos (27-may-2021): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/RLR_LL-Circular-Aclaratoria-N°2.pdf (T1).
5. DGC, Circular Aclaratoria N.º 4 Hospital de La Serena (5-oct-2021): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/HLS-Circular-Aclaratoria-N°4.pdf (T1).
6. DGC, Circular Aclaratoria N.º 4 Hospital de Coquimbo (26-dic-2021): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/HCoq-Circular-Aclaratoria-N°4.pdf (T1).
7. DGC, Circular Aclaratoria N.º 6 Instituto Nacional del Cáncer (10-jun-2022): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/INC-Circular-Aclaratoria-N°6.pdf (T1).
8. DGC, Bases Tipo de Licitación HSG (programa anterior, 2012 según OCR): https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/Bases-Tipo-de-Licitacion-HSG.pdf (T1).
9. DGC, Dípticos Red Maule ene, feb y may-2022: https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/Diptico_RMaule_2022_02.pdf (y _2022_01, _2022_05) (T1).
10. DGC, Informe Ejecutivo Hospital Buin-Paine nov-2025: https://concesiones.mop.gob.cl/uploads/sites/4/2026/01/Informe-Ejecutivo_HospitalBuinPaine_nov2025.pdf ; Díptico HBP ene-2024: https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/Diptico_HBP_2024_01.pdf (T1).
11. DGC, Informes Ejecutivos INN may-2024 y HSG dic-2022 / may-2023: https://concesiones.mop.gob.cl/uploads/sites/4/2025/03/Informe_Ejecutivo_INN_2024_05.pdf (T1).
12. DGC, Informes Ejecutivos sep-2026 de Hospital La Serena, Coquimbo, Red Los Ríos-Los Lagos, INC y Red Maule (uploads/sites/4/2026/11/…) (T1, búsqueda de «BIM» sin resultados).
13. TDLC, Resolución N.º 71/2022 (30-jun-2022), Rol NC 484-20, sobre las bases generales MINSAL de construcción de hospitales: https://www.tdlc.cl/wp-content/uploads/2023/12/Resolucion_N°_71_2022_.pdf (T1).
14. MINSAL, Subsecretaría de Redes Asistenciales, «Guía de Diseño para Establecimientos Hospitalarios de Mediana Complejidad», cap. C, rev. 0.1, nov-2019, vía Wayback 9-dic-2024: http://web.archive.org/web/20241209085628/https://www.concursos.hc.edu.uy/images/arquitecto/C.%20Guia%20Hospitales%20Mediana%20(criterios%20de%20partido%20general%20y%20anteproyecto%20de%20arquitectura)%20nov%202019.pdf (T1 por autoría; copia alojada por un tercero uruguayo).

**No verificado:** texto de las bases tipo MINSAL Res. N.º 1/2020 y Res. N.º 5/2015 de los Servicios de Salud; el documento «Documentos mínimos a generar como resultado de USO del BIM» (antecedente del art. 1.3.4, no publicado en la web); los anexos complementarios de La Serena, Coquimbo, INC y Red O'Higgins (podrían cambiar plazos y dotación); resoluciones de multa BIM aplicadas; la fecha exacta de las bases tipo HSG (OCR).

## Temas nuevos que abrió esta ficha (para el backlog)
- `sic-sistema-informacion-concesion-hospital` — SIC de concesiones hospitalarias: qué registra, integración con BIM, BPM y SCCA, indicadores de servicio.
- `minsal-bases-tipo-servicios-salud-2020` — Bases tipo MINSAL Res. 1/2020 para diseño y construcción por Servicios de Salud: evaluación, experiencia, si piden BIM.
- `informe-estado-arte-usos-bim` — Cómo se arma el IEA/IMEA mensual de usos BIM y qué observa el IF (casos Red Maule y Buin-Paine).
- `propiedad-intelectual-software-concesiones` — Art. 1.8.18.5 y equivalentes: código fuente, registro a nombre del MOP, efecto sobre proveedores SaaS.
- `libro-obra-digital-mop-lod` — Especificaciones del Libro de Obra Digital del MOP y sus secciones (LOD BIM, LOD COM, LOD CCON).
