# Listado Oficial de Comportamiento al Fuego (LOFC) y Listados Oficiales térmico (LOSCAT) y acústico (LOSCAA) del MINVU: cómo se leen, cómo se buscan y cómo se verifica en obra que lo instalado sea lo listado
Área: normativa · Fecha: 2026-11-28 · Confianza: alta (las ediciones vigentes de los tres listados, las resoluciones de procedimiento y un informe IDIEM de 2026 se leyeron en PDF del MINVU) / media (alcance del registro de laboratorios para ensayos de fuego, momento exacto en que una ficha vencida deja de servir)

Autor: investigación asistida por IA (para Alertín). Convención: **[V]** leído en la fuente primaria, con fecha; **[I]** inferido o secundario.
Cubre también el slug `listados-oficiales-fuego-termico-acustico`. No repite lo que ya está en otras fichas: la tabla F-xx por tipo de edificio a-d (art. 4.3.3), la tabla 1 de pisos (4.3.4), las reglas del 4.3.5 y los umbrales de 5, 7, 10 y 16 pisos están en `oguc-titulo-4-arquitectura` §6; las exigencias térmicas del 4.1.10 están en `oguc-titulo-4-arquitectura` §7 y `eficiencia-energetica-ley-21305`; las aprobaciones DITEC de vivienda industrializada están en `vivienda-industrializada-vit-ditec` §2.

## En una frase
El LOFC es el catálogo del MINVU (DITEC) de muros, tabiques, puertas, losas, cielos, techumbres y protecciones **ensayados** con su resistencia al fuego F-xx, y sirve para acreditar el art. 4.3.2 de la OGUC sin pedir un ensayo nuevo **siempre que en obra se construya exactamente la solución ensayada**: mismas placas, mismos espesores, mismo perfil y distanciamiento, mismos tornillos cada la misma distancia, misma aislación y mismo tratamiento de juntas; los listados térmico (LOSCAT) y acústico (LOSCAA) funcionan igual para los arts. 4.1.10 y 4.1.6.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Ediciones vigentes al 28-nov-2026** [V, página DITEC minvu.gob.cl/ditec/, leída 28-nov-2026]:
   - Fuego: **LOCF/LOFC ED17-2025** (enero 2025, 233 páginas, 484 soluciones descritas). La ED16-2024 está marcada «NO VIGENTE».
   - Térmico: **LOSCAT ED14-2026** (mayo 2026, aprobado por Res. Ex. N° 1.403 del 20-abr-2026, 373 páginas). La E13-2025 está «NO VIGENTE».
   - Acústico: **LOSCAA Edición 13 de 2024** (aprobado por Res. Ex. N° 786 del 31-may-2024).
2. **Qué dice la OGUC** (art. 4.3.2, citado textual en la página 3 del LOFC): la resistencia al fuego se acredita con ensayo NCh 935; habrá un Listado Oficial del MINVU; lo que no esté en el listado se acredita con **certificado de ensaye** de una «Institución Oficial de Control Técnico de Calidad»; con Estudio de Seguridad se aceptan ensayos ASTM, UL o DIN; y si en la **recepción definitiva** aparece un elemento sin listado ni certificado, se pide la certificación de un profesional especialista que lo asimile a un tipo del 4.3.3, o si no se puede, ensayo de laboratorio [V, LOFC ED17 p. 2-3; OGUC idNorma 8201 en ficha `oguc-titulo-4-arquitectura`].
3. **Cómo se lee un código del LOFC**: `A.2.3.60.97` = **A** (muros, paramentos, paneles verticales) · **2** (capítulo II, productos de marca; 1 = tradicionales, 3 = mixtos asimilables a F-15) · **3** (subfamilia: paneles verticales; en A.2.2 son paramentos de ladrillo) · **60** (la F: F-60) · **97** (correlativo de la solución) [V, LOFC ED17 p. 4 y 6-8]. La F-60 significa que la probeta resistió al menos 60 minutos en el horno según NCh 935/1 (elementos) o NCh 935/2 (puertas).
4. **Una ficha del LOFC vale por su descripción, no por su título.** Cada solución trae: código, nombre corto, «Descripción de la solución» (perfiles con medidas y espesor de acero, distanciamiento, placas con marca, tipo y espesor, tornillos con número, largo y distanciamiento, juntas, aislación con espesor y densidad), y una tabla con institución titular, **N° de informe de ensayo**, laboratorio, fecha de ensayo, resistencia y vigencia [V, LOFC ED17 p. 55, solución A.2.3.60.97].
5. **Vigencia**: cada solución inscrita vale **5 años** contados desde la resolución que la incorporó (p. ej. «5 años a contar de la fecha de la Res Ex N°1.762 del 2022» = hasta dic-2027; Res. Ex. 786/2024 = hasta may-2029; Res. Ex. 182/2025 = hasta ene-2030) [V, LOFC ED17, tablas de cada solución]. El procedimiento original (Res. Ex. 2.244/2013, título IV) fijaba 3 años y caducidad automática si no se renovaba [V, texto LeyChile del 2.244 en el instructivo MINVU, OCR].
6. **Alerta de diciembre de 2026 en el térmico**: en el índice del LOSCAT ED14, **346 fichas dicen «DICIEMBRE 2026»**, 26 «MAYO 2029» y 6 «ABRIL 2031» [V, conteo propio sobre el PDF, 28-nov-2026]. El propio listado dice que **una ficha vencida no sirve para acreditar el 4.1.10** (punto 1.6) [V]. Un proyecto que acredita la envolvente con una ficha LOSCAT que vence en diciembre debe revisar con su arquitecto y la DOM si necesita reemplazarla [I: el listado no aclara si manda la vigencia a la fecha del permiso o a la de la recepción].
7. **Lo que más se rechaza en revisión no es el F-xx, es la diferencia entre lo ensayado y lo construido**: zonas húmedas con otra placa que la ensayada, columnas metálicas dentro de un muro F-60 protegidas solo a F-30, pintura intumescente sin ensayo para vigas, una losa colaborante con un ensayo europeo que no es homologación, y «no hay claridad de que lo construido sea lo ensayado» [V, IDIEM Informe N° 2.178.936 para el MINVU, 13-abr-2026, viviendas El Olivar, Viña del Mar].

## Detalle técnico

### 1. El LOFC por dentro [V, LOFC ED17-2025, PDF MINVU, leído 28-nov-2026]
**Letras de elemento** (p. 4): A muros, paramentos y paneles verticales · B pilares y elementos estructurales verticales · C puertas y elementos constructivos verticales · D losas · E escaleras · F complejo cielo-techumbre (F.2.1) y conjunto cielo falso (F.2.2) · G entramados de entrepiso · H vigas · I y J elementos protectores.

**Estructura** (índice, p. 6-8):
| Título / capítulo | Qué trae | Ejemplos de código |
|---|---|---|
| I, cap. I: productos tradicionales | Tablas genéricas por espesor, sin marca | A.1.3 hormigón armado: 100 mm = F-90, 150 mm = F-150, 200 mm = F-180. A.1.4 bloque de hormigón 390×190×140 = F-120. A.1.5 madera maciza machihembrada: 20 mm F-15 … 190 mm F-120. B.1.3 acero con mortero proyectado sobre malla: 20 mm F-0, 25-30 mm F-30, 50 mm F-120 |
| I, cap. II: productos de marca | Paramentos de ladrillo (A.2.2) y paneles verticales (A.2.3, de F-15 a F-240); puertas (C.2.1, F-60 a F-120); pilares con estuco (B.2.1) | A.2.3.60.97 tabique acero, placa yeso-cartón 12,5 mm por cara, lana de vidrio 40 mm |
| I, cap. III | Paneles mixtos asimilables a F-15 | A.3.1.15 |
| II | Losas nervadas (D.2.2), complejo cielo-techumbre (F.2.1), cielo falso (F.2.2), entrepisos de madera protegidos (G.2.1, hasta F-60) | F.2.2.15.05 cielo Gyplac ST 10 mm con omega cada 400 mm |
| IV, cap. I: asimilaciones | Estudios de asimilación de un profesional especialista, inscritos (ASIM.1 muros, .2 entrepisos, .3 cielos, .4 techumbres, .5 losas, .6 puertas) | ASIM.1.60.01 |
| IV, cap. II | Ensayos de **probetas** de retardantes en madera (NCh 1974): **informativos, no normativos**, «válidos sólo para la muestra ensayada» | GUP-HB |
| IV, cap. III | **Sellos de penetración** ensayados con NCh 935/3:2013 (collarines, cintas intumescentes, siliconas) por tubería y diámetro | Promat, informe IDIEM N° 1.244.719, F120 |
| IV, cap. IV | Morteros | — |

**Reglas del listado** (p. 3-5):
- **Masividad** de perfiles de acero (superficie expuesta / sección) **≤ 390 m⁻¹** según NCh 935/1 Of.97.
- **Pinturas intumescentes**: el listado no publica soluciones sueltas, solo curvas o tablas consolidadas de varios ensayos, que permiten interpolar por masividad.
- **Complejo de techumbre**: el informe de ensayo vale para el conjunto completo (cielo falso, estructura, cubierta, aislación, fijaciones, aberturas y sello de focos de luminaria o ventilación); ninguna parte vale aislada.
- **Asimilación**: con criterios de **NCh3684/1:2022** (estructura de acero o madera y placas, con ensayos nacionales) y **NCh3684/2:2022** (elementos en general, con ensayos extranjeros); una solución con capas adicionales puede asimilarse a la ensayada si un profesional especialista acredita que las capas no alteran la resistencia. Para sumar minutos por capas adicionales en tabiques de madera o acero galvanizado se aplica **NCh3657** (método aditivo de componentes) [V, LOFC p. 4-5].
- **Pisos ventilados**: la resistencia al fuego la fija la OGUC (no hay atajo en el listado).

**Normas de ensayo citadas** (metadatos INN, ecommerce.inn.cl, leído 28-nov-2026, todas «Vigente») [V]: NCh935/1:1997 (elementos en general), NCh935/2:1984 (puertas y cierres), NCh935/3:2013 (sellos de penetración), NCh935/4:2016 (conductos de ventilación), NCh935/5:2016 (ductos de extracción de humo), NCh3684/1:2022 y /2:2022, **NCh3684/3:2024 y /4:2025** (asimilación de puertas con ensayos nacionales y extranjeros; aún no citadas en el LOFC ED17), NCh3657:2023. Solo metadatos: el texto es del INN.

### 2. Cómo se busca una solución (procedimiento de oficina técnica) [I, armado sobre la estructura del listado]
1. Del proyecto de arquitectura: destino, pisos y superficie o carga de ocupación → tipo a-d (art. 4.3.4) → F exigida por elemento (art. 4.3.3). Ver `oguc-titulo-4-arquitectura` §6.
2. Abrir el PDF **vigente** desde minvu.gob.cl/ditec/ (no desde un PDF guardado: la ED16-2024 sigue en línea con el nombre «LISTADO-OFICIAL-VIGENTE-LOFC-2024» y no está vigente) [V].
3. Ir a la letra del elemento y a la F igual o mayor que la exigida (p. ej. tabique divisorio entre departamentos de un edificio tipo b = F-90 → A.2.3.90 o superior).
4. Filtrar por las restricciones reales de la obra: estructura (madera, acero, hormigón), espesor total disponible, **zona seca y zona húmeda** (si el baño lleva otra placa, hay que encontrar una ficha para esa configuración), cara expuesta, altura del muro.
5. Copiar al plano y a las EETT el **código, el N° de informe de ensayo y el laboratorio**, y la descripción completa de la solución, no solo el nombre comercial.
6. Si nada calza: asimilación de un profesional especialista (NCh3684 / NCh3657) o ensayo nuevo según NCh 935.

### 3. Ensayos y laboratorios
- **Quién ensaya lo que hay en el LOFC ED17**: en el texto del listado aparece IDIEM (U. de Chile) 379 veces, DICTUC (UC) 117, INFOR 22 e INTEC 4 [V, conteo sobre el PDF; menciones, no número de soluciones].
- **Qué exige el procedimiento**: el informe de ensayo debe venir de un «Laboratorio de Control Técnico de Calidad de la Construcción inscrito en el MINVU», con número y fecha; el informe de asimilación debe adjuntar los ensayos base NCh 935/1, 935/2 o el código del LOFC; los ensayos no pueden tener más de **5 años desde su emisión** al pedir inscripción, modificación o renovación, y lo mismo rige para los ensayos base de una asimilación [V, Res. Ex. 1.693 del 4-nov-2024, que modifica la 2.244/2013, OCR].
- **Hallazgo abierto**: la nómina del Registro Nacional de Laboratorios de Control Técnico (DS 10/2002) actualizada al **02-11-2026** no tiene ninguna especialidad de fuego; su área «Acondicionamiento ambiental» solo trae «Acondicionamiento térmico» (U. del Bío-Bío y DICTUC), y la sede de IDIEM en Santiago no aparece, solo sus sedes de Iquique, Antofagasta, Coquimbo y Talcahuano en hormigón [V, PDF proveedorestecnicos.minvu.gob.cl, 28-nov-2026]. Cómo calza eso con la exigencia de «laboratorio inscrito» para ensayos de fuego **no lo pude resolver** [I].
- **Procedimiento de inscripción** (lo hace el fabricante, no la obra): solicitud a la DITEC → observaciones por correo, **15 días hábiles** para subsanar y luego 5 más → si no se subsana, se tiene por desistida → maqueta de la ficha al solicitante → resolución exenta que la incorpora → publicación [V, Res. Ex. 2.244/2013 título III]. Si cambia una norma que afecta la solución, el titular tiene **120 días hábiles** para actualizar antecedentes; la DITEC elimina soluciones con antecedentes falsos [V, título V].

### 4. Listados térmico y acústico (en breve)
| | LOSCAT (térmico, art. 4.1.10) | LOSCAA (acústico, art. 4.1.6) |
|---|---|---|
| Edición vigente | ED14-2026, Res. Ex. 1.403 del 20-abr-2026 [V] | E13-2024, Res. Ex. 786 del 31-may-2024 [V] |
| Qué trae | Soluciones de techumbre (1.1), muros (1.2), pisos ventilados (1.3) y sobrecimientos (1.4), con G = genérica y M = de marca; puertas (3.1) y ventanas (3.2); materiales aislantes con su R100 (R100/LV lana de vidrio, /LR lana de roca, /LM lana mineral, /PE poliestireno expandido) [V] | Divisorios verticales (D.M.: H hormigón, L albañilería, M madera, A acero, O otros) y horizontales (D.EP.), genéricos (01) y de marca (02-03); anexos informativos I. (fachadas e interiores) y revestimientos RM./RP. [V] |
| Ejemplo | 1.2.G.A1 muro de hormigón armado de 130 mm, vigente hasta dic-2026 | D.M.H.01.01 muro H.A. 110 mm: Rw = 48 dB, Rw + C = 48 dB, ensayo de laboratorio NCh2786 / NCh-ISO 10140-2, vigente hasta may-2029 [V] |
| Reglas que importan en obra | Ventanas: la clase de permeabilidad vale con ±10 % de superficie y reordenando hojas, pero la **U vale solo para la ventana ensayada** (si cambia el tamaño, hay que acreditar la U) [V, punto 1.4]. Puertas opacas: aislante con R100 ≥ 70 [V]. **Ficha vencida no acredita** [V, punto 1.6] | La exigencia del 4.1.6 se cumple con el indicador en negrita de la ficha; los demás son informativos. Sumando los términos C o Ctr en dB se obtiene el equivalente en dB(A) [V, ficha D.M.H.01.01]. Los ensayos de inspección en obra se miden como R'w, que suele dar menos que el Rw de laboratorio [I] |
| Fuego dentro del térmico | Desde la Res. Ex. 1.693/2024 una ficha térmica puede informar voluntariamente su F (mínimo F-15) con ensayo, código LOFC o asimilación [V] | Varias soluciones de marca traen la F en el nombre (p. ej. «Knauf W112/F120») [V]; el F se acredita igual en el LOFC, no en el LOSCAA [I] |

### 5. Qué verifica la obra: que lo instalado sea exactamente lo listado
Lista de chequeo por elemento, **antes de cerrar** (antes de la segunda cara del tabique, antes del cielo, antes de pintar) [I, armada sobre los campos de la ficha LOFC y los hallazgos del informe IDIEM 2026]:
| Campo de la ficha | Qué se mira en terreno | Error típico |
|---|---|---|
| Estructura | Perfil (C, U, omega), medidas y **espesor del acero** (0,5 vs 0,85 mm), escuadría de la madera, distanciamiento a eje (400 vs 600 mm), cadenetas | Montantes a 600 mm cuando la ficha dice 400; perfil más delgado |
| Placa | Marca, **tipo** (ST estándar, RH resistente a humedad, RF o XR resistentes al fuego) y **espesor** por cara; número de capas | ST en vez de RF; 12,5 en vez de 15; una capa por cara donde la ficha pide dos |
| Fijación | Tipo de tornillo y **distancia** (cada 300 mm en el campo, cada 150 mm en junta, si la ficha lo dice) | Tornillos cada 400-500 mm o clavos en vez de tornillos |
| Juntas | Traslape entre placas de capas distintas, cinta y masilla, sello perimetral | Juntas alineadas en las dos capas; sin sello al cielo |
| Aislación | Material, espesor y **densidad** (lana de vidrio 40 mm 11 kg/m³ no es lana de roca ni EPS) | Cambio de aislante por precio sin revisar la ficha |
| Altura y continuidad | Los divisorios entre unidades llegan hasta la cubierta o la losa | Tabique que muere en el cielo falso |
| Zona húmeda | Si cambia la placa (fibrocemento, RH), tiene que existir ficha o asimilación para esa variante | La ficha ensayada solo tiene fibrocemento de 5 mm; en obra hay yeso-cartón ST en un lado y fibrocemento en otro (IDIEM 2026) [V] |
| Pasadas de instalaciones | Cada tubería o ducto que cruza un elemento F lleva su **sello de penetración** ensayado para ese diámetro y material | Espuma de poliuretano común en vez de collarín o cinta intumescente |
| Acero estructural | Protección (placa, estuco, pintura intumescente) con espesor de ensayo y **masividad** calculada según el anexo de NCh 935/1 | Columna embebida en un muro F-60 protegida solo a F-30; pintura ensayada en pilares usada en vigas sin ensayo (IDIEM 2026) [V] |
| Cielo falso como protección | Solo cuenta si está en el LOFC o ensayado; en techumbre, además, adosado en forma continua y **sin instalaciones entre cielo y estructura** (OGUC 4.3.5 n.º 6) [V] | Ductos y cajas eléctricas sobre el cielo «protector» |
| Puertas | Puerta-marco completa de la ficha: marco, holgura, alma, herrajes, bisagras y burlete intumescente | Cambiar la cerradura o la bisagra por otra no ensayada |

**Qué se guarda**: por cada elemento con exigencia F, el código LOFC o la asimilación, la foto de cada capa con fecha y ubicación, la guía de despacho o factura de las placas y del aislante (para probar tipo y espesor) y la firma del ITO o del jefe de terreno. Es lo que pide la DOM o el Revisor Independiente cuando duda en la recepción (art. 4.3.2) [I].

### 6. Cómo lo usa Alertín en obra
- **Pregunta**: «¿qué tabique F-90 con estructura de acero cabe en 120 mm y sirve para zona húmeda?» → Alertín busca en el LOFC vigente y responde con código, N° de informe, laboratorio y vigencia, marcando que la elección final es del arquitecto.
- **Foto por capa antes de cerrar** (flujo propuesto, siempre como **borrador**): el capataz sube una foto de la estructura con huincha, otra de la aislación, otra de la primera placa con el rótulo visible y otra de la fijación; Alertín lee lo que se ve (perfil, distanciamiento medido, rótulo «RF 15 mm», tornillos por metro), lo compara campo a campo con la descripción de la ficha y entrega una lista de **coincide / no coincide / no se ve**. El ITO decide; Alertín no aprueba ni rechaza.
- **Alertas**: ficha vencida o por vencer (LOSCAT dic-2026); código que no existe en la edición vigente; zona húmeda sin variante ensayada; pasada sin sello; elemento F sin código en EETT; cambio de proveedor de placa o aislante sin revisión.
- **Límites**: una foto no mide espesores de acero ni densidades; para eso están la guía de despacho y el rótulo del producto. Alertín no reemplaza la asimilación de un profesional especialista ni el ensayo.

## Errores comunes y trampas
- **Buscar solo por código**: en el LOFC ED17 los códigos no son estables. La tabla de soluciones nuevas (p. 11) asigna **A.2.3.120.96** a un tabique Volcanboard XR, pero en el cuerpo del listado ese código es un panel Koverlana (ED16) y el Volcanboard XR aparece como A.2.3.120.97; la Res. Ex. 182/2025 numera la serie con otro corrimiento [V, LOFC ED17 p. 11 y p. 84 y siguientes; Res. Ex. 182 OCR]. Identificar siempre por **código + N° de informe de ensayo + descripción**.
- **Usar un PDF viejo**: en el servidor del MINVU sigue el archivo «LISTADO-OFICIAL-VIGENTE-LOFC-2024» y la DITEC lo marca NO VIGENTE [V].
- **Confundir el título con la solución**: «Tabique F-60 Volcanita» no dice nada si no se construye con la estructura, fijación y aislación descritas.
- **Usar las probetas del título IV cap. II** (retardantes en madera) como acreditación: son informativas y valen solo para la muestra [V].
- **Creer que el cielo falso protege la losa o la techumbre** sin estar listado o ensayado, o con instalaciones encima [V, OGUC 4.3.5 n.º 6].
- **Tomar un ensayo extranjero (UNE, EN) como si fuera ensayo NCh**: sin Estudio de Seguridad o asimilación según NCh3684/2 no sirve; IDIEM lo objetó en 2026 [V].
- **Ignorar la vigencia**: soluciones con vigencia «5 años desde la Res. 1.762 de 2022» vencen en dic-2027; el LOSCAT tiene 346 fichas que vencen en dic-2026 [V].
- **Cambiar materiales en obra por «equivalente técnico»** sin que el arquitecto actualice el código o pida asimilación.
- **Confundir F y Rw**: una solución del LOSCAA con «F120» en el nombre no está acreditando fuego en el listado acústico [I].

## Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| La edición vigente del LOFC es la ED17-2025 | La búsqueda web devolvió además el PDF «LISTADO-OFICIAL-VIGENTE-LOFC-2024» | La página DITEC (28-nov-2026) marca ED17 «LISTADO OFICIAL VIGENTE» y el de 2024 «NO VIGENTE». Gana la DITEC |
| Las soluciones valen 5 años | Res. Ex. 2.244/2013 título IV dice 3 años | Las fichas del LOFC ED17 dicen «5 años a contar de» la resolución, y la ficha VIT cita la Res. Ex. 786/2024 con 5 años. Rige 5 años; la modificación exacta que cambió el plazo no la leí [I] |
| El código identifica la solución | Tabla de la p. 11, cuerpo del listado y Res. Ex. 182 no coinciden | El código solo no basta: N° de informe + descripción |
| Los ensayos de fuego los hace un laboratorio inscrito en el MINVU | La nómina DS 10 al 02-11-2026 no tiene especialidad de fuego | Queda abierto [I]; en la práctica los informes del LOFC son de IDIEM, DICTUC, INFOR e INTEC |

## Incertidumbres / no verificado
- Si la vigencia que importa es la del permiso o la de la recepción cuando una ficha vence entre medio [I].
- Si existe una ED18 del LOFC en trámite: no la encontré al 28-nov-2026 [I, búsqueda negativa].
- La reforma del capítulo 4.3 de la OGUC estuvo en consulta pública y no la encontré publicada (ver `madera-mediana-altura-chile`) [I].
- No se leyó el texto de las NCh (derechos INN); los criterios internos del ensayo NCh 935/1 (capacidad portante, integridad, aislamiento térmico de la cara no expuesta) se describen en términos generales [I].

## Fuentes (URL, fecha de consulta)
1. MINVU-DITEC, página «DITEC» con los Listados Oficiales y sus resoluciones: https://www.minvu.gob.cl/ditec/ (28-nov-2026). T1.
2. MINVU-DITEC, Listado Oficial de Comportamiento al Fuego ED17-2025: https://www.minvu.gob.cl/wp-content/uploads/2025/02/00_Listado-Oficial-de-Comportamiento-al-Fuego-de-Elementos-y-Componentes-de-la-Construccion_-ED17-2025-NVO.pdf (28-nov-2026, pdftotext). T1.
3. MINVU-DITEC, LOSCAT ED14-2026: https://www.minvu.gob.cl/wp-content/uploads/2026/04/LOSCAT_E14_MAYO_2026.pdf (28-nov-2026). T1.
4. MINVU-DITEC, LOSCAA E13-2024: https://www.minvu.gob.cl/wp-content/uploads/2024/06/LISTADO-OFICIAL-VIGENTE-LOSCAA-2024.pdf (28-nov-2026). T1.
5. MINVU, Res. Ex. 1.693 del 4-nov-2024 (modifica la 2.244/2013): https://www.minvu.gob.cl/wp-content/uploads/2025/01/Res-Ex-N1693-de-fecha-04-11-2024-Modifica-Res-Ex-N2244-de-2013-que-aprueba-procedimiento-para-inscripcion-modificacion-renovacion-de-Soluciones-Constructivas.pdf (OCR, 28-nov-2026). T1.
6. MINVU, Instructivo de inscripción (texto LeyChile de la Res. Ex. 2.244/2013): https://www.minvu.gob.cl/wp-content/uploads/2024/07/Instructivo-de-Inscripcion-Modificacion-Renovacion-y-o-Eliminacion-en-Listados-Oficiales-MINVU.pdf (OCR, 28-nov-2026). T1.
7. MINVU, Res. Ex. 182 del 31-ene-2025 (inscripciones ED17 fuego): https://www.minvu.gob.cl/wp-content/uploads/2025/02/Res-Ex-N182-EXENTA-APRUEBA-INSCRIPCION-Y-MODIFICACION-DE-SOLUCIONES-EN-LISTADO-OFICIAL-DE-SOLUCIONES-CONSTRUCTIVAS-DE-COMPORTAMIENTO-AL-FUEGO.pdf (OCR, 28-nov-2026). T1.
8. IDIEM, Informe N° 2.178.936 «Revisión resistencia al fuego, proyecto El Olivar, vivienda pareada tipo A1», para el MINVU, 13-abr-2026: https://www.minvu.gob.cl/wp-content/uploads/2026/04/IDIEM-N°2.178.936-Estudio-de-revision-RF_MINVU_13-04-2026.pdf (28-nov-2026). T1 (informe técnico publicado por el MINVU).
9. MINVU-DITEC, Nómina del Registro Nacional de Laboratorios de Control Técnico de Calidad de Construcción, actualizada 02-11-2026: https://proveedorestecnicos.minvu.gob.cl/wp-content/uploads/2020/11/Reporte-Laboratorio-02.11.2026.pdf (28-nov-2026). T1.
10. INN, catálogo (solo metadatos): https://ecommerce.inn.cl/search?q=NCh935 · ?q=NCh3684 · ?q=NCh3657 · ?q=NCh2786 (28-nov-2026). T1.
11. OGUC, DS 47/1992, arts. 4.3.2-4.3.5, vía ficha `oguc-titulo-4-arquitectura` (LeyChile idNorma 8201, versión 2026-10-02). T1.

## Temas nuevos que abrió esta ficha (para el backlog)
- `sellos-penetracion-cortafuego-obra`: sellos NCh 935/3 por tubería y diámetro, quién los instala y cómo se recibe; el error de la espuma común.
- `pintura-intumescente-masividad-acero`: cálculo de masividad según NCh 935/1 anexo, tablas consolidadas del LOFC, control de espesor seco en obra.
- `registro-laboratorios-ds10-especialidades`: qué áreas y especialidades tiene el registro DS 10/2002 y dónde caben los ensayos de fuego y acústica.
