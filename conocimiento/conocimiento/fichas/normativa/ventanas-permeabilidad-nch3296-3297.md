# Ventanas y puertas exteriores en la reglamentación térmica: U, % por orientación, clase de permeabilidad al aire (NCh3296/3297), certificados, instalación en obra y registro por vano
Área: normativa · Fecha: 2026-11-28 · Confianza: alta en las exigencias de la OGUC 4.1.10 (texto y Tablas 3, 9, 12 y 16 leídos en LeyChile, versión 2026-10-02) y en las reglas del LOSCAT ED14-2026; media en cómo se combinan las dos clasificaciones de la NCh3296 (inferido de fichas oficiales, no del texto de la norma); media-baja en el ensayo de agua en obra, que en Chile no tiene norma de terreno ni exigencia reglamentaria y se describe con fuentes extranjeras.

Cubre también el slug `permeabilidad-ventanas-nch3296-3297-obra`. **Es el delta** de otras fichas, que no se repiten acá:
- `normativa/hermeticidad-ensayo-blower-door-nch3295`: Tabla 7 (ach a 50 Pa por provincia), muestreo Tabla 8, quién ensaya, PDA del sur.
- `normativa/eficiencia-energetica-ley-21305` y `normativa/oguc-titulo-4-arquitectura` §7: Ley 21.305, DS 15, calendario, resumen de todas las exigencias del 4.1.10.
- `normativa/calificacion-energetica-viviendas-cev`: cómo entra la ventana a la CEV (factura, valor por defecto, ensayo a 100 Pa).
- `normativa/listado-oficial-comportamiento-fuego` §4: el LOSCAT como sistema (vigencias, resoluciones).
- `normativa/puentes-termicos-condensacion-nch1973`: puente térmico del vano (P05, retorno de la aislación en dintel, jambas y alféizar). Acá solo se nombra.

## En una frase
Desde los permisos ingresados el 28-nov-2025, toda ventana y puerta opaca exterior de vivienda tiene **tres exigencias distintas** en la OGUC 4.1.10: un **valor U** que limita el **% de superficie vidriada por orientación** (o un U ponderado muro-ventana), y una **clase mínima de permeabilidad al aire a 100 Pa** según la zona térmica (A sin exigencia; B-C clase 1; D-F clase 2; G-I clase 3). Esa clase se acredita con un ensayo de laboratorio NCh3297 clasificado según NCh3296 o con una ficha del Listado Oficial (LOSCAT). La clase mide la ventana cerrada en laboratorio, **no la junta entre el marco y el vano**. Esa junta la juzga el blower door de la vivienda terminada, y ahí es donde falla la obra.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Son tres exigencias, cada una con su papel.** (a) A.5: % máximo de ventanas por orientación según el U de la ventana (Tabla 3), o como alternativa en las zonas B-I el U ponderado muro-ventana Upvm (Tabla 5). (b) Tragaluces y ventanas de techo con inclinación ≤ 60° en las zonas B-I: U ≤ 3,6 W/m²K. (c) Letra C: clase final de permeabilidad al aire a 100 Pa, «igual o mayor» a la de la Tabla 9 [V, OGUC 4.1.10 num. 1 A.5 y C, LeyChile idNorma 8201 versión 2026-10-02, leído 28-nov-2026].
2. **Tabla 9 (vivienda), clase mínima a 100 Pa**: zona A «---» (sin exigencia) · B 1 · C 1 · D 2 · E 2 · F 2 · G 3 · H 3 · I 3. La tabla rige para los **complejos de puertas opacas y ventanas**, así que las puertas exteriores también llevan clase. La nota dice que las clases están definidas en la NCh3296 y corresponden a la «Clasificación final del elemento ensayado según la NCh3297» [V, Tabla 9 leída como imagen, LeyChile 2026-10-02].
3. **Mayor número = más hermética.** Una ventana clase 3 sirve en cualquier zona; una clase 1 solo en B-C [I, se deduce de «igual o mayor» de la Tabla 9 y de la escala de las fichas LOSCAT, ver §3].
4. **Dos caminos para acreditar la clase**: (1) Informe de Ensayo NCh3297 + clasificación NCh3296, emitido por un laboratorio con inscripción vigente en el Registro Oficial de Laboratorios de Control Técnico de Calidad de la Construcción (DS 10/2002 V. y U.); (2) un elemento inscrito en el **Listado Oficial de Soluciones Constructivas para Acondicionamiento Térmico** (LOSCAT) [V, OGUC 4.1.10 num. 1 C]. Para el **U** hay tres caminos: ensayo NCh3076/1-2 de un laboratorio del DS 10, memoria de cálculo NCh3137/1-2, o el LOSCAT [V, num. 1 A.5].
5. **La ficha del LOSCAT tolera ±10 % de superficie, pero solo para la clase.** El U de la ficha vale «sólo para el elemento descrito»; si cambia el tamaño, hay que acreditar el U de nuevo. Se pueden reordenar hojas fijas y móviles. Las fichas ensayadas en 2 × 2 m (± 5 cm) acreditan la clase también para ventanas más grandes, sin tope, si mantienen todo lo demás. Una ficha vencida no acredita [V, LOSCAT ED14-2026, puntos 1.4 y 1.6, leído 28-nov-2026].
6. **La NCh3297 no incluye la junta marco-vano.** Según el alcance publicado por el INN, la norma «no se aplica a las juntas entre el marco de ventana o de puerta y donde éstas se instalen» [V, ecommerce.inn.cl/nch3297201345941, 28-nov-2026]. Consecuencia en obra: una ventana clase 3 mal sellada al vano sigue siendo «clase 3» en el papel y aun así puede hacer fallar el blower door. La Tabla 7 excluye las ventanas como elemento, pero en el ensayo NCh3295 la vivienda se mide con las ventanas cerradas (solo se sellan los dispositivos de ventilación), así que **las fugas por la ventana y por su junta cuentan dentro de las ach** [V, títulos y nota de la Tabla 7; I, lectura conjunta].
7. **Cuánto pesan las ventanas en el blower door**: en ensayos del CITEC UBB en viviendas chilenas, las ventanas aportaron entre 0,5 y 2 ach a 50 Pa y las puertas entre 1,5 y 2,6. En viviendas de hormigón armado (envolvente hermética) llegaron a ser entre el 22 % y el 51 % de la infiltración total [V, Manual de hermeticidad CITEC UBB-DECON UC 2014, cap. 6]. Con un límite de 5 ach (Santiago, Concepción, Temuco), la ventana y la puerta se pueden comer la mitad del margen.
8. **El cambio de proveedor es el riesgo n.° 1.** La clase pertenece a una línea, una configuración, un tipo de cierre, felpas y burletes, y un tamaño (±10 %). Si adquisiciones cambia la ventana «equivalente», se pierde la acreditación de la clase y del U, y la CEV cambia (factura obligatoria) [V, LOSCAT 1.4; I, práctica].
9. **Estanqueidad al agua: la OGUC no la pide; las EETT sí deberían.** El 4.1.10 regula aire y calor, no agua. Las normas chilenas de agua son de laboratorio (NCh891 método, NCh888 requisitos básicos); no encontré una norma chilena de ensayo de agua **en obra**. La práctica que sirve es la prueba de manguera o de cámara sobre una ventana instalada de muestra, antes de la serie (ver §6).
10. **Educación, salud y hoteles**: el U máximo de la ventana es directo (Tabla 12: A 5,8 · B-D 3,6 · E-G 3,0 · H 2,4 · I 3,0 W/m²K) y la clase de permeabilidad usa la Tabla 16, con los mismos valores que la Tabla 9 [V, OGUC 4.1.10 num. 2, Tablas 12 y 16 leídas como imagen]. Los hoteles van por el num. 2 [V, num. 1 A.5 último inciso].

## Detalle técnico

### 1. Normas de ventanas: solo metadatos (catálogo INN)
| Norma | Título (español / inglés) | Publicación · páginas · estado | Para qué sirve | Marca |
|---|---|---|---|---|
| **NCh3296:2013** | Puertas y ventanas - Permeabilidad al aire - Clasificación / *Doors and windows - Air permeability - Classification* | 25-oct-2013 · 4 p. · Vigente · ICS 91.060.50 · $26.180 | Clasifica el resultado del ensayo NCh3297 de ventanas y puertas de cualquier material | [V, ecommerce.inn.cl/nch3296201345940] |
| **NCh3297:2013** | Puertas y ventanas - Permeabilidad al aire - Método de ensayo / *Doors and windows - Air permeability - Test method* | 25-oct-2013 · 8 p. · Vigente · $42.840 | Ensayo de laboratorio con presiones positivas y negativas sobre la ventana completamente armada; simula la ventana instalada según el fabricante; **excluye la junta marco-obra** | [V, ecommerce.inn.cl/nch3297201345941] |
| **NCh3076/1 y /2:2008** | Transmitancia térmica de ventanas y puertas por ensayo (caja caliente) | 2008 | Camino «ensayo» para el U | [V, códigos en el catálogo INN; I, contenido por el 4.1.10] |
| **NCh3137/1:2008 y /2:2018** | Comportamiento térmico de ventanas, puertas y contraventanas - Cálculo de transmitancia térmica (parte 1 generalidades, eq. ISO 10077-1:2006; parte 2 método numérico para marcos, 74 p., 24-oct-2018) | Vigente | Camino «memoria de cálculo» para el U; la DITEC publica una planilla de cálculo de U de ventanas (v2024.1.0) | [V, INN nch31372201866881; planilla en minvu.gob.cl/nueva-reglamentacion-termica] |
| **NCh888:2000** | Arquitectura y construcción - Ventanas - Requisitos básicos | 29-dic-1999 · 15 p. · Vigente | Requisitos generales de la ventana; trae su propia escala antigua de infiltración (60a, 30a, 10a, 7a), que **no** es la de la OGUC | [V, INN nch888200041938; escala según Manual de hermeticidad 2014, Tabla 6.1] |
| **NCh892:2001** | Arquitectura y construcción - Ventanas - Ensayo de estanquidad al aire | 6-dic-2000 · 8 p. · Vigente | Método de aire anterior (equivalente a UNE-EN 1026 según el Manual 2014); el 4.1.10 exige la NCh3297 | [V, INN nch892200144284; I, equivalencia según CITEC] |
| **NCh891:2000** | Arquitectura y construcción - Puertas y ventanas - Ensayo de estanquidad al agua | 29-dic-1999 · 10 p. · Vigente | Ensayo de agua **de laboratorio** | [V, INN nch891200041945] |
| **NCh890:2000** | Arquitectura y construcción - Ventanas - Ensayos de resistencia al viento | Vigente | Resistencia mecánica al viento | [V, catálogo INN, ficha relacionada] |
| **NCh2496:2000** | Arquitectura y construcción - Ventanas - Instalación en obra / *Windows - Setting in the building* | 28-jul-2000 · 24 p. · Vigente | La norma chilena de **instalación**; no la cita el 4.1.10 | [V, INN nch2496200041939] |

El INN indica «Visualización gratuita disponible en www.minvu.cl» para la NCh3296, NCh3297, NCh888, NCh890 y NCh3137/1 [V, catálogo INN]. No se leyó ni se copia el texto de ninguna NCh (derechos del INN).

### 2. Exigencias del 4.1.10 para la ventana de vivienda (texto vigente, versión LeyChile 2026-10-02)
| Exigencia | Qué dice | Cómo se acredita | Marca |
|---|---|---|---|
| % de ventanas por orientación (A.5, Tabla 3) | Por zona térmica (NCh1079) y por orientación (Norte, Oriente-Poniente, Sur y OGT cuando menos del 60 % del muro perimetral da al exterior), el % máximo de vanos sobre la superficie interior de los paramentos verticales **incluyendo medianeros** baja a medida que sube el U de la ventana. Si en una orientación hay ventanas con U distintos, **manda la de mayor U**. Las ventanas salientes cuentan con su desarrollo completo | Informe de cumplimiento por orientación + U por ensayo NCh3076, memoria NCh3137 o LOSCAT | [V, num. 1 A.5 y Tablas 3-4] |
| Alternativa Upvm (Tabla 5, zonas B-I) | U ponderado de muros y ventanas por orientación (aquí los medianeros **no** suman) y el muro igual cumple la Tabla 1 | Informe Upvm | [V] |
| Ventana de techo ≤ 60° (zonas B-I) | U ≤ 3,6 W/m²K | Igual que el U | [V] |
| Permeabilidad al aire (C, Tabla 9) | Clase final a 100 Pa ≥ Tabla 9 para puertas opacas y ventanas | Ensayo NCh3297/NCh3296 de un laboratorio del DS 10 o LOSCAT | [V] |

**Ejemplos de la Tabla 3** (% máximo Norte / Oriente-Poniente / Sur / OGT) [V, Tabla 3 leída como imagen y confirmada con la presentación DITEC «Estándar para puertas y ventanas»]:
| Zona | U ≤ 2,8 (DVH razonable) | U ≤ 4,0 | U ≤ 5,8 (vidrio simple, marco sin RPT) |
|---|---|---|---|
| A | 97 / 87 / 78 / 48 | 91 / 75 / 63 / 42 | 50 / 30 / 25 / 25 |
| D | 83 / 60 / 48 / 35 | 73 / 49 / 35 / 28 | 25 / 15 / 10 / 10 |
| E | 78 / 51 / 38 / 30 | 67 / 41 / 26 / 23 | 10 / 8 / 5 / 5 |
| F | 73 / 42 / 28 / 26 | 60 / 32 / 17 / 17 | 0 / 0 / 0 / 0 |
| H | 62 / 25 / 18 / 20 | 47 / 16 / 7 / 11 | 0 / 0 / 0 / 0 |
| I | 57 / 34 / 16 / 18 | 39 / 24 / 5 / 10 | 0 / 0 / 0 / 0 |

Lectura de obra: en las zonas F a I el vidrio simple queda en 0 % en todas las orientaciones, o sea, **prohibido** [V, Tabla 3]. En G-I con U ≤ 4,4 la fachada sur también queda en 0 % [V].

**Vigencia**: el MINVU comunicó que la reglamentación actualizada «comenzó a regir el 28 de noviembre de 2025» [V, Comunicado MINVU, nov-2025]. Para qué permisos aplica, ver `eficiencia-energetica-ley-21305` §7. **«4.1.10 versión 2026»**: la versión 2026-10-02 de LeyChile trae para ventanas el mismo texto del DS 15; lo nuevo de 2025-2026 son herramientas (planilla de U de ventanas, Res. Ex. 1802 de condensación) y la presentación de educación y salud (ene-2026). No encontré un cambio en las exigencias de ventanas en 2026 [V, minvu.gob.cl/nueva-reglamentacion-termica, 28-nov-2026; I, ausencia de cambio].

### 3. Cómo se lee una clase: dos resultados y una clase final
Las fichas oficiales informan **dos** caudales a 100 Pa y una clase final [V, LOSCAT ED14 y fichas de ventanas del PDA Osorno, MMA]:
- por **superficie total** de la ventana, en m³/(h·m²);
- por **longitud de junta de apertura**, en m³/(h·m).

Casos reales:
| Ficha | m³/h·m² | m³/h·m | Clase final | Fuente |
|---|---|---|---|---|
| LOSCAT 3.2.V.A.C.0.01, aluminio corredera 2 hojas móviles 1,4 × 2 m, DVH 4-10-4, sin RPT, U 3,7 | 5,30 | 2,76 | **3** | [V, LOSCAT ED14] |
| LOSCAT 3.2.V.A.C.0.02, igual en 1,6 × 2 m, U 3,7 | 4,60 | 1,31 | **3** | [V] |
| PDA Osorno 3.1.V.A.1, PVC proyectante 0,5 × 0,5 m, DVH 3-8-3, U 3,2 | 5,1 (clase 3) | 0,64 (clase 4) | **4** | [V, Fichas soluciones ventanas, MMA] |

Lectura: cuando las dos clasificaciones difieren en uno, la final queda en la más favorable. Esto calza con la regla de la EN 12207, en la que la clasificación chilena parece inspirada, pero **no lo pude confirmar en el texto de la NCh3296** [I]. Los umbrales exactos de cada clase están en la NCh3296 y no se transcriben acá.

Valores típicos de mercado medidos por el CITEC UBB (más de 300 ensayos, 2007-2013, m³/h·m² a 100 Pa): aluminio corredera de 2 hojas móviles entre 11,5 y 55,5; PVC corredera de 2 hojas móviles entre 6,8 y 14,8; PVC oscilobatiente entre 0,2 y 7. Orden de peor a mejor según la forma de abrir: abatir, corredera de 2 hojas móviles, guillotina, corredera de 1 fija y 1 móvil, proyectante, oscilobatiente. La calidad de fabricación pesa más que el material [V, Manual de hermeticidad 2014, §6.2, Tabla 6.3].

### 4. Certificación del fabricante: qué existe y qué no
- **No hay certificación obligatoria de la fábrica de ventanas** en el 4.1.10. Lo que se exige es un **informe de ensayo** del tipo de ventana (prototipo) emitido por un laboratorio con inscripción vigente en el DS 10/2002, o una ficha LOSCAT [V, OGUC 4.1.10]. El ensayo es de **tipo**, no de lote: no hay control de producción en fábrica exigido [I, no aparece en el texto].
- **Fichas LOSCAT de ventanas (ED14, may-2026)**: aluminio (código 3.2.V.A), madera (3.2.V.M) y PVC (3.2.V.P), abatibles, correderas, fijas, guillotina y proyectantes; unos 145 códigos distintos. Hay fichas **genéricas** (Institución DITEC) y **de marca** (Armapvc, DVP, Glasstech). En las fichas leídas, el ensayo de permeabilidad es del **CITEC UBB** y el U viene de una memoria NCh3137 de la DITEC [V, conteo propio con pdftotext sobre el LOSCAT ED14, puede faltar alguna ficha]. Cada ficha trae: tipo de apertura, vidrio (espesores, espaciador, gas), RPT sí o no, factor de marco, cierre, **despiches, felpas, topes y burletes**. Todo eso es parte de lo que se acredita [V].
- En las fichas de ventanas, la columna «Vigencia» del índice dice «NCh3137 - NCh3297», no una fecha, a diferencia de las fichas de muros y aislantes, que vencen en dic-2026, may-2029, etc. [V, índice LOSCAT ED14]. Qué vigencia tienen las fichas de ventanas **no está claro**: revisarlo con la DITEC antes de apoyarse en una ficha de marca [I].
- **Laboratorios**: la nómina del Registro DS 10 al 02-11-2026 trae en «Acondicionamiento ambiental» solo «Acondicionamiento térmico» (U. del Bío-Bío y DICTUC) [V, según `listado-oficial-comportamiento-fuego` §3]. Antes de aceptar un informe, verificar que el laboratorio y la especialidad estén vigentes **a la fecha del ensayo** [I].
- **Qué pedir al proveedor** (para la carpeta de recepción): informe de ensayo NCh3297/NCh3296 con N.° de informe, laboratorio y fecha, **de la misma línea, configuración, cierre y tamaño (±10 %)**, o el código LOSCAT; memoria o ensayo de U para el tamaño real; ficha técnica de sellos y burletes; planos de armado de la línea (el Manual 2014 pide que las perforaciones de desagüe y fijación vengan de fábrica) [V, LOSCAT 1.4; Manual 2014 §4.3.2].

### 5. Instalación en obra: sello perimetral, alféizar y precerco
La NCh2496:2000 es la norma chilena de instalación (solo metadatos). Las prácticas siguientes vienen de fuentes técnicas públicas, no de esa norma:

**Vano y precerco** (guía de un proveedor español de perfiles, referencia útil pero **(vendedor)** y con normativa española):
- Holgura perimetral entre marco y vano o precerco: entre **5 y 20 mm**; si es mayor, hay que recalcular la junta [V, Technoform, Guía de instalación de ventanas 2023 (vendedor)].
- Escuadría del precerco antes de fabricar la ventana: diferencia de diagonales ≤ 3 mm hasta 2 m, ≤ 5 mm de 2 a 3 m, ≤ 8 mm de 3 a 5 m; desplome ≤ 2 mm en perfiles < 2 m y ≤ 3 mm en perfiles mayores; alabeo ≤ ½ de la holgura [V, misma guía (vendedor)]. Para vanos, el Manual de Tolerancias CDT (G2) da ±5 mm (ver `industria-chile/manual-tolerancias-cdt-edificaciones`).
- **Medir el vano real después del precerco y antes de fabricar** [V, misma guía].
- Calzos de apoyo bajo el marco para que el peso no lo deforme ni lo tuerzan los tornillos; marco sin contacto rígido con el precerco [V, misma guía].

**Sello perimetral (marco-vano)**:
- La lógica de tres capas: **exterior** estanco al agua y abierto al vapor, **centro** aislante (espuma o banda autoexpansiva), **interior** hermético al aire [V, guía (vendedor), que exige sello exterior estanco con salida de vapor y relleno aislante; I, el sello interior hermético es la práctica de la hermeticidad, ver Manual 2014 §4.3.3].
- Ficha oficial de PDA Osorno (MMA): silicona neutra **por el exterior y por el interior** en todo el contorno marco-muro; superficie limpia, seca y sin polvo; aplicación entre **10 y 40 °C**, cordón continuo con pistola, terminado con espátula; con EIFS, el sello exterior va **después** del enlucido base, y con siding, después de los forros y contraforros [V, Ficha Hermeticidad PDA Osorno H2, MMA].
- Sellar o retapar **todas las perforaciones de fijación** del marco al precerco o vano [V, Manual 2014 §4.3.3].
- Si queda luz visible entre el vano y el marco, sellar con espuma expansiva, cinta u otro sello según el fabricante [V, Manual 2014 §4.3.3].

**Alféizar** (antepecho):
- Los despiches (drenajes) interiores y exteriores **no deben quedar alineados**: van desfasados y con deflector de aleta [V, Manual 2014 §4.3.2, fig. 4.13].
- La junta inferior es la más expuesta al agua. El alféizar exterior debe tener pendiente hacia afuera y botaguas o cortagotas, y el sello inferior no debe tapar los despiches [I, práctica constructiva; no encontré la cifra de pendiente en una fuente chilena pública].
- Retorno de la aislación en el vano: ver `normativa/puentes-termicos-condensacion-nch1973`.

**Ventana misma (antes de cerrar la partida)**:
- Burletes y felpas continuos, sin luz de un lado a otro; hojas que cierran sin forzar; cierres en su posición; en las correderas, topes estancos arriba y abajo (si la línea no los trae, se recomienda agregarlos) [V, Manual 2014 §4.3.2]. En las mediciones CITEC, agregar topes estancos de goma a una corredera de aluminio de 2 hojas móviles bajó su infiltración a 100 Pa de forma marcada (Manual 2014, tablas del cap. 8) [V, orden de magnitud; I, cifra exacta por ventana no transcrita].
- Felpas y burletes duran menos que la ventana (cerca de 10 años según Indalum, citado por el Manual) y deben poder reemplazarse; no deben encogerse más del 20 % [V, Manual 2014 §7.6 (cita de proveedor)].

### 6. Ensayo de estanqueidad al agua en obra
- **En Chile**: solo hay normas de laboratorio (NCh891, NCh888). No encontré una norma chilena de ensayo de agua en terreno ni una exigencia en el 4.1.10 [V, catálogo INN y texto OGUC; I, ausencia].
- **Lo que se usa afuera** (fuente T2, revista técnica de EE. UU.) [I, no leí las normas AAMA/ASTM]:
  - **AAMA 501.2**: chorro de manguera con boquilla calibrada sobre las juntas, con agua a 205-240 kPa (30-35 psi) en la entrada de la boquilla; un observador revisa el interior. Sirve para juntas y sellos, no reemplaza una prueba con presión.
  - **ASTM E1105**: cámara sobre la ventana instalada que crea diferencia de presión de aire mientras se rocía agua; procedimiento A (presión constante) o B (cíclica).
  - **AAMA 502**: usa la E1105 en terreno, con procedimiento B (cíclico), a **⅔ de la presión de agua con la que la ventana fue clasificada en laboratorio**, salvo que el proyecto diga otra cosa; la versión antigua dejaba la junta perimetral fuera de la cámara.
- **Recomendación para la obra** [I]: exigir en las EETT (1) una **ventana de muestra** instalada con el detalle real y probada con manguera (y con cámara si el edificio es alto o expuesto al viento) antes de liberar la serie; (2) un muestreo de pruebas de manguera por piso y por tipo de vano; (3) registro con foto y video del interior durante la prueba. Hacerlo **antes** de estucos interiores, pintura y cortinaje.

### 7. Errores típicos de instalación que hacen fallar el blower door
| Error | Por qué falla | Cómo se ve en obra | Marca |
|---|---|---|---|
| Sello solo por fuera (o solo espuma) | La junta marco-vano queda abierta al aire por dentro; la espuma cortada o con huecos no es barrera continua | Con humo o con la mano en preensayo se siente el chiflón por el contorno del marco | [V, ficha MMA pide sello interior y exterior; I, espuma] |
| Holgura grande rellenada a la rápida | Holgura > 20 mm o irregular: cordón discontinuo, sello que se desprende | Marco «flotando» con cuñas y espuma a la vista | [V, guía (vendedor); I] |
| Fijaciones sin sellar | Cada perforación del marco es un orificio al exterior | Cabezas de tornillo en el riel o el marco sin tapa ni sello | [V, Manual 2014] |
| Despiches alineados | El aire pasa directo de afuera hacia adentro por el riel | Agujeros de desagüe frente a frente | [V, Manual 2014] |
| Felpas o burletes discontinuos, cortos o mal calzados | Fuga por el traslapo y por los rieles de la corredera | Luz entre hoja y marco; felpa encogida en las esquinas | [V, Manual 2014] |
| Correderas sin topes estancos | Fuga por los extremos de los rieles | Rieles sin goma arriba y abajo | [V, Manual 2014] |
| Hoja descuadrada o cierre mal regulado | La hoja no comprime la junta | Hoja que hay que forzar para cerrar; cremona que no tira | [V, Manual 2014] |
| Ventana distinta a la ensayada | Otra línea, otro cierre o tamaño fuera de ±10 %: la clase no se mantiene | Etiqueta o perfil distinto al del código LOSCAT o del informe | [V, LOSCAT 1.4] |
| Precerco de madera con uniones abiertas o sin sellar a la albañilería | La fuga se corre del marco al precerco | Encuentro precerco-muro sin sello bajo el guardapolvo o la cornisa | [I] |
| Cajón de persiana o cortinero empotrado sin sellar | Comunica el interior con la cámara exterior | Tapa registrable sin burlete | [I] |
| Puerta exterior sin burlete inferior ni umbral | La puerta lleva clase (Tabla 9) y aporta 1,5-2,6 ach | Luz bajo la puerta | [V, Tabla 9; Manual 2014 cap. 6] |
| Ventanas sin cerrar con cremona en el ensayo | Se mide la ventana abierta | Operativo del día del ensayo | [I] |

### 8. Lo que Alertín fotografía y registra por vano (propuesta de protocolo, [I])
Un registro por vano, identificado con **código de vano = edificio-piso-depto-recinto-n.°** y enlazado al elemento IFC (`IfcWindow`/`IfcDoor` GlobalId) si hay modelo, con foto fechada y georreferenciada en cada hito:

| Hito | Foto o dato | Alerta de Alertín si... |
|---|---|---|
| 0. Antes de comprar | Código LOSCAT o N.° de informe NCh3297 (laboratorio, fecha), clase, U, tamaño ensayado | Clase menor que la Tabla 9 de la zona; tamaño real fuera de ±10 %; U que no cumple el % de la orientación; laboratorio no vigente en el DS 10 |
| 1. Vano listo | Vano con huincha: ancho, alto y diagonales; nivel del alféizar; pendiente del antepecho exterior | Diagonales o desplome fuera de tolerancia; vano mojado o sucio |
| 2. Precerco | Precerco fijado y su sello con el muro | Uniones abiertas; precerco descuadrado |
| 3. Ventana llegada | Etiqueta del fabricante y del DVH (espesores, espaciador); perfil (con o sin RPT) | Etiqueta distinta a la acreditada |
| 4. Fijación | Calzos, tornillos y su sello o tapa | Fijaciones sin sellar |
| 5. Relleno | Espuma o banda autoexpansiva continua en todo el perímetro | Huecos o espuma cortada sin sello |
| 6. Sello interior | Cordón continuo en todo el contorno (cuatro lados + esquinas) | Tramo sin cordón |
| 7. Sello exterior y alféizar | Sello exterior después del EIFS o de los forros; despiches libres y desfasados; botaguas | Sello sobre el despiche; despiches alineados |
| 8. Hoja y cierre | Felpas, burletes y topes; hoja cerrada sin luz | Luz visible; topes faltantes en correderas |
| 9. Prueba de agua (muestra) | Video del interior durante la prueba de manguera | Gota o mancha en el interior o en el alféizar |
| 10. Preensayo de aire | Foto o video de humo en el contorno con la vivienda en depresión | Humo que entra por el marco |
| 11. Recepción | Factura de la ventana por vivienda o lote (CEV), carpeta de acreditación | Falta la factura o el informe |

Con esto Alertín puede responder «¿qué vanos del piso 4 no tienen sello interior fotografiado?», «¿qué ventanas no calzan con el código LOSCAT de las EETT?» y avisar antes del blower door: «12 de 48 vanos del lote sin foto de sello interior; riesgo de rechazo de la muestra».

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «¿Qué clase de ventana necesito en Temuco / Coyhaique / La Serena?» → busca la zona térmica de la comuna (NCh1079, tabla de comunas MINVU) y responde con la Tabla 9; avisa que en las áreas con PDA manda el Plan, que puede pedir más (p. ej. PDA Coyhaique: estanqueidad al viento 7 m³/(h·m²) a 100 Pa) [V, OGUC 4.1.10 inc. 2; Coyhaique según `hermeticidad-ensayo-blower-door-nch3295`].
- «El proveedor ofrece una ventana más barata, ¿sirve?» → compara clase, U, línea, cierre, tamaño ±10 % y vigencia de la ficha; avisa al evaluador CEV si cambia.
- «¿Cuánto vidrio puedo poner al sur con U 2,8 en zona D?» → 48 % de la superficie interior de los paramentos de esa orientación, medianeros incluidos (Tabla 3).
- «¿Por qué falló el blower door si las ventanas son clase 3?» → porque la clase no cubre la junta marco-vano; revisa el registro por vano (§8) y los errores de §7.
- Alerta de compra: «Ventana corredera de aluminio con vidrio simple en zona F: 0 % permitido».
- Alerta de recepción: falta el informe NCh3297 o el código LOSCAT de una puerta exterior (también lleva clase).

## Errores comunes y trampas
- **Creer que la clase de la ventana garantiza el blower door.** La NCh3297 excluye la junta con el vano [V, INN].
- **Confundir escalas**: la NCh888:2000 tiene clases 60a/30a/10a/7a (más bajo = mejor) y la NCh3296 tiene clases numeradas en que **más alto = mejor**. El 4.1.10 usa la NCh3296 [V, Manual 2014 Tabla 6.1; OGUC Tabla 9].
- **Confundir permeabilidad (ventana, laboratorio, 100 Pa, m³/h·m² o m³/h·m) con infiltración (vivienda, terreno, 50 Pa, ach)** [V, OGUC 4.1.10 C].
- **Usar el U de la ficha LOSCAT para otro tamaño**: la tolerancia del ±10 % vale solo para la clase [V, LOSCAT 1.4].
- **Olvidar las puertas opacas**: la Tabla 9 también les exige clase, además de su U (zonas B-I) [V].
- **Medianeros**: suman al paramento en la Tabla 3 y no suman en el Upvm [V, A.5].
- **Contar un tragaluz como ventana de muro**: con inclinación ≤ 60° tiene un U máximo propio de 3,6 en B-I [V].
- **«Certificado del fabricante» sin laboratorio**: una declaración comercial no acredita; tiene que ser un informe de un laboratorio con inscripción DS 10 vigente o una ficha LOSCAT [V, OGUC 4.1.10].
- **Sellar con silicona acética sobre aluminio o mortero**: las fichas oficiales piden silicona **neutra** [V, ficha MMA H2].
- **Aplicar el sello exterior antes del revestimiento final**: queda tapado o cortado por el EIFS o los forros [V, ficha MMA H2].

## Incertidumbres / no verificado
- Umbrales numéricos de cada clase de la NCh3296 y regla exacta para combinar las dos clasificaciones: inferidos de fichas oficiales; no se leyó la norma.
- Vigencia de las fichas de ventanas del LOSCAT (el índice no da fecha).
- Si el Registro DS 10 tiene otros laboratorios con ensayo NCh3297 además del CITEC UBB y DICTUC.
- Pendiente mínima del alféizar y detalle de la NCh2496: no leídos.
- Requisitos AAMA/ASTM de agua en terreno: tomados de una revista técnica (T2), no de las normas.

## Fuentes (URL, fecha de consulta)
1. OGUC (DS 47/1992 V. y U.), art. 4.1.10 num. 1 A.5, C y D; num. 2 A.5 y C; Tablas 3, 4, 5, 7, 9, 12 y 16 (imágenes en el XML), LeyChile idNorma 8201, versión 2026-10-02: https://www.bcn.cl/leychile/navegar?idNorma=8201 (XML `leychile.cl/Consulta/obtxml?opt=7&idNorma=8201`, 28-nov-2026). T1.
2. INN, catálogo (solo metadatos): NCh3296:2013 https://ecommerce.inn.cl/nch3296201345940 · NCh3297:2013 https://ecommerce.inn.cl/nch3297201345941 · NCh888:2000 https://ecommerce.inn.cl/nch888200041938 · NCh891:2000 https://ecommerce.inn.cl/nch891200041945 · NCh892:2001 https://ecommerce.inn.cl/nch892200144284 · NCh2496:2000 https://ecommerce.inn.cl/nch2496200041939 · NCh3137/2:2018 https://ecommerce.inn.cl/nch31372201866881 (28-nov-2026). T1.
3. MINVU-DITEC, «Estándar para puertas y ventanas», presentación de la actualización RT: https://www.minvu.gob.cl/wp-content/uploads/2025/11/Puertas-y-Ventanas_DITEC-1.pdf (28-nov-2026). T1.
4. MINVU, página «Nueva reglamentación térmica» (planilla de U de ventanas v2024.1.0, zonificación, presentaciones): https://www.minvu.gob.cl/nueva-reglamentacion-termica/ (28-nov-2026). T1.
5. MINVU, «Qué debes saber sobre la actualización de la Reglamentación Térmica chilena» (comunicado): https://www.minvu.gob.cl/wp-content/uploads/2025/11/COMUNICADO-R-TERMICA.pdf (28-nov-2026). T1.
6. MINVU-DITEC, LOSCAT ED14-2026 (Res. Ex. 1.403/2026), puntos 1.3-1.6 y Título III: https://www.minvu.gob.cl/wp-content/uploads/2026/04/LOSCAT_E14_MAYO_2026.pdf (28-nov-2026, pdftotext). T1.
7. Ministerio del Medio Ambiente, PDA Osorno, «Fichas soluciones ventanas»: https://pdao.mma.gob.cl/wp-content/uploads/2020/11/Fichas-soluciones-ventanas.pdf (28-nov-2026). T1.
8. Ministerio del Medio Ambiente, PDA Osorno, «Ficha Hermeticidad H2 (ventanas en albañilería y HA)»: https://pdao.mma.gob.cl/wp-content/uploads/2020/11/Ficha-Hermeticidad-PDA-Osorno-H2.pdf (28-nov-2026). T1.
9. CITEC UBB y DECON UC, Manual de hermeticidad al aire de edificaciones (2014), caps. 4, 6 y 7.6: https://construccionsustentable.uc.cl/images/Documentos/Manual_de_hermeticidad_al_aire_de_edificaciones.pdf (28-nov-2026). T1-T2 (académico).
10. Technoform, «Guía de instalación de ventanas» 2023 (España, **vendedor**): https://www.technoform.com/sites/default/files/2023-07/guia_de_instalacion_de_ventanas_2023.pdf (28-nov-2026). T2 con conflicto de interés.
11. The Construction Specifier, «Referencing and specifying fenestration field-testing» (AAMA 501.2, 502, ASTM E1105): https://www.constructionspecifier.com/referencing-and-specifying-fenestration-field-testing/4/ (28-nov-2026). T2.

## Temas nuevos que abrió esta ficha (para el backlog)
- `instalacion-ventanas-nch2496-sellos-obra`: protocolo de instalación con la NCh2496 (si Rodrigo consigue la visualización en MINVU), sellos por material de muro (hormigón, albañilería, liviano) y pendiente del alféizar.
- `ensayo-agua-ventanas-terreno-aama-502`: protocolo de prueba de manguera y de cámara para obras chilenas, presiones según la zona de viento (NCh432) y criterio de aceptación.
- `zonificacion-termica-nch1079-comunas`: tabla de comuna → zona térmica A-I (PDF de comunas MINVU) para que Alertín resuelva la Tabla 3 y la Tabla 9 sin preguntar.
