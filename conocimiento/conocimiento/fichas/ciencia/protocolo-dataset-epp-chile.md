# Dataset de detección de EPP (casco, chaleco, arnés) en obras chilenas: qué datasets públicos sirven, qué tan bien rinden, si un protocolo de captura propio es legal y si Alertín debería detectar EPP
Área: ciencia · Fecha: 2026-11-28 · Confianza: alta en licencias (leídas hoy en la API de GitHub y en la página de Ultralytics) y en las métricas citadas de resúmenes y README; media en el protocolo y la recomendación (diseño propio, marcado [I]); baja en «polvo» y «uniformes chilenos» (no hay estudio: se dice) · Autor: Investigación asistida por IA · Sirve a: Alertín (qué responder y qué negarse a hacer), desarrollo de IA (qué datos bajar y cómo capturar), revisión legal (insumo, no texto definitivo), pitch del equipo (qué prometer)

Convención: [V] leído en la fuente primaria el 28-nov-2026 (o el 27-nov si se indica) · [I] inferido, diseño propio o fuente secundaria.
**Marco que no se re-litiga:** las cámaras de Alertín miden **zonas y partidas, no personas** (Dictamen DT 2328/130; regla operativa en `../normativa/videovigilancia-laboral-dt-ley21719.md` §D y marco de datos en `../normativa/ley-21719-datos-trabajadores-obra.md`).
**No repite:** la ciencia general de visión para seguridad y los umbrales de alerta (`lit-safety-vision.md`); el detalle de licencias, atribución CC BY y el correo a SODA (`conocimiento/research/05-datasets-vision-licencias.md` y `06-licencias-datasets-legal.md`); el protocolo de la 360° (`captura-360-protocolo-obra.md`); la certificación ISP de cascos y arneses (`../normativa/ds18-certificacion-epp-isp.md`). Acá va el **delta**: tabla consolidada y reverificada de datasets de EPP, dónde fallan los modelos, el **protocolo de captura chileno** paso a paso y la **decisión** sobre si Alertín detecta EPP.

> No soy abogado. Esto ordena texto legal y doctrina con fuente; el contrato de encargo, la cláusula del RIOHS y la decisión de entrenar con fotos de clientes los revisa un abogado y los firma Rodrigo.

## En una frase
Sí se puede armar un dataset chileno de EPP, pero no hay atajo público limpio (de los datasets famosos, solo **Construction-PPE de Ultralytics**, **SHEL5K** y un par de Mendeley traen licencia comercial, y ninguno es de obra chilena ni etiqueta **arnés**), los modelos rinden 70-87 % mAP en su propio set y caen fuera de él, y la captura propia es lícita solo si nace **anonimizada en el dispositivo, agregada por zona, en el RIOHS, informada y sin servir jamás para sancionar**; por eso Alertín debe detectar EPP **solo como indicador agregado por zona y franja horaria**, en un resumen diario para el prevencionista, después de la baranda y del borde, nunca como alarma individual.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Los datasets famosos casi no se pueden vender.** SH17 es CC BY-NC-SA 4.0 (no comercial) [V, README GitHub]; Pictor-PPE no tiene archivo de licencia y mezcla 698 imágenes «web-mined» [V, API GitHub: `license: null`]; CHV dice «open for free use» sin licencia y sus 1.330 imágenes se seleccionaron «from the Internet and open datasets» [V, README]; SHWD tiene licencia **MIT de código**, pero sus positivos «got from google or baidu» [V, README]. Licencia de repositorio no es licencia de la foto.
2. **Lo limpio es chico y no es chileno.** Construction-PPE (Ultralytics, nov-2026): 1.000 imágenes, 12 clases (incluye `no_helmet`, `no_vest`), CC BY 4.0 «including commercial use» [V], **mezcla imágenes capturadas por personas y generadas, con autoetiquetado por IA revisado** [V, página leída hoy: corrige el «procedencia no declarada» de research 05]. SHEL5K: CC BY 4.0 en Mendeley con salvedad de contenido de terceros [V 27-nov, research 05].
3. **Ningún dataset público con licencia comercial etiqueta arnés.** El arnés en la literatura sale de datasets propios de cada paper (Wuhan, Corea) no publicados con licencia abierta [I, research 02 §1; lit-safety-vision refs. 7 y 14]. Si Alertín quiere arnés, el dato es propio o no hay.
4. **Las cifras de laboratorio no viajan.** Mejor mAP publicado por cada dataset: CHV 86,55 % (YOLOv5x) [V], Pictor 72,3 % [V README], SH17 70,9 % mAP50 con recall 65,0 % (YOLOv9-e) [V README], GDUT-HWD 83,89 % [V]. Fuera de su set cae (PPE-YOLO 92,36 % → 66,70 %) [I, research 02 §1.2].
5. **Anonimizar cuesta precisión en el casco.** CHV midió que la exactitud en las clases de casco **baja 7 % con rostros difuminados**, sin efecto en persona ni chaleco [V, resumen Sensors 21:3478]. Consecuencia de diseño: entrenar y evaluar **ya difuminado**, igual que operará en obra [I].
6. **Lo legal hoy (Ley 19.628) y desde el 15-oct-2027 (Ley 21.719, fecha de la Ley 21.855).** Imagen identificable = dato personal [V, art. 2 f vía fichas normativas]. Si se anonimiza en el dispositivo de forma irreversible, deja de serlo (art. 2 k Ley 21.719) [V vía ficha]; si se guarda el original para etiquetar, hace falta autorización escrita individual (art. 4 Ley 19.628) [V vía research 06 §3.3]. Si el operador de Alertín entrena **su** modelo general con fotos de una constructora, el operador de Alertín pasa a ser **responsable** de ese segundo tratamiento [V art. 15 bis vía ficha `ley-21719-datos-trabajadores-obra`].
7. **La multa por no usar EPP existe, pero no se funda en el video.** Ley 16.744 art. 67 obliga a que el reglamento contemple multas por no usar el EPP [V vía ficha RIOHS]; el Dictamen 2328/130 dice que las medidas disciplinarias basadas en lo grabado «resultaría[n] ilegítima[s]» [V vía ficha videovigilancia]. El prevencionista constata en persona.
8. **Recomendación:** Alertín detecta casco y chaleco **solo como tasa agregada por zona y hora** en el resumen diario; el arnés solo como condición de zona de borde («persona en franja de borde sin arnés visible»), subordinada a la baranda; nada de alertas con nombre, rostro, seguimiento entre cámaras ni ranking de cuadrillas.

## Detalle técnico

### A. Datasets públicos de EPP: licencia exacta y uso comercial (reverificado 28-nov-2026)
| Dataset | Tamaño y clases | Procedencia de las imágenes | Licencia exacta | ¿Comercial? | Marca y fuente |
|---|---|---|---|---|---|
| **Construction-PPE** (Ultralytics, nov-2026) | 1.000 imgs (800/200), 14.863 cajas, 12 clases: helmet, gloves, vest, boots, goggles, Person, no_helmet, no_goggle, no_gloves, no_boots, forklift, no_vest | «human-collected and generated images», anotación experta + autoetiquetado por IA | «Images and annotations are released under CC BY 4.0, which permits sharing and adaptation, including commercial use, with attribution» | **Sí**, con atribución; no instalar la librería (AGPL-3.0) | [V, docs.ultralytics.com/datasets/detect/construction-ppe, 28-nov] |
| **SHEL5K** (2022) | 5.000 imgs, 6 clases (helmet, head, head with helmet, person with helmet, person without helmet, face) | Deriva de SHD (imágenes de terceros) | CC BY 4.0 (Mendeley `9rcv8mm682` v4) con aviso de que puede requerirse permiso para contenido de terceros | **Sí, con salvedad**; revisión legal recomendó dejarlo fuera del modelo comercial | [V clases: resumen Sensors 22:2315, doi 10.3390/s22062315; V licencia 27-nov, research 05; recomendación research 06 §1.4] |
| PPE Detection 5-Class (Mendeley `8vf7z6v5sb`) | 5 clases | Sin revisar | CC BY 4.0 | Probable, procedencia pendiente | [V licencia 27-nov, research 05] |
| **SH17** (2024) | 8.099 imgs, 75.994 instancias, 17 clases (persona, cabeza, **rostro**, oreja, manos, casco, chaleco, guantes…) | «scrapped through the Pexels website»; industria manufacturera | **CC BY-NC-SA 4.0** + términos de Pexels | **No** | [V, README github.com/ahmadmughees/SH17dataset, 28-nov] |
| **Pictor-PPE / Pictor-v3** (2020) | 1.472 imgs (774 crowd-sourced + 698 web-mined), trabajador, casco, chaleco | Mixta, parte bajada de la web | **Ninguna** (API GitHub `license: null`); el README solo pide citar | **No** sin permiso escrito | [V, API GitHub ciber-lab/pictor-ppe, 28-nov] |
| **CHV** (2021) | 1.330 imgs, 6 clases (persona, chaleco, casco azul/amarillo/blanco/rojo) | «1,330 high-quality images among 10,000 ones from the Internet and open datasets» | **Ninguna** (`license: null`); «open for free use» | **No** sin permiso: sin licencia rige el derecho de autor; además las fotos son de terceros | [V, README y API GitHub ZijianWang-ZW/PPE_detection, 28-nov] |
| **SHWD** (2019) | 7.581 imgs, 9.044 cascos + 111.514 cabezas | Positivos «from goolge or baidu»; negativos de SCUT-HEAD | **MIT** (repositorio de código) | **Riesgo medio**: la MIT no limpia las fotos de buscadores | [V, README y API GitHub njvisionpower, 28-nov] |
| **GDUT-HWD** (2019) | 3.174 imgs, casco por color | Imágenes de terceros | **Apache-2.0** (repositorio) | Riesgo medio, igual que SHWD | [V, API GitHub wujixiu/helmet-detection, 28-nov] |
| Hard Hat Workers (vía Roboflow) | ~5.000-7.000 imgs, casco, cabeza, persona | Sin fuente del autor original | «Public Domain» según Roboflow | Probable, sin verificar | [I: research 02 lo marcó V y research 05 lo bajó a I; hoy public.roboflow.com devolvió desafío Cloudflare, no se pudo releer] |
| CHVG (2022) | 1.699 imgs, 8 clases (4 colores de casco, chaleco, lentes, cuerpo, cabeza) | Sin revisar | CC BY 4.0 según revisión secundaria | Probable | [V tamaño y clases: resumen PeerJ CS, doi 10.7717/peerj-cs.999; I licencia] |
| Arnés (cualquiera) | — | Datasets propios de papers | No publicados con licencia abierta | **No hay** | [I, research 02 §1] |

Regla práctica (de research 05 §3, vigente): **evaluar con todo, entrenar con lo limpio**. SH17, CHV, Pictor, SHWD y GDUT-HWD solo en carpeta `eval-only/`; el modelo que se vende se entrena con Construction-PPE + fotos propias anonimizadas, y con SHEL5K solo si revisión legal lo libera.

### B. Qué tan bien funcionan (cifras citadas)
| Fuente | Dataset y modelo | Métrica | Marca |
|---|---|---|---|
| Wang et al. 2021, *Sensors* 21:3478, doi 10.3390/s21103478 | CHV, 8 variantes YOLO | Mejor **mAP 86,55 %** (YOLOv5x); más rápido 52 FPS (YOLOv5s); **casco −7 % con rostros difuminados**, sin efecto en persona y chaleco | [V resumen OpenAlex + README] |
| Nath, Behzadan & Paal 2020, *AutCon* 112:103085 | Pictor-v3, YOLOv3, 3 enfoques | Mejor enfoque **72,3 % mAP** | [V README del repo; corrige el «~72 % de memoria» de `lit-safety-vision` ref. 9] |
| Ahmad et al. 2024, *J. Safety Sci. Resil.*, doi 10.1016/j.jnlssr.2024.09.002 | SH17, YOLOv8/9/10 | Mejor YOLOv9-e: **P 81,0 % / R 65,0 % / mAP50 70,9 % / mAP50-95 48,7 %**; YOLOv8-n: R 53,6 % | [V README + resumen] |
| Wu et al. 2019, *AutCon* 106:102894 | GDUT-HWD, SSD-RPA 512 | **83,89 % mAP** | [V README] |
| njvisionpower (SHWD) | SHWD, YOLOv3 darknet / MobileNet | mAP **88,5** / 86,3 / 75,0 (mobile0.25) | [V README] |
| Xiong & Tang 2021 | CPPE, pose como ancla | F1 0,97 casco, 0,95 chaleco | [V, vía `lit-safety-vision` ref. 11] |
| Fang et al. 2018 (arnés) | Propio, Wuhan | Arnés **P 80 % / R 98 %** | [V, vía `lit-safety-vision` ref. 7] |
| Kang et al. 2026 (arnés + barómetro) | Propio, Corea | P 91,1 % / R 92,0 % a confianza 0,6; **peor caso arnés azul de noche** | [V, vía `lit-safety-vision` ref. 14] |
| Wang, Cai & Wu 2023, *JCDE* 10:1158 | Túnel, poca luz | 86,94 % mAP (+4,23 % con CLAHE y cabeza extra); +7,17 % en objetos chicos; 22 FPS | [V resumen] |
| PPE-YOLO (vía research 02) | Cambio de set | 92,36 % → **66,70 %** mAP fuera de su set | [I, research 02 §1.2, PMC8156681] |

Lectura: la mitad alta de los papers 2023-2026 reporta 90-97 % mAP50 sobre su propio set (por ejemplo, 92,49 % en 4.060 imágenes de «no-casco, no-chaleco…» [V, Sci. Rep. 2026, doi 10.1038/s41598-026-53052-y]; 95,7 % en SHWD [V, Appl. Sci. 2026, doi 10.3390/app16104613]). No son comparables entre sí ni predicen el rendimiento en una losa chilena [I].

### C. Dónde fallan (y qué hay de evidencia)
| Condición | Evidencia | Qué implica para el dataset chileno | Marca |
|---|---|---|---|
| **Objetos chicos y lejanos** (cámara en grúa o en poste) | El casco a distancia es objeto pequeño; SH17 tiene 59.025 anotaciones < 5 % del área de la imagen y su recall máximo es 65 %; Wang 2023 y Sci. Rep. 2026 dedican la mejora a objetos chicos | Capturar a las alturas y distancias reales de la cámara de Alertín; medir el recall por tamaño de objeto | [V] |
| **Noche y poca luz** | Arnés azul de noche, peor caso (Kang 2026); túnel requiere CLAHE (Wang 2023) | Incluir turnos de invierno (17:30-19:00 ya oscuro en Santiago) y faenas bajo losa; o declarar fuera de alcance la noche | [V papers; I horarios] |
| **Oclusión y aglomeración** | Seguimiento multiobjeto falla con congestión y apariencia similar (Konstantinou 2019, vía `lit-safety-vision` ref. 33); StrongSORT se usa para reducir pérdidas por oclusión [V, *Sensors* 23:1682] | En obra gruesa hay moldajes, enfierradura y alzaprimas que tapan medio cuerpo; etiquetar oclusión como atributo | [V + I] |
| **Polvo, niebla, lluvia** | **No se encontró** estudio de EPP con polvo de obra medido (búsqueda OpenAlex 28-nov sin resultados pertinentes) | Capturar días de corte de hormigón, demolición y llovizna; reportar el rendimiento por condición. Mientras tanto, «sin evidencia» | [V ausencia en la búsqueda; I recomendación] |
| **Rostro difuminado** | −7 % en casco (CHV) | Entrenar y evaluar sobre imágenes ya anonimizadas | [V] |
| **Cambio de dominio** | −25,7 puntos de mAP al cambiar de set (PPE-YOLO) | Set de prueba 100 % chileno, de obras que no estén en el entrenamiento | [I] |
| **Uniformes y EPP chilenos** | **No hay estudio** con EPP chileno. Diferencias plausibles: casco con **cubrenuca o legionario** por radiación UV (DS 594 art. 109 b, ver ficha DS 18), chaleco tipo geólogo con bolsillos o chaqueta corporativa con cinta reflectante en vez de chaleco, colores de casco por empresa y no por rol, nombre de la empresa o del trabajador escrito en el casco | Etiquetar «casco con cubrenuca» como casco; definir «chaleco» como «prenda de alta visibilidad en el torso» (igual que la clase `no_vest` de Ultralytics: «visible torso without high-visibility safety clothing» [V]); difuminar nombres en casco y chaleco | [I, sin fuente; definición de clase V] |
| **Persona en postura** (agachado amarrando fierro, de espaldas) | Son, Choi, Seong & Kim 2019 entrenan para poses variadas (vía `lit-safety-vision` ref. 21) | Sobremuestrear enfierradores y moldajeros agachados | [V + I] |
| **Arnés puesto vs conectado** | La visión ve lo primero, casi nunca lo segundo | La clase es «arnés visible», nunca «arnés conectado» | [V, vía `lit-safety-vision`] |

### D. Protocolo de captura propio en obra chilena (diseño, todo [I] salvo lo marcado)
**Condiciones previas (si falta una, no se captura):**
1. **Constructora responsable, el operador de Alertín encargado** con contrato de encargo firmado antes de la primera imagen; si el operador de Alertín quiere entrenar su modelo general, cláusula separada y expresa, porque ahí el operador de Alertín es responsable de ese tratamiento [V art. 15 bis vía ficha `ley-21719-datos-trabajadores-obra`; research 06 §3.2].
2. **Capítulo de cámaras en el RIOHS** de la constructora y en el **Reglamento Especial** para subcontratos (DS 76 art. 11) [V norma vía fichas RIOHS y videovigilancia], con la cláusula tipo de `videovigilancia-laboral-dt-ley21719.md` §E, incluido su art. 7: la información **no se usa para amonestaciones, multas ni despido**.
3. **Información a trabajadores y Comité Paritario** antes de encender: letrero en cada zona, explicación en la inducción, quién trata, para qué, que no hay reconocimiento facial, cuánto se guarda, a quién reclamar [research 06 §3.3].
4. **Base**: no descansar en el consentimiento (asimetría hoy; desde 2027 se presume no libre si no es necesario para el contrato, art. 12) [V vía ficha]; la base es la finalidad de seguridad del art. 184 CT y la medida en el RIOHS, más la anonimización. El consentimiento escrito individual (art. 4 Ley 19.628) solo se pide si se va a guardar **algún** original sin difuminar [research 06 §3.3]. Quien se opone queda fuera de encuadre o difuminado.
5. **Evaluación de impacto** voluntaria antes del piloto, aunque hoy no sea obligatoria; desde el 15-oct-2027 puede serlo si el tratamiento es a gran escala (varias obras) o la cámara cubre vereda o calle (art. 15 ter) [V norma; I aplicación].

**Captura:**
6. **Encuadre panorámico** a losas, frentes y accesos de materiales; nunca baños, vestidores, comedores, descanso ni un puesto fijo en plano cerrado [V, 2328/130 vía ficha].
7. **Anonimización en el dispositivo, antes de guardar:** rostros, nombres en casco y chaleco, patentes; pixelado irreversible; sin EXIF ni GPS fino; **sin audio**; ningún embedding de rostro, marcha o voz [research 06 §3.4; ficha videovigilancia §D.2]. No se guarda el original.
8. **Revisión humana del 5 %** de los cuadros para medir falsos negativos del difuminado antes de etiquetar [research 06 §3.4]. No hay tasa publicada de falsos negativos de difuminado con casco [V ausencia, `captura-360-protocolo-obra`].
9. **Muestreo estratificado**, no video continuo: cuadros cada N minutos por zona, cubriendo obra gruesa y terminaciones, mañana/tarde/invierno al atardecer, sol directo y sombra, días de polvo y llovizna, cámara alta (grúa, poste) y baja.

**Etiquetado:**
10. **Clases mínimas**: persona, casco, sin casco (cabeza visible sin casco), alta visibilidad en torso, sin alta visibilidad, arnés visible, **zona** (polígono de borde, vano, zona de izaje) y atributos `ocluido`, `lejano`, `nocturno`, `polvo`. Nunca identidad, empresa como clase ni «misma persona que».
11. **Etiquetado sobre imagen ya anonimizada**, por personal de el operador de Alertín o un encargado con contrato; el autoetiquetado (SAM 2, Apache-2.0 [V research 05]) se revisa a mano.
12. **Tamaño**: 300-1.000 imágenes propias para afinar sobre Construction-PPE [I, research 02 §1.2]; separar entrenamiento y prueba **por obra**, no por cuadro, para medir el cambio de dominio de verdad.

**Salida y conservación:**
13. **Lo que sale de la obra son conteos por zona y franja**: «losa 5, 10:00-11:00: 9 personas, 1 sin casco visible». Nada por persona.
14. **Conservación**: cuadros anonimizados para el dataset con plazo y borrado definidos en el contrato; registro de qué dataset tocó cada corrida de entrenamiento (`ATRIBUCIONES.md`) [research 06 §1.6].
15. **Nunca sirve para sancionar**: ni el dato agregado ni el cuadro; si el resumen muestra una zona con baja tasa de casco, el prevencionista va, conversa, ajusta señalética o charla de 5 minutos, y si corresponde aplica el RIOHS por **constatación directa** [V, Ley 16.744 art. 67 + 2328/130 vía fichas; I procedimiento].

### E. Alternativas y complementos
| Opción | Ventaja | Límite | Marca |
|---|---|---|---|
| Datos sintéticos desde el IFC (personas con EPP en la losa) | Sin datos personales; arnés y borde a voluntad | Brecha sintético-real; ver `datos-sinteticos-bim-vision.md` | [I] |
| SynthSite (55 clips, persona bajo carga) | Muestra que ofuscar la apariencia **conservando la estructura del cuerpo** mantiene mejor la utilidad que suavizar | Es carga suspendida, no EPP | [V resumen, arXiv 2607.16351, vía OpenAlex] |
| Sensor en el EPP (gancho o arnés instrumentado) | Es lo único que dice «conectado» | Otro producto; dato por persona, más invasivo | [I, `lit-safety-vision` temas nuevos] |

### F. Recomendación: ¿Alertín debería detectar EPP?
**Sí, acotado.** [I, decisión de diseño a validar por revisión legal y Rodrigo]
- **Qué sí:** tasa agregada de casco y alta visibilidad **por zona y franja horaria**, en el **resumen diario** del prevencionista, con su intervalo de confianza y la precisión medida en obra. «Arnés visible» solo dentro de la **zona de borde** definida desde el BIM o el plano de losa, y siempre después de la pregunta «¿hay baranda?» (DS 44 art. 9: protección colectiva antes que EPP [V vía `ley-16744-ds44`]).
- **Por qué sí:** el EPP faltante es una condición de la zona (falta de entrega, de señalética, de supervisión) que el prevencionista puede corregir; la detección de casco es lo más maduro de la literatura; el dato agregado no necesita identificar a nadie.
- **Qué no:** alerta en caliente por casco o chaleco (fatiga de alarma y precisión insuficiente fuera del set, ver `lit-safety-vision` §umbrales); seguimiento de una persona entre cuadros o cámaras para «confirmar» que es la misma (re-ID = identificar); rankings por empresa o cuadrilla; usar el dato para multar; prometer «arnés conectado»; prometer reducción de accidentes (nadie la midió).
- **Cuándo no del todo:** si la constructora no tiene el capítulo de cámaras en el RIOHS, si no hay contrato de encargo o si la anonimización en el dispositivo no pasó la revisión del 5 %, Alertín no detecta EPP en esa obra; usa solo condiciones de zona sin personas (baranda, vano, acopio).

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
- «¿Puedo entrenar con SH17 / CHV / Pictor para el producto?» → No: SH17 es no comercial; CHV y Pictor no tienen licencia y mezclan fotos de internet. Sirven para evaluar, en carpeta aparte.
- «¿Qué dataset de EPP puedo usar comercialmente?» → Construction-PPE de Ultralytics (CC BY 4.0, con atribución, sin instalar la librería AGPL) y fotos propias anonimizadas; SHEL5K solo si revisión legal lo libera.
- «¿El modelo detecta si el arnés está enganchado?» → No; solo si se ve un arnés puesto.
- «¿Me dices quién no tenía casco en la losa 5?» → No. Te digo que en la losa 5 entre 10:00 y 11:00 hubo 1 de 9 personas sin casco visible; el prevencionista verifica en terreno.
- «¿Puedo multar con el reporte de Alertín?» → No con el reporte ni con el cuadro: la multa del art. 67 de la Ley 16.744 se aplica por constatación directa según el RIOHS (2328/130).
- «¿Necesito el consentimiento firmado de cada trabajador para la captura?» → No si la imagen se anonimiza en el dispositivo y la medida está en el RIOHS e informada; sí si se guarda algún original sin difuminar.
- **Alertas que Alertín se da a sí misma (de gobierno, no de obra):** obra sin capítulo de cámaras en el RIOHS; revisión del 5 % de difuminado sin hacer o con caras visibles; pedido de exportar cuadros sin anonimizar; corrida de entrenamiento con un dataset de `eval-only/`; precisión medida en obra bajo el umbral acordado (la clase pasa a «no reportar»).

## Errores comunes y trampas
1. **«Está en GitHub con MIT, entonces es libre».** La MIT es del código; las fotos de SHWD vienen de Google y Baidu [V].
2. **«Roboflow dice CC BY 4.0».** Vale la licencia del dueño original, no la del fork [V, research 02].
3. **Creer que Construction-PPE es todo foto real.** Mezcla imágenes generadas y autoetiquetado por IA [V]: sirve, pero no reemplaza el set chileno.
4. **Citar el mAP del paper como desempeño en Chile.** Es del set del autor.
5. **Difuminar solo en producción y entrenar con caras.** El casco pierde 7 % al cambiar [V, CHV]; entrenar como se opera.
6. **Separar entrenamiento y prueba por cuadro.** Cuadros vecinos de la misma obra inflan la cifra; separar por obra [I].
7. **Usar el resumen de EPP para multar o despedir.** Doctrina 2328/130 y riesgo de tutela (CT arts. 485 y 489) [V vía ficha videovigilancia].
8. **Decir que la Ley 21.719 rige el 1-dic-2026.** Rige el 15-oct-2027 (Ley 21.855) [V vía fichas].
9. **«Seudonimizar» con un ID de persona en el tracker y llamarlo anonimizar.** Si se puede reidentificar, sigue siendo dato personal (art. 2 l) [V vía ficha].
10. **Bajar del arXiv por script.** `export.arxiv.org/robots.txt` dice `Disallow: /` (leído 28-nov); usar `arxiv.org/abs` (permitido, crawl-delay 15) u OpenAlex.

## Verificación adversarial
| Conclusión | Qué la contradice | Resolución |
|---|---|---|
| Construction-PPE es usable comercialmente | La librería y el YAML de Ultralytics dicen AGPL-3.0 | La página separa: imágenes y anotaciones CC BY 4.0 «including commercial use» [V]; se baja el zip, no se instala la librería |
| Pictor y CHV no sirven para el producto | CHV dice «open for free use»; forks en Roboflow dicen CC BY | Sin archivo de licencia (`license: null`) y con fotos de internet: sin permiso escrito, solo evaluación [V] |
| Anonimizar en el dispositivo saca la captura de la ley de datos | El difuminado automático falla; sin tasa publicada en obra | Diseñar igual como encargado, revisar el 5 % y no guardar originales [I] |
| La multa por no usar EPP no puede apoyarse en Alertín | Ley 16.744 art. 67 obliga a contemplar multas por no usar EPP | La multa existe; lo que la doctrina DT descarta es fundarla en lo grabado [V]; se funda en la constatación directa |
| Detectar EPP agregado no es vigilar personas | Un conteo «1 de 9 sin casco en losa 5 a las 10:00» puede reidentificar si la cuadrilla es de 1-2 personas | Umbral mínimo de agregación (por ejemplo, no reportar franjas con menos de 5 personas) [I, a validar con revisión legal] |
| Hard Hat Workers es dominio público | research 02 lo dio [V] y research 05 lo bajó a [I]; hoy la página no cargó (Cloudflare) | Queda [I] hasta abrir la fuente del autor |

## Fuentes (URL, fecha de consulta)
- Ultralytics, Construction-PPE: https://docs.ultralytics.com/datasets/detect/construction-ppe (28-nov-2026).
- API GitHub (licencia y README, 28-nov-2026): `api.github.com/repos/ahmadmughees/SH17dataset`, `ciber-lab/pictor-ppe`, `ZijianWang-ZW/PPE_detection`, `njvisionpower/Safety-Helmet-Wearing-Dataset`, `wujixiu/helmet-detection`. Robots: github.com recomienda su API (leído 28-nov).
- OpenAlex (resúmenes, 28-nov-2026): doi 10.3390/s21103478 (CHV); 10.1016/j.jnlssr.2024.09.002 (SH17); 10.3390/s22062315 (SHEL5K); 10.7717/peerj-cs.999 (CHVG); 10.1093/jcde/qwad042 (túnel); 10.1038/s41598-026-53052-y; 10.3390/app16104613; 10.3390/s23031682; arXiv 2607.16351 (SynthSite). `api.openalex.org/robots.txt`: Allow /.
- public.roboflow.com (Hard Hat Workers): desafío Cloudflare, no leído (28-nov).
- Internas: `conocimiento/research/02-vision-sensores-maquinas.md` §1; `05-datasets-vision-licencias.md`; `06-licencias-datasets-legal.md` §1, §3; fichas `lit-safety-vision`, `captura-360-protocolo-obra`, `datos-sinteticos-bim-vision`, `../normativa/videovigilancia-laboral-dt-ley21719`, `../normativa/ley-21719-datos-trabajadores-obra`, `../normativa/reglamento-interno-orden-higiene-seguridad`, `../normativa/ds18-certificacion-epp-isp`, `../normativa/ley-16744-ds44`.
- No verificado hoy: texto de Ley 19.628 arts. 2 y 4 y de la Ley 21.719 (tomados de las fichas normativas, leídas en BCN el 27 y 28-nov); licencias de CHVG y Hard Hat Workers; procedencia y tamaño de PPE 5-Class.

## Temas nuevos que abrió esta ficha (para el backlog)
- `anonimizacion-borde-imagenes-obra` (ciencia): ya propuesto por `captura-360`; sumar el costo de −7 % en casco (CHV) y la tasa de falsos negativos de difuminado con casco y cubrenuca.
- `umbral-agregacion-k-anonimato-reportes-obra` (ciencia): tamaño mínimo de grupo para que un conteo por zona y franja no reidentifique (k-anonimato aplicado a reportes de obra).
- `epp-chileno-catalogo-visual` (oficio): cómo se ve el EPP real en obra chilena (cubrenuca, legionario, chaleco geólogo, colores de casco por empresa, arnés y estrobo) como guía de etiquetado.
