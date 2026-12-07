# Coordinación BIM de especialidades MEP y detección de interferencias (clash detection): modelo federado, reglas y tolerancias, herramientas, BCF, reuniones, métricas reales y qué hace Alertín antes de hormigonar
Área: oficio · Fecha: 2026-11-28 · Confianza: media-alta en definiciones, herramientas, BCF y Estándar Planbim (leídos en fuente primaria); media en métricas (casos autorreportados o estimados, ninguno chileno con cifras leídas)

Autor: investigación asistida por IA para Alertín. Convención: **[V]** leído en la fuente, con fecha de consulta; **[I]** inferido, práctica de obra o fuente secundaria. Esta ficha cubre el **delta** respecto de fichas existentes y no repite: Estándar Planbim, SDI/PEB, EAIM y NDI (`planbim-estandar-bim`, `sdi-peb-como-responder`); esquema BCF 3.0 por campo (`control-calidad-protocolos` §BCF); camisas, shafts y base legal de la coordinación DS 66 art. 21 (`instalaciones-especialidades` §8); BIM en hospitales concesionados (`bases-tipo-concesiones-salud-bim`).

## En una frase
La coordinación MEP con BIM consiste en juntar los modelos de arquitectura, estructura y especialidades en un **modelo federado**, correr **pruebas de interferencia** con reglas y tolerancias por par de disciplinas (hard, de holgura y de 4D), depurar los falsos positivos, registrar lo que importa como **incidencias BCF** con responsable y fecha, y cerrarlas en **reuniones de coordinación** antes de que la obra hormigone o monte. Que un modelo esté «libre de clashes» no garantiza que el diseño no tenga errores (Tommelein y Gholami 2012).

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El Estándar chileno lo define como uso BIM 6 «Coordinación 3D»:** «proceso de planificación entre las distintas disciplinas previo al diseño para evitar posibles interferencias», que «incluye además la detección de interferencias» con uno o más modelos BIM. Aplica en diseño y construcción y pide capacidades J-29 (coordinar modelos para evitar o detectar «incidencias, colisiones o conflictos») y J-30 (informes de interferencias y posibles soluciones) [V, Estándar BIM para Proyectos Públicos v1.1, Anexo I p. 84 y Anexo II, leído 28-nov-2026]. El modelo de **Coordinación** es el federado de, al menos, ARQ + EST + MEP (§5.3) [V, ver `planbim-estandar-bim`].
2. **Tres tipos de clash:** *hard* (un elemento atraviesa a otro), *soft* o de holgura (están más cerca que una distancia mínima: aislación, mantención, montaje) y *time* o 4D (chocan en el tiempo: andamio, grúa, secuencia) [V, Tommelein y Gholami 2012, IGLC-20]. Ojo: en Navisworks «soft clash» significa otra cosa (objetos animados) y la holgura se llama **Clearance** [V, Autodesk].
3. **La tolerancia decide cuánto ruido sale.** Sin tolerancia, cada tubo que toca un muro es un clash. Las herramientas filtran por profundidad de penetración (IfcClash), por volumen de intersección (Solibri) o por tamaño de la caja del clash (BIMcollab) [V/I, ver §2]. La literatura reporta que **la mayoría** de los clashes que arroja el software son irrelevantes; un artículo cifra los falsos positivos en **~50 %** [V, Lin y Huang 2019; Chahrour et al., leídos 28-nov-2026].
4. **Una incidencia = un tópico BCF:** con foto (snapshot), punto de vista, los GUID IFC de los elementos, estado, prioridad, responsable y fecha. BCF va **aparte** del modelo: no lo modifica. El Estándar chileno lo propone para «comentarios, incidencias y revisiones» y el MINVU lo usa para observaciones [V, Estándar §5.8.1, p. 67-68].
5. **Métricas reales: pocas, y casi todas autorreportadas.** El caso más citado (hospital de USD 96,9 M en California, 2008) reporta 20-30 % de ahorro de mano de obra MEP, «cero conflictos» en terreno y ~USD 9 M de ahorro, pero lo firman la constructora y su universidad socia [V resumen ITcon]. En Chile, el 53 % de los usuarios BIM declara beneficio alto en «reducción de conflictos durante construcción» (encuesta, percepción) [V, Encuesta Nacional BIM 2025]. **No hay una cifra chilena publicada y verificada de clashes resueltos antes de obra** (ver §5).
6. **Para la obra, el momento crítico es el hormigonado:** una pasada que no quedó con camisa en la losa se resuelve después picando hormigón, con autorización del calculista y registro en el Libro de Obras (`instalaciones-especialidades` §8). La coordinación sirve si su resultado llega **al plano de pasadas y a la lista de verificación previa al hormigonado** (`control-calidad-protocolos`).

## Detalle técnico

### 1. Flujo con modelos federados (ciclo típico)
| Paso | Qué se hace | Quién | Fuente |
|---|---|---|---|
| 0. Reglas del juego | En el PEB: CDE, consolidación federada o integrada, coordenadas y nomenclatura comunes, procedimiento de reuniones, formato de incidencias (BCF) | Gestor/Coordinador BIM | [V, Estándar §5.8 y form. 08-10 del PEB, p. 132-145] |
| 1. Publicación | Cada especialidad sube su IFC (o nativo) al CDE en estado «compartido» con fecha de corte | Modeladores de cada disciplina | [V, ISO 19650 citado en Estándar §5.8.1.1: trabajo en progreso, compartido, publicado, archivado] |
| 2. Federación | Se cargan juntos ARQ + EST + MEP (sanitario, clima, eléctrico, gas, incendio, corrientes débiles) con un origen común | Coordinador BIM | [V, Estándar §5.3] |
| 3. Pruebas | Matriz de pruebas por par de disciplinas, con tipo y tolerancia (ver §2) | Coordinador BIM | [I, práctica; ejemplos de parámetros en §2] |
| 4. Depuración | Agrupar clashes repetidos (un ducto que cruza 20 vigas = 1 problema), descartar falsos positivos, priorizar | Coordinador BIM | [V, Navisworks permite agrupar en carpetas; IfcClash agrupa por cercanía con OPTICS] |
| 5. Incidencias | Cada problema real pasa a un tópico BCF con responsable, prioridad y fecha | Coordinador BIM | [V, BCF-XML 3.0] |
| 6. Reunión | Se revisan los tópicos abiertos con las especialidades, se acuerda quién se mueve | Todas las especialidades + constructora | [V, Estándar §5.8.3 y form. 10] |
| 7. Corrección y nueva corrida | Los diseñadores corrigen; la siguiente corrida marca qué desapareció | Especialistas | [V, en Navisworks un clash ausente en la nueva corrida pasa a «Resolved» automáticamente] |
| 8. Salida a obra | Planos de pasadas y de shafts, planos coordinados por piso, modelo publicado | Oficina técnica | [I] |

Variantes de estrategia: coordinar en **paralelo** (todas las especialidades a la vez) o en **cascada secuencial** (primero la que tiene menos flexibilidad, típicamente gravedad y ductos grandes). Lee y Kim compararon ambas en un edificio farmacéutico (Automation in Construction 2014, DOI 10.1016/j.autcon.2014.03.004) [I: título y revista verificados en OpenAlex; resultados no leídos].

**Jerarquía usual para decidir quién se mueve** [I, práctica de coordinación MEP, sin fuente normativa chilena]: estructura no se mueve sin el calculista → redes por gravedad (alcantarillado, aguas lluvia) → ductos de clima de gran sección → cañerías a presión (agua, incendio, gas, clima) → bandejas y canalizaciones eléctricas → corrientes débiles. Lo más flexible cede.

### 2. Reglas de clash: tipos y tolerancias, por herramienta
| Herramienta | Tipos de prueba | Cómo filtra el ruido | Fuente |
|---|---|---|---|
| **Navisworks Manage (Clash Detective)**, Autodesk, propietario | **Hard** (intersección real) · **Hard (Conservative)** (igual que Hard con un método de intersección «conservador», que encuentra más casos, también más falsos positivos) · **Clearance** (geometría a menos de una distancia) · **Duplicates** (geometría duplicada). «Soft clash» = choques entre componentes en movimiento, solo con Object Animation | Campo de tolerancia por prueba; estados New, Active, Reviewed, Approved, Resolved; agrupación en carpetas | [V, help.autodesk.com, Navisworks 2019 «clash test types» y 2022 «Results Tab», leídos 28-nov-2026] |
| **Solibri** (Nemetschek), propietario | Reglas por plantilla (intersección entre componentes, distancia, área libre frente a componentes, matriz de clash SOL/245) | Ejemplo de la API oficial: tolerancia por **volumen de intersección**, por defecto **0,01 m³**; la regla general de intersección usa tolerancias horizontal, vertical y de volumen | [V, solibri.github.io Developer Platform 25.3.0, ejemplo de clash detection, leído 28-nov-2026]; [I, help.solibri.com vía buscador; la página devuelve 403 al lector] |
| **BIMcollab Zoom** (KUBUS), propietario | Reglas de clash y de distancia | Tolerancia sobre el lado más corto o más largo de la **caja del clash** (alineada a ejes X, Y, Z) o su volumen; los clashes se convierten en «Smart Issues» que revisan solos si el clash sigue; sin conexión a BIMcollab Nexus salen como BCF sin seguimiento | [I, helpcenter.bimcollab.com vía buscador 28-nov-2026; el artículo devolvió 404 al lector] |
| **IfcClash** (IfcOpenShell, LGPL-3.0, abierto, usa IFC directo) | **intersection** (protrusión o perforación), **collision** (las superficies se tocan o cruzan; opción `allow_touching`), **clearance** (a menos de una distancia) | `tolerance` en metros: la documentación pone **0,002 m** («protrusiones menores a 2 mm se ignoran») y recomienda tolerancia no nula para distinguir un enchufe apoyado en un muro de un tubo que atraviesa una viga; `clearance` de ejemplo **0,1 m**; `check_all` para medir la peor penetración; agrupación «smart» por cercanía; exporta a **BCF-XML** (v2 en el código actual) o JSON | [V, GitHub IfcOpenShell `src/ifcclash/ifcclash/ifcclash.py` y `docs/ifcopenshell-python/geometry_tree.rst`, rama v0.9.0, leídos 28-nov-2026] |

**Detalle de IfcClash que sirve para priorizar** [V, geometry_tree.rst]: en intersección distingue **protrusión** (X entra en Y: distancia = punto más profundo a la superficie de Y) y **perforación** (una arista de X entra y sale de Y: distancia = tramo dentro de Y). Si los sólidos no son cerrados (*manifold*), no puede medir penetración y degrada a «colisión» con distancia cero, ignorando la tolerancia. Moraleja para Alertín: modelos MEP con geometría abierta generan clashes sin profundidad útil para priorizar.

**Valores de tolerancia de referencia** [I: no hay norma chilena ni internacional que los fije; se acuerdan en el PEB]:
- Hard estructura vs MEP: 0 a pocos mm (cualquier penetración en viga o losa importa porque requiere pasada o refuerzo).
- Hard MEP vs MEP: unos 10 a 25 mm para descartar contactos de modelación.
- Holgura (clearance): según aislación, soportación y espacio de mantención; Tommelein y Gholami dan como ejemplo «mantener 5 cm (2") de holgura entre X e Y» [V, p. 6-7]. El espacio para abrir un registro o cambiar un filtro se modela como volumen reservado (*block-out*).
- Arquitectura vs cielos y tabiques: muchas «colisiones» son intencionales (ductos dentro de un entretecho). Se excluyen por regla, no a mano.

### 3. Incidencias en BCF (lo que agrega esta ficha)
- Versiones vigentes: **BCF-XML 3.0** y **BCF-API 3.0**, ambas publicadas el 18-jun-2021; existe 2.1 (ene-2017) [V, GitHub buildingSMART, releases, 28-nov-2026]. El MINVU pide «BCF» sin versión [V, `planbim-estandar-bim`]. IfcClash exporta con la librería de BCF v2 [V, código]. Conviene que el CDE lea las dos.
- **Tipos y estados no están fijados por el estándar:** `TopicType`, `TopicStatus`, `Priority`, `Labels`, `Stage` y `AssignedTo` son listas que cada proyecto define en `extensions.xml` [V, BCF-XML 3.0 Documentation README]. Consecuencia: «Abierto/En revisión/Resuelto/Cerrado» o «Clash/RDI/Observación» se acuerdan en el PEB. Si no se acuerdan, Alertín no puede saber qué significa «cerrado».
- **Ubicación del tópico:** el encabezado puede referir el `IfcBuildingStorey` (piso) por GUID y el punto de vista lista los componentes seleccionados por IfcGuid [V, README]. Con esto Alertín puede preguntar «¿qué BCF abiertos hay en el piso 7?».
- `ServerAssignedId`: número legible («#123») que asigna el servidor y que el cliente no puede cambiar [V, README]. Es el número que se dice por radio.
- Límite práctico: si un tópico selecciona más de 1.000 componentes, el cliente debe advertir y pedir que se reduzcan [V, README]. Un BCF por «todo el piso» es una mala incidencia.

### 4. Reuniones de coordinación
- El Estándar exige una **reunión de inducción** al inicio (recursos por uso, PEB Definitivo) y reuniones con **objetivo, participantes, frecuencia y modalidad** definidos [V, §5.8.3, p. 68]. El formulario 10 del PEB trae de ejemplo «Coordinación del Diseño: ARQ, CAL, ELE, CLI, cada 15 días, 8 reuniones, presencial y videoconferencia, respaldo minuta y video», y «cualquier otra reunión BIM con múltiples partes» cada 30 días [V, p. 145].
- En construcción, la práctica es más frecuente (semanal) y por sector o piso, adelantándose al frente de obra gruesa [I]. Formato útil: lista de BCF abiertos filtrada por los pisos que se hormigonan en las próximas 2-3 semanas, igual que el lookahead del Last Planner (`last-planner-lean-chile`) [I].
- Acta: cada acuerdo cambia el estado del tópico BCF y fija responsable y fecha; lo que no queda en BCF no existe para la siguiente corrida [I].

### 5. Métricas de clashes resueltos antes de obra (lo que existe y cuánto vale)
| Fuente | Qué mide | Cifra | Calidad de la evidencia |
|---|---|---|---|
| Khanzode, Fischer y Reed 2008, ITcon vol. 13, p. 324-342 (Camino Medical Group, Mountain View, EE.UU., USD 96,9 M, ~250.000 ft²) | Beneficios de coordinar MEP con VDC | Ahorro de mano de obra **20-30 %** en todos los subcontratos MEP; **100 %** prefabricación en sanitario; **< 0,2 %** de retrabajo en clima; **cero** conflictos en terreno; ~**6 meses** y ~**USD 9 M** de ahorro en el proyecto; 1 accidente registrado en el montaje MEP | [V, resumen en itcon.org/2008/22, 28-nov-2026]. Autorreportado: autores de DPR (la constructora) y Stanford CIFE. T2 con conflicto de interés declarado por afiliación |
| Chahrour et al., Construction Management and Economics (DOI 10.1080/01446193.2020.1802768) | Esquema para valorizar clashes en un proyecto de infraestructura en Qatar | **74** clashes de interfaz entre dos proyectos categorizados (3 mayores, 25 medios, 46 menores); ahorro **estimado** USD **15,2 M** sobre USD **75 M** (~**20 %** del alcance) | [V, PDF del repositorio de Teesside, 28-nov-2026]. Es un «¿qué habría costado si no se detectaba?» estimado en taller con expertos, no un costo medido |
| Chahrour et al. (misma fuente) | Falsos positivos | «número de falsos positivos, que llega a **50 %**» | [V, texto; la cifra se presenta sin cita visible en el pasaje] |
| Lin y Huang 2019, Applied Sciences 9(24):5324 | Filtrar clashes irrelevantes con reglas + aprendizaje supervisado | La literatura indica que **la mayoría** de los clashes detectados son irrelevantes; su método alcanza desempeño predictivo de **0,96** (mejora de 6-17 % sobre clasificadores solos) | [V, resumen vía OpenAlex, 28-nov-2026] |
| Akponeware y Adamu 2017, Buildings 7(3):75 | Causas raíz de clashes, encuesta a coordinadores BIM | Principal causa de clashes MEP: **trabajo aislado**; los CDE en la nube actuales crean «silos digitales»; proponen un WIP abierto para «evitar» en vez de «detectar» | [V, resumen vía OpenAlex; PDF de MDPI devolvió 403] |
| Tommelein y Gholami 2012, IGLC-20 | Causas raíz y definiciones | Hard, soft (clearance), time clash; causas: incertidumbre de diseño (componente provisorio), reglas de diseño ausentes, complejidad, plazos, error de diseño; «no porque un BIM esté libre de clashes el diseño está libre de errores» | [V, PDF IGLC, 28-nov-2026] |
| Encuesta Nacional BIM 2025 (Loyola, U. de Chile; 1.251 respuestas válidas, no probabilística) | Uso y beneficio percibido en Chile | Coordinación 3D: **47 %** la usa «siempre» y **17 %** «frecuentemente»; **53 %** declara beneficio alto en «reducción de conflictos durante construcción» (56 % en 2022) | [V, Informe de resultados p. 5, 10 y metodología, leído 28-nov-2026]. Percepción, no medición |
| Saldías 2010, memoria U. de Chile (prof. guía W. Wragg) | ROI de coordinación digital BIM, análisis *ex post* de pérdidas en 3 proyectos chilenos construidos sin BIM | En 2 de 3 proyectos la rentabilidad fue «bastante atractiva» para el mandante, con ahorros conservadores | [V, resumen en repositorio.uchile.cl/handle/2250/103904]. Cifras no leídas: el PDF está detrás de una verificación anti-bot y no se forzó |

**Lectura para Alertín** [I]: no hay una tasa universal de «clashes por m²» ni de «% resuelto antes de obra». Lo defendible es medir **en la propia obra**: clashes relevantes abiertos por piso, días promedio para cerrar un BCF, BCF abiertos al momento de hormigonar y picados posteriores registrados en el Libro de Obras. Ninguna de las cifras de esta tabla está en la lista de cifras verificadas del equipo: no salen a clientes.

### 6. Estándar chileno y BEP/PEB
- El BEP de ISO 19650 equivale en Chile al **PEB** (de Oferta y Definitivo); qué debe decir sobre CDE, consolidación y reuniones está en `sdi-peb-como-responder` [V].
- Lo que el PEB debería fijar para coordinar MEP y que el Estándar **no** fija [I]: matriz de pruebas por par de disciplinas con tolerancias, lista de `extensions.xml` del BCF (tipos, estados, prioridades), frecuencia de corridas, regla de quién se mueve, y la regla de que **ningún piso se hormigona con BCF abiertos de prioridad alta** sin firma del jefe de obra.
- El Estándar está en actualización desde la convocatoria de la CDT del 16-sep-2026 para alinearlo con ISO 19650 [V, `planbim-estandar-bim`]. Nota de método: el robots.txt de cdt.cl prohíbe ClaudeBot (verificado 28-nov-2026), así que esta ficha no usó cdt.cl.

## Cómo lo usa Alertín en obra

**Alerta «vas a hormigonar con pasadas no coordinadas»** [I, diseño propuesto]:
- Entradas: (a) fecha de hormigonado de la losa del piso N, sacada del programa o del plan semanal; (b) tópicos BCF del proyecto con estado no cerrado según `extensions.xml`, filtrados por `IfcBuildingStorey` = piso N o por componentes `IfcSlab`/`IfcBeam` de ese piso, o por `Labels` = «pasada»; (c) estado del protocolo de pasadas o de la lista de verificación previa al hormigonado (ver `control-calidad-protocolos`).
- Regla: si faltan ≤ 48 h para hormigonar y hay tópicos abiertos de prioridad alta en ese piso, o el protocolo de pasadas no está firmado, avisa por el canal de obra (radio o app; ver `radio-obra-puente-voz`): «Losa piso 7 se hormigona mañana 08:00. Hay 3 BCF abiertos en el piso 7: #212 ducto de clima contra viga V7-14, #215 pasada de alcantarillado sin camisa en eje C, #219 bandeja contra losa. El protocolo de pasadas no tiene firma del calculista. ¿Quién confirma?».
- **Leer el BCF abierto:** número (`ServerAssignedId`), título, responsable, fecha límite, comentarios, foto del punto de vista y los elementos involucrados. Puede responder «¿qué falta para cerrar el #215?» o «¿quién tiene los BCF vencidos del piso 9?».
- Puede correr IfcClash sobre los IFC publicados para hacer un **chequeo previo** acotado al piso que se hormigona: estructura contra MEP, con tolerancia de unos pocos mm. Su resultado es un **candidato** a incidencia y va al coordinador BIM, no a la obra como verdad [I].
- Métricas de obra que puede llevar: BCF abiertos por piso, antigüedad, BCF abiertos al hormigonar, y pasadas picadas después (si se registran).

**Lo que Alertín no hace:**
- No decide cómo se resuelve un clash ni quién se mueve: eso es de los especialistas y del coordinador BIM. Tampoco autoriza un pique en elemento estructural: eso es del calculista, con registro en el Libro de Obras.
- No detiene ni autoriza un hormigonado: avisa. Decide el jefe de obra con la ITO.
- No modifica modelos ni cierra tópicos BCF por su cuenta, y no certifica que un modelo esté «libre de interferencias».
- No ve la realidad de la losa: el BCF y el modelo dicen lo diseñado. Lo instalado se confirma con foto o protocolo en terreno.
- No inventa significados de estado: si el proyecto no definió `extensions.xml`, lo dice.
- El soporte de BCF 3.0 e IDS de la plataforma BIM de cada obra no lo verificó esta ficha: los estados mergeado, desplegado y funcionando los confirma el dueño del producto [I].

## Errores comunes y trampas
1. **Contar clashes en vez de problemas.** «Bajamos de 4.000 a 300» puede ser solo un cambio de tolerancia o de agrupación. Se mide en problemas agrupados y relevantes.
2. **Confundir «soft clash».** En Navisworks es animación; en la literatura y en obra es holgura. Hay que decir «Clearance» al hablar de la herramienta.
3. **Tolerancia cero o tolerancia gigante.** Con cero, el reporte se llena de contactos; con mucha tolerancia, se esconde la pasada de 50 mm en una viga.
4. **«Resolved» automático de Navisworks:** marca «resuelto» lo que ya no aparece. Eso también pasa si alguien ocultó o borró el elemento, o si cambió la prueba [V def.; I sobre la causa].
5. **Modelos MEP sin sólidos cerrados**: IfcClash no puede medir penetración y todo sale con distancia cero [V].
6. **Clash-free ≠ diseño correcto** (equipo mal dimensionado sin nada alrededor, objeto dentro de otro) [V, Tommelein y Gholami].
7. **BCF sin `extensions.xml` acordado:** cada software usa sus estados y los tópicos se pierden entre plataformas.
8. **Coordinar tarde:** si la reunión revisa el piso que ya se hormigonó, la coordinación se convierte en un registro de picados.
9. **Citar el «USD 9 M» o el «20 % del contrato» como promesa comercial.** Son casos extranjeros, autorreportados o estimados, y no son cifras propias verificadas.
10. **Leer cdt.cl con un agente:** su robots.txt prohíbe ClaudeBot (28-nov-2026).

## Fuentes (URL, fecha de consulta)
1. Planbim/Corfo, Estándar BIM para Proyectos Públicos v1.1 (jun-2021), §5.3, §5.8.1, §5.8.3, Anexo I ficha 6 (p. 84), Anexo II J-29/J-30, formulario 10 (p. 145): https://construye2025.cl/wp-content/uploads/2022/07/Estandar-BIM.pdf (texto local leído 28-nov-2026).
2. Autodesk, Navisworks 2019, tipos de prueba de clash: https://help.autodesk.com/cloudhelp/2019/ENU/Navisworks/files/GUID-B13377D4-8AFA-4E95-8435-C6DC4DF26AF4.htm (28-nov-2026).
3. Autodesk, Navisworks 2022, pestaña Results (estados y grupos): https://help.autodesk.com/cloudhelp/2022/ENU/Navisworks/files/GUID-FCC9E5E1-2717-48D2-8DBE-2055CF2DC61E.htm (28-nov-2026).
4. Solibri Developer Platform 25.3.0, ejemplo de clash detection: https://solibri.github.io/Developer-Platform/25.3.0/clashDetectionExample.html (28-nov-2026). Ayuda de reglas (403 al lector): https://help.solibri.com/hc/en-us/articles/23765423193111-245-Clash-Detection-Matrix.
5. BIMcollab, tolerancias de clash en Zoom (vía buscador; 404 al lector): https://helpcenter.bimcollab.com/portal/en/kb/articles/setting-tolerances-for-clash-detection ; página de producto: https://www.bimcollab.com/en/clash-detection-in-bim/ (28-nov-2026).
6. IfcOpenShell (LGPL-3.0), IfcClash y documentación del árbol geométrico: https://github.com/IfcOpenShell/IfcOpenShell/tree/v0.9.0/src/ifcclash y https://github.com/IfcOpenShell/IfcOpenShell/blob/v0.9.0/docs/ifcopenshell-python/geometry_tree.rst (vía gh api, 28-nov-2026).
7. buildingSMART, BCF-XML 3.0 Documentation README: https://github.com/buildingSMART/BCF-XML/tree/release_3_0/Documentation ; releases BCF-XML y BCF-API (vía gh api, 28-nov-2026).
8. Tommelein, I.D. y Gholami, S. (2012), «Root Causes of Clashes in Building Information Models», IGLC-20, San Diego: https://iglcstorage.blob.core.windows.net/papers/attachment-a184d742-e7ce-4e5c-a8fe-e7cefc440bbe.pdf (28-nov-2026).
9. Khanzode, A., Fischer, M. y Reed, D. (2008), ITcon 13, 324-342: https://www.itcon.org/2008/22 (resumen, 28-nov-2026).
10. Chahrour, R. et al., «Cost-benefit analysis of BIM-enabled design clash detection and resolution», Construction Management and Economics, DOI 10.1080/01446193.2020.1802768: https://research.tees.ac.uk/ws/files/24800290/Cost_benefit_analysis_of_BIM_enabled_design_clash_detection_and_resolution.pdf (28-nov-2026).
11. Lin, W.Y. y Huang, Y.-H. (2019), Applied Sciences 9(24):5324, DOI 10.3390/app9245324 (resumen vía api.openalex.org, 28-nov-2026).
12. Akponeware, A. y Adamu, Z.A. (2017), Buildings 7(3):75, DOI 10.3390/buildings7030075 (resumen vía api.openalex.org, 28-nov-2026).
13. Lee, G. y Kim, J. (2014), Automation in Construction, DOI 10.1016/j.autcon.2014.03.004 (solo metadatos vía OpenAlex, 28-nov-2026).
14. Loyola, M., Encuesta Nacional BIM 2025, Informe de resultados (dic-2025): https://fau.uchile.cl/dam/jcr:a81836e4-ba1a-4d39-8a14-4f6287aa5cb4/Encuesta%20Nacional%20BIM%202025%20-%20Informe%20de%20resultados.pdf (texto local leído 28-nov-2026).
15. Saldías Silva, R. (2010), memoria U. de Chile: https://repositorio.uchile.cl/handle/2250/103904 (resumen y metadatos, 28-nov-2026).
16. robots.txt de www.cdt.cl (ClaudeBot: Disallow /), verificado con GET el 28-nov-2026.

**No verificado:** artículos de ayuda de Solibri y BIMcollab (403/404 al lector, datos vía buscador); cifras de la memoria de Saldías; resultados de Lee y Kim 2014; versión de BCF que exige el MINVU; ningún caso chileno con conteo de clashes antes y después.

## Temas nuevos que abrió esta ficha (para el backlog)
- `bcf-extensions-estados-obra` — plantilla de `extensions.xml` (tipos, estados, prioridades, labels «pasada», «shaft») para obras chilenas y su mapeo entre Navisworks, BIMcollab, ACC y la plataforma BIM de la obra.
- `indicadores-coordinacion-bim-obra` — cómo medir en la propia obra BCF abiertos por piso, tiempo de cierre y picados posteriores, con línea base para casos piloto.
- `ifcclash-chequeo-previo-hormigonado` — receta técnica de IfcClash por piso (estructura vs MEP, tolerancias, agrupación, exportación BCF) como servicio de Alertín.
