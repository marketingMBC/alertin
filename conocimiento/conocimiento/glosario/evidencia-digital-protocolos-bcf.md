# Glosario · Evidencia digital de protocolos con BCF
Fecha: 2026-11-28 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/oficio/evidencia-digital-protocolos-bcf.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso de obra o explicación propia. No repite términos ya definidos en otros glosarios (BCF, Topic, Viewpoint, CDE, IFC, IfcGuid, extensions.xml, hash, sello de tiempo, RFC 3161, FEA, documento electrónico).

## BCF por dentro
- **bcfzip / .bcf**: el archivo BCF, un zip con una carpeta por tópico; la extensión «.bcf» existe desde BCF 2.1. buildingSMART BCF-XML 3.0 README [V, 28-nov-2026].
- **bcf.version**: archivo de la raíz del zip que declara la versión del esquema. BCF-XML 3.0 README [V].
- **markup.bcf**: XML dentro de la carpeta del tópico con el tópico, sus comentarios y la lista de puntos de vista. BCF-XML 3.0 README [V].
- **.bcfv**: archivo de punto de vista (cámara, cortes, elementos seleccionados por IfcGuid); inmutable una vez creado. BCF-XML 3.0 README [V].
- **snapshot**: imagen PNG o JPEG del punto de vista, lado mayor ≤ 1.500 px; no es la foto original de terreno. BCF-XML 3.0 README [V].
- **documents.xml / carpeta Documents**: documentos adjuntos dentro del BCF, guardados con su GUID como nombre; solo traen nombre y descripción, sin campo de hash. BCF-XML 3.0 documents.xsd [V].
- **ServerAssignedId**: número corto y legible del tópico («#215») que asigna el servidor; el cliente no lo fija. BCF-XML 3.0 README [V].
- **AuthoringToolId**: identificador del elemento en el software de origen (Revit, Archicad), respaldo cuando no hay IfcGuid; no sirve fuera de ese software. BCF-XML 3.0 README [V; I lo último].
- **BimSnippet**: archivo extra ligado a un tópico, por ejemplo un IFC parcial con pasadas. BCF-XML 3.0 README [V].
- **eventos de tópico**: historial que expone un servidor BCF-API 3.0 (creación, cambio de estado, de responsable, de plazo) con autor y fecha; no viaja en el archivo BCF exportado. BCF-API 3.0 §3.9 [V].

## Identificadores
- **GlobalId**: identificador de 22 caracteres de todo objeto IFC derivado de IfcRoot; GUID de 128 bits en una base 64 propia de IFC, primer carácter 0-3. IFC 4.3 IfcGloballyUniqueId [V].
- **GlobalId estable**: que el mismo elemento conserve su GlobalId entre exportaciones; depende de la opción del software («Keep ARCHICAD IFC ID», «Store the IFC GUID…» en Revit). Ayuda Archicad 22, OSArch [V].

## Metadatos de foto
- **EXIF**: metadatos que el teléfono o la cámara escribe dentro del JPEG (hora, equipo, GPS); editables. ExifTool [V].
- **DateTimeOriginal**: hora de la toma según el reloj del teléfono, sin huso horario. ExifTool, etiqueta 0x9003 [V].
- **OffsetTimeOriginal**: huso de la hora de la toma (p. ej., «-03:00»); sin él la hora es ambigua. ExifTool, 0x9011 [V].
- **GPSTimeStamp / GPSDateStamp**: hora y fecha UTC del fijado GPS; sirve de control cruzado con DateTimeOriginal. ExifTool GPS [V].
- **JFIF**: formato de cabecera JPEG sin bloque EXIF; así llegaron las fotos descargadas de WhatsApp en el estudio de 2020. Risemberg 2020 [V].
- **foto como documento**: enviar la imagen por WhatsApp como archivo adjunto en vez de como foto, para evitar la recompresión; que conserve el EXIF con el proveedor de WhatsApp está por probar. [I]
- **hora de servidor**: momento en que el sistema de Alertín recibió el archivo; se guarda junto a la hora EXIF y es la que el operador no puede discutir desde el teléfono. [I]

## ISO 19650
- **contenedor de información**: el archivo o conjunto que se gestiona en el CDE (modelo, plano, protocolo, BCF). UK BIM Framework Guidance Part C [V].
- **trabajo en progreso / compartido / publicado / archivo**: los cuatro estados de un contenedor en el CDE (ISO 19650-1, fig. 10). Guidance Part C [V].
- **código de estado y de revisión**: metadatos que ISO 19650-1 §12.1 recomienda asignar a cada contenedor; ISO 19650-2 §5.1.7 suma la clasificación. Guidance Part C [V].
- **S0-S7, A1, CR / P01.01, C01**: códigos de estado y de revisión del Anexo Nacional británico de ISO 19650-2, no de la ISO; Chile no los adoptó. Guidance Part C [V]; Estándar BIM Chile [V vía ficha planbim].
