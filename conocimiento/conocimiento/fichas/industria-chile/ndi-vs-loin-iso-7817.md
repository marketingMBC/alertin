# NDI (Estándar BIM Chile) vs LOIN (ISO 7817-1:2024) vs LOD (BIMForum): cómo se pide el nivel de información, cómo se verifica y qué nivel necesita Alertín para pagar por elemento
Área: industria-chile · Fecha: 2026-11-27 · Confianza: alta (Estándar v1.1 Tablas 08-10 y LOD Spec 2025 leídos en PDF; índice de ISO 7817-1 leído en DIN) / media (contenido normativo interno de ISO 7817-1, que es de pago: solo metadatos e índice) / la propuesta por partida para Alertín es [I], criterio propio

Autor: investigación asistida por IA para Alertín. Convención: **[V]** leído en la fuente primaria (página o sección, fecha de consulta); **[I]** inferido, comparación propia o fuente secundaria. No repite: historia de Planbim, TDI/EAIM en general y adopción (`planbim-estandar-bim.md`); dónde se declara el NDI en el PEB (`sdi-peb-como-responder.md`); reglas de medición NCh 353 y diferencias con IFC (`fichas/oficio/nch353-cubicacion-reglas.md`); armado del estado de pago (`fichas/oficio/estados-de-pago-ito.md`). Las normas ISO/EN son de pago: acá van solo metadatos, estructura del índice y explicación propia.

## En una frase
Hay tres idiomas para decir «cuánta información trae un elemento del modelo»: el **NDI** chileno (6 niveles por entidad, amarrados al estado de avance EAIM, basado en AIA/BIMForum), el **LOD** de BIMForum (100 a 500, solo geometría y confiabilidad) y el **LOIN** de ISO 7817-1:2024 (sin escala numerada: se especifica por propósito, hito, actor y objeto, separando geometría, información alfanumérica y documentación); para medir avance y armar un estado de pago Alertín no necesita LOD 400 sino **geometría de nivel NDI-3 / LOD 300 bien segmentada más seis datos alfanuméricos verificables con IDS**.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **NDI ≠ LOD ≠ LOIN.** El NDI es un número (1-6) que mezcla geometría y datos; el LOD de BIMForum es un número (100-500) que desde 2022 habla solo de geometría y de cuánto se puede confiar en ella; el LOIN no es un número: es una especificación por objeto que dice qué geometría, qué datos y qué documentos se necesitan para un propósito en un hito [V, Estándar §5.7.2 p. 60; LOD Spec 2025 Part I; índice ISO 7817-1 cl. 5-6].
2. **El NDI es por entidad, no por modelo.** «Modelo de arquitectura NDI-3» es el ejemplo **incorrecto** de la Figura 5 del Estándar; lo correcto es «cubiertas NDI-2, pilares NDI-1, puertas NDI-3» dentro del mismo modelo [V, Estándar p. 60, Figura 5].
3. **El NDI mínimo por elemento ya está tabulado** según el EAIM (Tabla 10): en Diseño de Detalle (DD) pilares, vigas, losas y muros van en NDI-3, pero **fundaciones en NDI-2** y acabados en NDI-3; en Construcción, Manufactura y Montaje (CM) casi todo sube a NDI-4 [V, Estándar Tabla 10, pp. 64-65].
4. **EN 17412-1:2020 ya no rige**: la reemplazó EN ISO 7817-1:2024, con cambios casi solo editoriales [V T2, Construction Management, M. Bolpagni, 17-jul-2024; V, índice DIN EN ISO 7817-1:2024-11].
5. **LOD 400 en hormigón = todo el fierro modelado** (incluido corte y stud rails), juntas de hormigonado, chaflanes y contraflecha. Pedirlo «a todo» es pedir un modelo de taller que casi nadie hace; BIMForum reforzó en 2025 sus textos justamente para que los modeladores puedan responder a pedidos de LOD excesivos [V, LOD Spec 2025, B1010.10.10 y «Specific Changes to 2025 Edition»].
6. **IDS verifica datos, no geometría.** IDS 1.0 (buildingSMART, final 3-jun-2024) revisa entidad, atributo, clasificación, propiedad, material y pertenencia (partOf); los chequeos de geometría y de valores calculados quedan fuera [V, GitHub buildingSMART/IDS, release v1.0.0 y `specifications.md`, 27-nov-2026].
7. **Para pagar por elemento importa más la segmentación que el LOD**: una losa modelada como un solo elemento de todo el piso, o un pilar continuo de fundación a cubierta, no se puede pagar por paño ni por piso aunque esté en LOD 400 [I].

## Detalle técnico (cifras, artículos, procedimientos)

### 1. NDI del Estándar BIM para Proyectos Públicos (v1.1, jun-2021)
- **Definición:** «grados de profundidad que puede tener tanto la información geométrica como no geométrica contenida en las entidades», según el EAIM; está «directamente relacionado con los TDI» [V, §5.7.2, p. 60, 27-nov-2026].
- **Base declarada:** AIA G202-2013 y BIMForum LOD Specification 2015 (notas 34-35). El propio Estándar advierte que «LOD» significa cosas distintas en el Reino Unido (detail/definition) y en EE. UU. (development) y por eso adopta «NDI» [V, p. 60]. Ojo: BIMForum hoy usa las definiciones de **AIA E201-2022**, no G202-2013; el NDI chileno quedó anclado a la versión anterior [V, LOD Spec 2025, nota 4] [I la consecuencia].
- **Tabla 08, los seis niveles** [V, p. 61]:

| NDI | Nombre en el Estándar | Lo que trae (paráfrasis) |
|---|---|---|
| NDI-1 | Información inicial general | Área, altura, volumen, ubicación y orientación estimativos de elementos generales |
| NDI-2 | Información básica aproximada | Tamaño, forma, ubicación, cantidad y orientación aproximados de sistemas y su ensamblaje |
| NDI-3 | Información detallada | Lo anterior detallado y relevante para el montaje |
| NDI-4 | Información detallada y coordinada | Más la interacción entre sistemas y elementos de montaje |
| NDI-5 | Información detallada de fabricación y montaje | Nivel de fabricación |
| NDI-6 | Información de lo construido y su puesta en marcha | Lo construido y su puesta en marcha (garantías, mantención) |

- **Dónde están los parámetros concretos:** no en el Estándar sino en la **Matriz de Información de Entidades** de Planbim (parámetros IFC por entidad, TDI y NDI; basada en la VA Object Element Matrix) [V T2, globalbim.org, 27-nov-2026]. El enlace original `planbim.cl/biblioteca/documentos/` respondió **404** el 27-nov-2026 [V]: hay que conseguir la matriz por MINVU/MOP o archivo.
- **Tabla 10, NDI mínimo por EAIM, entidades que le importan a la obra** [V, pp. 64-65, leído sobre la imagen de la tabla]:

| Entidad (IFC) | DB | DD | CC | CM | AB |
|---|---|---|---|---|---|
| Fundaciones (IfcFooting) | 1 | **2** | 3 | 4 | 4 |
| Pilares (IfcColumn) | 2 | 3 | 3 | 4 | 4 |
| Vigas (IfcBeam) | 2 | 3 | 3 | 4 | 4 |
| Losas/radier (IfcSlab) | 2 | 3 | 4 | 4 | 5 |
| Muros (IfcWall) | 2 | 3 | 3 | 4 | 4 |
| Cielos falsos/acabados (IfcCovering) | 2 | 3 | 4 | 4 | 5 |
| Puertas / ventanas | 2 | 3 | 4 | 4 | 5 |
| Zonas/espacios (IfcSpace/IfcZone) | 2 | 3 | 4 | 5 | 5 |

  (DB Diseño Básico · DD Diseño de Detalle · CC Coordinación de Construcción · CM Construcción, Manufactura y Montaje · AB As-Built.)
- **Reglas de uso:** la SDI no puede pedir NDI incoherentes con la etapa (ej.: NDI-6 en DA o DD, porque garantías y mantenciones aún no existen) [V, §5.7.3, p. 66]; en el PEB el NDI queda indicado indirectamente al declarar el EAIM de cada entrega (formulario C.2) [V, §5.7.4, p. 66].
- **Estado:** el Estándar está en actualización desde sep-2026 para alinearse a ISO 19650 (ver `planbim-estandar-bim.md`); si la versión nueva adopta el LOIN, este cuadro cambia [I].

### 2. LOIN, ISO 7817-1:2024 (antes EN 17412-1:2020)
- **Metadatos:** ISO 7817-1:2024 «Building information modelling — Level of information need — Part 1: Concepts and principles», 1.ª edición, publicada el **20-jun-2024**, ISO/TC 59/SC 13, ICS 35.240.67 y 91.010.01, vigente [V, BSI Knowledge, 27-nov-2026]. Adopción europea EN ISO 7817-1:2024, que **reemplaza a EN 17412-1:2020** (CEN/TC 442) [V T2, Construction Management 17-jul-2024; DIN EN ISO 7817-1:2024-11]. Partes 2 (guía de aplicación, TS) y 3 (esquema legible por máquina) en desarrollo [V T2, misma nota].
- **Estructura** [V, índice de DIN EN ISO 7817-1:2024-11, leído 27-nov-2026]:
  - Cl. 5 **Marco para especificar el LOIN:** se parte por el **propósito** (5.2), el **hito de entrega** (5.3), los **actores** (5.4) y los **objetos dentro de una estructura de desglose** (5.5).
  - Cl. 6 **Subdivisión:** 6.2 **información geométrica** con cinco aspectos: **detalle, dimensionalidad, ubicación, apariencia y comportamiento paramétrico** (más relación entre aspectos, 6.2.7); 6.3 **información alfanumérica**: **identificación** y **contenido de información**; 6.4 **documentación**.
  - Cl. 7 **Verificación y validación.** Anexo B: ejemplos de métodos para especificar el LOIN.
- **Lo que cambia en la cabeza** [I, explicación propia]: el LOIN no trae «LOIN 300». Se escribe una ficha por objeto y propósito, por ejemplo «para *pagar avance* en el hito *control mensual*, el *contratista* entrega por cada *losa*: geometría de detalle simple, 3D, ubicación absoluta; datos: GlobalId, piso, partida, volumen neto; documentos: protocolo de hormigonado». La autora principal de la norma resume que se trata de «alejarse de las etiquetas simples» (LOD, LOG, LOI) [V T2, Bolpagni, 17-jul-2024].

### 3. LOD de BIMForum (Level of Development Specification 2025)
- **Versión vigente:** LOD Spec 2025 Part I (PDF de ene-2026, 204 pp., gratis, CC BY-NC-ND 4.0; hay versión oficial en español) [V, bimforum.org/lod, 27-nov-2026].
- **Development ≠ detail:** el LOD mide cuánto se pensó la geometría y cuánto se puede confiar en ella, no cuánto detalle dibujado tiene. Un elemento muy detallado pero mal ubicado **no pasa de LOD 200**. Los requisitos son mínimos y acumulativos (salvo LOD 500) [V, «Fundamental LOD Definitions»].
- **Sin datos:** desde las definiciones AIA E201-2022 se eliminó la frase «se puede adjuntar información no gráfica»: cualquier dato puede ir en cualquier LOD, así que **un LOD no garantiza ninguna propiedad** [V, LOD Spec 2025, sección de cambios 2022].
- **No es una etapa:** la especificación no dice qué LOD corresponde a cada fase; cada fase tiene mezcla de LOD [V, Executive Summary y «LODs and Design Phase», p. 180].
- **Mapeo oficial a ISO 7817-1 (aspectos geométricos)** [V, LOD Spec 2025]:

| LOD | Definición AIA (paráfrasis) | Detalle | Dimensionalidad | Ubicación | Apariencia |
|---|---|---|---|---|---|
| 100 | Símbolo o representación genérica; datos derivables de otros elementos | ninguno | aproximada, 0-3D | aproximada, absoluta | sin requisito |
| 200 | Genérico, cantidad/tamaño/forma/ubicación aproximados | simplificado | aproximada, 3D | aproximada, absoluta | geometría reconocible |
| 300 | Como diseñado, cantidad/tamaño/forma/ubicación **medibles** | alto | exacta, 3D | exacta, absoluta | exacta |
| 350 | Lo anterior más **interfaces** con elementos vecinos medibles | complejo | exacta, 3D | exacta, absoluta | exacta |
| 400 | Detalle para fabricación, armado e instalación | complejo | exacta, 3D | exacta, absoluta | exacta |
| 500 | Condición existente o construida por observación/verificación en terreno, con exactitud declarada | ISO 7817-1 no cubre modelado de existentes | | | |

  Comportamiento paramétrico: «ninguno salvo keynote» en todos. **LOD 500 no es más alto que 400**: dice que la geometría salió de observar lo existente; BIMForum recomienda declarar exactitud con la LOA Specification de USIBD [V].
- **Hormigón (B1010.10.10, estructura de piso; B1010.10.12 pilares)** [V]: LOD 300 = envolvente exacta, vanos que requieren moldaje, pendientes; LOD 350 = todas las pasadas a medida de vano bruto, juntas de control y dilatación, anclajes, insertos, dowels, anclajes de postensado, zonas que no se pueden perforar, puntos de izaje; **LOD 400 = toda la armadura**, juntas de hormigonado, chaflán, contraflecha. Cambio 2025: en hormigón estructural, en LOD 300 se modelan los **vanos que requieren moldaje** (antes, cualquier vano > 15 cm) [V].
- **Tabiques y muros** (C1010.10 / B2010): LOD 200 = espesor aproximado en un solo elemento; LOD 300 = espesor total, capas medibles (tabiques), altura completa o parcial, vanos con refuerzo a medida nominal; LOD 350 = pasadas a vano bruto, cadenas y dinteles en albañilería [V].
- **Terminaciones interiores (C20):** LOD 200 = **área definida**; LOD 300 = espesor si supera 6 mm; LOD 350 = capas medibles (adhesivo y palmeta) [V].

### 4. Equivalencias aproximadas (no oficiales)
| NDI (Chile) | LOD BIMForum | Cómo se diría en LOIN | Marca |
|---|---|---|---|
| NDI-1 | 100 | geometría: detalle ninguno, aproximada | [I] |
| NDI-2 | 200 | detalle simplificado, 3D aproximado | [I] |
| NDI-3 | 300 | detalle alto, exacto, ubicación absoluta | [I] |
| NDI-4 | 350 | detalle complejo con interfaces | [I] |
| NDI-5 | 400 | detalle de fabricación | [I] |
| NDI-6 | 500 + datos de operación | (ISO 7817-1 no cubre existentes) | [I] |

El Estándar no publica esta tabla; sale de comparar las descripciones de la Tabla 08 con las definiciones AIA. Además el NDI arrastra datos (TDI) que en LOD y LOIN van aparte, así que la equivalencia vale **solo para la geometría** [I].

### 5. Cómo se verifica cada cosa
| Componente | Herramienta | Qué puede y qué no |
|---|---|---|
| Alfanumérico (identificación, contenido) | **IDS 1.0** (.ids, XML) | Seis facetas: entity, attribute, classification, property, material, partOf. No compara valores entre sí ni calcula [V, buildingSMART/IDS] |
| Geométrico | Revisión visual, clash detection, reglas propias | IDS no lo cubre [V]. Alertín corre reglas propias, p. ej. alerta si `NetArea` de una losa < 0,5 × su área en planta (caso Schependomlaan, `hack-prep/ids/avance.ids` A4b) [V, archivo local] |
| Documentación | CDE, checklist | IDS no tiene faceta de documento; se puede exigir una propiedad con el código o URL del protocolo, pero eso solo prueba que el campo existe [I] |
| NDI declarado en el PEB | Revisión manual del formulario C.2 | No hay validador oficial [I] |
| LOIN legible por máquina | ISO 7817-3 (en desarrollo) | No existe todavía; hoy el puente práctico es IDS [V T2 / I] |

### 6. Propuesta: el nivel que necesita Alertín por partida (criterio del equipo, [I] salvo donde se indica)
Principio: Alertín no pide un LOD, pide un **LOIN por partida** con propósito «medir avance físico y valorizar el estado de pago» en el hito «control mensual». La geometría basta en NDI-3 / LOD 300 (lo que la Tabla 10 ya exige en DD para pilares, vigas, losas y muros); lo que falta casi siempre son los datos y la segmentación.

| Partida | Unidad de pago | Geometría (LOIN) | Equivalente | Segmentación mínima | Alfanumérico (IDS) | Documentación | No pedir |
|---|---|---|---|---|---|---|---|
| Losas HA | m³ | detalle alto, 3D exacta, ubicación absoluta; vanos que requieren moldaje | NDI-3 / LOD 300 | **un elemento por paño o etapa de hormigonado** | GlobalId estable (A1), piso (A2), partida (A3), `NetVolume` (A4b), material (A5), `EstadoAvance` (A6) | protocolo de hormigonado, guía de despacho, código de probetas | armadura (LOD 400): el fierro se paga en kg por planilla de despiece (ver `nch353-cubicacion-reglas.md`) |
| Muros HA | m³ (moldaje en m² aparte) | igual | NDI-3 / LOD 300 | por piso y por tramo de hormigonado | A1-A6, `Qto_WallBaseQuantities.NetVolume` | protocolo de hormigonado | pasadas a vano bruto (LOD 350) salvo que se paguen aparte |
| Pilares | m³ | igual | NDI-3 / LOD 300 | **un elemento por piso**, nunca continuo de fundación a cubierta | A1-A6, `NetVolume` (A4c) | protocolo | insertos, anclajes (350) |
| Vigas | m³ | igual | NDI-3 / LOD 300 | por vano o eje | A1-A6, `NetVolume` (A4d) | protocolo | |
| Albañilería | m² (NCh 353: sin importar espesor, descuento parcial de vanos) | espesor total y vanos | NDI-3 / LOD 300 | por paño entre pilares/cadenas | A1-A5, `NetSideArea` más lista de vanos para recalcular el descuento NCh 353 | | cadenas y dinteles (LOD 350) |
| Fundaciones | m³ | **pedir NDI-3**: en DD el Estándar solo exige NDI-2 | NDI-3 / LOD 300 | por zapata o tramo de cimiento | A1-A6, `NetVolume` | protocolo, recepción de sello de excavación | |
| Terminaciones (cerámica, pintura, cielos) | m² | área definida (LOD 200) basta para pintura; espesor solo si importa (cerámica) | NDI-2/3 / LOD 200-300 | **por recinto y por cara** (piso, muro, cielo) | `IfcCovering` con `Qto_CoveringBaseQuantities.NetArea`, o, si no se modelan, `IfcSpace` con `Qto_SpaceBaseQuantities` `NetFloorArea` / `NetWallArea` / `NetCeilingArea` más una propiedad con el tipo de terminación [V nombres de Qto IFC4, buildingSMART GitHub] | recepción del recinto | capas (LOD 350) |

Consecuencias para el IDS de Alertín (`hack-prep/ids/avance.ids` v0.1): hoy cubre muros, losas, pilares y vigas (A1-A6). Faltan, si se quiere pagar más que obra gruesa: (a) una especificación para `IFCFOOTING` con `NetVolume`; (b) una para `IFCCOVERING` con `NetArea` o, en su defecto, `IFCSPACE` con `NetFloorArea`/`NetWallArea`; (c) la segmentación no se puede verificar con IDS, la revisa Alertín (p. ej. alerta si un `IfcColumn` cruza más de un `IfcBuildingStorey` en altura o si una losa supera el área de la etapa de hormigonado declarada) [I]. Estas son propuestas: no se editó el IDS.

## Cómo lo usa Alertín en obra
- **«¿El modelo que nos pasaron sirve para el estado de pago?»** → corre el IDS (A1-A6) y reporta por partida qué % de elementos cumple; luego revisa segmentación (pilares por piso, losas por paño). La respuesta no es «está en LOD 300», es «el 82 % de las losas tiene `NetVolume` y piso; 3 pilares cruzan dos pisos» (cifras de ejemplo).
- **«La ITO pide el modelo LOD 400.»** → explica que en hormigón eso es modelar toda la armadura (BIMForum 2025) y propone el LOIN por partida de la tabla 6; si el contrato público usa el Estándar, recuerda que el NDI se lee de la Tabla 10 según EAIM y que para CM el mínimo es NDI-4, no LOD 400 «a todo».
- **«La SDI dice NDI-3 para la estructura.»** → traduce: geometría medible (≈ LOD 300) por entidad, en DD; alerta que fundaciones en DD solo exigen NDI-2 y pueden venir aproximadas.
- **«¿Qué es LOD 500?»** → no es «más que 400»: es as-built por observación con exactitud declarada (LOA de USIBD).
- **Alerta automática:** si alguien escribe en un PEB chileno «LOD 300» o «modelo NDI-3» para un modelo entero, Alertín marca que el Estándar pide NDI por entidad y vía EAIM (§5.7.4, Figura 5).
- **Alerta:** cita de «EN 17412-1» como vigente → corregir a ISO 7817-1:2024.

## Errores comunes y trampas
1. **Confundir LOD con LOIN** (o con «Level of Detail»). LOD es una etiqueta numerada de geometría; LOIN es una especificación por propósito con geometría, datos y documentos [V].
2. **Pedir LOD 400 a todo.** En hormigón implica armadura completa; lo correcto es pedir por objeto y propósito. BIMForum 2025 lo dice explícitamente al reforzar sus «Expansion» [V].
3. **Asignar NDI o LOD al modelo completo** (Figura 5 del Estándar, «incorrecto») [V].
4. **Creer que LOD alto = datos completos.** Desde AIA E201-2022 el LOD no garantiza ninguna propiedad; un LOD 400 puede venir sin clasificación ni cantidades [V].
5. **Creer que LOD 500 > LOD 400** [V].
6. **Pedir NDI-6 en diseño** (garantías que no existen) [V, §5.7.3].
7. **Suponer que IDS revisa geometría** o que un IDS «verde» asegura que el volumen es correcto: IDS solo comprueba que el dato existe y cumple el patrón [V]. El caso Schependomlaan (área de losa 4,24 m² vs 323 m² en planta) pasa cualquier IDS de existencia [V, archivo local].
8. **Citar EN 17412-1:2020 como vigente** [V T2].
9. **Ignorar la segmentación**: el LOD no dice cómo se corta un elemento; para pagar por paño o por piso es el requisito que más falla [I].
10. **Pagar losas por `NetArea`/`GrossArea` del IFC**: el exportador puede escribir la cara equivocada; pagar por `NetVolume` y revisar (ver IDS A4b) [V, archivo local].
11. **Esperar que ISO 7817-1 traiga plantillas de niveles listas**: trae el método; los ejemplos están en un anexo informativo [V índice].

## Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| NDI-3 ≈ LOD 300 | El Estándar no publica equivalencias y mezcla TDI en el NDI | Se presenta como [I] y solo para geometría |
| EN 17412-1 fue reemplazada | Catálogos nacionales con fechas de adopción distintas (DIN 2024-11; otros) | La reemplazó en CEN; la fecha local de cada país varía, no cambia la conclusión |
| LOD 400 de hormigón = armadura completa | Versiones viejas y blogs describen LOD 400 como «listo para fabricar» sin detalle por elemento | Gana el texto de LOD Spec 2025 B1010.10.10 [V] |
| IDS no verifica geometría | Algunos vendedores anuncian «validación IDS + geometría» | Es una función extra del software, no del estándar IDS 1.0 [V manual] |
| Alertín no necesita LOD 400 | Un mandante podría querer pagar el fierro desde el modelo | Aun así conviene pagar fierro por planilla de despiece (kg) y no por modelo; si se insiste, es un LOIN aparte para `IfcReinforcingBar`, no LOD 400 general [I] |

## Incertidumbres / no verificado
- Texto normativo de ISO 7817-1 (definiciones exactas de cada aspecto, ejemplos del Anexo B): de pago, no leído. Lo descrito sale del índice DIN y del mapeo publicado por BIMForum.
- Matriz de Información de Entidades de Planbim: enlace 404; no se leyeron los parámetros por TDI/NDI.
- Si la actualización 2026 del Estándar adopta LOIN: sin información pública al 27-nov-2026.

## Fuentes (URL, fecha de consulta)
1. Planbim, Estándar BIM para Proyectos Públicos v1.1 (jun-2021), §5.7.2-5.7.4, Tablas 08-10, pp. 60-66: https://construye2025.cl/wp-content/uploads/2022/07/Estandar-BIM.pdf — 27-nov-2026 (T1).
2. BIMForum, Level of Development (LOD) Specification Part I 2025: https://bimforum.org/wp-content/uploads/2026/01/LOD-Spec-2025-Part-I-Official.pdf (español: https://bimforum.org/wp-content/uploads/2026/02/2025-LOD-Part-I-Espanol.pdf), índice en https://bimforum.org/LOD/ — 27-nov-2026 (T1).
3. DIN, índice de DIN EN ISO 7817-1:2024-11: https://www.din.de/de/mitwirken/normenausschuesse/nabau/veroeffentlichungen/wdc-beuth:din21:382382712/toc-3576891/download — 27-nov-2026 (T1, metadatos).
4. BSI Knowledge, ficha ISO 7817-1:2024 (fecha 20-jun-2024, ICS, estado): https://knowledge.bsigroup.com/products/building-information-modelling-level-of-information-need-concepts-and-principles-1 — 27-nov-2026 (T1, metadatos). iso.org/standard/82914.html respondió 403 al lector.
5. Bolpagni, M., «New level of information need standard published», Construction Management, 17-jul-2024: https://constructionmanagement.co.uk/new-level-of-information-need-standard-published/ — 27-nov-2026 (T2).
6. buildingSMART, IDS v1.0.0 (release 3-jun-2024) y manual de usuario: https://github.com/buildingSMART/IDS — 27-nov-2026 (T1).
7. buildingSMART, Qto IFC4 ADD2 TC1 (`Qto_CoveringBaseQuantities`, `Qto_SpaceBaseQuantities`): https://github.com/buildingSMART/IFC4.3.x-development/tree/master/reference_schemas/psd_IFC4_ADD2_TC1 — 27-nov-2026 (T1).
8. Global BIM Network, «Entity Information Matrix» (Chile): https://globalbim.org/info-collection/entity-information-matrix/ — 27-nov-2026 (T2).
9. IDS de Alertín: `conocimiento/hack-prep/ids/avance.ids` (v0.1) y `avance-propio.ids` (v0.2-propuesta) — leídos 27-nov-2026.

## Temas nuevos que abrió esta ficha (para el backlog)
- matriz-informacion-entidades-planbim — Conseguir y resumir la Matriz de Información de Entidades (parámetros por TDI/NDI), hoy con enlace 404.
- segmentacion-modelo-para-pago — Reglas de segmentación de elementos (paños de hormigonado, pilares por piso, terminaciones por recinto) y cómo verificarlas fuera de IDS.
- ids-terminaciones-fundaciones — Extender el IDS de Alertín a `IfcFooting`, `IfcCovering` e `IfcSpace` para pagar más que obra gruesa.
- lod500-loa-usibd-as-built — LOA (USIBD) y exactitud de as-built / escaneo para comparar avance con nube de puntos.
- fierro-desde-modelo-vs-planilla — Pagar armadura desde `IfcReinforcingBar` vs planilla de despiece NCh 353: exactitud y riesgos.
