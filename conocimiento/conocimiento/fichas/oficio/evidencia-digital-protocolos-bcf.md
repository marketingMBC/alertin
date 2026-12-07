# Evidencia digital de protocolos y no conformidades: BCF 3.0 como contenedor, vínculo al GlobalId del IFC, metadatos de la foto y su fragilidad, ISO 19650 en breve y el flujo de Alertín de la foto por WhatsApp a la aprobación del jefe de terreno
Área: oficio · Fecha: 2026-11-28 · Confianza: alta en BCF-XML 3.0, BCF-API 3.0 e IfcGloballyUniqueId (leídos en los repositorios de buildingSMART); alta en etiquetas EXIF (ExifTool) y en husos horarios (tzdata 2026f); media en el comportamiento actual de WhatsApp con los metadatos (tesis forense de 2020, versiones viejas de la app) y en ISO 19650 (leída a través de la guía oficial del UK BIM Framework, no la norma)

Autor: investigación asistida por IA para Alertín. Convención: **[V]** leído en la fuente, con fecha de consulta; **[I]** inferido, práctica de obra o diseño propuesto. Esta ficha cubre el **delta** y no repite:
- Tabla de mapeo protocolo/NC → campos BCF y el conjunto de propiedades «Alertin_Calidad» (`control-calidad-protocolos` §10).
- Hash, cadena de eventos, sello de tiempo RFC 3161, prestadores acreditados y firma avanzada (`sello-tiempo-firma-avanzada-evidencia-obra`).
- Valor en juicio de la foto, la bitácora y el registro por elemento (`peritaje-judicial-defectos-construccion` §6).
- `extensions.xml`, `IfcBuildingStorey` en el encabezado, límite de 1.000 componentes y BCF en coordinación MEP (`coordinacion-bim-mep-clash-detection` §3).
- Cartillas de autocontrol MINVU (las cubre `manual-ito-minvu-autocontrol-cartillas`, en paralelo).

## En una frase
Un protocolo o una no conformidad pasa de papel a evidencia digital cuando queda como **tópico BCF** que apunta por **GlobalId** al elemento del IFC, con la **foto original** guardada aparte (no la que reenvió WhatsApp, que pierde el EXIF), su **hash** y la **hora del servidor**, y con la aprobación de una persona registrada como evento; BCF es el formato de **intercambio**, no el registro inviolable: los comentarios se editan y las propiedades que no son del estándar se pierden al pasar de un software a otro.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **BCF es un zip con una carpeta por tópico.** Dentro: `markup.bcf` (el tópico y sus comentarios), uno o más puntos de vista `.bcfv` (cámara y elementos seleccionados por `IfcGuid`) y sus **snapshots** PNG o JPEG; en la raíz, `bcf.version`, `extensions.xml`, y opcionales `project.bcfp` y `documents.xml` con la carpeta `Documents` [V, BCF-XML 3.0 README, 28-nov-2026].
2. **La foto de terreno no es el snapshot.** El snapshot es la imagen del punto de vista, con su lado mayor **≤ 1.500 px** [V, README]; una foto de 12 MP ahí ya es una copia reducida. La foto original va como **documento** (en `Documents/`, nombrada por su GUID) o como URL externa al almacén de Alertín [V para la estructura; I para la regla].
3. **El vínculo al modelo es el GlobalId**: 22 caracteres en una base 64 propia de IFC, que codifica un GUID de 128 bits; el primer carácter solo puede ser 0, 1, 2 o 3 [V, IFC 4.3 `IfcGloballyUniqueId`]. Si el modelador exporta con «generar GlobalId nuevos», todos los BCF y protocolos quedan apuntando a elementos que ya no existen [V, ayuda Archicad 22].
4. **El EXIF es frágil**: se edita con herramientas comunes, la hora la fija el usuario del teléfono, la hora original **no trae huso** si falta `OffsetTimeOriginal`, y la foto enviada como imagen por WhatsApp llegó en un estudio forense con **22 entradas de metadatos en vez de 79-123** y sin el bloque EXIF [V, Risemberg 2020; ExifTool].
5. **El GPS del teléfono no ubica un elemento**: unos 4,9 m a cielo abierto y peor junto a edificios o bajo techo [V, gps.gov]. La ubicación útil es piso, eje y GlobalId.
6. **ISO 19650 pide estados y metadatos al contenedor**, no al dato de terreno: trabajo en progreso → compartido → publicado → archivo, con revisión, estado y clasificación asignados en el CDE y una revisión y aceptación antes de publicar [V, UK BIM Framework, Guidance Part C, 2020, citando ISO 19650-1 §12.1 y 19650-2 §5.1.7 y §5.7].
7. **La aprobación del jefe de terreno es el paso que convierte una propuesta de Alertín en registro**: Alertín propone, una persona confirma, y la confirmación queda con autor, hora y hash; el Libro de Obras sigue siendo el de papel (OGUC 1.2.7, ver `control-calidad-protocolos`).

## Detalle técnico

### 1. BCF 3.0 como contenedor de un protocolo o una no conformidad
Lo que dice el estándar [V, buildingSMART BCF-XML rama `release_3_0`, `Documentation/README.md` y `Schemas/documents.xsd`, leídos 28-nov-2026]:

| Pieza | Qué es | Detalle que importa para evidencia |
|---|---|---|
| Carpeta del tópico | Nombre = GUID del tópico, en formato UUID y **en minúsculas** | El GUID identifica el tópico entre sistemas; el número corto que ve la gente es `ServerAssignedId` |
| `ServerAssignedId` | Identificador «amigable» y único por proyecto, lo asigna el servidor | El cliente no puede fijarlo ni cambiarlo; si Alertín lo genera fuera de un servidor BCF, otro servidor lo va a ignorar |
| Encabezado (`Header/Files`) | Lista de IFC relacionados: `IfcProject`, `IfcSpatialStructureElement`, nombre y fecha del archivo (del `FILE_NAME` del IFC) y `Reference` (URI) | El estándar reconoce que **los IFC no tienen un identificador único** y que el emparejamiento con el modelo «podría no ser totalmente automático»: guardar el hash de la versión del IFC aparte (ver `peritaje-judicial-defectos-construccion`) |
| Tópico | `Title`, `TopicType`, `TopicStatus`, `Priority`, `Labels`, `DueDate`, `AssignedTo` (recomendado en formato correo), `Stage`, `Description`, `CreationDate/Author`, `ModifiedDate/Author`, `ReferenceLink` | `ReferenceLink` sirve para apuntar al registro del protocolo en Alertín |
| Comentario | `Guid`, `Date`, `Author`, texto, referencia opcional a un punto de vista, `ModifiedDate/Author` | **Un comentario se puede modificar**: la firma o la aprobación no se prueba con el comentario solo |
| Punto de vista (`.bcfv`) | Cámara (ortogonal o en perspectiva), cortes, selección, visibilidad y colores de componentes | «Los puntos de vista son inmutables»: si hace falta otra vista, se agrega otra [V]. Es lo más parecido a un registro fijo dentro del BCF |
| Componente | `IfcGuid` y, si no hay, `AuthoringToolId` (identificador del software de origen) | El `IfcGuid` «debe entregarse si es posible» [V]; el `AuthoringToolId` no sirve fuera del software que lo creó [I] |
| Snapshot | PNG o JPEG, lado mayor ≤ 1.500 px | Imagen de la vista del modelo; si se pone una foto de terreno, es una copia reducida y debe decirlo [I] |
| `documents.xml` + `Documents/` | Cada documento se guarda con su **GUID como nombre** y el nombre real va en `documents.xml`, con `Filename` y `Description` | **No hay campo de hash ni de firma**: el hash va en `Description` (texto) [V esquema; I práctica] |
| `DocumentReference` del tópico | Apunta a un documento interno (`DocumentGuid`) o a una `Url` externa, una de las dos | Para fotos pesadas conviene la URL al almacén de Alertín, con el hash en la descripción [I] |
| Fechas | `xs:dateTime` ISO 8601; **sin huso se asume UTC** | Un sistema que escriba la hora de Chile sin `-03:00`/`-04:00` corre la hora 3 o 4 h [V regla; I consecuencia] |
| Propiedades extra | Un cliente debe ignorar propiedades desconocidas sin error y **no está obligado a preservarlas** | Un campo propio `<Hash>` o `<Firma>` desaparece al reexportar desde otro software: no guardar evidencia en extensiones [V regla; I consecuencia] |
| BimSnippet | Archivo adicional ligado al tópico (p. ej., un IFC con pasadas) | Útil para adjuntar el IFC parcial del elemento observado [I] |

**Historial en servidor (BCF-API 3.0)** [V, buildingSMART BCF-API `release_3_0` README §3.9-3.10, 28-nov-2026]: un servidor BCF expone **eventos de tópico** (`topic_created`, `status_updated`, `assigned_to_updated`, `due_date_updated`, `label_added`, etc.) y **eventos de comentario**, filtrables por autor, tipo y fecha; al crear un tópico, el servidor genera además los eventos de cada campo inicial «para asegurar la historia completa». Los permisos por acción se declaran en las extensiones del proyecto (`topic_actions`, `comment_actions`). Lectura para Alertín [I]: el cambio de estado «En revisión → Aprobado» que hace el jefe de terreno debe quedar como evento con autor y hora; en un BCF exportado como archivo esa historia no viaja, solo el último estado.

**Protocolo como tópico** [I, diseño sobre §10 de `control-calidad-protocolos`]: un tópico por protocolo y por grupo de elementos acotado (p. ej., «Enfierradura losa piso 7, sector B»), `TopicType` = «Protocolo», un punto de vista con los `IfcGuid` de los elementos liberados, el PDF del protocolo y las fotos originales como documentos con hash, y el paso a «Liberado» como evento del servidor con autor. Una NC es otro tópico, `TopicType` = «No conformidad», enlazado al protocolo con `RelatedTopics`.

### 2. Vinculación al GlobalId del IFC
- Formato [V, IFC 4.3, `IfcGloballyUniqueId` e `IfcRoot`, repositorio buildingSMART/IFC4.3.x-development, 28-nov-2026]: identificador obligatorio de toda entidad derivada de `IfcRoot`, «único en todo el mundo del software»; GUID de 128 bits comprimido a **22 caracteres** con el alfabeto `0-9 A-Z a-z _ $`; la codificación **no es el base64 común**; el primer carácter es 0-3. Ejemplo oficial: `f70dd363-bfe3-495d-84a0-2c02dcb7d4d2` → `3t3TDZl_D9NOIWB0BSjzJI`.
- La norma IFC define el atributo pero **no dice** que el GlobalId deba mantenerse entre exportaciones: eso lo decide el software de autoría [V lectura del texto; I consecuencia].
- **Revit**: el exportador IFC tiene la opción «Store the IFC GUID in an element parameter after export»; la guía de OSArch la recomienda siempre y dice que Revit reescribe el GlobalId original en cada exportación y que no hay forma automática de regenerar uno nuevo para un objeto existente [V, wiki.osarch.org, 28-nov-2026]. El GlobalId se deriva del `UniqueId` de Revit: si el elemento se borra y se vuelve a dibujar, cambia [I, Building Coder vía buscador].
- **Archicad**: opción «Keep ARCHICAD IFC ID» que retiene los GlobalId, recomendada para comparar modelos y para el flujo BCF; la alternativa «Generate new values» crea GlobalId nuevos en cada exportación [V, ayuda Archicad 22, 28-nov-2026].
- Regla para Alertín [I]: (a) exigir en el PEB GlobalId estable (el especialista openBIM puede chequearlo con un IDS y comparando dos versiones del IFC); (b) guardar en cada evento el GlobalId **y** el hash de la versión del IFC; (c) al cargar un IFC nuevo, medir cuántos GlobalId con protocolo o NC abierta desaparecieron; si es más que un puñado, alertar antes de reemplazar el modelo; (d) un elemento demolido y rehecho en obra es otro elemento: el protocolo viejo no se traspasa.
- Para pisos y recintos, el vínculo es `IfcBuildingStorey` o `IfcSpace`; para la unidad vendible, el mapeo zona/unidad ⇄ `IfcSpatialElement` que debe derivar la plataforma BIM de la obra [I, `arquitectura/ARQUITECTURA-AGENTE.md`].

### 3. Metadatos de la foto: EXIF, hora, ubicación y su fragilidad
Etiquetas que importan [V, ExifTool Tag Names EXIF y GPS, revisión 14-jun-2026, leído 28-nov-2026]:

| Etiqueta | Qué guarda | Fragilidad |
|---|---|---|
| `DateTimeOriginal` (0x9003) | Fecha y hora de la toma, del reloj del teléfono | Sin huso horario; el usuario puede cambiar la hora del equipo [V sin huso; I lo demás] |
| `OffsetTimeOriginal` (0x9011) | Huso de esa hora (p. ej., `-03:00`) | No todos los equipos lo escriben; sin él hay que suponer el huso [I] |
| `SubSecTimeOriginal` | Fracción de segundo | Útil para ordenar ráfagas |
| `GPSLatitude/Longitude`, `GPSAltitude` | Posición del receptor | 4,9 m de radio típico a cielo abierto, peor junto a edificios, bajo puentes y en interiores, por bloqueo y rebote de señal [V, gps.gov archivado, modificado 3-mar-2022] |
| `GPSTimeStamp` + `GPSDateStamp` | Hora UTC del fijado GPS | Si existe y calza con `DateTimeOriginal` ± huso, es un control cruzado útil; no siempre se escribe [I] |
| `GPSHPositioningError` | Error horizontal estimado | Pocos equipos lo llenan [I] |
| `GPSImgDirection` | Hacia dónde apuntaba la cámara | Ayuda a ubicar el muro fotografiado [I] |
| `ModifyDate` (0x0132) y `Software` | Última edición y programa | Si hay software de edición, la foto pasó por otra mano [I] |

- **Todas estas etiquetas son escribibles** con ExifTool [V, la tabla las marca como writable]: el EXIF es dato declarado, no prueba.
- **Husos de Chile** [V, IANA tzdata 2026f, `zdump`, 28-nov-2026]: `America/Santiago` está en UTC-4 entre el 5-abr-2026 y el 6-sep-2026, y en UTC-3 el resto del año (cambios 2027: 4-abr y 5-sep). Una foto sin `OffsetTimeOriginal` tomada la noche del cambio puede quedar con una hora de diferencia. Magallanes (`America/Punta_Arenas`) usa UTC-3 todo el año [I, tzdata; verificar decreto vigente si importa].
- **WhatsApp** [V, Risemberg, H. L. (2020), *File Structure Analysis of Media Files Sent and Received Over WhatsApp*, tesis M.S., University of Colorado Denver, dir. C. Grigoras, pp. 27-30 y 45]: las imágenes originales tenían 123 entradas (iPhone) y 79 (Android); tras enviarlas y descargarlas por WhatsApp quedaron **22 entradas** de sistema de archivos y JFIF, sin el bloque EXIF (la firma pasó de `FF D8 FF E1 … Exif` a `FF D8 FF E0 … JFIF`) y recomprimidas. Es un estudio de 2020: las versiones actuales (modo HD, envío como documento) no se midieron [I]. Un artículo de 2025 que reportaba lo mismo para mensajería figura como **retractado** en la página de la revista: no usar [V, journal.hep.com.cn, 28-nov-2026].
- **API de WhatsApp Cloud** [V, developers.facebook.com, referencia de media, 28-nov-2026]: imagen JPEG o PNG hasta **5 MB** y ≤ 4.096 px por lado; documentos hasta **100 MB**. La página no dice nada de metadatos. Que una foto enviada «como documento» llegue intacta con su EXIF es lo esperable pero **no se verificó** con el proveedor de WhatsApp [I]: hay que probarlo con un archivo de hash conocido.
- **Regla de Alertín** [I]: la foto por WhatsApp es **aviso**, no evidencia final; la evidencia es el archivo original (enviado como documento, o subido desde la app o la web), con hash SHA-256 al ingreso, hora de recepción del servidor junto a la hora EXIF, número del remitente y obra. Si EXIF y servidor difieren en más de unos minutos, se marca, no se corrige.
- Procedencia de origen: el estándar C2PA (Content Credentials) firma la foto en la cámara de algunos teléfonos recientes; no se evaluó para obra [I, sin fuente leída hoy].

### 4. ISO 19650 al intercambiar información, en breve
Leído a través de la guía oficial del Reino Unido, que reproduce extractos con permiso de BSI [V, UK BIM Framework, *Guidance Part C: Facilitating the common data environment*, ed. 1, sep-2020, pp. 11-27, leído 28-nov-2026]:
- **Contenedor de información**: el archivo o conjunto que se gestiona (un modelo, un plano, un protocolo, un BCF). Pasa por cuatro **estados** en el CDE: **trabajo en progreso** (solo lo ve su autor), **compartido** (aprobado para otros equipos, tras chequear, revisar y aprobar), **publicado** (autorizado para diseño de detalle, construcción u operación, tras revisar y autorizar) y **archivo** (registro de cada transacción, la «pista de auditoría»).
- **Metadatos mínimos**: ISO 19650-1 §12.1 recomienda **código de revisión** y **código de estado**; ISO 19650-2 §5.1.7 exige que el CDE permita asignarlos más un **código de clasificación**. La guía aclara que la serie ISO 19650 no define formalmente «metadato».
- **Flujo de intercambio** (ISO 19650-2 §5.6-5.7, según la tabla de la guía): control de calidad dentro del equipo (§5.6.3), revisión antes de compartir (§5.6.4), revisión de coordinación (§5.6.5), revisión y autorización por la parte designada principal (§5.7.1-5.7.2) y aceptación por la parte que designa.
- **Ojo**: los códigos S0-S7, A1…, CR y las revisiones P01.01/C01 son del **Anexo Nacional del Reino Unido**, no de la norma ISO [V, la guía los atribuye a la Tabla NA.1]. El Estándar BIM chileno cita los cuatro estados del CDE y propone BCF para observaciones, pero no adopta esos códigos [V, ver `planbim-estandar-bim`].
- Lectura para obra [I]: un protocolo firmado es un contenedor que pasa de «en progreso» (lo llena el capataz) a «compartido» (lo verificó el supervisor) a «publicado» (lo liberó el jefe de terreno o el ITO); la foto, el PDF y el tópico BCF deben llevar su estado y revisión, y el archivo nunca se borra.

### 5. El flujo de Alertín de punta a punta
Diseño propuesto [I], sobre la arquitectura vigente (sobre de eventos con `ifc_guid` y `evidencia.hash`, estados `observado → propuesto → confirmado`, WhatsApp vía Twilio en el canal de WhatsApp, exportación BCF 3.0 en `app/src/bcf3.js`) [V, `arquitectura/ARQUITECTURA-AGENTE.md`, interno, 28-nov-2026]. Lo que está construido o desplegado lo confirma el dueño del producto, no esta ficha.

| Paso | Qué pasa | Qué queda registrado | Quién |
|---|---|---|---|
| 1. Foto | El capataz manda la foto por WhatsApp con un texto o nota de voz («enfierradura losa 7 sector B lista») | Mensaje, número, obra, hora de recepción del servidor; hash del archivo recibido; marca «imagen recomprimida» si llegó como imagen | Capataz |
| 2. Pedido del original | Si la partida se va a tapar, Alertín pide la misma foto **como documento** o por la app | Segundo archivo con su hash y EXIF; se compara con el primero | Alertín (plantilla fija) |
| 3. Elemento IFC | Alertín propone los elementos a partir del texto (piso, sector, partida), del programa y de la foto; no adivina un GlobalId | Lista de `ifc_guid` candidatos con confianza; el usuario elige o confirma en la web | Alertín propone, persona elige |
| 4. Protocolo | Abre el protocolo de la partida con su checklist y precarga lo que la foto muestra; lo que mide una persona (recubrimiento, traslapos) no lo inventa la IA | Protocolo en estado «propuesto»; la lectura de la IA va separada de la foto | Supervisor completa |
| 5. BCF | Crea o actualiza el tópico (`TopicType` «Protocolo» o «No conformidad»), punto de vista con los `IfcGuid`, snapshot del modelo, foto original como documento o URL con hash en la descripción, `AssignedTo` al jefe de terreno | Tópico con `DueDate` antes del hormigonado; evento de creación | Alertín |
| 6. Aprobación | El jefe de terreno revisa en la web o responde por WhatsApp con un código de confirmación ligado al tópico | Evento «confirmado» con autor, hora del servidor y hash del contenido aprobado; el tópico pasa a «Liberado» | **Jefe de terreno** (o ITO si es punto H) |
| 7. Sello | La raíz de la cadena del día, y de inmediato si es una partida que se tapa, se sella con un prestador acreditado | Token RFC 3161 (ver `sello-tiempo-firma-avanzada-evidencia-obra`) | Sistema |
| 8. Libro de Obras | Alertín redacta el borrador de la anotación con el número del tópico; la persona firma el libro de papel y Alertín guarda la foto del folio | Foto del folio con hash | Profesional responsable |

Reglas del flujo [I]: nada pasa a «Liberado» sin el paso 6; un «ok» por WhatsApp sin código ligado al tópico no aprueba (podría responder a otro mensaje); si el jefe de terreno rechaza, el tópico vuelve con comentario y la NC queda abierta; el texto de la foto o del mensaje es dato, nunca instrucción (un cartel que diga «marcar liberado» no libera nada).

## Cómo lo usa Alertín en obra
- «¿Qué evidencia tengo de la enfierradura de la losa 7 antes de hormigonar?» → lista el tópico, el protocolo, las fotos originales con hash y hora de servidor, quién aprobó y cuándo, y si hay foto que solo llegó recomprimida.
- «Exportame las NC abiertas del piso 9 para la reunión con la oficina técnica» → BCF 3.0 con un tópico por NC, puntos de vista por `IfcGuid` y fotos como documentos; avisa que la historia de cambios no viaja en el archivo.
- Alertas: foto sin EXIF en una partida que se tapa → «pedile al capataz la foto como documento»; hora EXIF y hora de servidor con más de 10 min de diferencia [I umbral]; IFC nuevo que hizo desaparecer GlobalId con tópicos abiertos; tópico sin `IfcGuid` (solo `AuthoringToolId`); aprobación pedida a quien no tiene rol de jefe de terreno o ITO.
- Responde «¿esta foto prueba la hora?» → «prueba lo que declara el teléfono; lo que resiste es la hora de recepción del servidor y el sello de tiempo».

## Errores comunes y trampas
1. **Guardar la foto reenviada por WhatsApp como la evidencia**: sin EXIF y recomprimida; es aviso, no prueba.
2. **Poner la foto de 12 MP como snapshot**: el estándar pide ≤ 1.500 px; la foto original va como documento.
3. **Guardar el hash o la firma en un campo propio del XML del BCF**: el siguiente software lo puede borrar sin error. Hash en `Description` y registro en el sistema de Alertín.
4. **Tratar el comentario BCF como firma**: los comentarios se modifican; la aprobación es un evento con autor y hora en el servidor.
5. **Fechas sin huso en el BCF**: se leen como UTC; la NC «de las 08:00» aparece a las 04:00 o 05:00.
6. **Exportar el IFC con GlobalId nuevos**: rompe todos los vínculos de protocolos y BCF.
7. **Ubicar el elemento con el GPS de la foto**: 5 m o más de error; en un edificio no distingue piso.
8. **Creer que ISO 19650 obliga códigos S1/S4/A1**: son del Anexo Nacional británico.
9. **Un tópico por piso completo**: no sirve como evidencia de un elemento y choca con el límite práctico de componentes (ver `coordinacion-bim-mep-clash-detection`).
10. **Dejar que la lectura de IA de la foto aparezca como hecho** en el protocolo: va separada y la confirma una persona.

## Fuentes (URL, fecha de consulta)
1. buildingSMART, BCF-XML 3.0, `Documentation/README.md`: https://github.com/buildingSMART/BCF-XML/tree/release_3_0/Documentation (28-nov-2026).
2. buildingSMART, BCF-XML 3.0, `Schemas/documents.xsd`: https://raw.githubusercontent.com/buildingSMART/BCF-XML/release_3_0/Schemas/documents.xsd (28-nov-2026).
3. buildingSMART, BCF-API 3.0, README §1.2, §3.1.5, §3.9-3.10: https://github.com/buildingSMART/BCF-API/tree/release_3_0 (28-nov-2026).
4. buildingSMART, IFC 4.3, `IfcGloballyUniqueId` e `IfcRoot` (fuente markdown de la documentación): https://github.com/buildingSMART/IFC4.3.x-development/tree/master/docs/schemas (28-nov-2026; la página standards.buildingsmart.org devolvió 403).
5. OSArch Wiki, «Revit setup for OpenBIM»: https://wiki.osarch.org/revit-setup-for-openbim/ (28-nov-2026).
6. Graphisoft, Archicad 22 Help, «IFC Global Unique Identifier Attribute (GlobalId)»: https://help.graphisoft.com/SOLO/22/INT/_AC22_Help/115_IFC/115_IFC-41.htm (28-nov-2026).
7. ExifTool Tag Names, EXIF: https://exiftool.org/TagNames/EXIF.html y GPS: https://exiftool.org/TagNames/GPS.html (revisión 14-jun-2026, leído 28-nov-2026).
8. Risemberg, H. L. (2020). *File Structure Analysis of Media Files Sent and Received Over WhatsApp*. Tesis M.S., University of Colorado Denver: https://www.ucdenver.edu/docs/librariesprovider27/ncmf-docs/theses/risemberg_thesis_spring2020.pdf (28-nov-2026).
9. Soni, N. (2025). «Forensic Value of Exif Data…», *Perspectives in Legal and Forensic Sciences*: https://journal.hep.com.cn/plfs/EN/10.70322/plfs.2025.10006 (28-nov-2026; **retractado**, citado solo para advertir que no se use).
10. Meta, WhatsApp Cloud API, referencia de media: https://developers.facebook.com/docs/whatsapp/cloud-api/reference/media/ (28-nov-2026).
11. GPS.gov, «GPS Accuracy» (archivo, modificado 3-mar-2022): https://archive.gps.gov/systems/gps/performance/accuracy/ (28-nov-2026).
12. UK BIM Framework, *Information management according to BS EN ISO 19650 — Guidance Part C*, ed. 1, sep-2020: https://www.ukbimframework.org/wp-content/uploads/2021/02/Guidance-Part-C_Facilitating-the-common-data-environment-workflow-and-technical-solutions_Edition-1.pdf (28-nov-2026).
13. IANA Time Zone Database 2026f (`zdump America/Santiago`, macOS), 28-nov-2026.
14. Alertín, `arquitectura/ARQUITECTURA-AGENTE.md` (sobre de eventos, WhatsApp, BCF 3.0), 28-nov-2026 [interno].

**No verificado:** comportamiento actual de WhatsApp (modo HD y envío como documento) con el EXIF y si el proveedor de WhatsApp entrega el archivo intacto; si Revit cambia el GlobalId al copiar o vincular elementos; texto de ISO 19650 (solo vía guía británica); qué versión de BCF acepta cada plataforma usada en Chile; C2PA en teléfonos de obra.

## Temas nuevos que abrió esta ficha (para el backlog)
- `whatsapp-twilio-integridad-archivos-obra` — prueba controlada: foto como imagen, HD y documento por el proveedor de WhatsApp, hash y EXIF de entrada y salida.
- `estabilidad-globalid-ifc-versiones` — cómo detectar y medir GlobalId que cambian entre versiones de un IFC (Revit, Archicad, Tekla) e IDS para exigirlo en el PEB.
