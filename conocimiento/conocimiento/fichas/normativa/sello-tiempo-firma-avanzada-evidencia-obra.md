# Sello de tiempo, firma electrónica avanzada y fecha de la evidencia de obra: Ley 19.799, prestadores acreditados, Libro de Obras y qué puede prometer Alertín
Área: normativa · Fecha: 2026-11-28 · Confianza: alta en textos legales y en el registro de prestadores (Ley 19.799, DS 181/2002, OGUC, LGUC, COT y lista TSL leídos hoy en la fuente); alta en el estado del boletín 18.286-03 (API del Senado y oficio de la Cámara); baja en costos (ningún prestador publica precio del sello de tiempo); baja en blockchain (sin jurisprudencia chilena encontrada)

Autor: investigación asistida por IA (para Alertín). Convención: **[V]** leído hoy en la fuente primaria; **[I]** inferido, calculado o secundario. No es asesoría legal.
**No repite**: el procedimiento judicial, el perito y la tabla «qué vale cada registro de Alertín» (están en `fichas/normativa/peritaje-judicial-defectos-construccion.md`, que esta ficha amplía en lo técnico); quién anota qué en el Libro de Obras (`fichas/normativa/oguc-1-2-profesionales-ito-revisor-independiente.md` §6) ni el expediente digital ante la DOM (`fichas/normativa/dom-en-linea-expediente-digital.md`). El Libro de Obra Digital del MOP en concesiones está en `fichas/proyectos/bases-tipo-concesiones-salud-bim.md`.

## En una frase
Un hash SHA-256 prueba que el archivo no cambió, no **cuándo** existió; en Chile la fecha de un documento electrónico privado «hace fe» solo con **fechado de un prestador acreditado** (Ley 19.799 art. 5) y hoy hay **6 prestadores con sellado de tiempo acreditado** (E-CertChile, Acepta, E-Sign, Certinet, BPO Advisors/IDOK y Thomas Signe), todos con tokens RFC 3161 a precio que se negocia por contrato; para Alertín lo correcto es **encadenar los eventos y sellar la raíz** (diaria y en hitos), no sellar cada foto, y nunca prometer que eso reemplaza el Libro de Obras en papel, que la OGUC 1.2.7 sigue exigiendo para la edificación privada.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Tres firmas distintas.** *Firma electrónica (simple)*: cualquier sonido, símbolo o proceso que identifique «al menos formalmente» al autor (un login, un «sí» por WhatsApp). *Firma electrónica avanzada (FEA)*: certificada por un **prestador acreditado**, bajo control exclusivo del titular y que detecta cualquier cambio posterior. *Fecha electrónica*: datos que constatan el momento de una actuación sobre otros datos [V, Ley 19.799 art. 2 f), g), i)].
2. **La regla de la fecha.** Instrumento privado con FEA = plena prueba, **pero no hace fe de su fecha** salvo **fechado electrónico de un prestador acreditado**. Con firma simple: «el valor probatorio que corresponda, de acuerdo a las reglas generales» [V, Ley 19.799 art. 5 n.º 2 e inc. final].
3. **Quién acredita.** La Entidad Acreditadora es la Subsecretaría de Economía (hoy «y Empresas de Menor Tamaño») [V, Ley 19.799 art. 2 e); registro en entidadacreditadora.gob.cl]. Las normas técnicas del sellado de tiempo están en el Reglamento DS 181/2002: ETSI TS 102 023, ETSI TS 101 861, ISO/IEC 18014-1/2/3, **RFC 3161** (+ RFC 5816), RFC 3628 y NIST SP 800-102 [V, DS 181/2002 disp. transitoria primera letra e), versión LeyChile 27-feb-2014].
4. **Hoy hay 12 prestadores de FEA acreditados y 6 con sellado de tiempo vigente** según la lista de confianza (TSL) oficial de Chile del 24-jul-2026 [V, CL-TSL-VI6.xml]. La página «Entidades» muestra 5 con resolución de sellado; Thomas Signe figura con TSA «granted» solo en la TSL (ver §2).
5. **Ningún prestador publica precio.** E-Cert dice que las tarifas «se acordarán de manera individual en cada caso» bajo «compra por volumen» [V, ECERT DPST PC-TSA-0001 R6 §2.3]. Hay que cotizar.
6. **El Libro de Obras de la edificación privada sigue en papel.** OGUC 1.2.7: hojas originales + dos copias con numeración correlativa, anotaciones firmadas, fechadas e individualizadas, original a la DOM en la recepción definitiva; LGUC 143: «debidamente firmadas» [V]. Ni la OGUC ni la LGUC traen un Libro de Obras electrónico para obras con permiso municipal (búsqueda de «electrón» y «digital» junto a «Libro de Obras» en ambos textos, versión 2-oct-2026) [V]. El «Libro de Obra Digital» (LOD) con FEA existe en **obra pública** (MOP) por bases de contrato [V, Of. DGOP sobre LOD; bases tipo Patrimonio Cultural citando Res. DGOP Ex. 511/2019].
7. **Viene un cambio:** el boletín **18.286-03** (mensaje, ingresó 2-jun-2026) se aprobó en la Cámara el **24-nov-2026** y pasó al Senado con **discusión inmediata**; redefine «sellado de tiempo» (con prestador acreditado), crea la «marca de tiempo» (sin prestador), reescribe el art. 5 y agrega la **neutralidad tecnológica** [V, API Senado y Oficio Cámara N.º 21.790]. **No es ley**: no se cita como vigente.

## Detalle técnico (cifras, artículos, procedimientos)

### 1. Ley 19.799 y fecha cierta: qué da fecha a un documento de obra
| Mecanismo | Qué logra | Norma | Marca |
|---|---|---|---|
| FEA sin fechado | Plena prueba de autoría e integridad; **la fecha no hace fe** | Ley 19.799 art. 5 n.º 2 | [V] |
| FEA + fechado de prestador acreditado | Plena prueba **incluida la fecha** | Ley 19.799 art. 5 n.º 2 | [V] |
| Firma simple (login de Alertín, «sí» del jefe de terreno) con o sin sello | «Reglas generales»: el juez pondera; el sello acreditado es un indicio fuerte de existencia en esa hora, pero el art. 5 no le asigna «fe de fecha» a un documento sin FEA | Ley 19.799 art. 5 inc. final | [V texto; I lectura] |
| Presentar el documento en juicio, copiarlo en un registro público, toma de razón por funcionario, muerte de un firmante | Fecha cierta **frente a terceros** desde ese hecho | CC art. 1703 | [V, citado en ficha de peritaje] |
| Protocolización ante notario | La fecha cuenta respecto de terceros desde su **anotación en el repertorio** | COT arts. 415 y 419 | [V, COT idNorma 25563, 28-nov-2026] |
| Instrumento público electrónico | Debe firmarse con FEA | Ley 19.799 art. 4 | [V] |

Lectura práctica [I]: un **sello RFC 3161 acreditado sobre el hash** da la mejor prueba disponible de que «este conjunto de datos existía a esta hora», sin depender de la palabra del operador de Alertín; para que la **fecha haga fe** en el sentido estricto del art. 5, el documento además tiene que llevar **FEA** de una persona (el profesional que lo suscribe).

### 2. Prestadores acreditados con sellado de tiempo (registro al 28-nov-2026)
| Prestador | Acreditación FEA | Sellado de tiempo (página «Entidades») | Servicio TSA en la TSL oficial (estado) | Marca |
|---|---|---|---|---|
| E-CertChile (Empresa Nacional de Certificación Electrónica SpA) | R.A.E. 317, 14-ago-2003 | R.A.E. 3779, 24-nov-2016 | «E-CERTCHILE TSA 02», granted 1-sep-2023 | [V] |
| Acepta.com SpA (grupo Sovos) | R.A.E. 650, 21-oct-2004 | R.A.E. 3556, 9-nov-2016 | «Autoridad de Sellado de Tiempo - G4» y «Emisor Sello de Tiempo - G4», granted 5-sep-2017 | [V] |
| E-Sign S.A. | R.A.E. 330, 1-jun-2005 | R.A.E. 1367, 6-may-2016 | «Class 3 Time Stamping Authority CA», granted 28-mar-2018 | [V] |
| Certinet S.A. | R.A.E. 380, 21-jul-2006 | R.A.EX. 1684, 5-jun-2019 | «TSA02» y «TSA03», granted 28-jun-2019 | [V] |
| BPO Advisors SpA (IDOK) | R.A.E. 3696, 6-nov-2017 | R.A.EX. 3580, 30-nov-2018 | «IDOK Autoridad de Sellado de Tiempo» (2018) y «TSA IDOK 2026» (15-abr-2026), granted | [V] |
| Thomas Signe Chile S.A. | R.A.E. 442, 12-feb-2020 | **no aparece** | «Thomas Signe Chile AC TSA» y «TSU 01», granted 17-oct-2024 | [V; discrepancia entre las dos páginas] |
| Abancert, DOX PSC, E-Digital PKI (Firmaki/Signapis), Microsystem, Certificadora del Sur, Trust Service Provider (firma.digital, acreditada 3-jun-2026) | Solo FEA | — | Sin TSA | [V] |
| TOC S.A. y E-Partners | **Sin acreditación vigente** (cancelada 2021 / cese 2022) | TOC tuvo TSA, hoy «withdrawn» | — | [V] |

Notas: la TSL vigente es la versión 6, emitida 24-jul-2026, próxima actualización 20-ene-2027 [V]. En la página «Entidades» el número R.A.E. 3779 aparece dos veces (sellado de E-Cert, 2016, y firma móvil de Acepta, 2017): uno de los dos está mal transcrito [I]. Antes de contratar, pedir al prestador **la resolución de acreditación de sellado** y verificar que su TSA siga «granted» en la TSL.

### 3. Cómo funciona el sello RFC 3161 y qué promete el prestador
- El cliente envía solo el **hash** del dato (campo `messageImprint`); la TSA firma un token que «indica que un dato existía en un momento determinado» [V, RFC 3161 §1-2.4]. **No viaja la foto ni el dato personal**, solo el hash [V].
- Los prestadores chilenos declaran **desviación máxima de 1 segundo respecto de UTC** [V, IDOK DPST TSA13PO02 §9.2; Acepta política §2.1.2; ECERT DPST R6].
- Acceso: por **suscripción** con contrato (IDOK pide RUT, correo y nombre del suscriptor para emitir el certificado de uso) [V, IDOK DPST §8.2.6]; Acepta define «suscriptores» que pueden ser «sistemas» [V, política Acepta]. Que haya endpoint HTTP RFC 3161 para integración máquina a máquina es lo esperable por el estándar, pero **ningún prestador publica la URL ni la documentación de API** en lo leído [I].
- Costo: **sin precio público**. E-Cert vende por volumen y precio individual [V]. Para el presupuesto de Alertín, cotizar con al menos 2 prestadores (por ejemplo E-Cert e IDOK) un paquete anual de sellos [I].
- Verificación: cualquier tercero valida el token con el certificado raíz de la TSA publicado por el prestador; los sellos deben conservarse junto con la cadena de certificados para validarlos años después [V, IDOK DPST §8.2.3; I conservación].

### 4. Libro de Obras: papel en la edificación privada, digital en la obra pública
| Ámbito | Regla | Marca |
|---|---|---|
| Obra con permiso DOM (OGUC/LGUC) | Libro en obra, permanente, **hojas originales + 2 copias** numeradas; anotaciones firmadas, fechadas e individualizadas; original a la DOM con la recepción definitiva total; nuevos tomos numerados | [V, OGUC 1.2.7; LGUC 143] |
| Trámites ante la DOM | «Podrán» ser electrónicos cumpliendo Ley 19.799 y con repositorio seguro; no se menciona el Libro de Obras | [V, OGUC 1.4.1 inc. 5-6] |
| DDU 463 (2-nov-2021) | Ingreso en papel o digital; no trata el Libro de Obras | [V, PDF minvu.cl] |
| Obra pública MOP | El LOD se aplica cuando las bases lo disponen; la DGOP instruyó un estándar de comunicaciones para «todos los contratos que cuenten con Libro de Obras Digital» | [V, Oficio DGOP «Instruye aplicación de estándar de información en LOD»] |
| Consultorías Patrimonio/MOP | Anotaciones «foliadas, con registro de fecha y hora, y suscritas con firma electrónica avanzada»; FEA de cargo del consultor; requisitos en Res. DGOP Ex. 511/2019 | [V, bases «Libro de Consultoría Digital» rev. 2, 30-jul-2021] |
| ¿Acepta hoy una DOM un Libro de Obras solo digital para edificación privada? | **No hay norma que lo habilite** y no se encontró circular DDU al respecto; sería decisión de cada DOM sin base en la OGUC | [I, ausencia en OGUC/LGUC y DDU 463] |

### 5. Anclaje de hash en blockchain
- **Sin jurisprudencia chilena encontrada** sobre registros en blockchain como prueba (búsquedas 28-nov-2026 en web y notas del Poder Judicial) [I].
- Una blockchain pública **no es prestador acreditado**: no da el «fechado» del art. 5 [V, art. 5 exige prestador acreditado; I aplicación]. Como prueba, entraría como documento electrónico o pericia informática, valorada por las reglas generales y la sana crítica del sumario [I].
- El boletín 18.286-03 agrega la **neutralidad tecnológica**, pero mantiene que el **sellado** requiere «la intervención de un prestador acreditado» [V, Oficio 21.790]. Aunque sea ley, el anclaje en blockchain no pasaría a ser «sellado» [I].
- Útil como **segunda capa barata** (redundancia e independencia del operador), nunca como la única fuente de la fecha [I].

### 6. Boletín 18.286-03 (no vigente): qué cambiaría
| Punto | Texto aprobado por la Cámara (24-nov-2026) | Marca |
|---|---|---|
| Marca de tiempo | «asignación por medios electrónicos de la fecha y, en su caso, de la hora en que se suscribe un documento electrónico» (sin prestador) | [V] |
| Sellado de tiempo | Lo mismo, «con la intervención de un prestador acreditado [...] quien certificará la exactitud e integridad de la marca de tiempo» | [V] |
| Art. 5 | FEA privada no hace fe de fecha «a menos que sean suscritos con sellado de tiempo», **sin perjuicio del art. 1703 CC** | [V] |
| Art. 4 bis | FEA + sellado reemplaza la autorización de firma ante notario (no la protocolización ni la comparecencia) | [V] |
| Vigencia | Modificaciones a la 19.799: **6 meses después de su publicación** en el Diario Oficial | [V, art. 1.º transitorio] |
| Etapa al 28-nov-2026 | Segundo trámite, Comisión de Economía del Senado, urgencia «discusión inmediata» | [V, API Senado] |

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)

### Arquitectura recomendada (qué sellar, con qué costo, qué no prometer)
1. **Cadena de hashes** en la bitácora: cada evento guarda `hash_evento = SHA-256(evento ∥ hash_anterior)`; la hora de **recepción del servidor** va aparte de la hora declarada por el teléfono [I, diseño].
2. **Sello diario de la raíz**: una vez al día por obra (cierre de jornada), un árbol de Merkle con todos los eventos del día y **un solo token RFC 3161** de un prestador acreditado sobre la raíz. Volumen: ~365 sellos por obra al año (o ~250 si solo se sella en días hábiles) [I, cálculo]. El costo depende de la cotización; con un solo sello diario, el sello pesa poco en el costo de Alertín [I].
3. **Sello inmediato en hitos que después se discuten** (no esperar el cierre diario): recepción de una partida **antes de tapar** (fierro antes del hormigonado, impermeabilización antes de la sobrelosa, instalaciones antes de cerrar el tabique); hormigonado con la guía de despacho; acta de entrega de una unidad; registro de un daño o reclamo de vecino; paralización, accidente o instrucción del ITO que cambia costo o plazo; foto del **folio firmado del Libro de Obras** [I, priorizado según la ficha de peritaje].
4. **FEA solo donde una persona responde**: informe o acta que el profesional (ITO, jefe de obra) firme con su propia FEA más el sello; Alertín prepara el PDF, la persona firma [I]. La FEA es un certificado por persona que se compra a un prestador acreditado (precio no verificado en esta ficha).
5. **Opcional**: anclar la raíz diaria también en una blockchain pública como redundancia [I].
6. **Exportación para peritaje**: paquete con eventos, archivos originales, hashes, prueba de Merkle de cada evento, token .tsr y certificados de la TSA, verificable con herramientas estándar (por ejemplo `openssl ts -verify`) [I].

**Qué no prometer**: (a) que la bitácora «reemplaza el Libro de Obras» (OGUC 1.2.7 exige el libro firmado en papel); (b) que el sello prueba **qué** pasó o que la foto es verdadera (prueba que ese hash existía a esa hora, no que el contenido no se fabricó antes); (c) «fecha cierta» o «plena prueba» sin FEA de una persona; (d) que la blockchain es «sello legal»; (e) cadena de custodia judicial: el CPC no la regula para la prueba civil y la contraparte puede objetar y pedir peritaje (CPC 348 bis).

### Preguntas que podrá responder
- «¿La foto que Alertín guardó del fierro antes de hormigonar sirve en un juicio?» → Sí como documento electrónico; su fecha resiste mejor si el evento quedó dentro de un sello RFC 3161 acreditado; para que haga fe plena, además, un acta con FEA del ITO o del profesional.
- «¿Puedo llevar el Libro de Obras en una app?» → En obra privada con permiso DOM, no reemplaza el libro de la OGUC 1.2.7; en obra pública MOP, sí, si las bases piden LOD.
- «¿Qué empresa nos puede dar sello de tiempo?» → Las 6 con TSA vigente en la TSL (§2), contratando por volumen.

### Alertas
- Evento crítico sin sello en más de 24 h → «el registro del {elemento} no tiene sello de tiempo: si se discute, la fecha será la palabra de la constructora».
- Partida que se va a tapar sin foto ni registro firmado → pedir foto + anotación en el Libro antes de autorizar el hormigonado.
- TSA del prestador contratado que cambia a «withdrawn» en la TSL → dejar de sellar con ella y avisar.

## Errores comunes y trampas
- **«Tenemos SHA-256, entonces tenemos fecha»**: el hash prueba integridad, no momento; sin sello externo, la fecha la pone quien opera el sistema.
- **Sellar con una TSA gratuita o extranjera**: técnicamente vale como RFC 3161, pero no es «prestador acreditado» de la Ley 19.799 [V, art. 5; Ley 19.799 art. 11 exige domicilio en Chile para acreditarse].
- **Confundir «Entidades» con la TSL**: hoy no muestran el mismo listado de sellado (Thomas Signe); usar la TSL y pedir la resolución.
- **Citar el boletín 18.286-03 como ley vigente**: va en el Senado; si se publica, rige 6 meses después.
- **Llamar «Libro de Obras digital» a la bitácora de Alertín** en una obra privada.
- **Mandar la foto entera a la TSA**: el estándar sella el hash; mandar datos personales (caras de trabajadores) a un tercero es innecesario y choca con la minimización de datos.
- **Perder los certificados de la TSA**: sin la cadena de certificados guardada, verificar un sello en 10 años (plazo del art. 18 LGUC) se complica.
- **Pensar que FEA = Clave Única**: Clave Única identifica ante el Estado; la FEA la emite un prestador acreditado (el DS 24/2019 permite que los prestadores usen Clave Única para verificar identidad, según fuente secundaria) [I].

## Fuentes (URL, fecha de consulta)
1. Ley 19.799, texto vigente (versión 9-feb-2024), arts. 2, 3, 4, 5, 11, 17-18: https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=19799 — 28-nov-2026 [T1]
2. DS 181/2002 Economía, Reglamento Ley 19.799 (versión 27-feb-2014), disposición transitoria primera e): https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=201668 — 28-nov-2026 [T1]
3. Entidad Acreditadora, «Entidades acreditadas»: https://www.entidadacreditadora.gob.cl/entidades/ — 28-nov-2026 [T1]
4. Lista de confianza de Chile CL-TSL-VI6 (emitida 24-jul-2026): http://www.entidadacreditadora.gob.cl/wp-content/uploads/2026/07/CL-TSL-VI6.xml — 28-nov-2026 [T1]
5. IDOK (BPO Advisors), Declaración de Prácticas de Sello de Tiempo TSA13PO02: https://psc.idok.cl/wordpress/wp-content/uploads/2025/08/TSA13PO02_Declaracion_de_Practicas_de_Sello_de_Tiempo.pdf — 28-nov-2026 [T1 del prestador]
6. ECERT, Declaración de Prácticas de Sellado de Tiempo PC-TSA-0001 R6: https://www.ecertla.com//content/uploads/2025/10/PC-TSA-0001-DPST-TSA-R6.pdf — 28-nov-2026 [T1 del prestador]
7. Acepta, Política de certificación de sello de tiempo: https://legal.acepta.com/cl/sello_tiempo_politica_certificacion.pdf — 28-nov-2026 [T1 del prestador]
8. RFC 3161, Time-Stamp Protocol: https://www.rfc-editor.org/rfc/rfc3161.txt — 28-nov-2026 [T1]
9. OGUC (versión 2-oct-2026), arts. 1.2.7 y 1.4.1: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=8201 — 28-nov-2026 [T1]
10. LGUC, arts. 18 y 143: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=13560 — 28-nov-2026 [T1]
11. COT, arts. 415 y 419: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=25563 — 28-nov-2026 [T1]
12. Circular DDU 463 (2-nov-2021): https://www.minvu.gob.cl/wp-content/uploads/2019/06/DDU-463.pdf — 28-nov-2026 [T1]
13. Oficio DGOP «Instruye aplicación de estándar de información en Libros de Obras Digital (LOD)»: https://dgop.mop.gob.cl/uploads/sites/5/2024/08/DGOP012.pdf — 28-nov-2026 [T1]
14. Bases «Libro de Consultoría Digital» rev. 2 (30-jul-2021), Servicio Nacional del Patrimonio Cultural: https://www.patrimoniocultural.gob.cl/sites/www.patrimoniocultural.gob.cl/files/2021-09/2021-07-30_Libro_de_Consultor%C3%ADa_Digital__REV_2.pdf — 28-nov-2026 [T1]
15. Boletín 18.286-03, tramitación: https://tramitacion.senado.cl/wspublico/tramitacion.php?boletin=18286 — 28-nov-2026 [T1]
16. Oficio Cámara N.º 21.790 (24-nov-2026), texto aprobado: https://www.senado.cl/appsenado/index.php?mo=tramitacion&ac=getDocto&iddocto=37532&tipodoc=ofic — 28-nov-2026 [T1]
17. Sovos, «Proyecto de reforma a la Ley de Firma Electrónica en Chile» (18-ago-2026): https://sovos.com/es/blog/iva/proyecto-de-reforma-a-la-ley-de-firma-electronica-en-chile/ — 28-nov-2026 [T2, vendedor: Sovos es dueño de Acepta]

robots.txt revisados: entidadacreditadora.gob.cl, psc.idok.cl, minvu.gob.cl, dgop.mop.gob.cl, senado.cl (solo excluyen /wp-admin o /proyecto-365). No se usó el Diario Oficial ni Contraloría por script.

### Verificación adversarial
| Conclusión | Fuente que contradice o matiza | Resolución |
|---|---|---|
| Hay 6 prestadores con sellado vigente | La página «Entidades» muestra 5 | La TSL es la lista técnica oficial firmada; se informan las dos y se pide la resolución al prestador |
| Sello acreditado = fecha que hace fe | Art. 5 aplica a instrumentos con FEA; con firma simple rige la regla general | Para fe plena hace falta FEA de una persona + sello; sin FEA, el sello es prueba fuerte pero valorada por el juez |
| El Libro de Obras privado sigue en papel | Existen LOD digitales con FEA (MOP) | El LOD viene de bases de contrato de obra pública, no de la OGUC |
| Blockchain no da fecha legal | Neutralidad tecnológica del boletín 18.286-03 | El mismo boletín exige prestador acreditado para el «sellado»; además no es ley |

### Incertidumbres / no verificado
- Precio por sello y existencia de API pública documentada de cada prestador.
- Contenido de la Res. DGOP Ex. 511/2019 (no leída).
- Contenido de los DS 83/2005 y DS 24/2019 que modifican el reglamento (solo citas secundarias).
- Jurisprudencia chilena sobre sellos de tiempo o blockchain como prueba.

## Temas nuevos que abrió esta ficha (para el backlog)
- `boletin-18286-reforma-firma-electronica` — seguimiento del boletín 18.286-03 en el Senado: art. 5 nuevo, sellado vs marca de tiempo, art. 4 bis, vigencia a 6 meses y efecto en la evidencia de Alertín.
- `cotizacion-tsa-prestadores-acreditados` — cotizar sello de tiempo RFC 3161 por volumen (E-Cert, IDOK, Acepta, E-Sign, Certinet, Thomas Signe): precio, endpoint, SLA, conservación de certificados.
- `res-dgop-511-2019-lod-requisitos` — requisitos funcionales, firmas y perfiles del Libro de Obras Digital MOP (complementa `libro-obra-digital-mop-lod` y `libro-de-obras-digital`, ya en el backlog).
