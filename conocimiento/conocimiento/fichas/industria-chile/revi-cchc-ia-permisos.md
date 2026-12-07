# REVI «Permisos con IA» (CChC) y la IA en la revisión de permisos DOM: quién la hace, dónde opera, qué revisa, el asistente del MINVU y la comparación con Singapur, Finlandia y Estonia
Área: industria-chile · Fecha: 2026-11-28 · Confianza: alta en qué es REVI, quién la impulsa y su alcance declarado (sitio oficial y nota de lanzamiento de la CChC leídos hoy); media en cobertura y uso (cifras del propio gremio, que cambian mes a mes); baja en reducción de tiempos (estimación del gremio con datos de los municipios, sin medición independiente publicada)

Autor: investigación asistida por IA (para Alertín). Convención: **[V]** leído hoy en la fuente; **[I]** inferido, secundario, o **cifra de prensa o del propio gremio** (aunque se haya leído en su fuente, se marca [I] porque no está verificada por un tercero).
Cubre también el slug `ia-revision-permisos-dom-revi-minvu`. **No repite** la plataforma DOM en Línea, su base legal ni su cobertura (están en `fichas/normativa/dom-en-linea-expediente-digital.md`, §6 de esa ficha tiene el resumen previo de REVI que esta amplía y actualiza), ni el contexto CDT/Construye2025 (`fichas/industria-chile/cdt-reportes-transformacion-digital.md`).

## En una frase
REVI es una herramienta **gratuita** de la CChC, desarrollada con CENIA y con soporte de Google Cloud, que pone asistentes de IA a revisar **el texto de los expedientes** de permisos de edificación y obras menores (Norman para el funcionario DOM, Clara para el arquitecto solicitante, y ahora Celeste para la DGA); al 28-nov-2026 dice operar en 23 comunas con 4.025 expedientes trabajados, recomienda y redacta observaciones, pero **no aprueba nada, no lee planos (al menos en su v1) y no está integrada a DOM en Línea** según toda la evidencia pública; el MINVU corre **en paralelo** su propio asistente normativo (piloto en 12 DOM, meta nacional a junio de 2027).

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Quién la hace.** Iniciativa de la **Cámara Chilena de la Construcción** [V, app.ia-revi.cl, 28-nov-2026], desarrollada con el **Centro Nacional de Inteligencia Artificial (CENIA)** [V, cchc.cl noticia 29-oct-2025]; el sitio dice «Desarrollado con BipBop Labs» y lista como apoyos a Google, CENIA, **el MINVU** y 23 municipalidades [V, app.ia-revi.cl]. La prensa agrega «soporte tecnológico de Google Cloud» y un acuerdo CChC-Google de jun-2026 para escalarla [I, T2: eldiarioinmobiliario.cl 18-jul-2026; pauta.cl 26-jun-2026]. El modelo de IA que usa **no está publicado** [I, ninguna fuente lo nombra].
2. **Tres asistentes** [V, app.ia-revi.cl]:
   - **Norman** (funcionario DOM): «Asiste la revisión de expedientes en la Dirección de Obras Municipales»; revisa con el funcionario y **redacta el acta de observaciones**.
   - **Clara** (solicitante, arquitecto, revisor independiente): pre-revisión del expediente **antes de ingresarlo** y apoyo para subsanar observaciones.
   - **Celeste** (analistas de la **DGA**): revisa solicitudes con el analista, reúne antecedentes faltantes y apoya el informe técnico. Es nueva: no aparece en ninguna nota de prensa leída [I].
3. **Estado: dejó de ser piloto.** Piloto de 8 semanas en **Maipú y Providencia** (lanzado el 29-oct-2025, término el 31-oct-2025, v2 en nov-2025) [V, cchc.cl 29-oct-2025]. Cifras de cobertura del gremio [I, todas]: 12 comunas (jul-2026), 17 (ago-2026), **23 comunas (28-nov-2026)** con 12 más anunciadas para 2027 [app.ia-revi.cl]. La meta subió: la prensa de jun-ago 2026 decía **75 municipios a fines de 2027** (por los 75 años de la CChC, «cerca del 80 % de la población»); el sitio oficial hoy dice **100 municipios a fines de 2027**, con «65 cupos libres» [I, pauta.cl 28-ago-2026; app.ia-revi.cl 28-nov-2026].
4. **Tiempos: estimación del gremio, sin medición independiente publicada.** La CChC estima **25-30 % menos** tiempo de revisión «en las comunas con mayor nivel de implementación», con «datos que nos han proporcionado los mismos municipios» [I, eldiarioinmobiliario.cl 18-jul-2026; La Tercera 17-ago-2026]. El «**hasta 50 %**» de Pauta (28-ago-2026) está solo en el titular y es la **meta** del alcalde de Peñalolén, no un resultado [I]. El lanzamiento hablaba de «hasta 25 %» y el piloto apuntaba a «hasta 20 %» [I]. La FEN de la U. de Chile hará una medición independiente; **no hay resultados publicados** a la fecha [I, eldiarioinmobiliario.cl 18-jul-2026; búsqueda 28-nov-2026 sin hallazgos].
5. **Qué revisa:** el **texto** del expediente contra LGUC, OGUC, ordenanza del PRC (**sin planos del PRC**) y circulares DDU; checklist de antecedentes, consultas normativas con referencia, completitud y **consistencia** entre documentos. En su v1 «procesa documentos de texto, no planos arquitectónicos» [V, cchc.cl 29-oct-2025]. La CChC sostiene que ~90 % del tiempo de análisis se va en detectar inconsistencias o información incompleta [I, gremio].
6. **Qué no hace:** no aprueba ni rechaza; «Esto no es 100 % automatizado» (C. von Igel, CChC); el funcionario «mantiene la responsabilidad sobre la revisión y aprobación»; «no modifica las atribuciones de las DOM» [I, T2: pauta.cl 28-ago-2026; eldiarioinmobiliario.cl 18-jul-2026]. No hay evidencia de que revise planos de arquitectura, modelos BIM/IFC, cálculo estructural ni especialidades [I, ausencia en todas las fuentes leídas].
7. **Conexión con DOM en Línea: ninguna demostrada.** Ni el sitio de REVI ni la CChC ni la prensa la mencionan [V, app.ia-revi.cl; cchc.cl 29-oct-2025; I prensa]. Son **canales separados**: el expediente se ingresa por DOM en Línea (si la comuna está adherida) o en papel; REVI es una herramienta aparte, con su propio registro (Clara) o su propia cuenta municipal (Norman) [I]. El MINVU figura solo como «apoyo» en el sitio [V].
8. **El MINVU tiene su propio asistente, distinto de REVI.** «A fines de 2025 el Ministerio de Vivienda y Urbanismo desarrolló su primer asistente virtual basado en inteligencia artificial, entrenado específicamente en normativa urbanística», piloto en **12 DOM**; la medida 20 del plan 2026-2027 es desplegarlo «con proyección de implementación a nivel nacional a junio de 2027» [V, MINVU, Ministerio_de_ViviendaVF-0226.pdf, §H p. 15 y medida 20]. Antecedentes: la DDU anunció en jul-2025 una app de consulta normativa con IA junto al **Laboratorio de Gobierno** [V, carta de V. Burgos, jefe DDU, La Tercera 2-jul-2025, T2 con autor T1], y el concurso Impacta GovTech 2025 lo ganó **MT2 con «Deepvision»**, con premio de USD 25.000 y opción de implementarla con el MINVU en Lo Barnechea, Las Condes, Maipú, Renca y Temuco [V, hacienda.cl 27-oct-2025]. Que el asistente del MINVU **sea** Deepvision es plausible pero **no está confirmado** [I].

## Detalle técnico (cifras, artículos, procedimientos)

### 1. Cronología de REVI
| Fecha | Hito | Marca |
|---|---|---|
| sep-2025 | Comienza piloto en Providencia y Maipú (8 semanas) | [I, pauta.cl 17-ago-2026; V duración en cchc.cl] |
| 29-oct-2025 | Lanzamiento CChC + CENIA con Maipú y Providencia; alianza que menciona a Stanford y U. de Chile | [V, cchc.cl] |
| 26-jun-2026 | Acuerdo CChC-Google para escalar a nivel nacional; 12 municipios, 137 funcionarios, 732 usuarios | [I, pauta.cl / AOA] |
| 18-jul-2026 | 12 comunas, 149 funcionarios, 946 usuarios; 25-30 % menos tiempo (gremio); medición FEN anunciada | [I, eldiarioinmobiliario.cl] |
| 17-ago-2026 | 17 comunas; 1.506 expedientes; Clara 741 pre-revisados y 1.292 usuarios; Norman 765 revisados, 2.738 observaciones, 160 funcionarios en 12 comunas; crecimiento 66 % mensual desde marzo | [I, La Tercera; pauta.cl] |
| 28-nov-2026 | 23 comunas; 2.890 personas en Clara; 346 funcionarios en Norman; 4.025 expedientes; meta 100 municipios a fines de 2027 | [I gremio, leído en app.ia-revi.cl] |

Inconsistencias del propio gremio: la meta 2027 aparece como «otras 57» y «53» comunas en la misma nota de La Tercera (17-ago-2026); luego pasa de 75 a 100 [I].

### 2. Comunas
- **Con logo en «Apoyan esta iniciativa» (23)** [V, app.ia-revi.cl 28-nov-2026]: Alto Hospicio, Puerto Aysén, Estación Central, Independencia, La Florida, La Serena, Los Ángeles, Maipú, Peñalolén, Providencia, Puerto Montt, Puerto Varas, Punta Arenas, Quilicura, Rancagua, Recoleta, Renca, San Miguel, Talca, Talcahuano, Valdivia, Vitacura, Viña del Mar. El sitio no dice explícitamente que sean las mismas 23 «con Revi hoy» [I].
- **Anunciadas para 2027 (12):** Arica, Copiapó, Lo Espejo, Purranque, Quillota, Quilpué, Quinta Normal, San Antonio, Temuco, Vallenar, Valparaíso, Villa Alemana [V lista; I compromiso].
- **Ranking de adopción (oct-2026, 0-100):** Recoleta 90,9 · Alto Hospicio 80,1 · Rancagua 74,4 · Talca 71,2 · Renca 63,0 [I, gremio].
- Antes de decirle a un usuario «tu comuna tiene REVI», mirar el sitio ese día: la lista cambia cada mes [I].

### 3. Contexto de plazos (por qué existe REVI)
| Dato | Fuente | Marca |
|---|---|---|
| Plazo legal DOM vigente (ingresos desde 24-jun-2026): 25 días hábiles, 15 con revisor independiente, 50/30 si carga ≥ 1.000 personas; antes, 30/60 días corridos (Ley 21.718) | LGUC 118, DDU 555 | [V en `fichas/normativa/permiso-edificacion-dom.md` §2] |
| Promedio efectivo 126 días, casos hasta 249 (la prensa lo contrasta con «30 días», o sea con el régimen anterior) | CNEP, citado por la prensa | [I, eldiarioinmobiliario.cl 18-jul-2026] |
| 133 permisos distintos para un edificio habitacional; 2,5 años promedio en trámites; plazos reales 2-5× los legales | CNP 2019, citado en el sitio de REVI | [I, app.ia-revi.cl; fuente original en `productividad-construccion-chile`] |

### 4. Límites legales de la revisión asistida
- La aprobación o rechazo es acto del **Director de Obras Municipales** (LGUC 116 y ss.); ninguna norma leída habilita a una IA a firmar ni a observar por sí misma [I, inferido de la LGUC; ver `permiso-edificacion-dom`]. Por eso REVI se presenta como «recomendación».
- El acta de observaciones que redacta Norman sigue siendo del funcionario: si la observación es errónea (norma mal citada, DDU derogada), la responsabilidad es municipal [I].
- Los expedientes traen datos personales del propietario. Hoy rige la Ley 19.628; la Ley 21.719 tiene su vigencia postergada (revisar la ficha de datos personales antes de citar fecha) [I]. No se encontró política de privacidad ni de retención de datos de REVI en lo leído [I].
- El sitio declara `Content-Signal: ai-train=no, use=reference` y bloquea a ClaudeBot, GPTBot y Google-Extended en su `robots.txt` [V, app.ia-revi.cl/robots.txt, 28-nov-2026]: **no se scrapea** ni se usa su contenido para entrenar; se lee a mano como referencia.

### 5. Comparación internacional (breve)
| País | Qué es | Tipo de revisión | Estado | Marca |
|---|---|---|---|---|
| **Singapur · CORENET X** (BCA, URA y otras agencias) | Plataforma única de aprobación con «Gateway Processes» y entrega BIM en formato **IFC-SG** | Basada en **modelo** (IFC), no en IA generativa; la circular no menciona IA | Obligatoria desde 1-oct-2025 para obras nuevas ≥ 30.000 m² GFA; desde **1-oct-2026** para ≥ 5.000 m²; < 5.000 m² puede seguir en CORENET 2.0 «por ahora» (circular revisada 23-jul-2026, que reemplaza el plan de 2025 que la hacía obligatoria para todas) | [V, URA circular DC26-08 / BCA APPBCA-2026-12] |
| **Finlandia** · Ley de Construcción 751/2023 + **Ryhti** (sistema nacional de información del entorno construido) | Permiso basado en **modelo de información** (IFC 4.3.2.0) o datos legibles por máquina, que alimentan el registro municipal y Ryhti | Chequeo automatizado de modelos en desarrollo (proyecto RAVA3Pro, liderado por Helsinki con 23 municipios); IA solo en proyectos adyacentes | Tuusula pasó al permiso basado en modelo el 1-ene-2026; los planos principales siguen en PDF | [V, tuusula.fi; I, valtioneuvosto.fi y Solibri sobre RAVA3Pro] |
| **Estonia** · Ehitisregister / e-ehitus | Permiso BIM a nivel nacional | **Motor de reglas** (no LLM) con ~47 criterios (vivienda, incendio, accesibilidad); «apoya, no reemplaza» el juicio | Anunciado como operativo, con problemas del nuevo registro en 2025; estado actual sin fuente oficial leída | [I, presentación de C. Raitviir 2026 (404 hoy), ERR, capítulo CRC 2025] |

Lectura: los tres países atacan la revisión **desde el modelo BIM y reglas computables**; Chile (REVI y MINVU) la ataca **desde el texto con IA generativa**, sin exigir BIM en el permiso [I]. Son caminos complementarios: el texto se puede revisar ya, con el expediente que existe; el modelo requiere estándar (en Chile, Planbim/Estándar BIM y la Hoja de Ruta BIM, que propone un «marco normativo» para BIM en su v2) [I, ver `planbim-estandar-bim` y `cdt-reportes-transformacion-digital`].

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «¿Qué es REVI y me sirve?» → Explica Norman/Clara/Celeste; recomienda **Clara** (gratis) para pre-revisar el expediente antes de ingresarlo, y aclara que no reemplaza al arquitecto ni al revisor independiente.
- «¿Mi comuna tiene REVI?» → Remite al sitio del día (app.ia-revi.cl); nunca afirma de memoria.
- «REVI dice que mi expediente está bien, ¿me aprueban?» → No: la DOM decide; REVI no lee planos (v1) ni garantiza plazo.
- «¿REVI reduce el plazo a la mitad?» → Corrige: 25-30 % es estimación del gremio con datos municipales; el 50 % es una meta; la medición independiente de la FEN no está publicada.
- **Alerta:** si un permiso ya está observado, Alertín puede sugerir usar Clara para responder el acta, y a la vez registrar en obra las modificaciones que la DOM exija (modificación de permiso antes de construir lo distinto).

### Qué significa para Alertín
| Eje | Lectura | Recomendación (dueño) |
|---|---|---|
| **Competencia** | Baja en obra. REVI vive **antes** del permiso (expediente DOM) y es gratis con el respaldo de CChC + Google + MINVU como apoyo; competir en la revisión DOM no tiene sentido económico [I]. | No construir un «revisor de permisos» propio (Alertín / Alertín-producto) |
| **Complemento** | Alto. Alertín vive **después** del permiso: obra, cambios, recepción final. REVI no lee planos ni modelos; Alertín sí trabaja con IFC/IDS vía la plataforma BIM de la obra, que es el camino de Singapur, Finlandia y Estonia [I]. | Posicionar Alertín como «lo que pasa cuando REVI termina»: del permiso aprobado al libro de obra y la recepción (Alertín, pitch del equipo en el discurso) |
| **Integración** | Sin API pública ni integración con DOM en Línea encontrada; el sitio prohíbe a bots de IA y el entrenamiento [V robots; I API]. Integrar exige acuerdo con la CChC. | Si interesa, propuesta formal a la CChC (Construir Innovando / CDT): decisión L1 de Rodrigo; mientras tanto, solo enlazar y recomendar |
| **Riesgo de discurso** | Citar «REVI reduce 50 %» o «REVI aprueba permisos» en un deck sería falso [I]. | Usar solo 25-30 % con atribución «estimación CChC»; no es cifra propia |
| **Hack CChC (dic-2026)** | REVI es la apuesta de IA más visible del gremio que organiza el hack: un jurado CChC la conoce [I]. | Mostrar Alertín como complemento de REVI, no como su reemplazo (Alertín, pitch del equipo en el pitch) |

## Errores comunes y trampas
- **Confundir REVI (CChC) con el asistente del MINVU (12 DOM).** Son iniciativas distintas; que el MINVU figure como «apoyo» en REVI no las fusiona [V MINVU; V sitio REVI].
- **Dar el «hasta 50 %» como resultado.** Es titular y meta de Peñalolén [I].
- **Decir que REVI está integrada a DOM en Línea.** No hay evidencia [I].
- **Decir que REVI revisa planos o BIM.** La v1 procesa texto; no hay anuncio posterior de lectura de planos [V cchc.cl 29-oct-2025; I lo posterior].
- **Usar cifras de cobertura viejas.** 12 → 17 → 23 comunas en cuatro meses; la meta pasó de 75 a 100 [I].
- **Creer que Singapur «usa IA» para aprobar permisos.** CORENET X es revisión basada en modelo IFC-SG y procesos de agencias; la circular de 2026 no habla de IA [V].
- **Creer que CORENET X es obligatorio para todo proyecto desde oct-2026.** La circular de jul-2026 lo dejó para ≥ 5.000 m² [V].
- **Fechar mal el piloto de MT2.** El concurso es de 2025 y la lista de 5 comunas es la del premio, no un despliegue confirmado [V hacienda.cl; I despliegue].

## Fuentes (URL, fecha de consulta)
1. Revi, sitio oficial, https://app.ia-revi.cl/ (cifras «al 28 de noviembre de 2026», comunas, asistentes, meta 100) y su robots.txt. Leído 28-nov-2026. T1 del gremio (cifras = [I]).
2. CChC, «CChC y CENIA lanzan herramienta de IA para acelerar tramitación de permisos en alianza con municipalidades de Maipú y Providencia», cchc.cl/noticias/…, 29-oct-2025. Leído 28-nov-2026. T1 gremio.
3. El Diario Inmobiliario, «IA para revisión de permisos de edificación reduce hasta 30 % los tiempos…», 18-jul-2026; también el PDF archivado en fen.uchile.cl/wp-content/uploads/2026/07/eldiarioinmobiliario.cl-FEN.pdf. Leídos 28-nov-2026. T2.
4. La Tercera (Pulso), «Revi, permisos con IA: CChC estima que la herramienta ha logrado reducir tiempos de tramitación en cerca de 30 %», 17-ago-2026. Leído 28-nov-2026. T2.
5. Pauta, «Alcaldes de la RM destacan avances de Revi… más de 1.500 permisos», 17-ago-2026; «IA entra a las Direcciones de Obras…», 28-ago-2026; «Acuerdo entre Google y la CChC…», 26-jun-2026 (este último solo por resultado de búsqueda). Leídos 28-nov-2026. T2.
6. MINVU, documento de gestión y plan 2026-2030, https://www.minvu.gob.cl/wp-content/uploads/2026/06/Ministerio_de_ViviendaVF-0226.pdf, §H «DOM en Línea» (p. 15) y medida 20. Descargado 28-nov-2026. T1.
7. La Tercera, carta «Modernización de las DOM», Vicente Burgos Salas (jefe DDU, MINVU), 2-jul-2025. Leído 28-nov-2026. T2 con autor T1.
8. Ministerio de Hacienda, «MT2 gana el concurso Impacta GovTech 2025…», 27-oct-2025. Leído 28-nov-2026. T1.
9. URA, circular DC26-08 «Updates to CORENET X Implementation Plan» (BCA APPBCA-2026-12), 23-jul-2026, https://www.ura.gov.sg/guidelines/circulars/dc26-08/. Leído 28-nov-2026. T1.
10. Municipio de Tuusula, «Information model-based permit processing», tuusula.fi. Leído 28-nov-2026. T1.
11. Gobierno de Finlandia (valtioneuvosto.fi) y Solibri sobre RAVA3Pro; resultados de búsqueda 28-nov-2026. T1/vendedor, no abiertos a fondo.
12. Estonia: presentación de C. Raitviir (eurogeographics.org, 2026; 404 al abrir), ERR (err.ee) sobre fallas del nuevo Ehitisregister, capítulo «BIM-based building permit» (CRC/Taylor & Francis). Solo resultados de búsqueda 28-nov-2026. T2/T3.
13. Fichas internas: `fichas/normativa/dom-en-linea-expediente-digital.md` §6; `fichas/industria-chile/cdt-reportes-transformacion-digital.md` (CChC Innovación, Recoleta 20-nov).

## Temas nuevos que abrió esta ficha (para el backlog)
- `minvu-asistente-ia-normativa-deepvision` (qué es el asistente IA del MINVU en 12 DOM, si es Deepvision de MT2, qué comunas y qué responde)
- `corenet-x-ifc-sg-revision-por-modelo` (cómo funciona la revisión basada en modelo de Singapur, Finlandia y Estonia, y qué tomaría para Chile vía IDS)
- `revi-medicion-fen-uchile` (seguimiento de la medición independiente de la FEN cuando se publique)
