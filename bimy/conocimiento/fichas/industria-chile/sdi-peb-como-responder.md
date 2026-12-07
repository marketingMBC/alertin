# Cómo responder una SDI BIM y armar el PEB (de Oferta y Definitivo) en un proyecto público chileno
Área: industria-chile · Fecha: 2026-11-27 · Confianza: alta (Estándar v1.1, plantillas Excel oficiales y tres SDI del MINVU leídas en la fuente) / media (revisión de cumplimiento y errores típicos: síntesis [I] sobre esas fuentes)

Autor: NIA · Investigador para Bimy. Convención: **[V]** leído en la fuente primaria (página o sección, fecha de consulta); **[I]** inferido o práctica. No repite: historia de Planbim, adopción, TDI/NDI/EAIM explicados ni estado institucional 2026 (ver `fichas/industria-chile/planbim-estandar-bim.md`); exigencias BIM de las concesiones de Calama y Collipulli-Temuco (ver `fichas/industria-chile/concesiones-mop-cartera.md` §8).

## En una frase
La SDI BIM es la pregunta del mandante y el PEB es tu respuesta formulario por formulario: el **PEB de Oferta** (9 formularios, secciones A-D, más una hoja de recursos por cada uso BIM pedido) va con la oferta y se evalúa como capacidad; el **PEB Definitivo** (14 formularios, agrega reuniones y la sección E de organización de modelos) se entrega tras adjudicar, se valida con el mandante y se actualiza durante toda la obra. Responder bien es **trazar cada requisito de la SDI a una fila del PEB con un responsable, un formato y una fecha**, sin prometer usos que el equipo no puede sostener.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **La SDI manda, el Estándar es la gramática.** La SDI BIM «puede actuar como complemento o anexo» de las bases, TDR o documentos de llamado, y define por qué y para qué se usa BIM [V, Estándar v1.1 §4.5, p. 35]. Contenido mínimo de una SDI: objetivos, usos + TDI + NDI, entregables, estrategia de colaboración y organización de los modelos [V, §4.5.1].
2. **Dos PEB si hay licitación.** Todos los oferentes entregan PEB de Oferta; solo el adjudicado hace el PEB Definitivo, que «actualiza y da mayor detalle». Si el proveedor ya está designado (sin licitación), solo hay PEB Definitivo [V, §4.6, p. 35].
3. **El PEB Definitivo es un documento vivo**: se complementa a medida que avanza el proyecto y al final debe reflejar todos los cambios [V, §4.6.2, p. 36]. En el DS 49 se actualiza «todas las veces necesarias» en Selección y Ejecución de obra [V, SDI DS 49 v1.4, §5.1.2, p. 11].
4. **Plantillas oficiales en Excel**: «Plantilla_Plan_de_Ejecucion_BIM_de_Oferta.xlsx» y «…_Definitivo.xlsx» en construye2025.cl (wp-content, ene-2025) [V, GET 27-nov-2026]. El enlace que cita el Estándar (planbim.cl/biblioteca/documentos) hoy da **404** [V, GET 27-nov-2026].
5. **Se entrega en Excel + PDF** (al menos en MINVU DS 49), los modelos en **IFC 2x3 mínimo con la MVD de la etapa + nativo**, planos en PDF y DWF/DWFx, apoyo opcional en **BCF** y LandXML [V, SDI DS 49 §6.1, p. 27]. El MINVU DS 49 **recomienda IFC 4** y acepta 2x3 «según se indique en el PEB» [V, §5.1.1, p. 11].
6. **El NDI no se declara aparte**: queda indicado de forma indirecta al declarar el EAIM de cada entrega (formulario 06) [V, Estándar §5.7.4, p. 66]. Si en el PEB escribís «LOD 300» estás hablando otro idioma.
7. **Planos que no salen del modelo hay que declararlos.** En la SDI de Villa Panamericana (DS 19), las planimetrías y planillas 2D no producidas desde el modelo «deben indicar esta condición claramente» [V, Anexo 3 SDI DS 19 v1.2, p. 26]. En concesiones (Calama) no hay alternativa: planos obligatoriamente extraídos del modelo y multas por incumplir el PEB (ver ficha de concesiones).

## Detalle técnico

### a. Cómo leer la SDI antes de escribir una línea (checklist de entrada)
| Qué buscar en la SDI | Dónde lo pide el Estándar | Qué decisión te obliga |
|---|---|---|
| Objetivo general y específicos | §5.1.3 | Cada objetivo debe quedar ligado a ≥ 1 uso BIM en formulario 03 [V, §5.1.4] |
| Usos BIM requeridos (de los 25) | §5.6.2 | Cuántos roles y horas: «existe una directa relación entre la cantidad de usos solicitados y la cantidad de recursos» [V, p. 55] |
| Modelos pedidos (de los 9 tipos) y EAIM por entrega | §5.3, §5.5.1 | Calendario de modelación; ejemplo DS 49: 3 entregas, Sitio DC→DA→DB, Arquitectura DA→DB→DD, MEP «no aplica» en la entrega 01 [V, SDI DS 49 §6, p. 25] |
| TDI pedidos | §5.7.1 | Parámetros que tus familias/objetos deben traer; DS 49 pide 9 TDI (A-F, I, J, K) [V, SDI DS 49 §4.1.4, p. 9] |
| Documentos (planos, planillas, EETT, informes) | §5.4.1 | Qué se extrae del modelo y qué es documento de apoyo |
| CDE, consolidación, reuniones | §5.8.4 | Si la SDI no define, **tu PEB propone y el mandante valida** [V, §5.8.5] |
| Organización: unidades, coordenadas, nomenclatura, colores, clasificación | §5.9.4 | Igual: si no viene, lo proponés en la sección E del Definitivo [V, §5.9.5] |
| Formatos y versión (IFC, MVD, BCF, LandXML) | §5.3.3, §6 de cada SDI | Prueba de exportación antes de ofertar [I] |
| Si agrega entregables nuevos | §5.2.1 | La SDI debe aclarar si suma entregables no especificados en otros TDR [V, p. 42]; la del DS 49 dice que solo agrega PEB y modelos [V, p. 10] |

### b. El PEB de Oferta, formulario por formulario (Anexo IV y planilla oficial)
| Sección | Formulario | Qué va | Truco de respuesta [I salvo indicado] |
|---|---|---|---|
| Portada | — | Solicitante, proyecto, ubicación, tipo y n.º de contrato, hoja de control de revisiones [V, p. 125] | Versionar desde la oferta (Rev. 0) |
| A. Empresas | 01 | Empresa, especialidad, código (ARQ, EST…), responsable + **declaración** de que el equipo acordó el PEB [V, p. 126] | Incluir subcontratos de especialidad que modelan; el código se reutiliza en la nomenclatura |
| B.1 Objetivos | 02 y 03 | Objetivo general copiado de la SDI; objetivos específicos ↔ usos BIM [V, p. 127] | No inventar objetivos: copiarlos y ligar cada uno |
| B.2 Usos | 04 | Uso BIM, empresa, **rol BIM** a cargo [V, p. 128] | Un uso sin rol asignado es una brecha visible |
| B.3 Recursos | Hoja «Recursos de los equipos U1…U25» | Por cada uso pedido: cómo cumplís recursos, capacidades y experiencia previa de la ficha del uso (Anexo I) [V, p. 128; planilla con 25 hojas, 27-nov-2026] | Es la parte que más pesa al evaluar capacidad: software, hardware, personas y obras previas por uso |
| C.1 Modelos | 05 | Modelo, especialidad, autor, responsable de control de calidad, formato nativo [V, p. 129] | Separar autor y revisor de calidad |
| C.2 EAIM | 06 | Matriz modelo × entrega con su EAIM [V, p. 130] | Copiar exacta la de la SDI; si no calza con tu programa, consultarlo en el foro de preguntas, no cambiarla en silencio |
| C.3 Documentos | 07 | Entrega, fecha, EAIM, entregable [V, p. 131] | Fechas coherentes con la carta Gantt de la oferta técnica |
| D.1 CDE | 08 | ¿Una o varias plataformas?; plataforma de colaboración, gestión documental, formato de requerimientos (ej. BCF) [V, p. 132] | Nombrar productos concretos y quién administra accesos |
| D.2 Consolidación | 09 | Federado o integrado [V, p. 132] | En obra con varios subcontratos, federado es lo habitual [I] |

La planilla trae además «C. Responsables de Entregables» y «3.2 Matriz Información Modelos» [V, nombres de hojas, 27-nov-2026].

### c. Lo que agrega el PEB Definitivo (Anexo V)
- Mismos formularios 01-09 con **personas y roles BIM**, entregables específicos y plataformas definitivas [V, §4.6.2].
- **D.3 / form. 10 Reuniones**: tipo, etapa, especialidades, frecuencia, cantidad, lugar, modalidad, respaldo (minuta, video). Ejemplos de la plantilla: inicio de requerimientos cada 15 días, revisión del PEB cada 45 días, coordinación de diseño cada 15 días [V, p. 145]. Antes hay una **reunión de inducción** con el mandante para confirmar recursos por uso y consensuar el PEB Definitivo [V, §5.8.3, p. 68].
- **E.1 / form. 11 Estructuración**: unidades (ej. metros con 3 decimales), coordenadas comunes (ej. origen en la intersección de ejes A-1 con un IfcBuildingElementProxy de referencia), subdivisión por edificio, piso, zona, área o disciplina [V, p. 146].
- **E.2 / form. 12 Nombres de archivo**: Proyecto-Organización-Disciplina-Zona-Nivel-Tipo-Número-Descripción-Estatus-Revisión, ej. `PR1-ABC-ARQ-Z1-01-MO-0001-Puertas-C-A` [V, p. 147].
- **E.3 / form. 13 Códigos y colores** por disciplina/sistema con RGB [V, p. 148]. **E.4 / form. 14 Clasificación** (ej. OmniClass; uno solo para todo el proyecto, base ISO 12006-2) [V, p. 149; §5.9.3].

### d. Roles: los nombres del Estándar y los de las bases
| Estándar (Anexo II) | Qué hace [V, Tabla Roles 01, p. 109] | Cómo aparece en bases y en obra [I salvo indicado] |
|---|---|---|
| Dirección en BIM | Lidera la implementación BIM en la organización | Gerente/directivo de la constructora |
| Gestión en BIM | Define entorno, estándares, modelos y vínculos, TI y protocolos; cronograma de entregas; contacto con gerentes de proyecto | «**Gestor BIM**» o «BIM Manager»; en Collipulli-Temuco el concesionario propone un Gestor BIM al Inspector Fiscal y este lo aprueba [V, ficha concesiones §8] |
| Coordinación en BIM | Integra y valida modelos de especialidades, prevé conflictos, organiza sesiones, mantiene modelos livianos, punto de contacto de modeladores | «Coordinador BIM» |
| Modelación en BIM | Modela y extrae documentación por especialidad | Modelador/proyectista |
| Revisión en BIM | Visualiza y verifica geometría y datos según etapa | ITO, Serviu, Inspector Fiscal, revisor interno |

Reglas del Estándar: un rol **no es un cargo**, una persona puede tener varios roles y un rol puede ejercerlo más de una persona; 5 roles × 42 capacidades en 14 áreas [V, Anexo II pp. 106-108]. Las fichas de uso remiten a esas capacidades (ej. Coordinación 3D: F-18 a I-28 para modelos, E-15, J-29 y J-30 para herramientas de revisión) [V, Anexo I p. 84].

### e. Entregables por etapa: ejemplos reales del MINVU
| SDI | Usos pedidos | Entregas y EAIM | Fuente |
|---|---|---|---|
| DS 49 v1.4 (22-jun-2022), etapa Diseño/ingreso a banco de proyectos | Levantamiento, Estimación de cantidades y costos, Diseño de especialidades, Análisis estructural, Validación normativa | 3 entregas; EAIM DC/DA/DB/DD; NDI 1 a 3; modelos Sitio, Volumétrico, ARQ, EST, MEP, Coordinación | [V, pp. 7-12, 25] |
| DS 19 Villa Panamericana v1.2 (25-ago-2020), Diseño y Construcción | Diseño: 8 usos (incl. Coordinación 3D, Revisión del diseño, Validación normativa); Construcción: Levantamiento, Cantidades, Fases, Coordinación 3D, Planificación de obra, As-built. Cantidades «solo revisión de cantidades, no costos» | EAIM DA/DB/DD + CC/CM/AB; informes de revisión de proyecto y de obra «Excel, pdf o BCF»; planimetría as-built | [V, pp. 8, 25-26] |
| DS 19 Llamado Especial Piloto v1.6 (30-abr-2021) | Incluye Revisión del Diseño | — | [V, p. 1 y línea 258 del PDF] |

Lectura para el contratista: en etapa de construcción lo que se te pide suele ser coordinación, planificación de obra, cantidades y as-built; COBie/gestión de activos aparece cuando el mandante opera el activo (hospitales, concesiones) [I].

### f. Revisión de cumplimiento: quién revisa y contra qué
- **Quién**: el Solicitante (Serviu, Dirección MOP, Inspector Fiscal en concesiones) con rol de Revisión en BIM [I sobre Anexo II].
- **Contra qué**: (1) que el PEB responda cada punto de la SDI; (2) que los IFC traigan la información pedida, exportados con la MVD de la etapa [V, §5.3.4, p. 46]; (3) entidades mínimas por modelo (Tabla 03) y parámetros mínimos de la **Matriz de Información de Entidades**, con los del MEI en rojo y los COBie en azul [V, SDI DS 49 §5.2.1-5.2.3, p. 13]; (4) EAIM por entrega.
- **Cómo te avisa**: en DS 49 «en caso de encontrar una inconsistencia en los modelos, el solicitante notificará inmediatamente» para aclarar o actualizar en los plazos del programa [V, p. 11]; en MINVU las observaciones van por **BCF** (sin versión fijada) [V, ficha planbim §c].
- **Qué te cuesta**: en edificación concesionada, multas por incumplir el PEB y por día de atraso en su entrega (Calama, 100 UTM) [V, ver ficha concesiones].
- **Cómo pre-chequear**: convertir los parámetros mínimos de la SDI en un **IDS** (buildingSMART, v1.0.0 del 3-jun-2024 [V vía research MBC 19-oct-2026, gh api]) y correrlo sobre el IFC antes de cada entrega; las fallas salen como BCF [I, flujo openBIM; skill `openbim-ids-mbc` de VIKA].

### g. Equivalencias con ISO 19650 (para clientes que piden «BEP»)
SDI BIM ≈ requisitos de intercambio de información (EIR); PEB de Oferta ≈ BEP pre-designación; PEB Definitivo ≈ BEP post-designación; formularios 06-07 ≈ plan de entregas (MIDP/TIDP) [I, lectura NIA; el Estándar cita ISO 19650-1/-2 pero no usa esos términos]. El Estándar está en actualización hacia ISO 19650 desde la convocatoria CDT del 16-sep-2026 (ver ficha planbim).

## Cómo lo usa Bimy en obra
- **«Nos llegó la SDI, ¿qué nos piden?»** → Bimy extrae de la SDI la tabla del punto a (objetivos, usos, modelos×EAIM, TDI, documentos, formatos, CDE) y la vuelca a una **matriz de trazabilidad SDI→PEB** con columnas requisito · sección SDI · formulario PEB · responsable · formato · fecha · estado.
- **Borrador del PEB de Oferta** en la planilla oficial: llena A, B.1, B.2, C.1-C.3 y D desde la SDI y el organigrama; deja marcadas en rojo las hojas B.3 que requieren evidencia real (personas, obras, licencias) que solo la empresa puede poner.
- **Alerta de sobrecompromiso**: «la SDI pide 8 usos y tu equipo declara 1 Gestor + 1 modelador; la ficha de Coordinación 3D exige experiencia en liderazgo y coordinación».
- **PEB Definitivo vivo**: control de versiones (hoja de control), recordatorio de la reunión de inducción y de la revisión periódica del PEB, actualización cuando cambia un subcontrato o un formato.
- **Matriz de entregables de obra**: por entrega, qué IFC, qué planos extraídos, qué informes (incl. informe de revisión de obra en BCF), y semáforo contra fecha.
- **Pre-chequeo** del IFC contra los parámetros mínimos (vía IDS) antes de subirlo al CDE del mandante, y bandeja de observaciones BCF del Serviu o del IF con responsable y plazo.
- Lo que Bimy **no** hace ni dice: no certifica cumplimiento, no garantiza aprobación del mandante, no reemplaza al Gestor BIM ni firma el PEB. Metabuild BIM implementa BCF y tiene IDS en hoja de ruta según el research de producto del 19-oct-2026 [I, no medido aquí: el estado «funciona» lo confirma el dueño del producto].

## Errores comunes y trampas
1. **Responder con un BEP genérico** (ISO o de otro país) en vez de la plantilla del Estándar: el revisor busca los formularios 01-09 y no los encuentra [I].
2. **Cambiar la matriz EAIM** de la SDI para acomodarla a tu programa sin consultarlo en el período de preguntas [I].
3. **Declarar NDI o «LOD 300»** por modelo: en el Estándar el NDI es por entidad y se deduce del EAIM (§5.7.4) [V].
4. **Prometer todos los usos** para sumar puntaje sin llenar la hoja B.3 con recursos reales; en el Definitivo la reunión de inducción confirma esa disponibilidad [V, §5.8.3] y en concesiones el incumplimiento del PEB tiene multa [V].
5. **Confundir rol con cargo** y poner «Gestor BIM» a una persona que además es jefe de terreno sin horas asignadas [V la regla, I el caso].
6. **Entregar solo nativo** o IFC sin MVD de la etapa; o IFC 2x3 cuando la SDI recomienda IFC 4 sin justificar en el PEB [V, DS 49].
7. **Planos 2D dibujados aparte** sin declararlo (DS 19) o, en concesiones, no extraídos del modelo [V].
8. **Olvidar la sección E** en el Definitivo: sin coordenadas y nomenclatura comunes la federación falla en la primera coordinación [I].
9. **Citar la plantilla en planbim.cl**: hoy da 404; usar construye2025.cl [V].
10. **Copiar la SDI del DS 49 para otro programa**: el propio documento prohíbe usarla fuera del DS 49 [V, p. 5].
11. Errata del Estándar: §5.8.5 habla de «PEB Inicial» por PEB de Oferta [V, p. 68]; no es un tercer documento.

## Fuentes (URL, fecha de consulta)
1. Planbim, «Estándar BIM para Proyectos Públicos» v1.1 (jun-2021), §4.5-4.6, cap. 5, Anexos I, II, IV y V: https://construye2025.cl/wp-content/uploads/2022/07/Estandar-BIM.pdf — leído 27-nov-2026 (T1).
2. Plantillas oficiales PEB de Oferta y Definitivo (xlsx): https://construye2025.cl/wp-content/uploads/2025/01/Plantilla_Plan_de_Ejecucion_BIM_de_Oferta.xlsx y https://construye2025.cl/wp-content/uploads/2025/01/Plantilla_Plan_de_Ejecucion_BIM_Definitivo.xlsx — hojas listadas 27-nov-2026 (T1).
3. MINVU DPH, SDI BIM DS 49 Etapa de Diseño v1.4 (22-jun-2022): https://www.minvu.gob.cl/wp-content/uploads/2023/07/minvu-bim-pro-ds49-sdi.pdf — leído 27-nov-2026 (T1).
4. MINVU DPH, SDI BIM Llamado Extraordinario DS 19 Villa Panamericana v1.2 (25-ago-2020): https://www.minvu.gob.cl/wp-content/uploads/2020/09/Anexo-3.-Solicitud-de-Informacion-BIM.pdf — leído 27-nov-2026 (T1).
5. MINVU DITEC, SDI BIM DS 19 Llamado Especial Piloto v1.6 (30-abr-2021): https://www.minvu.gob.cl/wp-content/uploads/2022/03/minvu-bim-pro-ds19-sdi-1.pdf — leído parcialmente 27-nov-2026 (T1).
6. Dirección de Arquitectura MOP, «Nuevos Requerimientos BIM» (presentación de 2018, subida nov-2024): https://arquitectura.mop.gob.cl/uploads/sites/6/2024/11/Requerimientos_BIM.pdf — leído 27-nov-2026 (T1, esquema TDR BIM DA: objetivos/usos, estado+NDI+TDI, PEB+modelos+documentos+formatos, roles).
7. DGOP-MOP, Oficio 410 «Directrices para la evaluación de contratos de consultoría» (2026): https://dgop.mop.gob.cl/uploads/sites/5/2026/07/OFICIO_410_Directrices-para-la-evaluacion-de-contratos-de-consultoria-1.pdf — revisado 27-nov-2026: **no menciona BIM**; no hay pauta pública de puntaje del PEB.
8. https://planbim.cl/biblioteca/documentos/ — GET 404, 27-nov-2026.
9. Research MBC «bim.md» (19-oct-2026), IDS v1.0.0 y BCF-XML v3.0 vía gh api: `ai-agents/research/2026-10-19-deep-research-productos/bim.md` (T1 indirecto).

**No verificado:** cómo puntúa cada institución el PEB de Oferta (depende de las bases; no hallé pauta general); versión de BCF exigida por MINVU; contenido de los TDR BIM vigentes de la DA-MOP 2025-2026.

## Temas nuevos que abrió esta ficha (para el backlog)
- `matriz-informacion-entidades-mei` — Matriz de Información de Entidades y Manual Básico de Entrega de Información (MEI) de Planbim: parámetros mínimos por entidad y cómo pasarlos a IDS.
- `pauta-evaluacion-peb-licitaciones` — Cómo puntúan el PEB de Oferta las bases reales (MOP DA, Serviu, SSS) en mercadopublico.cl.
- `usos-bim-fichas-construccion` — Fichas de los usos de obra (16 Planificación de obra, 19 Control de obra, 20 As-built): recursos y capacidades exigidas.
- `cde-mandante-publico-chile` — Qué CDE usan MOP, MINVU/Serviu y concesionarias y cómo se entregan IFC/BCF.
