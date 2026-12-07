# Terremoto 27F (2010): desempeño de edificios de hormigón armado, lecciones y cambios normativos
Área: industria-chile · Fecha: 2026-11-27 · Confianza: media-alta (decretos y reporte MINVU leídos en la fuente; papers por resumen y metadatos con DOI verificado en Crossref/OpenAlex; las cláusulas del DS 60 se leyeron por OCR de las imágenes que publica LeyChile)

Autor: investigación asistida por IA (para Alertín). Convención: **[V]** leído en la fuente primaria; **[I]** inferido o secundario.
Esta ficha **no** repite el mapa de normas sísmicas vigentes (NCh 433, DS 61, NCh433:2026, NCh 2369, RPCE): eso está en `fichas/normativa/nch433-sismica-metadatos.md`. Tampoco cubre el plan habitacional (ver `reconstruccion-vina-2024`). Acá va **qué falló, qué se aprendió y qué cambió por eso en el hormigón armado**, y cómo se traduce en obra.

## En una frase
El 27F (27-feb-2010, Mw 8,8) mostró que los edificios chilenos de muros de hormigón armado, en general, se portaron bien, pero un grupo chico de edificios nuevos de mediana altura sufrió fallas frágiles en la base de muros delgados con **bordes sin confinar**, cargas axiales altas y discontinuidades (el caso extremo fue el **colapso del Alto Río** en Concepción); la respuesta normativa fue el **DS 60 (hormigón armado) y el DS 61 (diseño sísmico) de 2011**, que exigen, entre otras cosas, **doble malla en todo muro sísmico, carga axial ≤ 0,35 f'c·Ag, elementos de borde de al menos 300 mm de espesor, estribos y trabas con ganchos de 135° y espaciamientos máximos de 200 mm** en bordes.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **El evento**: 27-feb-2010, 3:34 h, Mw 8,8, más de 120 s de sacudida en algunas zonas, epicentro ~105 km al NNE de Concepción [V, NIST GCR 14-917-25, cap. 1.3]. MINVU: más de 230 comunas en 7 regiones, **525 fallecidos y 52 desaparecidos**, más de 350 mil construcciones dañadas, pérdidas estimadas en **18 % del PIB** [V, MINVU Reporte 27F, avance al 28-feb-2023].
2. **Cuántos edificios altos fallaron**: cerca del **2 % de los edificios de hormigón armado de más de nueve pisos** tuvo daño estructural importante [V, Alarcón et al. 2015, resumen]. El **Alto Río (15 pisos, Concepción)** fue el único edificio moderno de hormigón armado de más de diez pisos que colapsó [V, Deger y Wallace 2015, resumen].
3. **Dónde y por qué falló**: el daño se concentró en los **dos primeros pisos y el primer subterráneo**, típicamente junto a **irregularidades verticales** (muros que cambian o se cortan entre pisos) [V, Jünemann et al. 2015]. Patrón repetido: el muro empieza a fallar en el **borde comprimido sin confinar** y la falla se propaga al alma; también corte en segmentos de muros perforados y daño en losas de acople [V, Westenenk et al. 2012].
4. **Detalles de armadura que se vieron en los muros dañados**: borde sin estribos cerrados o con estribos muy separados (p. ej., 200 mm), armadura horizontal a 200 mm, **ganchos de 90°** que se abrieron al saltar el recubrimiento, pandeo de barras verticales [V, NIST GCR 14-917-25 cap. 2, citando a Massone et al. 2012]. En muros de 150-200 mm, perder ~20 mm de recubrimiento por lado es perder ~25 % del espesor [V, ídem].
5. **Qué cambió**: tras el DS 117 y DS 118 de urgencia (2010), el MINVU dictó el **DS 61** (diseño sísmico, suelos por Vs30) y el **DS 60** (hormigón armado = ACI 318S-08 con adecuaciones chilenas), ambos del 2-nov-2011, DO 13-dic-2011, con un panel de expertos de universidades, CChC, ICH, Achisina y oficinas de cálculo [V, considerandos del DS 60 y DS 61]. Ley 20.703 (DO 5-nov-2013) creó los registros nacionales de **revisores de cálculo estructural** y de **ITO** [V, LeyChile]. Detalle del DS 61 y del RPCE: ver `nch433-sismica-metadatos`.
6. **Para el jefe de obra, en una línea**: los bordes de muro son la zona crítica; **lo que el calculista detalló en el borde (estribos cerrados, trabas, ganchos de 135°, espaciamiento, empalmes) se construye exacto y se recibe con protocolo antes de hormigonar**, porque ahí fue donde los edificios del 27F fallaron.

## Detalle técnico

### 1. Desempeño de edificios de muros: lo que dice la literatura (con DOI)
| Hallazgo | Fuente | Marca |
|---|---|---|
| Chile adoptó en 1996 NCh433.Of96 (enfoque similar a ASCE 7) y un código de hormigón basado en ACI 318-95; el daño se correlaciona con **carga axial alta en muros, bordes sin detallar y muros con alas (T, L)** | Wallace, Massone, Bonelli, Dragovich 2012, *Earthquake Spectra* 28(S1):281-299, doi:10.1193/1.4000047 | [V, resumen] |
| 8 edificios de muros de Concepción con daño severo: fallas que parten en **bordes comprimidos no confinados**; corte en muros perforados; daño en columnas, vigas y losas de acople; en la mayoría, < 10 % de los elementos resistentes se dañó (los edificios no redistribuyeron) | Westenenk, de la Llera, Besa, Jünemann et al. 2012, *Earthquake Spectra* 28(S1):257-280, doi:10.1193/1.4000037 | [V, resumen] |
| Base de 43 edificios (36 dañados): daño en pisos 1-2 y primer subterráneo, junto a irregularidades verticales; las variables más asociadas al nivel de daño fueron **la región y el tipo de suelo de fundación**; la mayoría eran edificios **nuevos de mediana altura** | Jünemann, de la Llera, Hube, Cifuentes, Kausel 2015, *Engineering Structures* 82:168-185, doi:10.1016/j.engstruct.2014.10.014 | [V, resumen] |
| ~2 % de los edificios de HA de más de 9 pisos con daño importante; muros con carga axial relativamente alta, mucha armadura vertical y **armadura transversal insuficiente**, lo que comprometió la ductilidad | Alarcón, Hube, Jünemann, de la Llera 2015, *Bulletin of Earthquake Engineering* 13(4):1119-1139, doi:10.1007/s10518-015-9727-0 | [V, resumen] |
| Principios de los cambios al código de hormigón chileno post 27F (enfoque por desplazamiento para detallar bordes) | Massone 2013, *Engineering Structures* 56:1335-1345, doi:10.1016/j.engstruct.2013.07.013 | [I, solo título y metadatos; resumen cerrado por el editor] |
| Prácticas chilenas: muros de 200 mm hasta ~16 pisos y 250 mm hasta ~25 pisos, dos mallas; normas chilenas sin exigencia de bordes confinados hasta 2010 por el buen desempeño histórico de sistemas redundantes de muros | NIST GCR 14-917-25 (2014), cap. 1.2.2, citando a Cowan et al. 2011 | [V, T1-T2: informe técnico de un organismo de EE. UU.] |

### 2. Alto Río (Concepción): el caso emblemático
- **Qué era**: edificio residencial de 15 pisos sobre 2 subterráneos, terminado en 2009 (diseño 2007), con muros de HA que ocupaban cerca del **7 % de la planta**, diseñado con la norma sísmica de 1996 [V, Song, Pujol, Lepage 2012, doi:10.1193/1.4000036; NIST GCR 14-917-25 tabla 1-2].
- **Cómo falló**: los muros del primer piso fallaron y el edificio **volcó entero** [V, Song et al. 2012, resumen].
- **Causas probables según el análisis no lineal**: falla por flexocompresión en el borde del alma de muros en T **bajo discontinuidades** del lado oriente; daño por corte en los muros del pasillo central del primer nivel; y fractura por tracción y **falla de empalmes** de la armadura de borde y alma al nivel del terreno en el lado poniente [V, Deger y Wallace 2015, *Earthquake Spectra* 31(3):1397-1425, doi:10.1193/060812eqs209m, resumen].
- **Consecuencia judicial**: el Tribunal de Juicio Oral en lo Penal de Concepción (dic-2013) condenó al ingeniero calculista y a tres ejecutivos de la inmobiliaria como autores de **ocho cuasidelitos de homicidio** y cuasidelitos de lesiones, con remisión condicional, más indemnizaciones civiles; cuatro imputados fueron absueltos [V, T2, Cooperativa 11-dic-2013]. No se revisó si hubo recursos posteriores [sin verificar]. Lección práctica: la responsabilidad del calculista y de la empresa es real y personal (LGUC art. 18, ver `ley-20016-responsabilidad-calidad`).
- Otros edificios estudiados por NIST: Alto Huerto, Centro Mayor, O'Higgins (colapso parcial en discontinuidades), Plaza del Río A (aplastamiento y pandeo de barras en bordes), todos en Concepción; Marina del Sol (Viña del Mar) y Mongolio (Santiago) [V, NIST GCR 14-917-25 tabla 1-2]. Esta ficha no evalúa responsabilidades de esos edificios.

### 3. Qué cambió el DS 60/2011 en muros (texto público del decreto, explicado) [V, DS 60 art. 3.º, leído por OCR de las imágenes de LeyChile idNorma 1034100, 27-nov-2026]
El DS 60 adopta el ACI 318S-08 con adecuaciones. Las que tocan directamente las lecciones del 27F:
| Cláusula (numeración ACI) | Qué exige el DS 60 | Lección del 27F que responde |
|---|---|---|
| 21.1.1.2 | Todo el territorio se considera de elevado riesgo sísmico; toda estructura de HA va a **Categoría de Diseño Sísmico D** del ACI | No hay zonas «tranquilas» para detallar menos |
| 21.1.4.7 | Muros estructurales ordinarios solo en estructuras de hasta 5 pisos diseñadas con R o Ro ≤ 4 | Sobre eso, muros especiales con detallamiento dúctil |
| 21.1.5.2 | Barras de pórticos y **bordes de muro**: NCh 204 A630-420H o ASTM A706M; A440-280H y A560-350H solo si la fluencia real no supera la nominal en más de 125 MPa | Controlar la sobrerresistencia del acero |
| R 12.14.3.2 | Empalmes mecánicos: resistencia ≥ 1,4 fy nominal (en vez de 1,25) o 1,15 fy real; ensayo AC 133 | Las barras chilenas tienen fy real muy sobre el nominal |
| 21.6.4.2 | **Estribos y trabas con ambos extremos doblados ≥ 135°** | Ganchos de 90° que se abrieron |
| 21.9.1.1 | Muros especiales delgados (relación espesor/altura libre menor a 1/16, según la lectura OCR) deben diseñarse considerando la inestabilidad | Pandeo fuera del plano de muros delgados |
| 21.9.2.2 | **Todo muro resistente a sismo con al menos dos capas de armadura** (doble malla) | Estabilidad fuera del plano y mejor confinamiento |
| 21.9.2.3 (e) | Verificación de empalmes en el núcleo confinado de zonas críticas cuando la cuantía es alta o el recubrimiento es chico | Falla de empalmes en la base |
| 21.9.2.4 | Diámetro de barra longitudinal del borde ≤ 1/9 de la menor dimensión del borde; diámetro del estribo ≥ 1/3 del de la barra que sujeta | Barras gruesas que pandean |
| 21.9.5.2 | Secciones compuestas (L, T, C) se verifican con la sección completa y toda su armadura (o ancho efectivo de ala) | Muros con alas mal evaluados |
| 21.9.5.3 | **Carga axial máxima Pu ≤ 0,35 f'c·Ag** | Muros con carga axial alta |
| 21.9.5.4 | Muros con H/lw ≥ 3: capacidad de curvatura > demanda; **deformación unitaria del hormigón en la fibra más comprimida ≤ 0,008** | Aplastamiento frágil del borde |
| 21.9.6.2 y 21.9.6.4(a) | Elementos de borde según la demanda de desplazamiento de diseño del edificio (el DS no exige el mínimo 0,007 del ACI en la ecuación 21-8) | Detallar por desplazamiento real |
| 21.9.6.4(c) | Espaciamiento de estribos en bordes ≤ la mitad de la menor dimensión del borde; separación horizontal entre barras sujetas ≤ mín(200 mm; mitad del espesor del borde) | Bordes con estribos muy separados |
| 21.9.6.4(f) | **Espesor del elemento de borde ≥ 300 mm**; largo confinado ≥ espesor del muro | Bordes de 150-200 mm que se aplastaron |
| 21.9.6.5(a) | Bordes sin elemento especial: si la cuantía > 2,8/fy, estribos según 21.6.4.2 con espaciamiento ≤ 200 mm; en zonas críticas donde la armadura puede fluir, ≤ mín(6 db; 200 mm) | Pandeo de barras en bordes «no especiales» |

Nota: la lectura es por OCR de imágenes; antes de usar un valor en una decisión, confirmarlo en el PDF del DS 60 del MINVU o con el calculista [V con salvedad].

### 4. Línea de tiempo normativa y legal post 27F
| Fecha | Hito | Marca |
|---|---|---|
| 27-feb-2010 | Terremoto y tsunami | [V] |
| 28-may-2010 | Ley 20.444: Fondo Nacional de la Reconstrucción e incentivos tributarios a donaciones | [V, LeyChile, fecha de publicación] |
| 12-jun-2010 | DE 406: se oficializa la NCh 433 Of.1996 mod. 2009 | [V, vía ficha `nch433-sismica-metadatos`] |
| 2010 | DS 117 (sísmico) y DS 118 (hormigón) de urgencia | [V, considerandos DS 60/61] |
| 13-dic-2011 | DO de DS 60 y DS 61 (promulgados 2-nov-2011), derogan DS 118 y DS 117 | [V, LeyChile] |
| 4-may-2012 | Ley 20.582: modifica normas de urbanismo y construcción para favorecer la reconstrucción | [V, LeyChile, título y fecha; contenido no revisado] |
| 5-nov-2013 | Ley 20.703: registros nacionales de ITO y de revisores de cálculo estructural; sanciones al revisor que no revisa cálculo o mecánica de suelos | [V, LeyChile] |
| 10-ago-2026 | NCh433:2026 oficial; rige ~10-feb-2027 | [V, ver ficha `nch433-sismica-metadatos`] |

**Corrección al encargo**: la **Ley 20.389 no es una ley post 27F**: es de oct-2009 (DO 24-oct-2009) y faculta a Bomberos para inspeccionar condiciones de seguridad de edificaciones [V, LeyChile]. No tiene relación con el diseño sísmico.

### 5. Plan de reconstrucción MINVU (solo cifras de contexto) [V, MINVU Reporte 27F, avance al 28-feb-2023]
- **224.031 soluciones habitacionales vigentes**, 223.960 ejecutadas (99,97 %), 71 en ejecución; por región, Biobío 67.549, Maule 54.386, RM 35.509, O'Higgins 26.787, Ñuble 20.858, Valparaíso 13.986, Araucanía 4.956.
- Escala ciudad: 109 iniciativas PRES (107 ejecutadas) y 111 PRU (todas terminadas).
- No encontré un reporte MINVU posterior a feb-2023 [sin verificar]. Las cifras fueron discutidas por organizaciones de damnificados en 2013 [I, T2, CIPER]. El detalle de política habitacional va en `reconstruccion-vina-2024` y `plan-emergencia-habitacional`.

## Cómo lo usa Alertín en obra
- **Preguntas que responde**: «¿por qué el calculista pide bordes de 30 cm si el muro es de 20?» (DS 60 21.9.6.4(f)); «¿puedo hacer el gancho del estribo a 90° porque no cabe?» (no: 135° en ambos extremos, 21.6.4.2); «¿puedo armar un muro con una sola malla?» (no si resiste sismo, 21.9.2.2); «¿qué pasó con el Alto Río?»; «¿dónde se concentra el daño en un edificio de muros?» (pisos 1-2 y primer subterráneo, junto a discontinuidades).
- **Alertas que puede dar**: estribos con ganchos de 90° en bordes de muro; espaciamiento de estribos en borde > 200 mm o mayor a lo indicado en plano; empalmes de barras de borde concentrados en la base sin lo especificado; recubrimiento excesivo en muros delgados (reduce el núcleo confinado); vanos nuevos o muros cortados en obra bajo pisos superiores (discontinuidad vertical) sin visación del calculista y del RPCE; acero sin certificado de calidad para bordes (A630-420H).
- **Checklist de recepción de armadura en muro de borde** (antes de hormigonar, con protocolo firmado por ITO; ver `control-calidad-protocolos`): diámetro y número de barras verticales del borde según plano; estribos cerrados y trabas, ganchos de 135°, espaciamiento según plano en la zona crítica; largo del elemento de borde; doble malla; empalmes en la ubicación y longitud especificadas; separadores que aseguren el recubrimiento del plano, ni más ni menos.
- **Límite**: Alertín explica y alerta; **no** calcula ni decide si un muro necesita elemento de borde. Eso es del calculista y del RPCE.

## Errores comunes y trampas
- Creer que «los edificios chilenos colapsaron en el 27F»: el daño importante afectó a ~2 % de los edificios altos de HA; el problema fue concentrado y frágil, no generalizado [V, Alarcón et al. 2015].
- Creer que el problema fue que la norma sísmica pedía poca fuerza: NIST concluye que el corte basal de diseño chileno era casi igual al de EE. UU.; la diferencia estaba en el **confinamiento de bordes**, las vigas de acople y las irregularidades [V, NIST GCR 14-917-25 cap. 1.2.1].
- Tratar el gancho de 90° o un estribo más espaciado como «detalle menor»: fue uno de los detalles comunes en muros dañados.
- Cortar o perforar un muro en obra (ducto, puerta) sin consultar: las discontinuidades verticales concentraron el daño y aparecen en las causas del Alto Río.
- Citar la «Ley 20.389» como ley de la reconstrucción: es de Bomberos (2009).
- Usar las cifras de daño o de subsidios como si fueran de hoy: las de MINVU están fechadas al 28-feb-2023.
- Repetir el número de muertos del Alto Río sin fuente: la sentencia (según prensa) da ocho cuasidelitos de homicidio; el número exacto de víctimas no se confirmó en una fuente primaria.

## Verificación adversarial
| Conclusión | Fuente que contradice o matiza | Resolución |
|---|---|---|
| DS 60 exige borde ≥ 300 mm y Pu ≤ 0,35 f'c·Ag | Lectura por OCR; búsquedas web no lo confirmaron en texto | El OCR de la imagen oficial de LeyChile es legible y coherente con el comentario R 21.9.5.3; se marca [V con salvedad] y se pide confirmar en el PDF antes de decidir |
| Alto Río fue el único colapso total de un edificio moderno de HA > 10 pisos | O'Higgins (21 pisos) tuvo **colapso parcial** (NIST tabla 1-2) | Se mantienen ambos: colapso total solo Alto Río; parcial, O'Higgins |
| ~2 % de edificios > 9 pisos con daño importante | Jünemann et al. trabajan con una base de 36 edificios dañados (número absoluto, no proporción) | Son compatibles: uno es un conteo de casos estudiados y el otro una proporción del parque de más de 9 pisos |
| 525 fallecidos | Las cifras de víctimas se fueron ajustando en los años posteriores [I, no contrastado aquí] | Se usa la cifra MINVU fechada al 28-feb-2023 (525 + 52 desaparecidos) y se cita con su fecha |

## Fuentes (consultadas 2026-11-27)
1. DS 60 (V. y U.) 2011, LeyChile idNorma 1034100 (art. 3.º en imágenes dto60-3-*.jpeg, leídas por OCR) — https://www.bcn.cl/leychile/navegar?idNorma=1034100
2. DS 61 (V. y U.) 2011, LeyChile idNorma 1034101 — https://www.bcn.cl/leychile/navegar?idNorma=1034101
3. MINVU, Reporte WEB 27F 2010, avance al 28-feb-2023 — https://www.minvu.gob.cl/wp-content/uploads/2019/04/Reporte-WEB-27F-2010-febrero-2023.pdf
4. NIST GCR 14-917-25, *Recommendations for Seismic Design of Reinforced Concrete Wall Buildings Based on Studies of the 2010 Maule, Chile Earthquake* (NEHRP Consultants JV, 2014) — https://nehrp.gov/pdf/GCR%2014-917-25_RecommendationsforRCWallBuildings_std.pdf
5. Song, Pujol, Lepage (2012), doi:10.1193/1.4000036
6. Wallace, Massone, Bonelli, Dragovich (2012), doi:10.1193/1.4000047
7. Westenenk et al. (2012), doi:10.1193/1.4000037
8. Jünemann et al. (2015), doi:10.1016/j.engstruct.2014.10.014
9. Alarcón et al. (2015), doi:10.1007/s10518-015-9727-0
10. Deger y Wallace (2015), doi:10.1193/060812eqs209m
11. Massone (2013), doi:10.1016/j.engstruct.2013.07.013 (solo metadatos)
12. Ley 20.444 (DO 28-may-2010), Ley 20.582 (DO 4-may-2012), Ley 20.703 (DO 5-nov-2013), Ley 20.389 (DO 24-oct-2009), LeyChile `obtxml?opt=7&idLey=…`
13. Cooperativa, «Tribunal entregó sentencias contra responsables del desplome de edificio», 11-dic-2013 (T2) — https://cooperativa.cl/noticias/pais/sismos/catastrofe-en-chile/tribunal-entrego-sentencias-contra-responsables-del-desplome-de-edificio/2013-12-11/110654.html
14. CIPER, «Minvu y damnificados sacan cuentas distintas…», 2013 (T2, contexto) — https://www.ciperchile.cl/radar/minvu-y-damnificados-sacan-cuentas-distintas-sobre-la-reconstruccion-en-el-tercer-aniversario-del-27f

## Temas nuevos que abrió esta ficha (para el backlog)
- `ds60-hormigon-armado-adecuaciones` (ya propuesto por `nch433-sismica-metadatos`): leer todo el art. 3.º del DS 60 en el PDF MINVU (recubrimientos, empalmes, vigas de acople) y confirmar el OCR.
- `elementos-borde-muros-obra` — oficio: cómo se arma, se inspecciona y se hormigona un elemento de borde confinado (congestión de armadura, vibrado, separadores).
- `empalmes-mecanicos-ac133` — empalmes mecánicos en obra, ensayos y el factor 1,4 fy del DS 60.
- `acero-a630-420h-certificacion` — certificación del acero de refuerzo (NCh 204), control de lotes en obra.
- `ley-20582-reconstruccion` — qué modificó la Ley 20.582 en LGUC (permisos y reconstrucción post catástrofe).
- `irregularidades-verticales-edificios` — discontinuidades de muros y pisos blandos: cómo detectarlas en planos.
