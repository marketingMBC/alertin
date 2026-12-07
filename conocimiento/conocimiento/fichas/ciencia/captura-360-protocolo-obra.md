# Captura de realidad con cámaras 360° en obra: protocolo, mercado, ciencia y privacidad
Área: ciencia · Fecha: 2026-11-27 · Confianza: media (DOI y metadatos verificados en Crossref; resúmenes leídos en 8 papers; guías de captura leídas en la fuente para HoloBuilder/FARO, Cintoo y Multivista/Hexagon; OpenSpace y DroneDeploy bloquearon la lectura directa con Cloudflare y quedan [I]; ley y DT leídas en fuente primaria) · Autor: Investigación asistida por IA · Sirve a: Alertín (protocolo de captura y alertas), especialista openBIM y hardware (piloto), revisión legal (aviso a trabajadores)

Convención: [V] = leído en la fuente el 27-nov-2026 · [I] = inferido, de resumen de buscador o práctica, confirmar antes de usar hacia afuera. Cifras de proveedores marcadas **(vendedor)**.

Para no repetir: la ciencia general de avance automático (Golparvar-Fard, Bosché, Braun, TRL 0 % en 8-9) está en `fichas/ciencia/lit-progress-monitoring.md`; cómo se alinea una nube con el BIM (ICP, ArUco, error de registro) en `registro-bim-nube-puntos.md`; el VLM que redacta el parte en `vlm-parte-diario-obra.md`; el marco legal de fotos con trabajadores y el orden de anonimización en `research/06-licencias-datasets-legal.md` §3. El panorama comercial (Buildots, OpenSpace + Disperse, Doxel, Track3D, ObraLink) está en `research/01-estado-del-arte-agentes-construccion.md` §2.3. Esta ficha cubre **cómo se captura** y **qué pasa con las personas que salen en la imagen**.

## En una frase
La 360° en casco o en bastón es el sensor más barato para documentar interiores semana a semana, pero solo sirve para medir avance si el recorrido se repite igual (mismo inicio, mismo orden, un piso por video, buena luz) y si se anonimiza antes de guardar; la ciencia ya la alinea con el BIM con error de decímetros y menos trabajo manual, mientras los proveedores prometen «precisión» sin publicar cifras, y en Chile cualquier cámara que capte trabajadores debe estar en el reglamento interno y no puede usarse para evaluar a personas.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **Tres modos de captura, tres preguntas distintas.** (a) **Recorrido 360° caminando** (casco o bastón): interiores, de tabiquería a terminaciones; la base de OpenSpace, Buildots, HoloBuilder, Cupix, DroneDeploy Walk. (b) **Cámara fija o time-lapse** (poste, edificio vecino, pluma de grúa): obra gruesa, fachada, logística, continuo y sin operador, pero un solo punto de vista. (c) **Dron**: exterior, techumbre, movimiento de tierra (ver `lit-progress-monitoring` tabla D) [V guía Multivista: el modo video es «best for interiors from framing through finishing» y para obra de terreno, losa y fundaciones recomienda fotos 360 sueltas].
2. **Lo que mide de verdad una 360° es «cómo se veía este punto este día».** Medir avance por elemento exige además **registrar** la trayectoria con el BIM y un detector o una persona que decida «construido/no». La 360° sola no da tolerancias: para eso, láser con targets (`registro-bim-nube-puntos`).
3. **Frecuencia.** OpenSpace recomienda entre una y tres capturas por semana según la velocidad de la obra, y hay clientes que capturan casi a diario [I, resumen de buscador de support.openspace.ai; página con Cloudflare]. Regla práctica para Alertín [I]: obra gruesa, una vez por semana el mismo día (antes del estado de pago); terminaciones e instalaciones, dos a tres veces por semana; **siempre una captura antes de cerrar cielo o tabique** (lo que queda tapado ya no se documenta).
4. **El recorrido fijo es lo que permite comparar.** Mismo punto de partida (marcado en el plano), mismo sentido de giro, un video por piso o sector, nunca cambiar de piso dentro de un video [V HoloBuilder/FARO; V Multivista]. Videos de menos de 10 min; si el piso es grande, se parte en sectores [V Multivista; Cintoo fija 9 min máximo por video en su modo simple].
5. **Las personas salen en la foto.** La imagen de un trabajador identificable es dato personal (Ley 19.628 art. 2 letra f) y su tratamiento exige ley que lo permita o autorización escrita e informada (art. 4) [V, corpus BCN]. La DT exige que el control por cámaras esté en el **reglamento interno** y respete los derechos fundamentales, y que la vigilancia del trabajador sea solo un efecto «accidental» del sistema [V, Ord. DT 408, 6-jun-2025]. El difuminado automático de caras de los proveedores **no es perfecto** y muchas veces viene apagado [V FARO/HoloBuilder].
6. **El 15-oct-2027 cambia la vara.** Con la Ley 21.719 (fecha fijada por la Ley 21.855, DO 23-nov-2026) los rasgos faciales usados para identificar son **dato biométrico sensible** (art. 16 ter), rige el principio de proporcionalidad (art. 3 letra c) y un dato anonimizado (irreversible) deja de ser dato personal (art. 2 letra k) [V, corpus BCN]. Diseñar hoy con anonimización en origen evita rehacer el piloto en 2027.

## Detalle técnico (cifras, artículos, procedimientos)

### A. Protocolo de captura 360° caminando (síntesis de guías de proveedores)
| Parámetro | Recomendación | Fuente | Marca |
|---|---|---|---|
| Velocidad | «Normal, steady pace» (HoloBuilder) · «steady, moderate» (Multivista) · mitad de la caminata normal, **2-3 km/h**, «más lento siempre es mejor» (Cintoo) · 4-6 km/h, la constancia importa más que la cifra (Prevu3D) | Guías oficiales | [V] HoloBuilder, Multivista, Cintoo · [I] Prevu3D (resumen de buscador) |
| Altura y montaje | Sobre la cabeza, hasta 2 m del suelo, cámara vertical sin girar el bastón (Cintoo) · bastón o soporte de casco, sobre la cabeza (Multivista) | Guías oficiales | [V] |
| Arranque | Caminar 2 s en línea recta para que el seguimiento se inicialice (Multivista) · verificar que graba antes de caminar (HoloBuilder) | Guías | [V] |
| Inicio y fin | Separados **al menos 5 m**, idealmente en esquinas opuestas; si el recorrido es un círculo, partirlo en dos videos (HoloBuilder) · cerrar lazos cuando se pueda (Cintoo) | Guías | [V] |
| Giros y salas chicas | Sin pivotear: arco suave (Multivista) · detenerse ~3 s en salas chicas (HoloBuilder) | Guías | [V] |
| Puertas | Abiertas antes de partir; cruzarlas muy lento o deteniéndose (HoloBuilder, Cintoo) | Guías | [V] |
| Escaleras y pisos | Un piso por video; para cambiar de piso, detener, cambiar plano y grabar de nuevo (HoloBuilder) · si se capturan escaleras: descanso inferior, escalera completa, descanso superior, muy lento (Cintoo) | Guías | [V] |
| Iluminación | Bien iluminado; frenar al pasar de claro a oscuro para que la exposición se ajuste; sol directo en el lente y contrastes extremos degradan; en zonas oscuras, luz adicional (HoloBuilder, Cintoo, Multivista) · OpenSpace sugiere luces de casco | Guías + blog OpenSpace (2-sep-2025) | [V] |
| Distancia a lo que se documenta | Ideal unos 3 m («within 10 feet»); a menos de ~1,5 m («5 feet») baja la calidad (OpenSpace) | Blog OpenSpace 2-sep-2025 | [V] (vendedor) |
| Zonas difíciles | Pasillos blancos largos y tramos rectos sin rasgos: el seguimiento se pierde (Cintoo) | Guía | [V] |
| Lente | Limpiar antes de cada recorrido (OpenSpace, Multivista) | Guías | [V] |
| Formato | Cintoo modo simple: 5,7K, 10 fps, 60 Mbps, máx. 9 min, «no cambiar» | Guía Cintoo | [V] (vendedor) |
| Operador | No ponerse **delante** de la cámara; el operador fuera del campo visual; **avisar al personal** cuando se captura (Cintoo) | Guía | [V] |

### B. Cámara fija, time-lapse y cámara en pluma de grúa
| Hallazgo | Detalle | Marca |
|---|---|---|
| Cámaras en la punta de plumas de grúa + puntos de control en terreno → COLMAP → fachada rectificada → YOLOv8 | Avance de **muro cortina** por piso en un rascacielos: reconstrucción con precisión de **decímetros** y **95,9 % de precisión** en la identificación del avance del muro cortina | [V resumen] Zhong, Lu, Wang & Li, Proc. 6th ICCBEI, *Kalpa Publications in Computing* 22, 10.29007/s3k8 |
| Cámaras de vigilancia fijas → detección y seguimiento de muros prefabricados → estado al BIM | Ya en `lit-progress-monitoring` (ref. 19) | [V] Wang et al. 2021, 10.1061/(ASCE)CP.1943-5487.0000933 |
| Video de vigilancia en interior con poca luz → YOLOv4 adaptado + DenseNet + conteo por morfología/Hough | Cuenta pilas de palmetas de piso elevado y operarios; mejor exactitud y tiempo que YOLOv4 base; separa material acopiado, instalado y desecho | [V resumen] Wong, Bameri, Ahmadian Fard Fini & Maghrebi (2023), *Construction Innovation* 25:461-489, 10.1108/CI-10-2022-0275 |
| Time-lapse con poca luz ambiente | Reconocimiento de maquinaria en videos time-lapse con iluminación baja; caso de estudio | [V título] Ren et al. (2015), Computing in Civil Eng., 10.1061/9780784479247.011 |
| Panorámicas desde dron | Generación automática de panorámicas de alta resolución en obra, con preprocesamiento | [V título] Bang et al. (2017), *AutCon*, 10.1016/j.autcon.2017.08.031 |
| Proveedores de time-lapse | **OxBlue**: «HD photos, time-lapse, and live streaming», IA para «activity, safety and weather»; «51 k+ jobsites monitored» **(vendedor)**, sin cifras de resolución ni intervalo en la portada. **EarthCam**: ConstructionCam 4K con PTZ de 360°, IA que identifica «over 110 types of construction materials, vehicles and safety issues» **(vendedor)**. Ninguna portada menciona difuminado de personas | [V] oxblue.com, earthcam.net, 27-nov |

Límite de la cámara fija [I + lit-progress-monitoring]: punto de vista único, oclusión, interior invisible. Sirve para logística, obra gruesa y fachada; no reemplaza el recorrido interior.

### C. Papers sobre 360° para avance (no repetidos en `lit-progress-monitoring`)
| Ref. | Autores, año, medio, DOI | Qué hicieron | Resultado | Marca |
|---|---|---|---|---|
| 1 | Barbosa & Costa (2022), *IOP Conf. Ser.: Earth Environ. Sci.* 1101:082007, 10.1088/1755-1315/1101/8/082007 | Dos casos exploratorios: **360° en el casco** para interiores + fotogrametría con dron para exterior, ambos contra BIM | Propone un método para obra residencial (mucho interior) y evalúa fortalezas, límites y recomendaciones de uso de la 360° | [V resumen] |
| 2 | Bagh, Hwang & Han (2026), Computing in Civil Engineering 2025, 10.1061/9780784486436.075 | 360° + SLAM visual + **marcadores fiduciales** con coordenadas BIM medidas → matriz de transformación SLAM→BIM | Valida en un caso de estudio; sin cifras en el resumen | [V resumen] |
| 3 | Hwang, Bagh & Han (2026), *J. Constr. Eng. Manage.*, 10.1061/JCEMD4.COENG-18279 | Puntos de referencia registrados en el BIM **dentro** del ajuste de haces del SLAM 360° (no alineación posterior) | **RMSE medio 26,22 % menor** que un SLAM visual 360° del estado del arte, aun sin cierre de lazo, y **39,54 % menor** que el mismo sistema sin cierre de lazo; **95,80 % menos tiempo** de alineación que a mano | [V resumen] |
| 4 | Faqir, Alshibani, Mohammed & Billah (2026), preprint SSRN, 10.2139/ssrn.6205388 | **Insta360 X4** a intervalos fijos + **SAM** (segmentación con cajas como prompt) + BIM; % de avance = cobertura de máscara por muro y piso; alimenta valor ganado (EVM) | Caso residencial en terminaciones (estuco, cerámica, pintura): la cerámica aparece como principal causa de sobrecosto; «daily, repeatable» con hardware común. **Preprint, sin revisión de pares; sin cifras de precisión en el resumen** | [V resumen] |
| 5 | Chauhan & Seppänen (2025), preprint SSRN, 10.2139/ssrn.5085727 | Avance a nivel de actividad con detección y localización de objetos en **video 360°** de interiores | Resumen no disponible | [V título] |
| 6 | Pal, Lin, Hsieh & Golparvar-Fard (2024), *AutCon* 105157, 10.1016/j.autcon.2023.105157 | Avance a nivel de actividad por segmentación semántica de imágenes ortográficas informadas en 3D | Cifras no leídas | [V título y DOI] |
| 7 | Dong, Lu & Chen (2024), *AutCon* 105448, 10.1016/j.autcon.2024.105448 | Recuperación de nubes semánticas por **renderizado neuronal** para avance interior | Cifras no leídas | [V título y DOI] |
| 8 | Shim, Paik, Kim & Kim (2026), *AutCon* 107336, 10.1016/j.autcon.2026.107336 | Registro global BIM-mapa SLAM con escaneo LiDAR virtual y aprendizaje profundo | Cifras no leídas | [V título y DOI] |
| 9 | Pokuciński et al. (2023), *Procedia Computer Science*, 10.1016/j.procs.2023.10.233 · Chou et al. (2020), WACV, 10.1109/WACV45572.2020.9093262 | YOLOv5 en panorámicas **equirectangulares** de interiores · dataset 360-Indoor de objetos en imágenes equirectangulares | La distorsión equirectangular obliga a adaptar detectores o a cortar la esfera en vistas planas (cubemap) [I] | [V títulos] |
| 10 | Roh, Aziz & Peña-Mora (2011), *AutCon*, 10.1016/j.autcon.2010.07.003 | Modelo de **recorrido 3D** por objetos para avance interior (antecedente) | — | [V título; segundo y tercer autor [I]] |

Otros usos de la misma 360° (no avance): capacitación inmersiva de seguridad con panorámicas reales, 30 practicantes, 92 % valoró bien la interfaz [V resumen, Taha, Abdelaty & Marzouk 2025, *ITcon*, 10.36680/j.itcon.2025.047]; visitas virtuales a obra con humanos virtuales [V título, Eiris, Wen & Gheisari 2020/2021, 10.1061/9780784482865.117 y 10.1016/j.autcon.2021.103754].

**Señal de riesgo:** el mismo hardware sirve para vigilar personas. Hwang, Afifi & Han (2026, *AutCon* 106844, 10.1016/j.autcon.2026.106844) reconocen **acciones de trabajadores** con cámara en la cabeza y SLAM visual [V título]. Alertín no hace eso (ver §E).

### D. Productos del mercado: qué prometen y qué miden
| Producto | Captura | Qué prometen | Qué miden de verdad / qué se sabe | Privacidad |
|---|---|---|---|---|
| **Buildots** | «360 cameras, drones or laser scans»; captura propia o servicio gestionado | «Predict delays weeks in advance with a high degree of accuracy», «pinpoint accuracy» en interiores **(vendedor)**; procesa capturas en 24-36 h | Avance por elemento contra BIM y programa; **sin cifra de precisión publicada** [V buildots.com/product, 27-nov; research 01] | Solo SOC 2 Tipo 2, ISO 27001, GDPR; nada sobre trabajadores en la página de producto [V] |
| **OpenSpace** (+ Disperse) | 360° caminando | Captura con IA «and human verified» | Avance por hito con verificación humana; no requiere BIM (research 01) | Difuminado de caras **a pedido** a soporte; según la versión en chino también difumina el cuerpo; no cubre Field Notes ni LiDAR; el cliente responde por el consentimiento y se sugiere aviso y capturar con poca gente [I, resumen de buscador; página bloqueada] |
| **HoloBuilder / FARO** (SiteWalk, Sphere XG) | 360° video o foto | «AI fully automated faceblurring» | — | Se activa **a pedido** por espacio de trabajo; pixela por defecto; **irreversible**; «cannot completely eliminate the rate of false-negatives or false-positives»; en fotos nuevas puede tardar ≥24 h; retoque manual en WebEditor [V help.holobuilder.com, 27-mar-2026] |
| **Cintoo** | Ricoh 360° en bastón | Captura simple 5,7K | Nube y comparación con BIM (producto); guía técnica detallada | **Difuminado de caras activo por defecto**; el usuario responde por anonimización adicional; avisar al personal [V help.cintoo.com] |
| **DroneDeploy Walk** | 360° caminando | Privacy Mode | — | Enmascara caras y cuerpos, método de reducción de resolución [I, resumen de buscador; página con Cloudflare] |
| **Matterport** | Cámara propia y 360° | — | — | Quitó el difuminado automático de caras de la Capture App por problemas de calidad [I, resumen de buscador] |
| **OxBlue, EarthCam** | Cámara fija / PTZ / time-lapse | Ver §B **(vendedor)** | — | No mencionado en portada [V] |
| **ObraLink** (Chile) | Ver research 01 | — | — | Sin revisar en esta ficha |

Conclusión del cruce: ningún proveedor publica precisión independiente (coincide con research 01) y el difuminado es **opcional, a pedido o imperfecto** en la mayoría. Si Alertín usa imágenes de un proveedor, la constructora debe pedir que se active y que no se guarde el original.

### E. Privacidad de trabajadores: marco chileno aplicado a la 360°
| Norma | Qué dice (resumen) | Qué implica para la captura | Marca |
|---|---|---|---|
| Ley 19.628 art. 2 f | Dato personal = información de personas naturales identificadas o identificables | Una cara o un nombre en el casco en una 360° es dato personal | [V corpus BCN idNorma 141599] |
| Ley 19.628 art. 4 | Tratamiento solo si la ley lo autoriza o el titular consiente expresamente, informado del propósito, **por escrito**, revocable | Si se guarda la imagen sin anonimizar: autorización escrita; si se anonimiza en origen, basta aviso + contrato (inferido en research 06) | [V corpus] |
| Código del Trabajo art. 5 inc. 1 | Las facultades del empleador tienen como límite las garantías constitucionales, en especial intimidad, vida privada y honra | Nada de capturas en baños, vestidores, casino | [V corpus] |
| CdT art. 154 (reglamento interno) y 154 ter | El reglamento interno fija obligaciones, prevención y medidas; el empleador guarda reserva de los datos privados del trabajador | La cámara (fija o 360°) debe estar descrita en el RIOHS | [V corpus] |
| Ord. DT 408 (6-jun-2025) | La DT no autoriza cámaras, fiscaliza; el control por cámaras debe estar en el reglamento interno respetando derechos fundamentales; finalidad: seguridad de personas o instalaciones o exigencia técnica del proceso; la vigilancia del trabajador solo como efecto secundario «accidental» | Medir avance de obra es finalidad técnica; vigilar personas no | [V dt.gob.cl] |
| Ord. DT 388/32 (2-sep-2026) | Sobre tecnología de prevención de fatiga: no requiere autorización previa; la DT verifica finalidad declarada, trabajadores informados, uso solo para el fin y alerta al trabajador; la información **no puede usarse para evaluar desempeño, medir productividad individual ni sancionar**; datos bajo Ley 19.628 y art. 154 ter; deja sin efecto doctrina anterior incompatible | Es doctrina sobre otro tipo de sistema; aplicarla por analogía a la 360° es **[I]**, pero marca la línea: nada de productividad por persona | [V texto dt.gob.cl; aplicación a 360° = I] |
| Ley 21.719 (rige 15-oct-2027) | Art. 2 k: anonimización irreversible, el dato anonimizado deja de ser personal · art. 3 c: proporcionalidad y supresión o anonimización al cumplir el fin · art. 16 ter: datos biométricos (incluye rasgos faciales que permiten identificación única) | Anonimizar en el borde, guardar solo lo necesario, cero reconocimiento facial | [V corpus BCN; fecha por Ley 21.855] |

Estudio de percepción (arXiv 2408.04844, 2024, sin DOI): en video 360° el intercambio de caras («face-swapping») se ve más realista que el difuminado o las cajas negras, pero los participantes dudaron de que anonimice de verdad [V resumen arXiv]. Para obra: **difuminado o pixelado fuerte e irreversible**, no face-swap.

## Cómo lo usa Alertín en obra
**El celular o la 360° es un sensor más**, igual que el parte diario o la planilla de avance: Alertín no decide solo, propone y el jefe de obra confirma (research 01).

Flujo propuesto [I, a validar en piloto]:
1. **Plan de captura** por obra: rutas por piso dibujadas sobre el plano, punto de partida marcado con un marcador impreso (ArUco amarrado a un GUID del BIM, como en `registro-bim-nube-puntos` y en Bagh 2026), día fijo.
2. **Captura** con la checklist de §A.
3. **Anonimización en el borde** antes de subir (orden de research 06 §3.4): caras, nombres en casco y chaleco, patentes; quitar EXIF y GPS fino; no guardar el original; revisión humana del 5 %.
4. **Registro** con el BIM (marcadores o puntos de referencia, Hwang 2026) y **detector entrenado** que cuenta y ubica; el VLM solo describe y redacta (`vlm-parte-diario-obra`).
5. **Salida agregada**: avance por partida, piso y sector; nunca por persona.

Preguntas que podrá responder:
- «¿Cada cuánto hay que pasar con la 360°?» → una por semana en obra gruesa, dos o tres en terminaciones, siempre antes de cerrar cielo o tabique (guía de proveedor + práctica [I]).
- «¿Por qué no sirve el video de ayer?» → se mezclaron pisos, pasó de 10 min, partió y terminó en el mismo punto, sala oscura, o no siguió la ruta de la semana anterior.
- «¿Con la 360° puedo controlar que el muro esté a plomo?» → no; eso es láser con targets.
- «¿Puedo usar las fotos para ver quién trabaja menos?» → no: ver Dictamen DT 2328/130 y Ord. DT 408; Alertín no lo hace.
- «¿Qué letrero pongo?» → quién trata, para qué (avance de obra), que no hay reconocimiento facial, cuánto se guarda, a quién reclamar (research 06 §3.3).

Alertas que podrá dar:
- «Falta la captura semanal del piso 7» · «el video del piso 4 dura 14 min: partilo» · «este video cruza de piso 3 a piso 4» · «la captura del sector B tiene 40 % de cuadros oscuros» · «el recorrido de hoy no pasa por el shaft que se cierra mañana» · «hay caras sin difuminar en 3 cuadros: no se guarda hasta corregir» · «la cámara fija nueva apunta al casino: reubicar».

## Errores comunes y trampas
1. **Creer la «pinpoint accuracy».** Ningún proveedor publica precisión independiente; tratarlo como (vendedor).
2. **Recorridos distintos cada semana.** Sin ruta fija, la comparación cuadro a cuadro (split view) no sirve.
3. **Usar la 360° para tolerancias.** Es documentación y avance; la verificación dimensional es otra herramienta.
4. **Dar por hecho que el proveedor difumina.** En OpenSpace y FARO se pide; en FARO puede tardar 24 h y hay falsos negativos; Matterport lo sacó. Hay que pedirlo por contrato y muestrear.
5. **Guardar el original «por si acaso».** Convierte la base en datos personales con autorización escrita individual (art. 4).
6. **Confundir aviso con consentimiento.** El consentimiento del trabajador frente al empleador es débil (research 06); la base debe ser la finalidad técnica + reglamento interno + anonimización.
7. **Medir productividad por persona** con las imágenes: choca con el Dictamen DT 2328/130 y el Ord. DT 408.
8. **Detector de cámara normal sobre imagen equirectangular.** La distorsión en polos y bordes baja el desempeño; cortar en vistas planas o usar modelos adaptados [I].
9. **Pasillos blancos, sol directo y puertas cerradas** rompen el seguimiento; la culpa no es del software.
10. **Citar el Ord. DT 388/32 para cámaras.** [corregido 27-nov, ficha videovigilancia-laboral-dt-ley21719] El 388/32 excluye expresamente la videovigilancia de recintos; para cámaras de obra rigen el Dictamen 2328/130, el ORD 798 y el ORD 408, con el reglamento interno (CdT 154; reserva de datos hoy en el art. 154 ter).
11. **Citar la Ley 21.719 «desde el 1-dic-2026».** La fecha vigente es el 15-oct-2027 (Ley 21.855).

## Verificación adversarial
| Conclusión | Fuente que la tensiona | Resolución |
|---|---|---|
| La 360° registrada contra BIM ya es precisa | Hwang 2026 reporta mejoras **relativas** de RMSE, no un error absoluto en cm en el resumen; Zhong (grúa) llega a decímetros | Se dice «mejora relativa» y «decímetros» y no se promete precisión de centímetros |
| Faqir 2026 muestra avance automático de terminaciones | Es preprint sin revisión y sin cifra de precisión | Se cita como prueba de concepto, no como evidencia |
| El difuminado automático resuelve la privacidad | FARO admite falsos negativos; Matterport lo retiró; arXiv 2408.04844 muestra dudas de eficacia | Difuminado + revisión humana por muestreo + no guardar original |
| Ord. 388/32 aplica a cámaras 360° | Trata de mecanismos de prevención de fatiga | Se usa como analogía [I]; la norma directa es Ord. 408 + CdT 154 |

## Incertidumbres / no verificado
- Guías de OpenSpace (frecuencia, difuminado) y DroneDeploy (Privacy Mode) leídas solo por resumen de buscador: Cloudflare bloqueó la lectura directa. Reverificar con navegador.
- Cifras de los papers 5-9 (resúmenes de Elsevier y SSRN no disponibles en APIs abiertas; OpenAlex agotado y Semantic Scholar con 429 el 27-nov).
- No se encontró estudio con **tasa de falsos negativos** de difuminado de caras en obra con casco y en 360°.
- Intervalos de foto y resolución de OxBlue y EarthCam: no publicados en portada.
- La búsqueda web se agotó durante la ficha: no se revisaron Cupix, StructionSite, Reconstruct ni ObraLink en su fuente.

## Fuentes (URL, fecha de consulta)
1. HoloBuilder/FARO, «VideoMode best practices»: https://help.holobuilder.com/en/articles/8435615-videomode-best-practices · 27-nov-2026 (T2, vendedor).
2. FARO/HoloBuilder, «Increasing privacy through AI – fully automated FaceBlurring» (27-mar-2026): https://help.holobuilder.com/en/articles/9273197-increasing-privacy-through-ai-fully-automated-faceblurring · 27-nov.
3. Cintoo, «Acquisition with 360 Ricoh camera»: https://help.cintoo.com/en/support/solutions/articles/101000573973-acquisition-with-360-ricoh-camera · 27-nov.
4. Multivista/Hexagon, «360 Walk best practices»: https://support.multivista.com/en/articles/15216702-360-walk-best-practices (la versión en support-buildings.hexagon.com anuncia su retiro) · 27-nov.
5. OpenSpace, «5 tips… site walks» (2-sep-2025): https://www.openspace.ai/blog/5-tips-to-increase-the-effectiveness-of-site-walks-using-360-photo-documentation-technology/ · 27-nov.
6. OpenSpace soporte (caminar, difuminado) https://support.openspace.ai/en/articles/3564935-walking-the-project-site-with-openspace · https://support.openspace.ai/hc/en-us/articles/41950625566611 · DroneDeploy Privacy Mode https://help.dronedeploy.com/hc/en-us/articles/23335241334039 · Prevu3D https://doc.prevu3d.com/docs/360-video-capture-guidelines: **bloqueadas o no abiertas, solo resumen de buscador** [I] · 27-nov.
7. Buildots producto: https://buildots.com/product/ · OxBlue: https://www.oxblue.com/ · EarthCam: https://www.earthcam.net/ · 27-nov (vendedor).
8. Ley 19.628 arts. 2, 4 (BCN idNorma 141599); Ley 21.719 arts. 2 k, 3 c, 16 ter; Ley 21.855 art. único N° 2 (idNorma 1230520); Código del Trabajo arts. 5, 154, 154 ter (idNorma 207436): corpus local `conocimiento/corpus-legal/articulos/*.jsonl`, descargado 27-nov-2026 (T1).
9. DT, Ord. N° 408 (6-jun-2025): https://dt.gob.cl/legislacion/1624/w3-propertyvalue-192793.html · Ord. N° 388/32 (2-sep-2026): https://dt.gob.cl/legislacion/1624/w3-propertyvalue-150795.html · 27-nov (T1).
10. Crossref `api.crossref.org/works/<DOI>`: metadatos y resúmenes de Barbosa 2022, Faqir 2026, Zhong (ICCBEI), Wong 2023; OpenAlex `/works/doi:` resúmenes de Hwang 2026, Bagh 2026, Taha 2025 · 27-nov.
11. arXiv 2408.04844 (export.arxiv.org) · 27-nov.

## Temas nuevos que abrió esta ficha (para el backlog)
- `anonimizacion-borde-imagenes-obra` — detector de caras y nombres en casco sobre equirectangular, tasa de falsos negativos medida, pixelado irreversible, borrado de EXIF; cómo auditar el 5 %.
- `documentacion-instalaciones-antes-de-cerrar` — registro fotográfico/360° de instalaciones sanitarias, eléctricas y de clima antes de cerrar cielo o tabique: quién lo exige (ITO, recepción, garantías) y cómo lo usa la postventa.
- `ruta-captura-fija-por-piso` — diseño de rutas 360° repetibles sobre el plano y marcadores ancla para el piloto de Alertín (cruza con `calibracion-camara-grua` y `registro-bim-nube-puntos`).
