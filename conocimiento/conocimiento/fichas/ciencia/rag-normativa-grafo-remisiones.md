# RAG sobre normativa legal: remisiones, versiones vigentes y diseño mínimo para Alertín
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (16 referencias con arXiv ID o DOI verificados el 27-nov-2026 en la API de arXiv y en Crossref; los resultados numéricos salen de los resúmenes, no de los PDF completos. La medición del corpus es mía, con regex sobre `conocimiento/corpus-legal/articulos/*.jsonl`; en una muestra al azar de 15 aristas, 13 estaban bien resueltas [I]) · Autor: Investigación asistida por IA · Sirve a: desarrollo de IA (índice RAG v0, S3 11-17 dic), Alertín, revisión legal

Convención: [V] = leído en la fuente (resumen o metadatos de arXiv/Crossref, XML de LeyChile o el corpus) el 27-nov-2026 · [I] = inferido o de segunda mano. Nada de esto es cifra propia verificada.

Para no repetir: Yang & Zhang (2026, RAG + grafo sobre un código de edificación, 10.1061/jccee5.cpeng-7400), Zheng et al. (2025, GraphRAG sobre contratos EPC), Fuchs et al. (LegalRuleML) y el RAG sobre el código canadiense de Aqib et al. ya están en `fichas/ciencia/lit-llm-construccion.md` (refs. 18, 22 y 23). Esta ficha trata lo propio del derecho legislado: remisiones, versiones y evaluación de citas.

## En una frase
Trocear la ley por artículo es necesario pero no basta: en el corpus de Alertín **el 46 % de los artículos vigentes remite a otro artículo, inciso o letra** (2.464 remisiones a artículo, 1.155 a incisos y 184 a letras en 2.215 registros), y el texto que entrega LeyChile es el de la **última versión**, que no siempre es la que rige hoy ni la que regía al ingresar un permiso. El diseño que la literatura 2024-2026 respalda es: artículo como unidad, remisiones resueltas en un grafo determinista (sin LLM), búsqueda híbrida BM25 + embeddings, filtro por fecha de vigencia y abstención cuando la cita no se puede sostener.

## Lo esencial (lo que un jefe de obra o un gerente de proyecto debe saber)
1. **La norma chilena se lee a saltos.** OGUC 5.1.7 (cálculo estructural) o LGUC 116 bis (revisor independiente) son destinos de decenas de remisiones. Si Alertín recupera solo el artículo que «se parece» a la pregunta, pierde la mitad de la respuesta: el plazo, la excepción o el requisito están en el artículo citado [V, medición propia 27-nov].
2. **«Inciso anterior» es la remisión más frecuente**: 278 veces «inciso anterior» y 100 «inciso precedente» en el corpus. Por eso nunca hay que cortar un artículo por la mitad sin repetir su número y el inciso al que pertenece [V, medición].
3. **El texto vigente de LeyChile puede adelantarse al derecho que rige hoy.** El art. 22 del Código del Trabajo en el corpus dice «cuarenta horas» (versión 2023-04-26), pero el art. primero transitorio de la Ley 21.561 fija 44 h al primer año, 42 h al tercer año y 40 h al quinto, contados desde la publicación [V, `articulos/ley-21561.jsonl` y `codigo-del-trabajo.jsonl`]. Con publicación el 26-abr-2023, al 27-nov-2026 rigen 42 h [I, cálculo de fechas]. Un RAG ingenuo respondería 40.
4. **La pregunta de obra casi siempre tiene fecha.** «¿Qué exigía la OGUC cuando ingresé el permiso?». LeyChile entrega la versión vigente a una fecha con `obtxml?opt=7&idNorma=8201&idVersion=2020-01-01` (devolvió la versión del 2019-09-30) [V, probado 27-nov]. De 502 artículos de la OGUC comparables entre esa versión y la actual, **87 cambiaron de texto** [V, medición], y 137 de los 621 artículos vigentes tienen versión posterior a 2019 [V].
5. **RAG reduce, pero no elimina, las alucinaciones legales.** Las herramientas comerciales de investigación legal con RAG (Lexis+ AI, Westlaw AI) alucinaron entre 17 % y 33 % en una evaluación preregistrada [V, Magesh et al. 2025]. Sin RAG, los LLM generales alucinan entre 58 % y 88 % en preguntas verificables sobre fallos [V, Dahl et al. 2024]. Alertín tiene que citar artículo e inciso y abstenerse cuando no puede.

## Detalle técnico

### A. Medición en el corpus de Alertín (27-nov-2026, script de solo lectura fuera del repo)
Corpus: 17 normas, 2.241 registros, 2.215 vigentes (`corpus-legal/MANIFIESTO.md`). Patrones: `art(ículo)s? N` (con bis, ter… undecies y «183-A»), `inciso (anterior|primero|…)`, `letra x)`, `número N`. El destino se resolvió por la frase que sigue («de la Ley General de Urbanismo…», «del Código del Trabajo», «de la ley N° 16.744», «de esta Ordenanza»). Sin indicación, se asume la misma norma, salvo dos reglas heurísticas: en la OGUC un número entero sin puntos remite a la LGUC, y en una ley modificatoria remite a la norma que modifica (21.718 y 21.826 → LGUC; 21.561 y 20.123 → Código del Trabajo; 21.855 → 21.719).

| Medida | Valor [V, medición] |
|---|---|
| Registros vigentes con al menos una remisión | 1.025 de 2.215 (46 %) |
| Remisiones a artículo | 2.464 |
| … resueltas a un artículo del corpus | 2.058 (1.816 sin heurística) |
| … entre normas distintas (p. ej. OGUC → LGUC) | 570 |
| … a normas fuera del corpus (DL 824, Ley 18.018, Código Civil…) | 259 |
| … no resueltas | 147 (la mayoría, Ley 21.719 → artículos nuevos de la 19.628 que aún no están consolidados) |
| Remisiones a inciso | 1.155 (anterior 278, primero 265, segundo 153, precedente 100) |
| Remisiones a letra | 184 |
| Normas que más remiten (origen) | OGUC 1.125, Código del Trabajo 1.061, LGUC 423 |
| Normas más citadas (destino) | LGUC 640, Código del Trabajo 620, OGUC 511 |

**Los 10 artículos más citados del corpus** [V, medición]:

| # | Destino | Remisiones | De qué trata (primera línea del texto) |
|---|---|---|---|
| 1 | LGUC art. 116 bis | 46 | Revisor independiente en permisos de construcción |
| 2 | LGUC art. 130 | 39 | Derechos municipales por permisos (no son impuesto) |
| 3 | LGUC art. 55 | 32 | Construcción y subdivisión fuera del límite urbano |
| 4 | OGUC art. 2.2.4 | 29 | Obligación de urbanizar (loteo y otros casos) |
| 5 | LGUC art. 118 | 27 | Plazo de la DOM para pronunciarse sobre permisos (25 días hábiles) |
| 6 | OGUC art. 5.1.7 | 23 | Proyecto de cálculo estructural obligatorio |
| 7 | LGUC art. 28 octies | 22 | Imagen objetivo y consulta pública de los IPT |
| 8 | OGUC art. 2.2.5 | 21 | Cesiones de áreas verdes, equipamiento y circulación en loteos |
| 9 | Código del Trabajo art. 22 | 20 | Jornada ordinaria |
| 10 | Código del Trabajo art. 163 | 20 | Indemnización por años de servicio |

Siguen LGUC 118 bis (19), LGUC 70, LGUC 116, OGUC 1.6.3 y OGUC 2.6.3 (17 cada uno). El nodo central para obra es el **permiso de edificación**: 116 bis, 118, 130 y 5.1.7 forman su vecindario.

**Defectos del corpus que encontró la medición** (para desarrollo de IA, antes de indexar):
- **Notas al margen mezcladas en el texto del Código del Trabajo.** El XML trae las notas de modificación de la columna lateral intercaladas en la frase: «…empleadores L. 19250 con una o más organizaciones sindicales… Art. 1º, Nº 1 que se unan…» [V, `codigo-del-trabajo.jsonl`]. Hay 811 marcas «Art. N» en 510 registros del Código; excluí 305 que mi regex habría contado como remisiones falsas. Sin limpiar, contaminan los embeddings y el BM25.
- **58 números de artículo repetidos** dentro de una misma norma (23 en el Código del Trabajo, 11 en la Ley 21.442, 10 en la LGUC), en general permanente frente a transitorio (art. 2 y art. 2 transitorio). La clave de un nodo tiene que ser `norma + artículo + transitorio`, no el número solo [V, medición].
- 12 autorreferencias por encabezados pegados al título del párrafo («…Espacio Público Artículo 2.8.2.»), excluidas.

### B. Qué dice la literatura 2023-2026

| # | Trabajo (verificado) | Qué hace | Resultado clave [V resumen] |
|---|---|---|---|
| 1 | Pipitone & Houir Alami (2024), **LegalBench-RAG**, arXiv:2408.10343 | Primer benchmark de la etapa de *recuperación* en derecho: hay que traer el fragmento mínimo exacto, no el documento | 6.858 pares pregunta-respuesta sobre 79 M de caracteres, anotados por expertos; fragmentos precisos permiten citar |
| 2 | Hou et al. (2025), **CLERC**, Findings NAACL 2025, 10.18653/v1/2025.findings-naacl.441 · arXiv:2406.17186 | Recuperación de citas jurisprudenciales y generación de análisis (EE. UU.) | IR *zero-shot* llega a 48,3 % de *recall*@1000; GPT-4o tiene el mejor ROUGE pero es el que más alucina |
| 3 | Singh, Tripathi & Singh (2026), **StrucChunk**, arXiv:2610.26313 | Documento como grafo acíclico de disposiciones; **resuelve las remisiones antes de vectorizar**; BM25 + BGE-M3 con RRF | Conserva 97,6 % de las remisiones (0 % el troceo recursivo); en LegalBench-RAG, Char-Recall@8 de 48,18 % frente a 23,59 %; en derecho indio el troceo explica 88 % y 73 % de la mejora |
| 4 | Jalocha & Michelsen (2026), **CRAwLeR**, arXiv:2606.21676 | Benchmark de recuperación que *exige* seguir la remisión (danés y polaco) | Mejor Recall@10: 55 % y 59 %; aun cuando el destino está en el top 10, los fragmentos de contexto lo superan en el ranking |
| 5 | de Oliveira Lima (2025), **Poly-Vector Retrieval**, arXiv:2504.10508 | Varios vectores por disposición: contenido, etiqueta («art. 5 de la Constitución») y apodos | La gente busca la norma por su nombre o número, y las remisiones funcionan como punteros; probado sobre la Constitución de Brasil |
| 6 | de Martim (2025), **SAT-Graph RAG**, JURIX 2025, 10.3233/FAIA251598 · arXiv:2505.00039 | Grafo ontológico (LRMoo) que separa la obra de sus versiones y modela cada modificación como evento | Recuperación «a una fecha», impacto jerárquico y trazabilidad, determinista; estudio de caso en la Constitución de Brasil, sin métrica cuantitativa en el resumen |
| 7 | de Martim (2025), arXiv:2506.07853 | Patrón de versionado por componente (artículo) y por evento legislativo | Reconstrucción exacta de cualquier parte del texto tal como estaba en una fecha |
| 8 | Prior, Schultz & Grabmair (2026), arXiv:2605.23497 | 312 preguntas sensibles al tiempo sobre leyes alemanas; modos de falla «obsolescencia» y «sesgo a lo reciente» | Fuerte caída sin RAG tras la fecha de corte; RAG con extracción de la fecha del hecho y filtro de versión mejora en todas las categorías; la búsqueda web muestra sesgo a lo reciente. Conclusión: la vigencia temporal es una **restricción dura** |
| 9 | Fan et al. (2026), **LegalSearch-R1**, arXiv:2605.25920 | Agente con RAG local de leyes + web, entrenado con datos indexados por período de modificación | +57,7 a 80,3 % en consistencia temporal frente a líneas base; la web sola no da citas precisas de artículo |
| 10 | Beta et al. (2026), **GreekBarRetrieval**, arXiv:2608.18752 | 283 preguntas, 6.308 artículos candidatos | Denso puro supera a BM25 puro en Recall@100, pero BM25 con reformulación de la consulta por LLM obtiene el mejor nDCG y MAP |
| 11 | Sawarkar, Mangal & Solanki (2024), **Blended RAG**, IEEE MIPR, 10.1109/MIPR62202.2024.00031 · arXiv:2404.07220 | Recuperación híbrida semántica + consultas por palabras | Base empírica de la búsqueda híbrida (no legal) |
| 12 | Cormack, Clarke & Buettcher (2009), SIGIR, 10.1145/1571941.1572114 | **Reciprocal Rank Fusion** (RRF) | Fusión por rango simple que supera a métodos aprendidos; es la que usa StrucChunk |
| 13 | Magesh et al. (2025), *J. Empirical Legal Studies*, 10.1111/jels.12413 · arXiv:2405.20362 | Evaluación preregistrada de herramientas legales comerciales con RAG | Alucinan 17-33 %; las promesas de «sin alucinaciones» están sobredimensionadas |
| 14 | Dahl et al. (2024), *J. Legal Analysis* 16(1):64-93, 10.1093/jla/laae003 · arXiv:2401.01301 | Tipología de alucinaciones legales | 58 % (GPT-4) a 88 % (Llama 2) en preguntas verificables; los modelos no saben cuándo alucinan |
| 15 | Gao et al. (2023), **ALCE**, arXiv:2305.14627 | Métricas para texto con citas: corrección, fluidez y calidad de cita | Base para medir si cada afirmación está respaldada por la cita |
| 16 | Franzone et al. (2026), **LegalRewardBench**, arXiv:2609.14739 | Modelos de recompensa para anclaje y **abstención** con recuperación ruidosa o insuficiente | DPO contextual mejora la evaluación anclada hasta +25,6 pp |

**Español y Chile.** No encontré un benchmark de RAG sobre legislación chilena ni sobre normativa de construcción en español [I, ausencia en búsquedas acotadas en arXiv el 27-nov]. Lo más cercano: Loeffler et al. (2026, arXiv:2605.26019) hacen RAG híbrido denso-disperso con *reranking* para detectar cláusulas abusivas en términos de servicio chilenos (100 contratos, 10.029 cláusulas) y corre con modelos abiertos locales [V resumen]; su versión previa está en *Artificial Intelligence and Law* (10.1007/s10506-025-09462-w) [V Crossref]. En español de España: MEL, modelo de lenguaje legal sobre XLM-RoBERTa con el BOE (arXiv:2501.16011) [V]. Sirve como candidato de *embeddings* o *reranker* en español, sin evaluación propia en normativa chilena.

### C. Diseño mínimo para Alertín (v0, para el índice de S3)
1. **Unidad = artículo**, con su encabezado de contexto pegado al texto antes de vectorizar: `OGUC art. 5.1.6 · Título 5, Cap. 1 · versión 2026-xx-xx`. Los artículos largos (5.1.6 tiene más de 20 numerales) se parten por número o inciso, repitiendo el encabezado. Las remisiones relativas («inciso anterior») se resuelven dentro del artículo, por eso no se separa un inciso de su artículo sin el encabezado.
2. **Limpieza previa**: quitar las notas al margen del Código del Trabajo (`L. 19.250`, `Art. 1º Nº 1`, `D.O. dd.mm.aaaa`), y usar como clave `slug + artículo + transitorio`.
3. **Tabla de remisiones** (sin LLM, con el regex de la medición): `remision(origen, destino, tipo[articulo|inciso|letra], ancla_texto, resolucion[explicita|heuristica|externa|no_resuelta])`. Hoy: unas 2.058 aristas resueltas. Se guarda también al revés: «quién cita al 116 bis».
4. **Recuperación híbrida**: BM25 (texto en español en Postgres, `tsvector`) + embeddings (pgvector), fusionados con RRF (k = 60, el valor de Cormack et al.) [I, valor por defecto, ajustar con el eval]. Más una **ruta exacta**: si la pregunta trae «art. 116 bis» o «5.1.7», se busca por etiqueta antes que por semántica (idea de Poly-Vector).
5. **Expansión por grafo a 1 salto**: por cada artículo recuperado, agregar hasta 3 destinos de sus remisiones resueltas, marcados como «citado por». Si el destino está fuera del corpus (259 casos), no se inventa: se dice «remite a la Ley X, art. Y, que no está en mi base».
6. **Fecha como filtro duro**: si la pregunta trae una fecha («al ingreso del permiso, marzo 2021»), se baja la versión de LeyChile con `idVersion=<fecha>` y se cachea por `fechaVersion`. No hace falta guardar todas las versiones en v0. Además, una tabla manual corta de **vigencias diferidas** (Ley 21.561 por tramos; Ley 21.719 → 15-oct-2027 por la Ley 21.855) que se consulta siempre que la respuesta toque esas normas.
7. **Respuesta con cita exacta y abstención**: cada afirmación lleva `norma, artículo, inciso, versión`. Si el puntaje de la evidencia es bajo, si la remisión no se resolvió o si la pregunta pide una NCh (texto no está en el corpus por derechos del INN), Alertín se abstiene y dice qué fuente falta.
8. **Evaluación** (antes de prometer nada): un set dorado de 50-100 preguntas con `norma + artículo + inciso` de referencia, que incluya preguntas multisalto (que exigen la remisión), preguntas con fecha y preguntas sin respuesta en el corpus. Métricas: *recall*@5 del artículo de referencia, exactitud de la cita (norma + artículo + inciso), cita respaldada (estilo ALCE), tasa de abstención correcta y exactitud temporal [I, propuesta].

## Cómo lo usa Alertín en obra
- «¿Cuántos días tiene la DOM para pronunciarse sobre mi permiso?» → LGUC art. 118 + la remisión al 116 bis (con revisor independiente el plazo cambia) + la versión a la fecha de ingreso.
- «¿Qué decía la OGUC sobre cesiones cuando ingresamos en 2020?» → versión `idVersion=2020-xx-xx` del 2.2.5, con la advertencia si cambió después.
- «¿Cuál es la jornada máxima hoy?» → art. 22 del Código del Trabajo **más** el art. primero transitorio de la Ley 21.561: 42 h hasta el 26-abr-2028 [I, cálculo].
- Alerta: «Esta respuesta usa el art. X, que fue modificado el AAAA-MM-DD, después de la fecha de ingreso que me diste».
- Alerta: «El artículo remite a la NCh 433 / al DL 824, que no tengo en mi base. No respondo sobre eso».

## Errores comunes y trampas
- **Usar `fechaVersion` de la norma en vez de la del artículo.** La LGUC trae 2222-02-02 como fecha centinela (MANIFIESTO §notas 1).
- **Indexar la ley modificatoria como si fuera derecho vigente.** El texto de la 21.718 dice «modifícase…» y sus «artículo 118» apuntan a la LGUC; mi medición sin heurística dejaba esas remisiones sin resolver.
- **Confiar en que el texto consolidado ya rige.** Vigencias diferidas y graduales (21.561, 21.719).
- **Partir por tokens fijos** (500 tokens): rompe «inciso anterior» y separa el numeral de su artículo. StrucChunk mide 7,7 % de precisión de límites con troceo recursivo en un código procesal [V].
- **Confiar en el GraphRAG genérico** (Edge et al. 2024, arXiv:2404.16130) para normativa: está pensado para resúmenes globales de un corpus y construye el grafo con un LLM. Las remisiones legales son explícitas y se sacan con regex de forma determinista y auditable [I].
- **Medir solo la respuesta y no la cita.** Un artículo correcto con el inciso equivocado es un error en obra.

## Verificación adversarial
| Conclusión | Fuente que la contradice o matiza | Resolución |
|---|---|---|
| Hay que resolver remisiones antes de vectorizar | CRAwLeR: aun con contextualización, Recall@10 de 55-59 %, y la brecha la explica el LLM que contextualiza | Se sostiene para remisiones explícitas (regex, sin LLM). La contextualización con LLM queda como mejora posterior |
| Híbrido BM25 + denso es mejor que denso | GreekBarRetrieval: la reformulación de la consulta superó a la fusión denso-dispersa | Se matiza: híbrido + ruta exacta en v0; la reformulación se prueba con el eval |
| Un grafo temporal (SAT-Graph RAG) es el modelo correcto | Autor único, estudio de caso, sin métrica cuantitativa en el resumen; título distinto en arXiv («Structural») y en JURIX/Crossref («Hierarchical») | Se usa como modelo conceptual. En v0 basta `idVersion` bajo demanda; no se construye la ontología |
| RAG elimina alucinaciones legales | Magesh et al.: 17-33 % en herramientas comerciales | Se retira «sin alucinaciones» de cualquier promesa de Alertín |
| 46 % de artículos con remisión | Regex propio, con heurísticas y precisión no auditada en todo el corpus (13/15 en muestra) | Orden de magnitud confiable; el número exacto puede moverse ±10 % [I] |

## Afirmaciones previas que este research corrige o completa
- `corpus-legal/MANIFIESTO.md` no menciona las **notas al margen intercaladas en el Código del Trabajo** ni los **58 números de artículo duplicados**: hay que tratarlos en `trocear.py` antes del índice (propuesta para desarrollo de IA, no aplicada).
- `lit-llm-construccion.md` §recomendaciones 1 propone «RAG por artículo con grafo de remisiones»: se confirma y se le agrega el filtro temporal y la ruta exacta por etiqueta.

## Incertidumbres / no verificado
- Los resultados numéricos salen de resúmenes; no leí los PDF.
- La regla «entero en la OGUC = LGUC» es heurística; puede fallar en remisiones al DS 47 o a la Ley 19.300.
- No verifiqué la fecha exacta de publicación de la Ley 21.561 en esta ficha (26-abr-2023 sale de la versión del art. 22 en el corpus) [I].
- Contextual Retrieval de Anthropic (2024) se menciona como línea base en CRAwLeR; no leí la fuente original [I].

## Fuentes (consultadas el 27-nov-2026)
1. https://arxiv.org/abs/2408.10343 (LegalBench-RAG)
2. https://doi.org/10.18653/v1/2025.findings-naacl.441 · https://arxiv.org/abs/2406.17186 (CLERC)
3. https://arxiv.org/abs/2610.26313 (StrucChunk)
4. https://arxiv.org/abs/2606.21676 (CRAwLeR)
5. https://arxiv.org/abs/2504.10508 (Poly-Vector Retrieval)
6. https://doi.org/10.3233/FAIA251598 · https://arxiv.org/abs/2505.00039 (SAT-Graph RAG)
7. https://arxiv.org/abs/2506.07853 (versionado diacrónico LRMoo)
8. https://arxiv.org/abs/2605.23497 (fallas temporales, leyes alemanas)
9. https://arxiv.org/abs/2605.25920 (LegalSearch-R1)
10. https://arxiv.org/abs/2608.18752 (GreekBarRetrieval)
11. https://doi.org/10.1109/MIPR62202.2024.00031 · https://arxiv.org/abs/2404.07220 (Blended RAG)
12. https://doi.org/10.1145/1571941.1572114 (RRF)
13. https://doi.org/10.1111/jels.12413 · https://arxiv.org/abs/2405.20362 (Magesh et al.)
14. https://doi.org/10.1093/jla/laae003 · https://arxiv.org/abs/2401.01301 (Dahl et al.)
15. https://arxiv.org/abs/2305.14627 (ALCE)
16. https://arxiv.org/abs/2609.14739 (LegalRewardBench)
17. https://arxiv.org/abs/2605.26019 · https://doi.org/10.1007/s10506-025-09462-w (cláusulas abusivas, Chile)
18. https://arxiv.org/abs/2501.16011 (MEL, español legal)
19. https://doi.org/10.1561/1500000019 (Robertson & Zaragoza 2009, BM25)
20. https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=8201&idVersion=2020-01-01 (OGUC a 2020; devolvió `fechaVersion` 2019-09-30)
21. `conocimiento/corpus-legal/articulos/*.jsonl` y `MANIFIESTO.md` (descargados el 27-nov-2026)

## Temas nuevos que abrió esta ficha (para el backlog)
- `vigencias-diferidas-normativa-chile` — tabla de normas con vigencia gradual o diferida que afectan a obra (21.561, 21.719/21.855, NCh433:2026 por DE 28/2026, NCh2369:2025)
- `eval-dorado-normativa` — set de 50-100 preguntas con cita exacta, multisalto, con fecha y sin respuesta
- `limpieza-xml-leychile-notas-margen` — cómo separar notas de modificación, tablas en imagen y transitorios en el XML de LeyChile
- `circulares-ddu-capa-interpretativa` — las DDU como aristas «interpreta» sobre artículos de la OGUC/LGUC
