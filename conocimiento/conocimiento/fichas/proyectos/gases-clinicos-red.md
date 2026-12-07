# Redes de gases clínicos en hospitales chilenos: norma, materiales, pruebas y entrega
Área: proyectos · Fecha: 2026-11-27 · Confianza: media (MINSAL «Orientaciones Técnicas para Diseño de Anteproyectos de Hospitales Complejos» oct-2017 §6.6.5, DS 3/2010, DS 161/1982, DS 43/2015 y la NTB de atención cerrada (DS 58/2008, copia Armada) leídos en la fuente; NCh 2196, NCh 3211, ISO 7396-1 y NFPA 99 **no se leyeron** (pago): solo metadatos; los valores numéricos de pruebas vienen de la especificación federal VA 22 63 00 (EE.UU., T2) y son de referencia, no exigencia chilena)

Complementa sin repetir: `fichas/proyectos/hospitales-concesiones.md` (recintos técnicos del hospital, lista de gases, alerta general) y `fichas/oficio/instalaciones-especialidades.md` (gas combustible SEC, que es otro mundo).

## En una frase
La red de gases clínicos (oxígeno, aire medicinal, vacío, óxido nitroso, CO₂, nitrógeno y evacuación de gases anestésicos) se diseña en Chile con la **NCh 2196** como norma de red, la **NCh 3211** para la soldadura fuerte del cobre, y **NFPA 99 / ISO 7396-1** como referencia técnica que piden las bases; se monta en cobre limpio para oxígeno soldado con purga de nitrógeno, y no se entrega (ni se cierran cielos) sin un protocolo de pruebas firmado por un tercero independiente: estanqueidad, contaminación cruzada, limpieza, pureza e identidad del gas en cada toma.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **No hay un decreto chileno de diseño de redes de gases clínicos**, pero sí normas NCh específicas. MINSAL (2017) cita como referencias normativas de la especialidad: **NCh 2196/2014** «Gases comprimidos – Redes centralizadas y equipos para distribución de gases no inflamables de uso médico – Requisitos generales para su construcción y funcionamiento», **NCh 3211-2010** «Soldadura – Recomendaciones para soldadura fuerte de tuberías y accesorios de cobre para sistemas o redes de distribución de gases de uso médico», **NFPA 99** y **NFPA 99C**, NCh 1025 (marcado de cilindros), NCh 2168/2169/2179/2180/2188/2197 (calidad de O₂, N₂, CO₂, N₂O, He y aire) [V, MINSAL Orientaciones 2017 §6.6.5 pp. 363-364, leído 27-nov]. Esto **corrige** lo dicho en `hospitales-concesiones.md` («no se encontró norma de red; las NCh son de calidad del gas»): la NCh 2196 sí es de red.
2. **El gas es un medicamento.** El DS 3/2010 (Reglamento del Sistema Nacional de Control de Productos Farmacéuticos) clasifica los **gases medicinales** como especialidad farmacéutica (art. 10 f) y los define en el art. 16 como «uno o más componentes gaseosos de concentración conocida, grado de impureza acotado y elaborado de acuerdo a especificaciones registradas», regidos «por la reglamentación específica que los regule» [V, LeyChile idNorma 1026879, versión 21-ago-2020, leído 27-nov]. El que controla el producto es el **ISP**; la red del hospital es la vía por donde ese medicamento llega al paciente.
3. **La autorización sanitaria pide los planos.** La Norma Técnica Básica de autorización sanitaria para atención cerrada (anexo 1 del DS 58/2008 MINSAL, publicado 18-may-2009) exige que el establecimiento tenga «copia de planos y especificaciones técnicas de las instalaciones construidas de electricidad, sanitarias, de combustibles y de **gases clínicos**» [V, decreto en LeyChile idNorma 1002316; texto del anexo leído en copia de la Armada de Chile «basado en Normativa Ministerio Salud año 2009», leído 27-nov]. El **as-built de gases** no es un trámite de cierre: lo revisa la SEREMI de Salud.
4. **Mínimos de tomas por recinto (NTB 2009).** Quirófano: **1 toma de aire medicinal, 2 de oxígeno, 1 de óxido nitroso y 3 de vacío** por aspiración [V, NTB atención cerrada, ámbito infraestructura «Quirófano»]. Módulo de UCI neonatal: 2 tomas de O₂, 1 de aspiración, 1 de aire comprimido [V, mismo]. En otros recintos (box de urgencia, recuperación, sala de procedimientos) la NTB acepta **red centralizada o balones/motor portátil con anclaje** [V, mismo]. Las bases de un hospital nuevo suelen exigir bastante más que el mínimo [I].
5. **Base legal de los equipos.** El Reglamento de Hospitales y Clínicas (DS 161/1982) exige que todo establecimiento asegure «aplicación de oxígeno y aspiración» (art. 16 c), y oxígeno y aspiración en recuperación (art. 32) y salas de parto (art. 36) [V, LeyChile idNorma 10272, versión 14-feb-2020, leído 27-nov].
6. **Centrales: criterios MINSAL** [V, Orientaciones 2017 §6.6.5 pp. 362-363]:
   - Central de gases con recintos **separados** para: generadores de aire (medicinal, dental, industrial), sistema de vacío y extracción de gases anestésicos, cilindros en uso y reserva, y bodega de cilindros llenos y vacíos.
   - **Estanque criogénico** de oxígeno líquido siempre **fuera del edificio principal**, lejos de fuentes de ignición, con acceso para el camión; losa de hormigón armado **nunca terminada en asfalto** (hidrocarburo frente a un derrame de O₂ líquido).
   - **Respaldo de oxígeno en cilindros para al menos 24 h** de consumo (conectados + llenos almacenados), con protección sísmica de cilindros.
   - **Vacío dúplex**: cada equipo capaz del 100 % del consumo proyectado, con crecimiento recomendado del 20 %; recinto independiente de los compresores de aire (puede compartir con evacuación de gases anestésicos).
   - N₂O, CO₂ y N₂ en **bancos de cilindros con igual cantidad en uso y en reserva**, unidos por barra de alta presión (manifold).
   - Compresores y bombas con amortiguación de vibración y aislación acústica, sin perder la ventilación limpia.
   - Autonomía recomendada para gases de uso medicinal: **15 días** [V, Orientaciones 2017, sección de redundancia y autonomías de redes, que también exige cumplir la NCh 2196].
7. **Redes: criterios MINSAL** [V, mismo]: las matrices salen de las centrales (fuera del edificio), recorren el subterráneo formando **anillos** de compensación, suben por **shafts** con derivaciones independientes, y llevan **válvulas de corte** en cada subida de shaft y en cada piso o sector para aislar por mantención o ampliación.

## Detalle técnico (cifras, artículos, procedimientos)

### Gases y redes típicas
| Red | Presión | Uso | Fuente |
|---|---|---|---|
| Oxígeno (O₂) | positiva | soporte vital, el más crítico; respaldo 24 h | [V] MINSAL 2017 |
| Aire medicinal | positiva | ventiladores, nebulización; mismo recinto que aire dental e industrial | [V] MINSAL 2017 |
| Aire industrial | positiva | esterilización, autoclaves, secado; MINSAL pide **calidad igual al aire medicinal** | [V] MINSAL 2017 |
| Vacío (aspiración) | negativa | aspiración de secreciones, drenajes, quirófano | [V] MINSAL 2017, DS 161 |
| Evacuación de gases anestésicos (EGA/AGSS) | negativa | pabellones; dimensionamiento propio | [V] MINSAL 2017; norma ISO 7396-2 [I] |
| N₂O, CO₂, N₂ | positiva (N₂ a mayor presión para herramientas) | anestesia, laparoscopía, herramientas quirúrgicas | [V] MINSAL 2017; presión N₂ ~1.380-1.520 kPa [V, VA 22 63 00 alarmas 190/220 psig] |

Rangos de operación de referencia (EE.UU., no norma chilena): alarmas de presión de O₂, N₂O y aire medicinal en **< 275 kPa (40 psig) y > 413 kPa (60 psig)**; alarma de **bajo vacío bajo 40 kPa (12 inHg)** [V, VA 22 63 00 (05-01-23) §2 alarmas, leído 27-nov]. La memoria USM 2019 habla de vacío «en torno a 75 kPa» citando a MINSAL 2009 sin decir si es manométrica o absoluta: **no usar sin aclarar** [V que lo dice; I su sentido].

### Materiales y montaje
- **Cañería**: cobre sin costura **ASTM B819** (tubo para gases medicinales, limpio para oxígeno de fábrica y taponado). La VA exige **tipo K** con fittings ASME B16.22 o B16.50 y rotulado «OXY», «MED», «OXY/MED», «ACR/OXY» o «ACR/MED» [V, VA 22 63 00 §2.1 A]. La memoria USM 2019 indica **tipo K para presión positiva y tipo L para vacío y evacuación de gases anestésicos** [V que lo dice, T3]. Qué tipo exige la NCh 2196 o el proyecto: [I], manda la EETT.
- **Soldadura fuerte (brazing), nunca blanda**: aleación cobre-fósforo **BCuP** (AWS A5.8) con punto de fusión > 538 °C; **fundente prohibido en uniones cobre-cobre** [V, VA §2.1 B]. En Chile la referencia es la **NCh 3211-2010** [V que existe, MINSAL 2017; contenido I]. La USM menciona plata al 15 % sin fundente y libre de cadmio [V que lo dice, T3].
- **Purga con nitrógeno durante la soldadura**: la unión se purga continuamente con **nitrógeno libre de aceite** hasta que esté fría al tacto, para que no se forme óxido de cobre (cascarilla) dentro del tubo [V, VA §3.1 G]. Sin purga, la cascarilla viaja hasta el flujómetro del paciente [I mecanismo].
- **Limpieza**: tubo cortado con **cortatubo, nunca sierra ni esmeril**; escariar sin dejar viruta; extremos **siempre taponados**; si un tramo se contaminó con aceite o grasa, «ya no sirve para servicio de oxígeno» [V, VA §3.1 C-D]. No se dobla el tubo: se usan fittings [V, VA §3.1 H; USM].
- **Rotulado durante el montaje**, no al final [V, VA §3.1 L]. Código de colores: la USM lo toma de NCh 1025 (tablas en imagen, no extraídas) [I colores; verificar EETT y NCh 1025].
- **Uniones roscadas** solo donde son indispensables, con cinta de teflón u otro sellante apto para oxígeno [V, VA §2.1 C; USM].
- **Válvulas de zona**: la VA pide una caja de válvulas de zona fuera de cada quirófano y al menos una cada 18 tomas, con manómetro aguas abajo [V, VA §3.1 P-Q]. MINSAL pide corte por shaft y por piso o sector [V].
- **Pasadas cortafuego** con sello intumescente donde la cañería cruza muros o losas cortafuego [V, VA §3.1 O; en Chile, OGUC 4.3, I detalle].
- **Prohibido el «hot tap»** (picar una red de oxígeno en servicio) y conectar a una red activa sin volver a probar y verificar [V, VA §1 H]. Relevante en ampliaciones de hospitales en operación.

### Secuencia de pruebas (referencia NFPA 99 vía VA 22 63 00; la NCh 2196 e ISO 7396-1 tienen las suyas, no leídas)
| # | Prueba | Quién | Criterio de referencia | Fuente |
|---|---|---|---|---|
| 1 | Soplado inicial (blowdown) con gas inerte | instalador | arrastra partículas antes de instalar tomas | [V] VA §3.2 A; detalle NFPA 99 [I] |
| 2 | Prueba de presión / estanqueidad alta y baja, documentada; la red **queda presurizada** con gas de prueba hasta las pruebas finales | instalador | presiones y duración según NFPA 99 (p. ej. prueba de presión estable de 24 h) | [V] VA §3.1 N y §3.2 A; valores [I] |
| 3 | **Contaminación cruzada (cross-connection)** y verificación de rotulado | verificador independiente | cada toma entrega solo su gas | [V] VA §3.2 B.1 |
| 4 | Purga de cañería (limpieza) | verificador | **1.000 L** por filtro blanco de **0,45 µm** a ≥ 100 L/min; sin decoloración y **≤ 0,1 mg** de materia; en la toma más lejana de cada zona | [V] VA §3.2 B.3 |
| 5 | Pureza de cañería | verificador | punto de rocío, CO, hidrocarburos totales y halogenados vs. la fuente; variación máx. 2 °C de rocío, 2 ppm CO, 1 ppm HC, 2 ppm halogenados | [V] VA §3.2 B.4 y B.8 |
| 6 | Caudal en tomas | verificador | O₂, N₂O y aire: **100 L/min con caída ≤ 34 kPa** a 345 kPa estática | [V] VA §3.2 B.5 |
| 7 | Contaminación de la fuente (aire) | verificador | rocío 4 °C a 690 kPa; CO 10 ppm; CO₂ 500 ppm; HC 25 ppm; halogenados 2 ppm | [V] VA §3.2 B.6 |
| 8 | **Análisis de identidad y concentración en cada toma** | verificador | aire medicinal 19,5-23,5 % O₂; N₂O ≥ 99 %; CO₂ ≥ 99 %; O₂ según la fuente (VA: ≥ 97 %) | [V] VA §3.2 B.7 |
| 9 | Alarmas, válvulas y operación de la central | verificador | cada señal llega a alarma maestra y de área | [V] VA §3.2 B.1 |

- **Independencia**: la VA exige que pruebas y verificación las haga **un tercero distinto del contratista instalador**, con personal calificado según **ASSE serie 6000** (instaladores ASSE 6010, verificadores ASSE 6030) [V, VA §1 D y sección 22 61 13.74]. En Chile no existe una certificación SEC ni un registro estatal de verificadores de gases clínicos [I, no se encontró]; en la práctica lo hace el proveedor de gases o una empresa especializada según lo que diga la EETT [I].
- **Oxígeno de la fuente**: el oxígeno criogénico de un proveedor y el producido en sitio (PSA, ~93 %) no tienen la misma pureza; qué acepta el hospital depende del registro ISP del producto y de la EETT [I, no verificado].

### Responsables (cadena típica en obra pública chilena) [I salvo lo marcado]
| Rol | Qué firma |
|---|---|
| Proyectista de gases clínicos | planos, EETT, memoria de cálculo de consumos y simultaneidad |
| Subcontrato de gases (instalador) | montaje, pruebas de presión, protocolos por tramo |
| Proveedor del gas | central, estanque criogénico (en comodato o venta), puesta en servicio y análisis del gas [I] |
| Verificador independiente | pruebas 3 a 9 de la tabla, informe final |
| ITO / Inspector Fiscal (concesión) | recepción de la partida y del as-built |
| SEREMI de Salud | autorización sanitaria del establecimiento; revisa planos y EETT de gases clínicos [V, NTB 2009] |
| Servicio de Salud / farmacia del hospital | recibe el gas como medicamento (DS 3/2010, art. 16) [V lo de medicamento; I el rol interno] |
| Superintendencia de Salud | acreditación: INS 3.1 «programa de mantenimiento preventivo de las instalaciones relevantes para la seguridad de pacientes» [V, Manual atención cerrada 2009]; que incluya gases clínicos explícitamente en la pauta de cotejo: [I, no leído] |

### Almacenamiento de oxígeno líquido
- El MINSAL 2017 manda a cumplir distancias del **DS 78** «Almacenamiento de Sustancias Peligrosas». **Ese decreto está derogado**: el **DS 43/2015** MINSAL lo derogó al entrar en vigencia, 180 días después de su publicación del 29-mar-2016 (art. 193) [V, LeyChile idNorma 1088802, versión 17-ago-2022, leído 27-nov]. El DS 43 trae tablas de distancias para estanques de gases división 2.2 (art. 155), una tabla específica **entre estanques de oxígeno e inflamables** (art. 156) y 5 m libres en la zona de carga y descarga para estanques existentes (art. 157); en gases criogénicos **no** se permite enfriamiento externo por el riesgo de congelar alivios y venteos (art. 153) [V texto; valores de las tablas en imagen, no extraídos].

## Cómo lo usa Alertín en obra
- **Antes de cerrar cielos (la alerta clave)**: Alertín pregunta por sector o piso si existe, con evidencia (foto + protocolo firmado + fecha): (1) prueba de presión aprobada y red aún presurizada con manómetro a la vista, (2) rotulado y sentido de flujo instalados, (3) soportes según EETT, (4) sellos cortafuego en pasadas, (5) válvulas de zona accesibles con registro. Sin eso, **no se cierra cielo**: abrir un cielo terminado para buscar una fuga cuesta más que esperar un día.
- **Antes de entregar un recinto clínico**: pide el informe del verificador independiente con contaminación cruzada, limpieza, pureza e identidad **toma por toma**, y lo cruza contra la lista de tomas del plano (p. ej., un quirófano con menos de 1 aire + 2 O₂ + 1 N₂O + 3 vacíos no cumple la NTB).
- **En terreno**: alerta si ve tubo destapado en bodega, corte con esmeril, soldadura sin botella de nitrógeno conectada, fundente en la caja del soldador de gases, o tubo sin el rótulo ASTM B819/«OXY-MED».
- **Ampliaciones en hospital operando**: alerta de «hot tap» prohibido; exige plan de corte con el hospital (válvula de zona, respaldo de cilindros en el recinto) y re-verificación del tramo nuevo antes de abrir la válvula.
- **Centrales**: verifica que el estanque criogénico esté fuera del edificio, sobre losa de hormigón sin asfalto, con acceso de camión; que el vacío sea dúplex y que el respaldo de O₂ cubra 24 h.
- **Preguntas que responde**: «¿qué norma chilena rige la red?» (NCh 2196, NCh 3211, más NFPA 99/ISO 7396-1 según bases), «¿por qué nitrógeno al soldar?», «¿quién firma las pruebas?», «¿puede el mismo subcontrato verificar?», «¿el DS 78 sigue vigente?».

## Errores comunes y trampas
1. **Decir que en Chile no hay norma de red**: existen la NCh 2196 (redes) y la NCh 3211 (soldadura fuerte). Lo que no hay es un **decreto** de diseño ni una certificación estatal tipo SEC.
2. **Citar la NCh 2196 con el año equivocado**: el mismo documento MINSAL la cita como «NCh 2196/2014» en las referencias y «NCh 2196 Of 94» en otra página. Verificar la versión vigente en el catálogo del INN antes de ponerla en una EETT [V la inconsistencia].
3. **Citar el DS 78/2009** para distancias del estanque: está derogado por el DS 43/2015 desde ~sep-2016.
4. **Soldar sin purga de nitrógeno** o con fundente: deja óxido y residuos dentro del tubo que ninguna prueba de presión detecta; solo la prueba de limpieza con filtro lo pilla.
5. **Probar estanqueidad con oxígeno o aire de compresor de obra**: las pruebas se hacen con gas inerte (nitrógeno libre de aceite) [V para purga y pruebas finales, VA; I para la prueba de presión].
6. **Que el instalador se autoverifique**: la referencia internacional exige verificador independiente.
7. **Confundir la red de gases clínicos con gas combustible (SEC, DS 66)**: son regímenes distintos; el MINSAL 2017 incluso recomienda no tener gas combustible dentro del hospital.
8. **Usar la memoria USM 2019 como marco legal**: mezcla normas colombianas (Resoluciones INVIMA 4410/2009, etc.). Sirve como descripción técnica.
9. **Tratar los valores de la VA como exigencia chilena**: son de referencia de una especificación federal de EE.UU. que aplica NFPA 99; en un contrato chileno mandan las EETT y la norma que ellas citen.
10. **NCh 433 Of96** en la losa del estanque (MINSAL 2017): la norma sísmica cambia (ver ficha de sísmica); usar la versión que exija el permiso.

## Fuentes (URL, fecha de consulta)
1. MINSAL, División de Inversiones, Depto. de Arquitectura, «Orientaciones Técnicas para Diseño de Anteproyectos de Hospitales Complejos», octubre 2017, §6.6.5 Instalaciones de gases clínicos (pp. 362-364) y sección de redundancia y autonomías: https://www.minsal.cl/wp-content/uploads/2018/02/ORIENTACIONES.pdf (enlazado desde https://www.minsal.cl/orientaciones-tecnicas-2/) · 27-nov-2026 · T1.
2. DS 3/2010 MINSAL, Reglamento del Sistema Nacional de Control de los Productos Farmacéuticos de Uso Humano, arts. 10 y 16: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=1026879 · 27-nov-2026 · T1.
3. DS 161/1982 MINSAL, Reglamento de Hospitales y Clínicas, arts. 16, 30, 32, 36: https://www.leychile.cl/Navegar?idNorma=10272 · 27-nov-2026 · T1.
4. DS 58/2008 MINSAL (DO 18-may-2009), Normas Técnicas Básicas de autorización sanitaria: https://www.bcn.cl/leychile/navegar?i=1002316 · 27-nov-2026 · T1. Anexo 1 (atención cerrada) leído en la copia de la Armada de Chile, Dirección de Sanidad: https://www.sanidadnaval.cl/wp-content/uploads/2025/06/ATENCION-CERRADA_word.xml-2011.pdf · 27-nov-2026 · T2 (reproducción institucional).
5. DS 43/2015 MINSAL, Reglamento de Almacenamiento de Sustancias Peligrosas, arts. 153-157 y 193: https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=1088802 · 27-nov-2026 · T1.
6. Superintendencia de Salud, Manual del Estándar General de Acreditación, Atención Cerrada (2009), INS 3.1: https://www.superdesalud.gob.cl/portal/articles-4530_Manual_AC_pdf.pdf · 27-nov-2026 · T1.
7. U.S. Department of Veterans Affairs, Master Specification 22 63 00 «Gas Systems for Laboratory and Healthcare Facilities», 05-01-23: https://www.wbdg.org/FFC/VA/VAASC/VA%2022%2063%2000.pdf · 27-nov-2026 · T2 (especificación oficial de EE.UU. que aplica NFPA 99).
8. N. Muñoz González, «Guía de instalación de gases medicinales», memoria USM Concepción, 2019: https://repositorio.usm.cl/bitstreams/3237a217-44cb-4152-b78f-d7fae9740f96/download · 27-nov-2026 · T3.
9. ISO 7396-1:2016 «Medical gas pipeline systems – Part 1» (+ Amd 1:2017; confirmada en 2022; ISO/FDIS 7396-1 ed. 4 en aprobación): https://www.iso.org/standard/60061.html y https://www.iso.org/standard/87169.html · 27-nov-2026 · solo metadatos vía extracto de buscador (la página devolvió 403) [I].
10. NCh 2196/2014 y NCh 3211-2010: solo título, tal como los cita la fuente 1; no se consultó el catálogo INN (búsqueda web agotada) [I sobre versión vigente].

## Temas nuevos que abrió esta ficha (para el backlog)
- `nch-2196-redes-gases-medicos` · Metadatos, versión vigente y alcance de NCh 2196 y NCh 3211 en el catálogo INN; qué piden de pruebas.
- `oxigeno-psa-hospital-isp` · Oxígeno generado en sitio (PSA/concentradores) en hospitales chilenos: registro ISP, pureza 93 % vs 99,5 %, aceptación.
- `ds43-sustancias-peligrosas-obra` · DS 43/2015 aplicado a obra y hospitales: estanques criogénicos, distancias (tablas en imagen), bodegas de cilindros.
- `acreditacion-superdesalud-instalaciones` · Pautas de cotejo INS/EQ vigentes (Circulares IP) y qué evidencia de instalaciones pide la acreditación a un hospital nuevo.
- `ric-locales-uso-medico` · Pliegos RIC (DS 8/2019) para locales de uso médico: tierra, IT aislado en pabellón, respaldo eléctrico de centrales de gases.
