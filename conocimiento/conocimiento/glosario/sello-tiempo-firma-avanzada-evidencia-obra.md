# Glosario · sello-tiempo-firma-avanzada-evidencia-obra
Fecha: 2026-11-28 · Autor: Investigación asistida por IA · [V] leído en fuente / [I] uso de oficio o secundario

- **Firma electrónica (simple)**: cualquier sonido, símbolo o proceso electrónico que permite identificar al menos formalmente al autor (login, «sí» por WhatsApp). Ley 19.799 art. 2 f). [V]
- **Firma electrónica avanzada (FEA)**: firma certificada por un prestador acreditado, bajo control exclusivo del titular, que detecta cualquier modificación posterior e impide desconocer integridad y autoría. Ley 19.799 art. 2 g). [V]
- **Fecha electrónica / fechado electrónico**: datos que constatan el momento en que se efectuó una actuación sobre otros datos; da fe de la fecha solo si lo otorga un prestador acreditado. Ley 19.799 arts. 2 i) y 5. [V]
- **Sello de tiempo (time-stamp token, TST)**: token firmado por una autoridad de sellado (TSA) que indica que un dato (su hash) existía en un momento; estándar RFC 3161. [V]
- **TSA (Time-Stamping Authority) / TSU**: autoridad de sellado de tiempo y su unidad técnica que firma los tokens; en Chile, debe estar acreditada ante la Subsecretaría de Economía para que el fechado haga fe. DS 181/2002; TSL Chile. [V]
- **Prestador acreditado (PSC)**: persona jurídica domiciliada en Chile, acreditada por la Entidad Acreditadora e inscrita en su registro. Ley 19.799 arts. 11 y 17-18. [V]
- **Entidad Acreditadora**: Subsecretaría de Economía y Empresas de Menor Tamaño; lleva el registro de prestadores (entidadacreditadora.gob.cl). [V]
- **TSL (Trust Service List)**: lista de confianza oficial, firmada, con cada servicio de cada prestador y su estado (granted / withdrawn); la de Chile v6 es del 24-jul-2026. [V]
- **messageImprint**: campo de la solicitud RFC 3161 que lleva el hash del dato; la TSA nunca recibe el archivo. [V]
- **Marca de tiempo**: en el boletín 18.286-03, asignación electrónica de fecha y hora sin intervención de prestador acreditado (distinta del sellado). No vigente. [V]
- **Fecha cierta**: fecha de un instrumento privado oponible a terceros (CC 1703: presentación en juicio, copia en registro público, toma de razón, muerte de un firmante; COT 419: anotación en el repertorio al protocolizar). [V]
- **Protocolización**: agregar un documento al final del registro de un notario, con constancia en el repertorio el mismo día. COT art. 415. [V]
- **Cadena de hashes**: bitácora donde cada evento incluye el hash del anterior, de modo que cambiar uno rompe todos los siguientes. [I]
- **Raíz de Merkle**: hash único que resume un lote de eventos; sellar la raíz fecha a todos los eventos del lote con un solo token. [I]
- **LOD (Libro de Obra Digital)**: libro de obra electrónico de los contratos de obra pública del MOP, con anotaciones foliadas, fechadas y suscritas con FEA según las bases; no confundir con Level of Development. [V, DGOP; bases Patrimonio]
- **Libro de Obras (OGUC 1.2.7)**: libro en obra con hojas originales + 2 copias numeradas, anotaciones firmadas y fechadas; el original va a la DOM en la recepción definitiva total. [V]
