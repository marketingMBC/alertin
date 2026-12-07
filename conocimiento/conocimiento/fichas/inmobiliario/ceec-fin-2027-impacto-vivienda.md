# Fin del Crédito Especial de Empresas Constructoras (CEEC) en 2027 y su efecto en la vivienda
Área: inmobiliario · Fecha: 2026-11-27 · Confianza: alta en la norma y el calendario (texto legal y circular SII leídos); media en el efecto en precio (sin estudio T1 que lo mida)

Convención: [V] leído en la fuente primaria con fecha · [I] inferido, cálculo propio o fuente secundaria. No repite el ciclo del proyecto ni el tipo de contrato (ver `fichas/inmobiliario/desarrollo-inmobiliario-ciclo.md`) ni el crédito de construcción y garantías (ver `fichas/inmobiliario/financiamiento-proyectos.md`). Aquí se profundiza en **qué queda del CEEC desde el 1-ene-2027, a quién le sigue sirviendo y cómo se cruza con la exención de IVA de la Ley 21.850**.

**Verificación vuelta 4 (27-nov-2026, revisión de código):** Ley 21.558 art. 5, Circular SII 37/2023 (§1.2, §2 a §5), Ley 21.850 art. cuarto transitorio, Res. Ex. SII 146/2026, Informe de Gasto Tributario (partidas 13.38 y 14.1) y boletines 17004-07 y 18216-05 releídos: el calendario, los factores y la excepción de los permisos anteriores al 30-abr-2023 calzan. Sin errores de cifra; dos precisiones (cita de la Res. 146 y ventas con subsidio después de 2026). Detalle en `verificacion/2026-11-27-vuelta4.md`.

## En una frase
El CEEC permitía a la constructora recuperar contra sus PPM el 65 % del IVA débito de la venta o del contrato general de construcción de viviendas de hasta 2.000 UF (tope 225 UF por vivienda); la Ley 21.420 lo elimina y, tras la Ley 21.558, **desde el 1-ene-2027 ningún proyecto nuevo lo tiene**, salvo los que solicitaron su permiso de edificación antes del 30-abr-2023, que conservan el 0,65 completo sin fecha de término.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Qué era.** Art. 21 del DL 910 de 1975: la empresa constructora descuenta de sus pagos provisionales obligatorios (PPM) **0,65 del débito IVA** de (a) la venta de viviendas que ella construyó o (b) los contratos generales de construcción de viviendas **que no sean por administración**. Requisitos: vivienda de valor ≤ 2.000 UF, tope **225 UF por vivienda**. Si sobra, se imputa a otros impuestos de retención o recargo del mismo mes, a los meses siguientes y, al cierre de diciembre, queda como pago provisional voluntario [V, SII Circular N° 37 de 6-sep-2023, §1.2 y §2.1.2].
2. **Vivienda con subsidio MINVU.** Esas ventas y contratos están exentos de IVA (art. 12 letra F de la Ley sobre Impuesto a las Ventas y Servicios, LIVS), así que no hay débito: el beneficio se calcula como **0,1235 del valor de la venta o del contrato** (= 0,65 × 19 %), para viviendas de hasta **2.200 UF**, con el mismo tope de 225 UF [V, Circ. 37 §1.2.2 y §2.1.2; exención art. 12 F vigente, LeyChile DL 825, versión 5-feb-2026, leído 27-nov-2026].
3. **El calendario de salida** (Ley 21.420, DO 4-feb-2022, artículos quinto, sexto y sexto bis transitorios, modificados por la Ley 21.462, DO 26-jul-2022, y la Ley 21.558, DO 25-abr-2023) [V, Circ. 37 §2-§4; Ley 21.558 art. 5, LeyChile idLey 21558]:

| Tramo | Requisito | Factor sobre débito IVA | Factor con subsidio (sobre valor) |
|---|---|---|---|
| Permiso de edificación **solicitado antes del 30-abr-2023** | Solo eso; da igual la fecha del contrato o de la venta | **0,65** (íntegro, sin fecha de término) | 0,1235 |
| Contratos celebrados o ventas de obras iniciadas en **2023-2024** | Permiso pedido desde el 30-abr-2023 y obtenido antes del 1-ene-2025; obra iniciada antes del 1-ene-2025 | 0,325 | 0,06175 |
| Contratos celebrados **1-ene-2025 a 31-dic-2026** | Permiso pedido desde el 30-abr-2023 y obtenido antes del 1-ene-2027; obra iniciada antes del 1-ene-2027 | **0,1625** | 0,030875 |
| Contratos celebrados desde el **1-ene-2027** u obras iniciadas desde esa fecha | (no hay) | **0** | 0 |

4. **«Obra iniciada»** = trazados hechos y excavaciones comenzadas según los planos (OGUC art. 1.4.17); el SII fija cómo se verifica por resolución (Res. Ex. N° 29 de 2023) [V, Circ. 37 §2.2.1 d) y nota 15]. **El 31-dic-2026 es la última fecha para tener permiso obtenido, contrato celebrado con fecha cierta y excavación empezada** si se quiere el 0,1625.
5. **Fecha cierta del contrato.** Si el contrato general de construcción no es escritura pública, debe estar al menos **protocolizado** o acreditar fecha cierta por otro medio legal [V, Circ. 37 §2].
6. **Modificar sustancialmente el contrato o el permiso después de la fecha de corte equivale a un contrato o una obra nuevos**: si ocurre desde el 1-ene-2027, se pierde el CEEC y hay que **restituir** lo usado en exceso [V, Circ. 37 §5].
7. **La Ley 21.850 (DO 17-oct-2026) no toca el CEEC.** No modifica el art. 21 del DL 910 ni los transitorios de la Ley 21.420 (revisé sus 34 artículos permanentes y los transitorios) [V, LeyChile idLey 21850, leído 27-nov-2026]. Lo que hace en vivienda es otra cosa: una **exención de IVA por un año** para la primera venta de viviendas que ya tenían recepción definitiva antes del 17-oct-2026 (art. cuarto transitorio). Ver §Detalle 3.

## Detalle técnico (cifras, artículos, procedimientos)

### 1. Cadena normativa
| Norma | Qué hizo | Fuente |
|---|---|---|
| DL 910 de 1975, art. 21 | Crea el CEEC (0,65 del débito IVA, contra PPM) | [V, Circ. 37 §1.2] |
| Ley 20.780 (2014) y Ley 20.899 (2016) | Desde 2017: tope de 2.000 UF por vivienda (2.200 UF con subsidio) y 225 UF de crédito por vivienda | [V, SII Informe de Gasto Tributario 2025-2031, oct-2026, partida 14.1; Circ. 37 nota 12] |
| **Ley 21.420** (DO 4-feb-2022), art. 5 y art. 6 N° 3 | Elimina el art. 21 del DL 910 y el párrafo primero del N° 6 del art. 23 LIVS. Texto original: eliminación total el 1-ene-2025 y 0,325 en 2023-2024 | [V, LeyChile idLey 21420; SII Circular N° 43 de 14-sep-2022, hoy sin efecto] |
| Ley 21.462 (DO 26-jul-2022) | Repone el transitorio del art. 23 N° 6 LIVS, que se había borrado por error; las operaciones del 1-abr al 26-jul-2022 se rigen por el texto al 31-mar-2022 | [V, Circ. 37 §1.1.2] |
| **Ley 21.558** (DO 25-abr-2023), art. 5 | Corre la eliminación de «2025» a «2027»; protege con 0,65 a los permisos pedidos antes del 30-abr-2023; crea el sexto bis (0,1625 para 2025-2026) | [V, LeyChile idLey 21558, texto del art. 5] |
| Boletín 17004-07 (moción, reforma constitucional para prorrogar 10 años el CEEC) | La Sala de la Cámara **rechazó la idea de legislar el 6-ago-2025** y se archivó | [V, API de tramitación del Senado, boletín 17004, leído 27-nov-2026] |
| Ley 21.850 (DO 17-oct-2026) | No modifica el CEEC; crea una exención transitoria de IVA en la venta de viviendas nuevas | [V, LeyChile idLey 21850] |

**No encontré ninguna ley ni proyecto con tramitación activa a nov-2026 que prorrogue el CEEC más allá del 31-dic-2026** [I: búsqueda web y boletín 17004; no revisé el buscador completo de la Cámara, que da 403].

### 2. Cómo se calcula (ejemplo ilustrativo) [I, cálculo propio]
Venta de un departamento en 2.000 UF IVA incluido, con 400 UF de terreno (la LIVS permite descontar el valor del terreno de la base, art. 17; supuesto del ejemplo):
- Base gravada ≈ (2.000 − 400) / 1,19 ≈ 1.344 UF → IVA débito ≈ 255 UF.
- CEEC con 0,65 ≈ **166 UF** (bajo el tope de 225 UF) · con 0,325 ≈ 83 UF · con 0,1625 ≈ **41 UF** · desde 2027 = **0**.
- O sea, el «costo tributario adicional» de perder el CEEC completo en esta unidad es del orden de **8 % del precio** (166/2.000). Contra el régimen 2025-2026 (0,1625), el salto de 2027 es mucho menor: ~2 % (41/2.000).
- Con subsidio (venta exenta, 2.000 UF): 0,1235 × 2.000 = 247 → **tope 225 UF**; con 0,030875 ≈ 62 UF; desde 2027 = 0.

### 3. Cruce con la exención de IVA de la Ley 21.850 [V, art. cuarto transitorio, leído 27-nov-2026]
- **Qué exime:** la primera venta de una «vivienda» (cualquier inmueble construido y destinado a habitación, **sin tope de valor, superficie ni número de unidades**), con estacionamientos y bodegas si se venden en el mismo acto y están amparados por la misma recepción.
- **Requisitos:** primera enajenación después de la recepción definitiva; **recepción definitiva DOM (art. 144 LGUC) con fecha anterior al 17-oct-2026**; no vale entre empresas relacionadas (art. 8 N° 17 del Código Tributario); escritura dentro del año de vigencia, o posterior si viene de una promesa por escritura pública o instrumento protocolizado firmada dentro del período; mención expresa de la exención en la escritura.
- **Plazo:** un año desde el primer día hábil del mes subsiguiente al de la publicación. Publicada el 17-oct-2026, el «mes subsiguiente» es diciembre: **desde el 1-dic-2026 hasta ~el 30-nov-2027** [V inicio, SII Res. Ex. 146 de 23-oct-2026; término ~30-nov-2027 = cálculo propio].
- **Crédito fiscal:** el vendedor conserva el IVA soportado en la construcción y puede usarlo contra otros débitos; el remanente asociado puede ir a costo o a gasto. Esas ventas no cuentan para la proporcionalidad del art. 23 N° 3 LIVS.
- **Retroactividad:** las escrituras otorgadas entre el ingreso del mensaje y el 1-dic-2026 que pagaron IVA pueden pedir devolución (art. 126 Código Tributario) si el vendedor acredita que restituyó el IVA al comprador. Detalle [V, SII Res. Ex. 146/2026, resolutivos 2.° a 4.° y 8.°]: formulario F3298, una solicitud por venta, dentro de 3 años desde el 1-dic-2026; el comprador presenta antes la declaración jurada F3299; si la venta usó CEEC se devuelve el IVA menos el CEEC de la factura. La resolución no da la fecha de inicio: dice «fecha de ingreso del mensaje», que es el 22-abr-2026 [V, Senado, boletín 18216-05]. [corregido vuelta4: la fecha se atribuía a la resolución y todo al resolutivo 3.°]
- **Relación con el CEEC:** si la venta queda exenta no hay débito IVA y, por lo tanto, **no hay CEEC sobre esa unidad**; Cuatrecasas lo dice expresamente sobre el proyecto («no dan derecho a restitución adicional del CEEC») [T2, Legal Flash may-2026; el texto final no lo dice, la conclusión se sostiene porque el CEEC se calcula sobre el débito: I]. Para una unidad con 0,1625 la exención es mucho más conveniente para el comprador; para un proyecto **con permiso anterior al 30-abr-2023 (0,65)** conviene que la constructora haga el cálculo unidad por unidad, porque renuncia a hasta 225 UF de CEEC.
- **Gasto tributario estimado por el SII** (millones de pesos de cada año): exención 21.850 «Venta de viviendas» **$427.607 MM en 2026 y $651.423 MM en 2027** [V, SII Informe de Gasto Tributario 2025-2031, oct-2026, partida 13.38].

### 4. Cuánto cuesta al fisco y cuánto le queda al CEEC [V, SII Informe de Gasto Tributario 2025-2031, oct-2026, partida 14.1, millones de pesos de cada año]
| 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|---|
| 612.935 | 518.838 | 417.576 | 445.304 | 475.935 | 509.743 | 546.021 |

**Ojo con la vivienda con subsidio vendida después de 2026** [agregado vuelta4]: el inciso segundo del artículo sexto bis transitorio (Ley 21.558 art. 5 n.º 3) da el 0,030875 a las ventas exentas «realizadas desde el 1 de enero del 2025 hasta el 31 de diciembre del 2026»; la Circular 37 §3.3 no repite esa fecha de cierre y solo exige permiso obtenido y obra iniciada antes del 1-ene-2027 [V ambos textos]. Para una venta con subsidio escriturada en 2027 de una obra iniciada en 2026, la letra de la ley y la circular no dicen lo mismo: no prometer ese crédito sin consulta al SII o al asesor tributario.

Lectura [I]: el SII **sigue proyectando gasto en CEEC después de 2027**. Es coherente con la ley: los proyectos con permiso pedido antes del 30-abr-2023 conservan el 0,65 sin plazo, y las ventas de obras iniciadas antes de 2027 siguen usando 0,1625. No leí la metodología de proyección, así que la cifra 2028-2031 se cita como estimación oficial, no como dato observado.

### 5. Efecto en precio y en las constructoras
- **Gremio (T2, con interés):** la CChC estimó en dic-2021 que eliminar el CEEC subiría el costo de adquisición de viviendas en **cerca de 12 %** y reduciría la oferta bajo 2.000 UF con subsidio [Pauta, 27-dic-2021, citando a la CChC]. El 12 % calza con el factor máximo 0,65 × 19 % = 12,35 % del valor neto, es decir, supone traspaso total a precio y una vivienda bajo el tope [I].
- **Gobierno:** en oct-2022 el ministro Marcel anunció correr el fin a 2027 con una rebaja de 25 % en 2025-2026 en vez de 50 % en 2023-2024 [DF, 27-oct-2022, T2]; eso es lo que quedó en la Ley 21.558 (0,1625 = 25 % de 0,65) [V].
- **No encontré** un estudio del Banco Central, de la DIPRES ni de la CChC posterior a 2023 que **mida** el traspaso efectivo del recorte a precio [I, sin fuente T1]. No usar el 12 % como dato de mercado.
- **Para la constructora** [I]: el CEEC era caja mensual (rebaja de PPM). Su fin empeora el flujo de los contratos a suma alzada de vivienda económica y obliga a cotizar más alto o a absorber el costo; el segmento más expuesto es la vivienda social y con subsidio (DS 49, DS 19, DS 1) donde el precio está fijado en UF por el programa y el 0,1235 era margen. La CChC propuso en dic-2025 un mecanismo de reemplazo del CEEC [T2, resumen de búsqueda; documento no leído].

## Cómo lo usa Alertín en obra
Preguntas que podrá responder:
- «¿Mi contrato firmado en dic-2026 tiene CEEC?» → Sí, 0,1625, solo si el permiso fue pedido desde el 30-abr-2023 y **obtenido** antes del 1-ene-2027, el contrato tiene fecha cierta y la obra (trazado y excavación) empezó antes del 1-ene-2027.
- «¿Y si el permiso se pidió en marzo de 2023?» → 0,65 íntegro, aunque el contrato se firme en 2027 o después; ojo con modificar sustancialmente el permiso (cuenta como obra nueva).
- «¿La Ley 21.850 extendió el CEEC?» → No. Creó una exención de IVA de un año para la primera venta de viviendas con recepción definitiva anterior al 17-oct-2026.
- «¿Me conviene vender exento por la 21.850 si tengo CEEC?» → Pierde el CEEC de esa unidad; con 0,1625 casi siempre conviene la exención; con 0,65 hay que hacer el número con el contador.

Alertas que podrá dar:
- Diciembre 2026: obras de vivienda ≤ 2.000 UF con permiso obtenido pero sin excavación iniciada → **iniciar trazado y excavación y dejar evidencia antes del 31-dic-2026** (libro de obra, fotos fechadas, aviso de inicio a la DOM).
- Contrato general de construcción sin escritura ni protocolización → riesgo de que el SII no reconozca la fecha de celebración.
- Contrato por administración delegada → nunca tuvo CEEC.
- Modificación de proyecto (art. 119 LGUC) en obras acogidas al CEEC → revisar con el área tributaria si es «sustancial» antes de ingresarla.

## Errores comunes y trampas
- **«Desde 2027 nadie tiene CEEC.»** Falso: los permisos solicitados antes del 30-abr-2023 conservan el 0,65 sin fecha de término [V, Ley 21.558 art. 5 N° 1 b); Circ. 37 §2.1 y §2.4]. La ficha `desarrollo-inmobiliario-ciclo` y su pregunta de evaluación lo dicen incompleto («se elimina para contratos nuevos»): falta esa excepción.
- **Leer el texto consolidado de la Ley 21.420 en LeyChile.** Al 27-nov-2026, el artículo quinto transitorio consolidado todavía dice «2025» y «el artículo siguiente», aunque la Ley 21.558 ordenó cambiarlo por «2027» y «los artículos siguientes» [V, XML LeyChile idLey 21420 vs. idLey 21558]. Para el calendario manda el texto de la Ley 21.558 y la Circular 37.
- **La pregunta frecuente del SII que dice «entra en vigencia el 1-ene-2025»** está desactualizada (ya anotado en la ficha de ciclo).
- **Confundir la exención de IVA de la Ley 21.850 con una prórroga del CEEC**, o creer que aplica a viviendas que se reciban después de la ley (solo recepción anterior al 17-oct-2026).
- **Usar el 0,65 sobre el precio total.** Se aplica sobre el **débito IVA**, que excluye el terreno; el tope es por vivienda, no por proyecto.
- **Citar la Circular 43 de 2022.** Quedó sin efecto con la Circular 37 de 2023.
- **Asumir que el beneficio con subsidio es 65 %.** Es 0,1235 del valor (o sus fracciones), porque la venta está exenta.

## Verificación adversarial
| Conclusión | Fuente que la contradice | Resolución |
|---|---|---|
| El CEEC se elimina el 1-ene-2027 | Texto consolidado LeyChile de la Ley 21.420 (art. quinto: «2025») y FAQ SII | La Ley 21.558 art. 5 N° 1 a) i. cambia «2025» por «2027»; la Circ. 37 lo confirma. El consolidado no recogió el cambio |
| Los permisos pedidos antes del 30-abr-2023 siguen con 0,65 después de 2027 | Prensa y la ficha de ciclo hablan de eliminación total | Inciso segundo del art. quinto transitorio (texto Ley 21.558) y Circ. 37 §2.4 «salvo que cumplan con los requisitos del apartado 2.1»; el SII proyecta gasto hasta 2031 |
| La Ley 21.850 no toca el CEEC | Otras fichas la citan junto al CEEC; Cuatrecasas habla de CEEC en el proyecto | Su texto no modifica el DL 910 ni la Ley 21.420; la mención de Cuatrecasas es sobre que la venta exenta no genera CEEC |
| No hay prórroga vigente ni en trámite | Notas de prensa de 2022 sobre «extensión» | Esa extensión es la Ley 21.558 (a 2027). La moción 17004-07 se rechazó el 6-ago-2025. No revisé todos los boletines de 2026 [I] |
| Fin del CEEC sube 12 % el precio | Ninguna medición T1 | Es una estimación gremial de 2021 con traspaso total; se cita con atribución |

## Fuentes (URL, fecha de consulta)
1. SII, Circular N° 37 de 6-sep-2023 (régimen transitorio CEEC, Leyes 21.420, 21.462 y 21.558) — https://www.sii.cl/normativa_legislacion/circulares/2023/circu37.pdf (27-nov-2026) [T1]
2. SII, Circular N° 43 de 14-sep-2022 (texto original, sin efecto) — https://www.sii.cl/normativa_legislacion/circulares/2022/circu43.pdf (27-nov-2026) [T1]
3. Ley 21.420 (DO 4-feb-2022) — https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=21420 (27-nov-2026) [T1]
4. Ley 21.558 (DO 25-abr-2023), art. 5 — https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=21558 (27-nov-2026) [T1]
5. Ley 21.850 (DO 17-oct-2026), art. cuarto transitorio — https://www.leychile.cl/Consulta/obtxml?opt=7&idLey=21850 (27-nov-2026) [T1]
6. DL 825 (LIVS), art. 12 letra F, versión 5-feb-2026 — https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=6369 (27-nov-2026) [T1]
7. SII, Informe de Gasto Tributario 2025 a 2031 (oct-2026), partidas 13.38 y 14.1 — https://www.sii.cl/aprenda_sobre_impuestos/estudios/gasto_tributario_2025-2031.pdf (27-nov-2026) [T1]
8. Senado, tramitación boletín 17004-07 — https://tramitacion.senado.cl/wspublico/tramitacion.php?boletin=17004 (27-nov-2026) [T1]
9. Cuatrecasas, Legal Flash «Proyecto de Reconstrucción 2026: exención de IVA», may-2026 — https://cuatrecasas.com/resources/proyecto-de-reconstruccion-2026-exencion-de-iva-y-regimenes-sustitivos-69f9f0e7a205c919391545.pdf (27-nov-2026) [T2]
10. KPMG Chile, Tax Alert Ley de Reconstrucción, ago-2026 — https://assets.kpmg.com/content/dam/kpmgsites/cl/pdf/2026/08/Tax%20Alert%20Aprobaci%C3%B3n%20Ley%20de%20Reconstrucci%C3%B3n.pdf.coredownload.inline.pdf (27-nov-2026) [T2]
11. Diario Financiero, «Minvu y Hacienda anuncian extensión del IVA a la construcción», 27-oct-2022 — https://www.df.cl/empresas/industria/minvu-y-hacienda-anuncian-extension-del-iva-a-la-construccion-y (27-nov-2026) [T2]
12. Pauta, CChC sobre el fin del crédito, 27-dic-2021 — https://www.pauta.cl/economia/pgu-cchc-exencion-tributaria-credito-iva-construccion-deficit-habitacional (27-nov-2026) [T2]

## Temas nuevos que abrió esta ficha (para el backlog)
- `iva-venta-inmuebles-base-terreno` (art. 8 letra m, art. 17 y art. 23 N° 6 LIVS: base imponible, rebaja del terreno, crédito fiscal provisional de inmobiliarias)
- `exencion-iva-ley-21850-resolucion-sii` (resolución del SII que instruye la exención, cómo se acredita y fecha exacta de término)
- `inicio-obra-oguc-1417-acreditacion` (qué cuenta como inicio de obra, aviso a la DOM, Res. Ex. SII 29/2023)
- `credito-sistemas-solares-termicos-ley-20365` (otro crédito contra PPM para constructoras, vigencia)
