# Puentes térmicos y riesgo de condensación en vivienda: OGUC 4.1.10 B, Res. Ex. 1802 MINVU y NCh1973 (incluye P01-P05 de la CEV)
Área: normativa · Fecha: 2026-11-28 · Confianza: alta en la exigencia (OGUC 4.1.10 leída en LeyChile, versión 2026-10-02) y en las condiciones de cálculo (Res. Ex. 1802 leída por OCR del PDF MINVU); alta en la definición de P01-P05 (Manual CEV 2025); media en los umbrales numéricos de §3.4 (cálculo propio con las condiciones de la Res. 1802); baja en los errores de obra con cifra (no hay estadística pública chilena por tipo de puente térmico) · Autor: Investigación asistida por IA · Sirve a: Alertín (revisión de detalles antes de tapar, alertas de condensación en postventa)

Convención: [V] leído en la fuente, con fecha de consulta · [I] inferido, cálculo propio o fuente secundaria. De la NCh1973, NCh853 y NCh2457 solo se usan metadatos del catálogo INN y del portal de normas MINVU; no se copia su texto. Cubre también el slug `puentes-termicos-geometricos-p01-p05`.

**Qué no repite esta ficha** (está en otras): calendario del DS 15 y tablas de U por zona en `normativa/eficiencia-energetica-ley-21305.md` §4 y `normativa/oguc-titulo-4-arquitectura.md` §7; cómo la CEV usa P01-P05 en la letra y la tabla de evidencias para el evaluador en `normativa/calificacion-energetica-viviendas-cev.md` §3 y §6; infiltraciones y ensayo NCh3295 en `normativa/hermeticidad-ensayo-blower-door-nch3295.md`; vigencia de fichas LOSCAT en `normativa/listado-oficial-comportamiento-fuego.md`.

## En una frase
Desde el DS 15 (permisos ingresados desde el 28-nov-2025) la OGUC 4.1.10 B obliga a demostrar con una memoria de cálculo NCh1973 que techos, muros perimetrales y pisos ventilados no condensan ni en la superficie ni dentro, **incluyendo los puentes térmicos de la solución**, con las condiciones fijas de la Res. Ex. 1802 MINVU (interior 19 °C y 75 % HR, exterior según comuna); en obra eso se gana o se pierde en los cantos de losa, vigas, pilares, dinteles y sobrecimientos donde la aislación se corta, y en la barrera de vapor puesta del lado equivocado o perforada.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Es exigencia, con memoria obligatoria.** OGUC 4.1.10 num. 1 B: en complejos de techumbre, muros perimetrales y piso ventilado «se deberá verificar que no exista riesgo de condensación superficial e intersticial», según la NCh1973 y las condiciones que fija el MINVU por resolución, acreditándolo «por medio de una Memoria de Cálculo». A diferencia de la U, **no se puede acreditar con ficha LOSCAT ni con la Precalificación Energética**: el mismo artículo dice que condensación, infiltraciones y ventilación se acreditan siempre por su propio literal [V, OGUC 4.1.10 inc. 4 y num. 1 B, LeyChile idNorma 8201 versión 2026-10-02, leído 28-nov-2026].
2. **Los puentes térmicos entran al cálculo.** «El análisis de condensación superficial debe incluir los puentes térmicos contenidos en la solución constructiva o en el sistema constructivo adoptado» [V, OGUC 4.1.10 num. 1 B]. La Res. Ex. 1802 lo baja a obra: se calcula **al menos en dos secciones**: A (la de mayor resistencia térmica, por el aislante) y B (la de menor resistencia, «puente térmico constructivo»: pilar, viga, pie derecho, montante de acero, mortero de pega) [V, Res. Ex. 1802 §1.1, OCR del PDF MINVU, leído 28-nov-2026].
3. **El vapor que entra tiene que poder salir.** Texto literal de la OGUC: el diseño «debe permitir que el vapor de agua que ingrese al respectivo complejo pueda salir al exterior» [V, num. 1 B]. Es la regla que castiga poner una lámina impermeable al vapor (polietileno, papel con cera, pintura de caucho) en la cara fría.
4. **La aislación debe ser continua por norma.** «Los aislantes térmicos o soluciones constructivas ... deberán cubrir en forma continua el máximo de la superficie ... procurando la continuidad de la envolvente térmica, la que solo podrá interrumpirse por elementos de la estructura o por las redes o canalizaciones de las instalaciones» [V, OGUC 4.1.10 num. 1 A]. Cortar el EPS para pasar un cable o dejar un canto de losa sin aislar porque «total es estructura» se nota justo en la sección B.
5. **Sobrecimiento: el puente térmico con regla propia.** El aislante del sobrecimiento va **por el exterior**, desde el piso terminado hasta el hombro de la fundación o hasta 30 cm bajo el terreno; el radier no exige aislante bajo él [V, OGUC 4.1.10 num. 1 A.6]. La propia OGUC dice que esto es «para minimizar el puente térmico» [V].
6. **Hoteles exentos** de condensación en vivienda (num. 1 B). **Educación y salud sí deben cumplir** (num. 2 B, misma redacción, sin la frase del vapor) [V].
7. **P01-P05 no son detalles constructivos MINVU: son categorías de cálculo de la CEV.** El Manual CEV 2025 define cinco puentes térmicos geométricos que el evaluador mide en metros lineales: P01 esquina saliente, P02 esquina entrante, P03 losa o muro interior que corta el aislante, P04 elemento que sobresale (alero, terraza, cornisa, marco), P05 encuentro ventana-muro (lo calcula la herramienta) [V, Manual CEV 2025 §6.2.2-6.2.5 y §6.7.1, leído 28-nov-2026]. No encontré un catálogo MINVU de «detalles P01-P05» dibujados [I: búsqueda en minvu.gob.cl/nueva-reglamentacion-termica y Manual CEV, 28-nov-2026].

## Detalle técnico (cifras, artículos, procedimientos)

### 1. Normas en juego (solo metadatos)
| Norma | Qué es | Estado | Fuente |
|---|---|---|---|
| **NCh1973:2014** | «Comportamiento higrotérmico de elementos y componentes de construcción - Temperatura superficial interior para evitar la humedad superficial crítica y la condensación intersticial - Métodos de cálculo»; 49 p.; ICS 91.060.01 / 91.120.10. Métodos simplificados: temperatura superficial bajo la cual es probable el moho y riesgo de condensación intersticial por difusión. **No** considera succión capilar, movimiento de aire por rendijas ni capacidad higroscópica | Vigente en INN; edición 2008 «No Vigente» | [V, ecommerce.inn.cl/nch1973201445963, 28-nov-2026] |
| Oficialización NCh1973:2014 | Decreto anexo en el portal de normas MINVU: «DS 257 (normas técnicas) 2015» | Oficial | [V, normastecnicas-api.minvu.cl/api/normas, 28-nov-2026; I: número y año tomados del nombre del archivo anexo] |
| Origen | «Traducción modificada de la Norma ISO 13788:2012» | | [V, MINVU-DITEC «Riesgo de condensación», nov-2025] |
| **NCh853:2021** | Resistencia y transmitancia térmica, métodos de cálculo (54 p.) | Oficial por Decreto 40 Exento de 10-may-2025 | [V, INN y API MINVU, 28-nov-2026] |
| **NCh2457:2014** | Propiedades de transmisión de vapor de agua de materiales (ensayo de plato, 28 p.) | Oficial por DS Ex. 5/2016 | [V, INN y API MINVU] |
| NCh3117 | Transmisión de calor por el terreno (la CEV la usa para pisos contra terreno; Res. 1802 fija λ terreno = 2 W/mK para muros enterrados) | | [V, Manual CEV §6.4.2; Res. 1802 §4] |

### 2. Res. Ex. 1802 MINVU (26-nov-2025): condiciones de cálculo de condensación
Firmada el 26-nov-2025 por el MINVU [V, OCR del PDF minvu.gob.cl, leído 28-nov-2026]; publicada en el Diario Oficial el 3-dic-2025 [I, según la ficha `oguc-titulo-4-arquitectura` y un resultado de búsqueda; el DO no se consultó por la restricción de robots.txt].

| Parámetro | Valor | Fuente |
|---|---|---|
| Humedad relativa crítica en la superficie | φsicr = 1,0 (100 %, condensación). Opcional: 0,8 (80 %, moho) | [V, §1.1] |
| Interior | **19 °C y HR hasta 75 % inclusive** | [V, §1.2] |
| Exterior | T y HR por comuna y zona térmica (NCh1079), Anexo 1; con «particularidades climáticas» propias (Calama, San Pedro de Atacama, María Elena, Sierra Gorda, San José de Maipo, Futaleufú, Palena, islas, Antártica) y opción de «macrozonas» (no para zona A ni islas) | [V, Anexo 1] |
| Ejemplos de comunas | Santiago 2,2 °C / 92 %; Temuco 3,8 °C / 94 %; Puerto Montt 3,5 °C / 98 %; Valparaíso 4,8 °C / 90 %; zona A general 10,3 °C / 73 % | [V, Anexo 1, lectura por OCR: confirmar en el PDF antes de una memoria] |
| Resistencias superficiales (m²K/W) | Rsi techo 0,10 (flujo ascendente) · muro 0,13 (horizontal) · piso ventilado 0,17 (descendente) · Rse 0,04 · opcional efecto mobiliario Rsi 0,25 | [V, Anexo 2; I: la columna Rse se leyó en una sola fila del OCR] |
| Secciones | Mínimo dos: A (mayor R) y B (menor R, puente térmico constructivo), con espesor, λ y resistencia al vapor de cada capa | [V, §1.1] |
| Excepciones | (a) revestimiento interior con resistencia al vapor «infinita» (se toma 1×10⁶): solo condensación superficial; (b) revestimiento exterior con cámara de aire: no se considera ese revestimiento; (c) techumbre con barrera hidrófuga bajo cubierta impermeable al vapor (zinc): la cubierta no entra al intersticial; (d) **puentes térmicos puntuales que no superen el 10 % de la superficie**: se puede omitir el cálculo en esa sección | [V, §1.3; DITEC nov-2025 lo resume igual] |
| U y R (NCh853) | Con capas heterogéneas se promedian límites superior e inferior; error relativo máximo 20 %, si no, método detallado (4.3 NCh853) o acreditar R100 del aislante | [V, §3] |

Ojo con la excepción (d): habla de puentes **puntuales** (un anclaje, un tornillo). Un canto de losa, una viga o un pilar corrido son **lineales** y no caben ahí [I, lectura del texto; no hay criterio MINVU publicado que lo aclare].

### 3. Método de verificación (cómo se hace la memoria)
1. **Herramienta MINVU**: «Planilla para análisis de Condensaciones» DITEC V2026.04 (zip), basada en NCh1973, con base de datos de materiales con su resistencia al vapor (NCh2457) y de clima por comuna (temperatura media mínima de julio y su HR); integra U (NCh853:2021) y condensación; uso libre; analiza techos, muros y pisos ventilados, φ 1,0 y 0,8 y el Rsi de mobiliario [V, minvu.gob.cl/nueva-reglamentacion-termica y DITEC «Riesgo de condensación», nov-2025, leídos 28-nov-2026]. Hay además una planilla de análisis higrotérmico v2026.07.13 [V, misma página; I: no la abrí].
2. **Condensación superficial**: se calcula la temperatura de la cara interior en cada sección y se compara con la que da 100 % (u 80 %) de HR en la superficie. Es donde mandan los puentes térmicos (DITEC: el moho aparece «especialmente en puentes térmicos») [V, DITEC].
3. **Condensación intersticial** (método de Glaser simplificado de la NCh1973): perfil de temperatura y de presión de vapor capa por capa; si la presión de vapor supera la de saturación en una interfase, hay riesgo. DITEC ilustra el caso típico de **condensación entre el EPS y el muro de hormigón** [V, DITEC].
4. **Secciones típicas que pide la planilla** (ejemplos DITEC) [V]:
   | Sistema | Sección A | Sección B (puente térmico) |
   |---|---|---|
   | HA con EIFS | estuco / adhesivo+malla / EPS / adhesivo / HA | según el caso: pilar o viga sin el aislante del paño |
   | Albañilería con EIFS | EIFS / ladrillo | EIFS / mortero de pega |
   | Albañilería sin aislante | ladrillo | **pilar o viga de HA** |
   | Tabique de madera | fibrocemento / fieltro / lana de vidrio / polietileno / yeso cartón | ídem con **pino 2"x3"** en vez de lana |
   | Tabique de acero (SIP o placas) | fibrocemento / OSB / lana / yeso cartón ×2 | ídem con **perfil de acero** |

#### 3.4 Umbrales que se desprenden (cálculo propio, 1D) [I]
Con las condiciones de la Res. 1802 (19 °C y 75 %): presión de vapor interior ≈ 1,64 kPa; punto de rocío ≈ **14,5 °C**; con el criterio opcional de moho (80 %), la superficie debe quedar sobre ≈ **18,0 °C** [I, fórmula de Magnus; la NCh1973 puede usar otra expresión de saturación con diferencias de décimas].
| Comuna (Te) | Factor fRsi mínimo (φ = 1,0) | U máx. de la sección para no condensar, Rsi = 0,13 | Con Rsi = 0,25 (mobiliario) |
|---|---|---|---|
| Santiago (2,2 °C) | 0,73 | ≈ 2,1 W/m²K | ≈ 1,1 |
| Temuco (3,8 °C) | 0,70 | ≈ 2,3 | ≈ 1,2 |
| Puerto Montt (3,5 °C) | 0,71 | ≈ 2,3 | ≈ 1,2 |
Un muro o viga de HA de 15-20 cm **sin aislante** tiene U ≈ 3,4-3,8 W/m²K (λ HA ≈ 1,63 W/mK) [I]: **condensa en la superficie en cualquiera de esas comunas**. Por eso el pilar o la viga de HA sin aislar en una vivienda de albañilería, o el canto de losa sin aislar en un edificio de HA con EIFS en los paños, es el puente térmico que hace fallar la memoria. Con el criterio de moho (80 %) la exigencia sube a U ≈ 0,5 W/m²K en la sección: casi cualquier puente térmico sin corte falla [I]. Esto es una aproximación 1D: los encuentros (canto de losa, esquina) son 2D y una simulación tipo THERM puede dar otro resultado [I].

### 4. Dónde están los puentes térmicos en la vivienda chilena
| Punto | Tipo (CEV) | Por qué es crítico | Qué se espera ver en obra [I salvo cita] |
|---|---|---|---|
| **Losa en voladizo (balcón, terraza)** | P04 | La losa atraviesa la envolvente y sale al exterior; aleta de enfriamiento | Rotura de puente térmico (conector aislado) o aislante envolviendo el voladizo; la CEV solo reconoce mitigación si hay aislante ≥ 20 mm × 300 mm por la cara inferior, o por ambas caras (≥ 20 × 300 o ≥ 40 × 600 mm) [V, Manual CEV §6.2.5] |
| **Canto de losa / encuentro muro-losa** (edificio con EIFS) | P03 (losa interior que corta el aislante) | Si el EIFS se interrumpe en la franja de la losa o la cornisa, toda la línea queda fría | EIFS continuo por delante del canto; sin «cinta» de hormigón a la vista entre paños |
| **Viga y cadena de HA en albañilería** | Constructivo (sección B) | Sin aislante, U ≈ 3,5 W/m²K (§3.4) | Aislante exterior corrido sobre viga y cadena, o EIFS en todo el paño |
| **Pilar en fachada / machón** | Constructivo; P01 si está en esquina | Ídem; las esquinas salientes suman efecto geométrico | Aislante continuo que dé la vuelta a la esquina |
| **Dintel y jamba de ventana** | P05 | El marco y el vano son el encuentro más frío; la CEV pide posición de la ventana y si hay **retorno de la aislación** en el vano | Aislante que retorne en el vano hasta el marco; marco con RPT si es metálico [V CEV §6.7.1 para los parámetros; I para el detalle] |
| **Sobrecimiento** | Piso contra terreno (CEV lo calcula con NCh3117) | Puente térmico perimetral del primer piso | Aislante rotulado NCh2251 por el exterior hasta hombro de fundación o 30 cm bajo terreno [V, OGUC A.6] |
| **Alero, cornisa, marco que sobresale** | P04 (los aleros que son parte de la techumbre no cuentan) | Elemento que sale de la envolvente | Aislante que envuelva o corte [V CEV §6.2.5 para la regla del alero] |
| **Montantes de madera o acero en tabique** | Constructivo (va en el U, no en P01-P05) | El acero es el peor: corta la lana | Aislante exterior continuo (EPS o lana rígida) por fuera del perfil [I] |
| **Encuentro muro-techumbre (cielo)** | P01 | Si la lana del cielo no llega al muro, queda una franja fría en la esquina superior: el moho típico de dormitorio | Lana del cielo montada sobre la solera hasta encontrar el aislante del muro [I] |

### 5. Barrera de vapor: lo que dice el MINVU
- «Una barrera de vapor no siempre resuelve los problemas de condensación y no siempre es necesaria»; se reduce el riesgo con más R, la **ubicación del aislante**, el **orden de las capas** y barreras de vapor cuando corresponda [V, DITEC «Riesgo de condensación», conclusiones 5-6, nov-2025].
- Ejemplo oficial de solución sin barrera de vapor: la ficha de muros del PDA de Osorno (tabique con lana de vidrio + EPS continuo por fuera + fieltro) declara «Barrera al vapor de agua (No se considera)» y **prohíbe** el papel combinado con polietileno o cera en la lana, porque «al quedar en la cara superior del aislante» impide la salida del vapor [V, MMA PDA Osorno, Ficha Muros F7, 2016, leída 28-nov-2026].
- Programa de vivienda social: el itemizado técnico (Res. Ex. 557) pide barrera de vapor continua e hidrófugo exterior permeable al vapor [V, según `proyectos/vivienda-social.md`]. Regla práctica [I]: si el proyecto la tiene, va **en la cara caliente (interior) del aislante**, continua, traslapada y sellada en encuentros y perforaciones; la barrera **exterior** (fieltro, membrana hidrófuga) debe ser permeable al vapor.

## Cómo lo usa Alertín en obra
- **Antes de tapar** (placa interior, EIFS con malla, cielo), Alertín pide estas fotos, georreferenciadas por eje y piso, con fecha y sello de tiempo (ver `normativa/sello-tiempo-firma-avanzada-evidencia-obra.md`):
  1. Paño de muro con aislante colocado, **sin huecos** en cajas eléctricas, cortes de montante ni pasadas (una foto por paño y por fachada).
  2. **Cada canto de losa, viga y pilar de fachada** con el aislante o el EIFS continuo por delante (foto frontal + foto de canto con huincha mostrando espesor).
  3. **Voladizos y terrazas**: el conector de rotura de puente térmico o el aislante en cara inferior/superior con huincha de ancho y espesor (alimenta el P04 de la CEV).
  4. **Vanos de ventana**: retorno del aislante en dintel, jambas y alféizar antes del marco; sello marco-vano.
  5. **Sobrecimiento**: aislante por fuera, con la huincha mostrando que baja hasta el hombro de fundación o 30 cm bajo terreno, antes de rellenar.
  6. **Barrera de vapor**: lado (interior), traslapos, cinta en uniones y en cajas eléctricas; foto del rótulo del producto.
  7. **Encuentro cielo-muro**: lana del cielo llegando a la solera y tocando el aislante del muro.
  8. **Rótulos** de los aislantes (NCh2251, espesor, densidad) contra lo que dice la memoria y las EETT.
- **Preguntas que responde**: «¿Necesito memoria de condensación si uso una ficha LOSCAT?» (sí, la condensación siempre va por memoria NCh1973); «¿qué condiciones uso?» (Res. Ex. 1802: 19 °C / 75 %, exterior por comuna); «¿el canto de losa sin aislar pasa?» (en Santiago, a 1D, no); «¿qué es un P03?».
- **Alertas**: (a) detalle en planos distinto al de la sección B de la memoria → avisar a la ITO y al arquitecto; (b) aislante cortado en franja de losa; (c) polietileno o papel con cera en la cara exterior; (d) moho en esquinas o cantos en postventa → derivar a revisión de puente térmico y ventilación (`normativa/hermeticidad-ensayo-blower-door-nch3295.md`).

## Errores comunes y trampas
1. **Creer que la ficha LOSCAT cubre la condensación.** Cubre la U; la condensación va por memoria NCh1973 [V, OGUC 4.1.10 inc. 4].
2. **Calcular solo la sección A.** La Res. 1802 exige también la de menor R (puente térmico constructivo) [V].
3. **Usar la excepción del 10 % para puentes lineales.** Es para puentes **puntuales** [V texto; I alcance].
4. **Aislación discontinua en obra**: EPS recortado alrededor de vigas o cantos «porque no cabe», adhesivo que se mete entre planchas de EPS (DITEC: «cualquier adhesivo que se acumule entre las planchas creará puentes térmicos») y juntas sin traslapo del 50 % [V, MINVU-DITEC Estándares técnicos AT condominios DS 27, nov-2019]; lana de vidrio comprimida o corta que deja franjas sin aislar [I].
5. **Barrera de vapor en la cara fría** o lámina impermeable al vapor por fuera: atrapa el vapor contra el aislante, que se moja y pierde capacidad [V, OGUC num. 1 B «debe poder salir»; PDA Osorno F7; I: mecanismo].
6. **Barrera de vapor perforada** por cajas eléctricas, tornillos de cielo o pasadas sin sellar: el vapor entra por convección, que la NCh1973 **no** modela (su alcance excluye el movimiento de aire por rendijas) [V, alcance NCh1973:2014 en INN; I: consecuencia]. La memoria puede pasar y la obra condensar igual.
7. **Confundir P01-P05 con exigencias**: son categorías de medición de la CEV; los mínimos de mitigación del P04 (20 mm × 300 mm, etc.) son para que la CEV reconozca la mejora, no un mínimo OGUC [V, Manual CEV §6.2.5; I: no hay mínimo OGUC equivalente].
8. **Pensar que la ventilación arregla todo.** En postventa la condensación se suele resolver con extractores, «sobre ventilando y enfriando la vivienda»; el MINVU lo presenta como parche y gastó UF 550.000 en 2019-2020 en acondicionar 1.184 viviendas con patologías por condensación [V, DITEC «Riesgo de condensación», nov-2025].
9. **HR exterior irrelevante en lo superficial**: para la condensación superficial pesa la temperatura exterior; la HR exterior entra en el intersticial [I, física del método].
10. **Leer los datos climáticos del OCR de esta ficha como definitivos**: confirmar en el PDF de la Res. 1802 antes de firmar una memoria.

## Fuentes (URL, fecha de consulta)
1. OGUC (DS 47/1992 V. y U.), art. 4.1.10 inc. 1-4, num. 1 A, A.6, B y num. 2 B, LeyChile idNorma 8201, versión 2026-10-02 (XML obtxml): https://www.bcn.cl/leychile/navegar?idNorma=8201 (28-nov-2026). T1.
2. MINVU, Res. Ex. N° 1802 de 26-nov-2025, «Informa condiciones para cálculos de condensación según NCh1973 y otras normas relacionadas…», PDF escaneado leído por OCR: https://www.minvu.gob.cl/wp-content/uploads/2025/11/Condiciones-de-Calculos-Condensacion_Res.-Ex.-1802.pdf (28-nov-2026). T1.
3. MINVU-DITEC, «Riesgo de condensación. Análisis y cálculo. Actualización reglamentación térmica», nov-2025: https://www.minvu.gob.cl/wp-content/uploads/2025/11/Condensacion_DITEC.pdf (28-nov-2026). T1.
4. MINVU-DITEC, «Actualización RT: implicancias», nov-2025: https://www.minvu.gob.cl/wp-content/uploads/2025/11/Actualizacion-RT_DITEC.pdf (28-nov-2026). T1.
5. MINVU, página «Nueva reglamentación térmica» (planilla de condensaciones V2026.04, planilla higrotérmica v2026.07.13): https://www.minvu.gob.cl/nueva-reglamentacion-termica/ (28-nov-2026). T1.
6. MINVU, Manual Técnico para la Calificación Energética de Viviendas, versión 2025-08-18 (Res. Ex. 1.339/2025), §6.2.2-6.2.5, §6.4.2, §6.7.1, §11.2: https://www.calificacionenergetica.cl/media/2025.08.18-Manual-CEV.pdf (28-nov-2026). T1.
7. INN, catálogo NCh1973:2014 (y 2008 no vigente), NCh2457:2014, NCh853:2021 (solo metadatos): https://ecommerce.inn.cl/nch1973201445963 · https://ecommerce.inn.cl/nch2457201445951 · https://ecommerce.inn.cl/nch853202179509 (28-nov-2026). T1 metadatos.
8. MINVU, API del portal de normas técnicas oficiales (decretos anexos): https://normastecnicas-api.minvu.cl/api/normas (28-nov-2026). T1 índice.
9. MINVU-DITEC, «Estándar higrotérmico ZT F y G» (subsidio, 2023: condensación a < 76 % HR con la herramienta MINVU; continuidad del aislante): https://www.minvu.gob.cl/wp-content/uploads/2023/04/Estandar-higrotermico_ZT-FyG.pdf (28-nov-2026). T1.
10. MINVU-DITEC, «Estándares técnicos proyectos de acondicionamiento térmico en condominios DS 27», nov-2019 (procedimiento EIFS/SATE): https://www.minvu.gob.cl/wp-content/uploads/2026/07/Estandares_Tecnicos_Proyectos_AT_Condominios_DS_27_DITEC_NOV2019_FINAL.pdf (28-nov-2026). T1.
11. MMA, PDA Osorno, Ficha Muros F7 (2016): https://pdao.mma.gob.cl/wp-content/uploads/2020/11/Ficha-Muros-PDA-Osorno-F7.pdf (28-nov-2026). T1.
12. Muñoz, C.; Bobadilla, A., «Simulación y evaluación de puentes térmicos…», Revista de la Construcción (PUC) 11(2):92-111, 2012: http://www.redalyc.org/articulo.oa?id=127625512003 (28-nov-2026). T1 académico; usado solo como contexto (método THERM y cámara térmica).

**No verificado**: texto del DO de la Res. 1802 (no consultado por robots.txt); signo y valores de las comunas de zona I en el OCR; contenido de la planilla V2026.04 (no abierta); existencia de un catálogo MINVU de detalles constructivos de encuentros (no encontrado); valores ψ por defecto que usa la herramienta CEV para P01-P05.

## Temas nuevos que abrió esta ficha (para el backlog)
- `eifs-sate-ejecucion-control-obra`: procedimiento EIFS/SATE (arranque, adhesivo, traslapos, malla, anclajes), errores y fotos; fuentes MINVU DS 27 y fabricantes (vendedor).
- `rotura-puente-termico-voladizos-conectores`: conectores de losa en voladizo, cálculo ψ 2D (THERM, ISO 10211) y su uso en Chile.
- `humedad-moho-postventa-diagnostico`: diagnóstico en postventa (termografía, higrómetro, ventilación vs puente térmico) y responsabilidad Ley 20.016.
