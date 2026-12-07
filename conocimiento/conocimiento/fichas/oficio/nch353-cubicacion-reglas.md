# Cubicación de obra en Chile: reglas de NCh 353 por partida, cubicación desde IFC y paso a estado de pago
Área: oficio · Fecha: 2026-11-27 · Confianza: media (las reglas de NCh 353 se leyeron en la paráfrasis de Mineduc, no en el texto INN; las definiciones Net/Gross de buildingSMART y las cantidades del modelo Schependomlaan están medidas en fuente primaria; moldaje y sobreconsumo son práctica de obra [I])

Convención: [V] leído en fuente, con fecha · [I] inferido o práctica de obra sin fuente escrita verificada. NCh 353 se cita por metadatos y explicación propia; no se reproducen texto ni tablas del INN. Esta ficha **no repite** la tabla general de unidades e itemizado de `fichas/oficio/itemizado-partidas.md` (§2-3): agrega el porqué de cada regla, los números de la cubicación desde IFC y la cadena hasta el estado de pago.

## En una frase
Cubicar es medir en los planos la cantidad **geométrica neta** de cada partida con las reglas de NCh 353 (sin pérdidas, que van al APU), y cubicar desde BIM es leer `IfcElementQuantity` del modelo, que **no sigue NCh 353**: entre NetVolume y GrossVolume, el orden de intersecciones y el descuento de vanos, la cantidad del modelo puede diferir 3 % a 20 % de la cubicación de la oficina técnica, y esa diferencia termina cobrada o perdida en el estado de pago.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
- **NCh 353 Of2000 «Construcción - Cubicación de obras de edificación - Requisitos»** fija procedimientos uniformes para medir cantidades de un presupuesto por partidas. Supone materiales en «ambiente ideal»: **la cubicación no incluye pérdidas ni rendimientos**; esos se ponen en el APU [V sec., Mineduc, leído 27-nov-2026]. Estado de vigencia en el catálogo INN: **sin verificar** (la búsqueda en ecommerce.inn.cl dio 404; Mineduc la llama «vigente») [I].
- **Una partida = un precio unitario.** Si cambia el material, el grado del hormigón, el elemento, el moldaje o el equipo, es otra partida, aunque sea «el mismo muro» [V sec.].
- **Las intersecciones se miden una sola vez**: primero pilares y muros, luego vigas, al final losas [V sec.]. El modelo BIM resuelve las intersecciones con la prioridad que configuró el modelador, que puede no ser ésa.
- **Excavación en banco, retiro esponjado, relleno compactado**: tres volúmenes distintos para el mismo suelo. Pagar el transporte con el volumen en banco deja corto al subcontrato; pagar la excavación con el esponjado le paga de más [V sec. + I].
- **El hormigón no descuenta el fierro** (ni ductos chicos) y sí descuenta vanos sobre ~0,05 m² [V sec.]. El volumen que se paga a la planta es otro: el fresco despachado (NCh 1934, ver `control-hormigon-ensayos-nch.md`).
- **La albañilería va en m², no en m³**, «independiente de su espesor», con descuento de vanos **parcial según tamaño** del vano y si lleva pilar de HA [V sec.]. El IFC solo trae área neta (todo vano descontado) o bruta (ningún vano descontado): ninguna de las dos es la de NCh 353.
- **Desde IFC**: `NetVolume` = descuenta vanos **y** geometría de conexión; `GrossVolume` = sin vanos ni conexiones (muros) o sin vanos ni rebajes (losas) [V, buildingSMART IFC 4.3, 27-nov-2026]. En la práctica cada exportador lo calcula a su manera (ver §3).

## Detalle técnico

### 1. Reglas por partida y su lógica (paráfrasis propia del resumen Mineduc de NCh 353; reverificar contra el texto INN antes de usar en contrato)
| Partida | Unidad | Regla (paráfrasis) | Por qué existe | Marca |
|---|---|---|---|---|
| Excavación | m³ en banco | Volumen geométrico del terreno sin remover, con taludes del informe de mecánica de suelos; una partida por cada precio distinto (a máquina, a mano, roca) | El precio depende del medio de excavación, no del volumen suelto | [V sec.] |
| Sobreexcavación por moldaje de fundación | m³ | Holgura lateral para poder sacar el moldaje, creciente con la altura de la fundación (del orden de decímetros por lado) | Si no se cubica, se excava igual y nadie la paga | [V sec.] |
| Últimos ~0,30 m de excavación de fundación | m³ a mano | Se cubican como excavación manual | No alterar el sello de fundación | [V sec.] |
| Retiro de excedentes y escombros | m³ esponjado | Volumen en banco × (1 + esponjamiento). NCh 353 trae una escala por dureza del terreno, de ~10 % (suelo que sale a pala) a ~50 % (roca con explosivos) | El camión carga suelo suelto, no en banco | [V sec.] |
| Rellenos | m³ geométrico neto | Volumen del hueco a llenar; la compactación (escala de ~8 % a ~45 % según terreno) define cuánto material comprar, no cuánto cubicar; partida separada de rellenos bajo piso | El material compactado ocupa menos que el suelto | [V sec.] |
| Hormigón armado | m³ | Sin descontar armaduras ni ductos chicos; se descuentan vanos y pasadas sobre ~0,05 m²; radieres, sobrelosas y emplantillados por **m² indicando espesor**; fundaciones por volumen real | El fierro ya se paga en kg; los vanos grandes no se hormigonan | [V sec.] |
| Muros de HA | m³ | Altura entre caras superiores de losa, o hasta fondo de viga si la hay; límite inferior donde cambia el espesor o el grado; largo entre paramentos de pilares | Evitar contar dos veces el nudo | [V sec.] |
| Moldaje | m² de contacto | Superficie de hormigón que toca el moldaje (dos caras de muro, fondo y costados de viga, fondo de losa y borde); no se cuenta la cara superior de losas ni la cara contra terreno; partida por tipo (muro, losa, pilar, curvo, a la vista) | Se paga el panel que se arma, no el volumen | **[I]** práctica de obra: el resumen Mineduc no trae regla de moldaje |
| Enfierradura | kg | Masa nominal (kg/m) × largo total con repartición, suples y estribos; trabas y patas +5 % si los planos no las detallan; alambre en el APU; barras > 12 m aparte; el resumen usa traslapo de 40 diámetros | Se compra y se paga por peso; 12 m es el largo comercial | [V sec.]; el largo de traslapo real lo fija el calculista (DS 60 / ACI 318) [I] |
| Albañilería (ladrillo, bloque) | m² efectivo | Superficie sin importar el espesor; los vanos se descuentan **por tramos**: chicos (< ~1,5 m²) casi no se descuentan, medianos en parte, grandes (> ~3 m²) total o casi; descuentan más si el vano tiene pilar de HA; escala más favorable al ladrillo hecho a mano; refuerzos de acero dentro del APU | Formar el vano (dinteles, rasgos, cortes) cuesta mano de obra que compensa el material que no se pone | [V sec.] |
| Tabiques | ml con altura, o m² | No descuentan vanos < 3 m² si el dintel es del mismo material | Igual que albañilería | [V sec.] |
| Estucos, pinturas | m² | Pintura: vanos < 1 m² descuentan la mitad, > 1 m² completos; estuco: vanos descontados con el remate de rasgos en el PU | Idem | [V sec.] |
| Cerámicos | m² real | Descuentan vanos > 0,5 m² | | [V sec.] |
| Guardapolvos, molduras | ml | No descuentan vanos < 1 m | Compensa retornos | [V sec.] |
| Cubierta, hojalatería | m² de vertiente / ml con desarrollo | Sin traslapos | El traslapo es pérdida del APU | [V sec.] |

### 2. Dónde van las pérdidas (y no en la cubicación)
El resumen Mineduc trae porcentajes de provisión **recomendados para el APU**, no de cubicación: fierro como obra vendida 1 % a 8 %; albañilería 10 % (ladrillo y bloque) y 4 % (hormigón celular); molduras 10 %; revestimientos cerámicos 8 %; madera de techumbre 15 % [V sec., 27-nov-2026]. Son recomendaciones de un texto docente, no valores de la norma ni medición de obra. La pérdida medida en terreno (sobreconsumo) se controla en bodega: ver `bodega-y-materiales.md`.

**Sobreconsumo de hormigón** [I]: cubicación neta (m³ geométrico) < volumen fresco despachado. Causas: sobreexcavación en fundaciones hormigonadas contra terreno, moldaje deformado o abierto, sobreespesor de losa por flecha del alzaprimado, derrames y sobrante del último camión. La planta factura el fresco (NCh 1934); la obra cobra al mandante la cubicación. La diferencia es costo del constructor salvo que el contrato diga otra cosa. No hay en esta ficha una cifra chilena verificada de sobreconsumo típico por elemento (pendiente `sobreconsumo-hormigon-cubicacion`).

### 3. Cubicación desde BIM: lo que trae el IFC y cómo se compara
**Definiciones oficiales** [V, buildingSMART `Qto_WallBaseQuantities.xml` y `Qto_SlabBaseQuantities.xml`, IFC 4.3, leído 27-nov-2026], en paráfrasis:
- Muro `GrossVolume`: sin descontar vanos ni geometría de conexión. `NetVolume`: con vanos restados y con la geometría de conexión considerada.
- Muro `GrossSideArea` / `NetSideArea`: área en elevación del plano medio, sin o con modificaciones (vanos).
- Losa `GrossVolume`: sin vanos, rebajes ni salientes. `NetVolume`: vanos y rebajes restados, salientes sumadas. `GrossArea`/`NetArea` solo se dan si la losa es prismática.
- En IFC2x3 el conjunto se llama `BaseQuantities` (sin prefijo `Qto_`) y lo escribe el exportador; en IFC4 se llama `Qto_<Clase>BaseQuantities`.

**Medición real en el modelo de la demo** (Schependomlaan `design-model.ifc`, IFC2x3, ArchiCAD; parseado con script propio, 27-nov-2026) [V]:
| Elemento | Bruto | Neto | Diferencia | Lectura |
|---|---|---|---|---|
| Losa 01 `0QMRbnWY93Av6dpvLwMXTd` (`BaseQuantities`) | GrossVolume 76,876 m³ | NetVolume 74,542 m³ | 2,334 m³ (3,0 %) | Coincide con los vanos: «Holes Surface Area» 8,047 m² × 0,29 m = 2,334 m³ |
| Misma losa (`ArchiCADQuantities`) | «Gross Volume of the Slab with Holes» 93,687 m³ (= 323,06 m² × 0,29 m) | «Net Volume» 74,542 m³ | 19,1 m³ (20 %) | El `GrossVolume` de IFC **ya** viene sin ~19 m³ que ArchiCAD resta por conexión con otros elementos [corregido 27-nov por el especialista openBIM con IfcOpenShell: NO son muros que atraviesan (suman ≈1,3 m³); la losa tiene espesor variable (0,23 m en 318 m² y 0,29 m en 4,24 m²) y ArchiCAD multiplica toda la planta por el espesor máximo. NetVolume IFC = volumen de la geometría] |
| Misma losa, áreas `BaseQuantities` | GrossArea 12,29 m² | NetArea 4,24 m² | — | **Inservibles**: la losa mide 323 m² en planta; el exportador llenó el área con otra cosa. No usar para moldaje de losa |
| Muro doble 01 `3xcd5VqGn5fu$PUBghiK4$` | GrossSideArea 31,45 m² · GrossVolume 6,73 m³ | NetSideArea 24,88 m² · NetVolume 5,32 m³ | 6,57 m² de vanos (3 vanos) | El neto descuenta los 3 vanos completos; NCh 353 descontaría por tramos según tamaño |
| Muro albañilería 00 `0sp70S3SL34xgjHRQAVzCH` | 29,38 m² · 8,815 m³ | igual | 0 | Sin vanos: bruto = neto |
| **Todo el modelo, 932 muros** | Σ GrossVolume 372,33 m³ · Σ GrossSideArea 2.597,7 m² | Σ NetVolume 313,52 m³ · Σ NetSideArea 2.135,9 m² | −15,8 % vol. · −17,8 % área | |
| **Todo el modelo, 275 losas** | Σ GrossVolume 583,43 m³ | Σ NetVolume 533,49 m³ | −8,6 % | |

Ejemplo de la brecha IFC vs NCh 353 en albañilería [I, cálculo ilustrativo]: el muro doble tiene 6,64 m² de vanos en 3 aberturas (promedio ~2,2 m² c/u). Si cada vano cae en el tramo intermedio de la escala de NCh 353 para ladrillo de máquina sin pilar (descuento parcial), la superficie a pagar queda **entre** 24,88 m² (neto IFC) y 31,45 m² (bruto), del orden de 28 m²: ~13 % más que el NetSideArea. Cobrar por NetSideArea perjudica al subcontratista de albañilería; cobrar por GrossSideArea perjudica al mandante.

**Diferencias estructurales entre cubicar con IFC y con NCh 353** [I salvo donde se indica]:
| Tema | NCh 353 | IFC / modelo | Riesgo |
|---|---|---|---|
| Vanos en hormigón | Descuenta > ~0,05 m² [V sec.] | `NetVolume` descuenta todo vano modelado | Pequeño en losas, casi nulo en muros |
| Vanos en albañilería, pintura, cerámica | Descuento por tramos | Todo o nada (Net o Gross) | Hasta ~10-15 % en muros con muchas ventanas |
| Intersecciones | Pilar/muro > viga > losa [V sec.] | Prioridad del modelador; a veces duplicada entre ARQ y EST | Doble conteo o volumen perdido |
| Fierro | kg de planilla de despiece | `IfcReinforcingBar` casi nunca modelado | Hay que traerlo de la planilla o de cuantías |
| Moldaje | m² de contacto | No existe como elemento; derivar de caras | Partida sin cantidad automática |
| Excavación y retiro | m³ en banco y esponjado | No existe como elemento | Se cubica aparte |
| Unidad | La del itemizado | La que exporte el software (mm, m) | Error de 1.000× si no se lee `IfcUnitAssignment` |
| Fiabilidad | Planilla firmada por cubicador | Lo que calcula el exportador (ver losa con NetArea 4,24 m²) | Cantidad aparentemente exacta y falsa |

### 4. Cadena cantidad IFC → partida → estado de pago (cómo la usa Alertín)
Diseño vigente en `hack-prep/MAPEO-MARCADORES.md` §2 y §4 (el especialista openBIM, 27-nov-2026) [V, leído]:
1. Marcador ArUco → `GlobalId` → clasificación NL/SfB → partida de demo (3.1 losa HA, 2.1 muro albañilería, 2.2 muro doble).
2. Cantidad modelo = `BaseQuantities.NetVolume` del elemento.
3. Cantidad ejecutada del período = cantidad modelo × (fracción de paños ejecutados actual − fracción del EP anterior).
4. Línea del borrador = partida · cantidad · PU **ficticio de demo** · subtotal; la aprueba el jefe de obra.

Observaciones de esta ficha a esa cadena (propuestas, no cambios; las decidel especialista openBIM/Alertín):
- **Unidad de albañilería**: el mapeo paga 2.1 y 2.2 en **m³** (`NetVolume`). En un itemizado chileno la albañilería se cubica en **m²** según NCh 353. Para la demo ante la CChC conviene pasar 2.1 y 2.2 a m² con `NetSideArea` (29,38 m² y 24,88 m² en los muros de ejemplo) o rotular la unidad como «m³ por simplificación del modelo». Si un jurado constructor lo ve, es lo primero que va a corregir [I].
- **Losa en m³ con `NetVolume`**: coherente con NCh 353 (hormigón en m³, vanos descontados, losa medida después de muros). Ojo: si los muros que cruzan la losa son de albañilería, el hormigón que realmente pasa sobre ellos queda fuera del NetVolume [I].
- **Neto vs bruto como alerta**: si `GrossVolume − NetVolume` de un elemento supera ~10 %, Alertín marca la línea como «cantidad a revisar con oficina técnica» antes de que entre al EP [I, umbral propuesto].
- **Contrato manda**: a suma alzada la cantidad del EP es el % de avance sobre la partida contratada, no el volumen del modelo; a serie de precios se paga la cantidad ejecutada verificada (ver `estados-de-pago-ito.md`).

## Cómo lo usa Alertín en obra
- «¿Cuántos m³ de retiro pido al camionero si excavé 1.200 m³ de grava?» → explica que se cubica en banco y el retiro va esponjado (escala de NCh 353 para ese terreno, de orden 20 %), y que el precio por viaje depende de la capacidad del camión.
- «¿Por qué el m³ de hormigón del modelo no calza con la cubicación de la OT?» → revisa Net vs Gross, orden de intersecciones, duplicado ARQ/EST y unidades; muestra la diferencia por elemento.
- «¿Pago la albañilería al subcontrato con el área del modelo?» → advierte que el NetSideArea descuenta todos los vanos y NCh 353 no; propone recalcular por tramos o pactarlo por escrito.
- «¿El fierro se paga con la planilla o con la guía de la acería?» → planilla de despiece (kg nominales) como cubicación; la diferencia con lo comprado es pérdida del subcontrato si es obra vendida (1-8 % recomendado en APU).
- Alertas: partida de moldaje sin cantidad; albañilería en m³; cantidad IFC con área imposible (NetArea de losa menor que el 10 % de su volumen/espesor); suma de EP de una partida > cubicación contratada; despacho de hormigón > cubicación del elemento en más del margen del APU.

## Errores comunes y trampas
- **Meter la pérdida en la cubicación y otra vez en el APU** (se cobra dos veces) o no ponerla en ninguna parte (se compra corto).
- **Pagar retiro con volumen en banco** o excavación con volumen esponjado.
- **Usar `NetVolume` o `NetSideArea` como si fueran NCh 353**: descuentan todo vano y siguen la prioridad de intersección del software.
- **Confiar en el nombre del atributo**: en el modelo de la demo `BaseQuantities.NetArea` de una losa de 323 m² vale 4,24 m². El nombre estándar no garantiza que el exportador lo calculó bien.
- **Sumar ARQ + EST**: la misma losa aparece en los dos modelos.
- **Tomar el traslapo de 40 diámetros como regla de diseño**: es convención de cubicación del resumen; el largo lo define el calculista.
- **Una sola partida de hormigón para todo**: NCh 353 separa por grado, elemento y moldaje; mezclar H-30 de muros con H-25 de radier distorsiona el PU.
- **Cubicar albañilería en m³** porque el modelo da volumen.

## Fuentes (URL, fecha de consulta)
1. Mineduc, Currículum Nacional, Especialidad Construcción, «Cubicación de materiales e insumos» (guía con análisis de NCh 353 Of2000, §6-9 y siguientes): https://www.curriculumnacional.cl/614/articles-228610_recurso_6.docx (T2, paráfrasis de la norma, 27-nov-2026)
2. buildingSMART, IFC 4.3 `Qto_WallBaseQuantities` y `Qto_SlabBaseQuantities`: https://raw.githubusercontent.com/buildingSMART/IFC4.3.x-development/master/reference_schemas/psd/Qto_WallBaseQuantities.xml · .../Qto_SlabBaseQuantities.xml (T1, 27-nov-2026)
3. DataSet Schependomlaan, openBIMstandards, CC BY 4.0, `hack-prep/ifc/schependomlaan-ifc2x3/design-model.ifc` (cantidades leídas con script propio, 27-nov-2026)
4. `conocimiento/hack-prep/MAPEO-MARCADORES.md` (el especialista openBIM, 27-nov-2026)
5. INN, catálogo en línea (ecommerce.inn.cl): búsqueda de NCh 353 sin resultado (404), 27-nov-2026: vigencia sin verificar
6. Fichas hermanas: `fichas/oficio/itemizado-partidas.md`, `estados-de-pago-ito.md`, `control-hormigon-ensayos-nch.md`, `bodega-y-materiales.md`

## Temas nuevos que abrió esta ficha (para el backlog)
- `nch353-texto-inn-verificacion` — leer NCh 353 Of2000 en biblioteca o comprada (INN) y confirmar vigencia y reglas de moldaje, que el resumen Mineduc no trae.
- `moldaje-cubicacion-desde-ifc` — derivar m² de contacto desde la geometría IFC (caras de muro, fondo de losa) con IfcOpenShell y compararlo con la cubicación tradicional.
- `sobreconsumo-hormigon-cubicacion` — (ya propuesto en `control-hormigon-ensayos-nch`) cifras chilenas de volumen fresco vs cubicación por elemento.
- `planilla-despiece-fierro` — cómo se lee una planilla de despiece (formas, códigos de doblado, masa nominal NCh 204) y cómo se concilia con las guías de la acería.
- `calidad-cantidades-exportadores-ifc` — validar con IDS que `BaseQuantities` venga completo y plausible (áreas vs volúmenes) antes de usarlo en un EP.
