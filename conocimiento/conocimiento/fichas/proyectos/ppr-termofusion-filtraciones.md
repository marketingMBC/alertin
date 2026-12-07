# Patologías de postventa en vivienda chilena: PPR termofusión, filtraciones, humedad, cerámicos y ventanas
Área: proyectos · Fecha: 2026-11-27 · Confianza: alta en el procedimiento PP-R y el índice MINVU (leídos en la fuente primaria); media en patologías de impermeabilización, cerámicos y ventanas (manuales CChC/CDT, recomendaciones no obligatorias); baja en frecuencias y costos de postventa (no hay estadística pública reciente por partida)

Autor: investigación asistida por IA (para Alertín). Convención: **[V]** leído en la fuente el 27-nov-2026; **[I]** inferido, secundario o práctica de obra. **No duplica**: plazos 10/5/3 años, acciones y jurisprudencia están en `fichas/normativa/ley-20016-responsabilidad-calidad.md`; protocolos por partida, PIE y tolerancias CDT en `fichas/oficio/control-calidad-protocolos.md`; valores RIDAA de pruebas de agua y alcantarillado en `fichas/oficio/instalaciones-especialidades.md`. Acá va el **delta**: cómo falla cada partida, qué control lo evita y qué alerta puede dar Alertín.

## En una frase
La postventa chilena es sobre todo agua (filtraciones de redes PP-R, impermeabilizaciones de terrazas, zonas húmedas, subterráneos y ventanas, más condensación), casi siempre por **ejecución** y no por material, y desde 2025-2026 el MINVU la persigue con un manual PP-R, un checklist de «no continuidad» con prueba hidráulica firmada antes de tapar y un índice trimestral de desempeño de constructoras en postventa.

## Lo esencial (lo que un jefe de obra / gerente de proyecto debe saber)
1. **La falla es de instalación, no del tubo.** En 40.254 reclamos de postventa de instalaciones domiciliarias de agua potable y alcantarillado, el 87,5 % fue mala instalación, 8,9 % material, 3,4 % mantención y 0,2 % diseño [V cita del estudio SISS en el Manual PP-R MINVU 2025, cap. 8; el estudio SISS original no se leyó, sin año].
2. **PP-R se termofusiona a 260 °C ± 20 °C**, con corte perpendicular, profundidad de inserción marcada, calentamiento simultáneo de tubo y fitting, inserción sin giro hasta la marca y unión inmóvil durante el enfriamiento [V, Manual PP-R MINVU 2025 §6.1.1]. Rechazo visual: rodón único, irregular o excesivo, quemadura, unión girada o desalineada, sección estrangulada [V, Checklist PP-R 2026, anexo].
3. **Prueba hidráulica antes de tapar**: 10 kg/cm² (10 bar) como mínimo **en el punto de mayor cota** del tramo (bomba y manómetro en el extremo inferior), 10 min sin variación del manómetro, con manómetro calibrado por organismo acreditado; tramos ≥ 20 m; primera prueba antes de hormigonar o cerrar tabiques, segunda recomendada con artefactos instalados [V, Manual PP-R §7, basado en RIDAA art. 103].
4. **Regla de no continuidad (Serviu, 2026)**: no se hormigona, reviste, mete en ducto, tapa ni cierra tabique o zanja hasta completar el checklist PP-R-01, aprobar la prueba y tener la firma de conformidad; cualquier ítem incumplido es rechazo de la partida; **no se aceptan parches ni recalentamiento**: se reemplaza la unión y se repite la prueba completa [V, Checklist PP-R 2026, ítems 35-36].
5. **Impermeabilización**: los puntos que más vuelven en postventa son losas expuestas de estacionamiento, muros y losas de subterráneo, jardineras, terrazas, zonas húmedas, juntas de dilatación, azoteas, cubiertas planas, ventanas, muros exteriores en los primeros 30 cm, piscinas y estanques [V, Manual de Impermeabilización CChC 2023 §15.2, encuesta del Grupo de Impermeabilización]. La prueba de inundación se mantiene **mínimo 48 h** o lo que diga el proyecto [V, ídem §12.1.1].
6. **Casi todos los clientes reclaman algo**: 92 % (2014), 89 % (2015) y 95 % (2016 y 2017) de los clientes reportaron problemas en la vivienda, según la encuesta Adimark citada por la CChC [V cita en Guía Posventa CChC 2018, nota 9; encuesta original no leída].
7. **El MINVU ahora mide a las constructoras en postventa** (Res. Ex. 764, 20-may-2026, DO 29-may-2026): índice trimestral por empresa, ponderado por partida afectada (habilitación de terreno 40 %, obra gruesa 30 %, instalaciones 20 %, terminaciones 10 %), publicado en el sitio del MINVU y usado «en la asignación de proyectos» [V].
8. **Costo de postventa como % de obra: no hay cifra pública citable.** La Guía Posventa CChC dice que «no existe una forma clara» de presupuestarla y que se usa un % del costo directo, un % de la venta neta o la historia de proyectos anteriores, sin dar valores [V]. La única cifra agregada es del Estado: ~US$ 80 millones entre 2020 y 2025 para reparar más de 9.000 departamentos sociales, con filtraciones de PPR entre las fallas [I, Emol 9-jun-2026, cifra del MINVU no leída en fuente primaria] (≈ US$ 8.900 por departamento [I, cálculo propio, no es costo de postventa privada]).

## Detalle técnico

### 1. Redes de agua potable en PP-R

**Normas y material** [V, Manual PP-R MINVU 2025 §3-4, Ditec + Instituto de la Construcción, presentado el 10-dic-2025]:
| Tema | Dato |
|---|---|
| Normas de producto | NCh 3151/1 (tuberías) y NCh 3151/2 (accesorios); instalación y pruebas: NCh 3202 (integra UNE ENV 12108); diseño: NCh 2485 |
| Aprobación | Todo material con resolución de la SISS; certificación por organismos acreditados en el INN; certificado de marca de conformidad y de lote (anexos C y D del manual) |
| Variantes | PP-R, PP-RCT, y ambas con capa intermedia de fibra de vidrio (+FV, menor dilatación) |
| Clases de aplicación | Sanitario solo clase 1 (agua caliente ≤ 60 °C) y clase 2 (≤ 70 °C); 4 y 5 son calefacción |
| Marcado mínimo | Norma, fabricante, dn × espesor y serie (ej. 20 × 2,8 S3,2), material, clase/presión (ej. Clase 1/10 bar), uso AP, año-mes y planta de producción |
| Acopio | Altura ≤ 1,50 m, superficie plana, bajo techo o con lona (UV causa fotooxidación y fragilidad), 5-35 °C, sin arrastrar; > 63 mm no se manipula a mano |
| Métodos de unión | Termofusión socket 16-160 mm; electrofusión desde 16 mm; termofusión a tope desde 200 mm; roscas con inserto metálico (BSP con BSP o NPT con NPT, teflón, sin sobre-apriete) y bridas |

**Por qué filtra una unión** [V, Manual PP-R §8.4]: rodón deformado por exceso de temperatura o tiempo de calentamiento; **un solo cordón** por temperatura o tiempo insuficientes; rebaba excesiva por temperatura alta o movimiento de la pieza; ángulo distinto de 180° por inserción torcida o herramienta dañada. La termofusora con el teflón de los dados dañado «no soldará en forma óptima» y se cambia [V, §6.1.1].

**Por qué falla la red aunque las uniones estén bien** [V, §5.2 y §8.3]: dilatación térmica sin compensar (liras o brazos de dilatación en tramos rectos, recomendado máximo 30 m), puntos fijos mal ubicados (deben ir en derivaciones, cambios de dirección, reducciones y válvulas), abrazaderas fuera de la distancia de UNE EN 12108 (tablas 3 y 4; × 1,3 en vertical). Embutida en hormigón con recubrimiento ≥ diámetro, la propia tubería absorbe la dilatación; a la vista (cielos, tabiques, shafts) necesita fijación y compensación.

**Checklist PP-R-01 del Serviu** [V, MINVU, 29-jul-2026, 36 ítems + 2 opcionales; uno por sector de control; base: Manual PP-R, RIDAA art. 103, Itemizado FSEV, NCh 3151/1-2, NCh 1360, NCh 3202]:
- A. Antecedentes: proyecto sanitario aprobado y coordinado; certificación SISS de cada tubo y fitting; marcado legible; **lotes registrados y vinculados a guía o factura y ubicación**; instaladores en nómina con capacitación; termofusora y dados identificados; manómetro calibrado. Opcional: unión de muestra por instalador, diámetro y procedimiento antes de la instalación masiva.
- B. Recepción y acopio (ítems 9-12). C. Trazado, fijaciones y uniones (13-28). D. Prueba hidráulica y conformidad (29-36): registro de sector, hora, presión inicial y final, manómetro, instalador, calidad, ITO/FTO; **foto mínima**: marcado y lote, trazado, uniones y soportes, manómetro al inicio y al final.
- Control: autocontrol del contratista al 100 %; FTO o supervisor Serviu en presencia aleatoria.

**Contexto** [V, nota MINVU 10-dic-2025]: el ministro Montes dijo que los manuales nacieron de los socavones de Viña del Mar y de «la mala calidad de los PP-R (tuberías plásticas) de esa época», y que después apareció «la impermeabilización de zonas húmedas y también el de los hongos». El MINVU impulsa un proyecto de ley para llevar de 5 a 10 años la responsabilidad por elementos constructivos e instalaciones [I, Emol 9-jun-2026; sin boletín verificado].

### 2. Impermeabilización: terrazas, zonas húmedas, subterráneos
[V, Manual de Impermeabilización en Edificaciones CChC-CDT, ago-2023, §6, §12, §15-16]
- Debe haber **proyecto de impermeabilización** como especialidad, no como nota de arquitectura: «las estadísticas de reclamos de posventa muestran que los problemas de humedad son frecuentes y tienen costos de reparación importantes».
- Causas por origen: **proyecto** (sin solución de singularidades, juntas de dilatación o evacuación de aguas); **cambio de producto o solución sin aprobación del proyectista**; **ejecución** (sustrato mal preparado y no aprobado por ITO, personal sin capacitación, traslapos y retornos no respetados, singularidades mal tratadas, sellos cortados o despegados, condiciones climáticas fuera de ficha, tiempos de secado no respetados, **falta de registro y seguimiento** con las partidas anteriores y siguientes); **mantención** por personal no especializado; **mal uso** (cambio de uso de la cubierta).
- Prueba de inundación en losas: verificar que esté terminada y conforme, canalizar desagües, mantener agua **≥ 48 h** (o lo del proyecto), cubicar el agua (si entra más de lo calculado, se está llenando otro sector), medir evaporación en exterior e inspeccionar por debajo con buena luz, en encuentros y atraviesos. Alternativa: lluvia continua 24 h [V, CDT ET4 losas, 2018].

### 3. Humedad por condensación
[V, CDT Edición Técnica N.º 26 Condensación superficial, 2020]: la condensación aparece cuando la superficie interior (muro, vidrio, metal) está bajo el punto de rocío del aire; fuentes: mala ventilación, calefacción de llama sin evacuación, uso (secado de ropa, cocina); puntos singulares: encuentros muro-losa y techumbre, puentes térmicos; efecto: moho y hongos. Lectura de obra [I]: en postventa la mancha negra en esquinas y detrás de muebles suele ser condensación (uso y ventilación más puente térmico), no filtración; el diagnóstico decide si procede o es mal uso, y el manual del propietario entregado y firmado es la prueba (ver ficha Ley 20.016 §6).

### 4. Desprendimiento y «sopladura» de cerámicos
[V, CDT Edición Técnica N.º 10 Revestimientos cerámicos, ene-2019]: en Chile **no hay norma de adhesivos** cerámicos; se usan UNE-EN 12004, UNE-EN 1348, ISO 13007 e IRAM 45062. Tolerancias de terminación: contacto adhesivo-palmeta **mínimo 70 %** de la superficie (verificado golpeando con martillo pequeño: donde el sonido no es lleno no hay adhesivo efectivo; cuidado con sobrelosas, yeso cartón y hormigón celular que cambian el sonido); diferencia de nivel 1 mm en pisos y 2 mm en muros; canterías ± 2 mm en 3 m; respetar juntas de dilatación de proyecto y perimetrales. Causas típicas [I, práctica]: adhesivo inadecuado al sustrato o vencido, llana dentada insuficiente o «puntos» de pegamento, sustrato húmedo o sucio, sin juntas perimetrales, calefacción o agua caliente bajo piso.

### 5. Ventanas y sellos
[V, CDT «Recomendaciones técnicas para la especificación de ventanas», 2011]: normas NCh 888 (requisitos básicos), NCh 890 (viento), NCh 891 (estanquidad al agua), NCh 892 (estanquidad al aire), NCh 523 (carpintería de aluminio). «El sellado de cerramientos toma más relevancia cada día debido a los costos de post-venta que implica el resellado» y la infiltración de agua; sellar **por dentro y por fuera** del marco, superficies limpias, y ojo con la **silicona acética, incompatible con el hormigón**. Drenaje: tapas y perforaciones de desagüe de la cámara deben quedar libres [V, mismo documento, glosario de piezas]. Ventanas figura además entre las patologías de impermeabilización más frecuentes en postventa (§2).

### 6. Fisuras en tabiques y losas [I]
Sin fuente primaria chilena nueva en esta vuelta. Práctica: fisuras de retracción en losas por curado deficiente (ver `fichas/oficio/moldajes-y-hormigon.md`), fisuras en juntas de placas de yeso cartón por huincha o masillado mal ejecutado o por deformación de losa, fisuras en encuentros tabique-hormigón sin junta. Para clasificar si es terminación (3 años) o estructura (10 años) manda el origen, no el síntoma (ficha Ley 20.016).

### 7. Índice de desempeño de constructoras en postventa (MINVU)
[V, Res. Ex. 764 V. y U., 20-may-2026, DO 29-may-2026, CVE 2814717]
- **Alcance**: proyectos de programas MINVU (DS 49 colectivos CNT y megaproyectos, DS 19, DS 10, DS 27) con recepción DOM (o Serviu en DS 49) dentro de los últimos 10 años.
- **Postventa contractual**: DS 49 exige servicio de postventa **mínimo 120 días** desde la entrega material; boleta de buena ejecución DS 49 art. 30 por 1 año desde la recepción definitiva; garantía DS 19 art. 27 por 120 días.
- **Categorías**: habilitación de terreno (rellenos, cortes, muros de contención, fundaciones especiales), obra gruesa (fundaciones, radieres, muros, losas, tabiques estructurales, techumbre), instalaciones (agua potable, alcantarillado, electricidad, gas, corrientes débiles) y terminaciones (tabique interior zona seca y **zona húmeda**, cielo, piso, puertas, **ventanas**, revestimientos, cubierta, canales y bajadas, aleros, escalera).
- **Cálculo**: por empresa, cada proyecto válido pesa 1/n; índice de proyecto = peso × factor de la partida más incidente (0,40 / 0,30 / 0,20 / 0,10; 0 si no hay problema); índice de empresa = suma. **Más alto = peor**. Ejemplo oficial: 4 proyectos válidos, 2 con problemas de instalaciones resueltos → 0,25 × 0,20 × 2 = 0,10. En esta primera etapa solo se registra la postventa más incidente por proyecto y si está «en proceso» o «resuelto»: resolver no borra el hallazgo.
- Datos: Serviu informa trimestralmente a la Ditec. No verifiqué si ya hay publicaciones trimestrales en el sitio del MINVU.

## Cómo lo usa Alertín en obra (preguntas que podrá responder, alertas que podrá dar)
Preguntas:
- «¿A qué temperatura se termofusiona el PP-R y cómo reviso una unión?» → 260 °C ± 20 °C, criterios de aceptar/rechazar del anexo del checklist.
- «¿Qué presión y tiempo lleva la prueba del agua potable en PP-R y dónde pongo el manómetro?» → mínimo 10 bar en el punto de mayor cota del tramo, 10 min sin variación, bomba y manómetro en el extremo inferior, manómetro calibrado (en un tramo vertical el manómetro de abajo marca más que la presión arriba).
- «Me falló la prueba en una unión, ¿la recaliento?» → No: se corta y reemplaza la unión y se repite la prueba completa del sector.
- «¿Cuánto dura la prueba de inundación de la terraza?» → mínimo 48 h o lo del proyecto de impermeabilización.
- «¿Cómo afecta un reclamo de postventa al índice del MINVU?» → factor por partida y peso 1/n; un problema de habilitación de terreno pesa 4 veces lo que uno de terminaciones.
- «¿Esta mancha es filtración o condensación?» → preguntas de diagnóstico (ubicación, temporada, ventilación, calefacción, puente térmico) y derivación.

Alertas (sobre el BIM, el plan de inspección y los protocolos):
- **Sector PP-R con hormigonado, tabique cerrado o zanja tapada programados sin protocolo de prueba hidráulica firmado** → bloqueo (regla de no continuidad).
- Protocolo de prueba sin número o fecha de calibración del manómetro, sin presión inicial y final, sin foto del manómetro al inicio y al final, o sin firma de ITO/FTO.
- Lote de tubería o fitting sin certificado de lote o sin vínculo a guía o factura y ubicación (sin trazabilidad no hay repetición contra el proveedor).
- Instalador sin registro de capacitación o sin unión de muestra; termofusora sin identificación.
- Tramos rectos a la vista sobre ~30 m sin lira o brazo de dilatación en el modelo; matriz vertical sin puntos fijos en las tees.
- Losa de terraza, jardinera o zona húmeda con sobrelosa o pavimento programado sin protocolo de prueba de inundación (≥ 48 h) ni foto.
- Cambio de producto de impermeabilización o de sellante sin aprobación del proyectista.
- Ventanas sin registro de sello interior y exterior o con silicona acética sobre hormigón.
- Recepción de cerámicos sin muestreo de sonido (contacto ≥ 70 %).
- En postventa: reclamo de filtración en un recinto → muestra el protocolo PP-R o de inundación del sector, quién firmó, el lote y la foto; si no existe, avisa «sin evidencia de ejecución: riesgo de 5 años sin defensa».

## Errores comunes y trampas
- **Creer que la tubería es la culpable**: el 87,5 % de los reclamos de agua y alcantarillado fue instalación (dato SISS citado por MINVU).
- **«Parchar» la unión que filtró** o recalentarla: el checklist lo prohíbe.
- **Probar con artefactos o griferías conectados** en la primera prueba: la primera es solo de tuberías y accesorios; la segunda, recomendada, es con artefactos.
- **Mezclar PP-R con PP-RCT** o fittings de otro material sin control: el manual exige concordancia tubo-accesorio con las EETT; PP, PPH, PPB, PPR y PPRCT se parecen a la vista.
- **Dejar tubería al sol** en la losa semanas antes de instalar (fotooxidación).
- **Confundir la postventa contractual con la responsabilidad legal**: los 120 días del DS 49 o la boleta de 1 año no acortan los 3/5/10 años de la LGUC art. 18.
- **Usar el índice MINVU como ranking público de calidad** sin leer el método: solo cubre programas MINVU, registra la partida más incidente y depende de que el Serviu responda (sin respuesta el proyecto se excluye).
- **Citar un % de postventa sobre el costo de obra**: no hay fuente pública; cualquier número que circule es práctica interna de una empresa.
- **Diagnosticar como filtración lo que es condensación** (o al revés) sin revisar ventilación y puentes térmicos.

## Fuentes (URL, fecha de consulta)
1. MINVU Ditec e Instituto de la Construcción, «Manual de recomendaciones para instalación de tuberías de PP-R en edificaciones», versión oficial 2024-2025, 74 pp.: https://www.minvu.gob.cl/wp-content/uploads/2025/12/Manual-PPR-2025.pdf (27-nov-2026)
2. MINVU, «Checklist PP-R · Hito de recepción Serviu PP-R-01», 2026 (PDF creado 29-jul-2026): https://www.minvu.gob.cl/wp-content/uploads/2026/07/CHECKLIST-PP-R-2026.pdf (27-nov-2026)
3. MINVU, Res. Ex. 764, 20-may-2026, «Aprueba procedimiento de índice de desempeño de empresas constructoras en la etapa de postventa», DO N.º 44.461, 29-may-2026, CVE 2814717: https://www.diariooficial.interior.gob.cl/publicaciones/2026/05/29/44461/01/2814717.pdf (27-nov-2026; descarga con User-Agent de navegador, sin él da 403)
4. MINVU, noticia 10-dic-2025, «Minvu y CChC presentan manuales… dunas y tuberías plásticas»: https://www.minvu.gob.cl/noticia/minvu-y-cchc-presentan-manuales-con-recomendaciones-tecnicas-para-edificaciones-en-dunas-y-tuberias-plasticas-tras-experiencias-de-socavones/ (27-nov-2026)
5. MINVU, noticia 18-jul-2026, fiscalización de Curauma, Talagante y Cerrillos por filtraciones: https://www.minvu.gob.cl/noticia/ministro-ivan-poduje-fiscalizo-proyectos-en-curauma-talagante-y-cerrillos-afectados-por-las-lluvias-y-exigio-soluciones-inmediatas-a-las-empresas/ (27-nov-2026)
6. CChC Gerencia de Suministros y CDT, «Manual de impermeabilización en edificaciones», ago-2023: https://cms.cdt.cl/wp-content/uploads/2026/11/MANUAL-DE-IMPERMEABILIZACION-CChC_170723_VF.pdf (27-nov-2026)
7. CChC Grupo de Calidad y Posventa, «Guía posventa para proyectos inmobiliarios» (PDF de oct-2018): https://cms.cdt.cl/wp-content/uploads/2026/11/41_Guia-Posventa.pdf (27-nov-2026)
8. CDT, Edición Técnica N.º 10 «Revestimientos cerámicos» (ene-2019): https://cms.cdt.cl/wp-content/uploads/2026/11/ET10_Edicion_Tecnica_Revestimientos_Ceramicos.pdf (27-nov-2026; el servidor antepone un aviso PHP al PDF: recortar hasta «%PDF»)
9. CDT, Edición Técnica N.º 26 «Condensación superficial» (2020): https://cms.cdt.cl/wp-content/uploads/2026/11/ET-No26-Condensacion-Superficial.pdf (27-nov-2026)
10. CDT, ET4 «Recomendaciones prácticas para una correcta impermeabilización de losas» (2018): https://cms.cdt.cl/wp-content/uploads/2026/11/ET4_Recomendaciones_practicas_correcta_impermeabilizacion_de_losas.pdf (27-nov-2026)
11. CDT, «Recomendaciones técnicas para la especificación de ventanas» (2011): https://cms.cdt.cl/wp-content/uploads/2026/11/Recomendaciones_Tecnicas_para_la_Especificacion_de_Ventanas.pdf (27-nov-2026)
12. Emol, «Construcción anticipa alzas en costos de viviendas por proyecto que busca elevar plazo de garantía», 9-jun-2026 (T2): https://www.emol.com/noticias/Economia/2026/06/09/1202281/construccion-anticipa-alza-costo-viviendas.html (27-nov-2026)
13. Armijo Pérez, B., «Soluciones del proceso constructivo para reducir problemas de posventa en viviendas nuevas en la Región Metropolitana», memoria U. de Chile, 2023 (solo resumen leído): https://repositorio.uchile.cl/handle/2250/206642 (27-nov-2026)

Búsqueda sin resultado: Crossref (Revista de la Construcción ISSN 0718-915X y Revista Ingeniería de Construcción ISSN 0718-5073) con «defects housing», «post-sale», «water leakage»: ningún paper chileno de frecuencia de postventa; OpenAlex agotado por IP (429). No hay en esta ficha un paper revisado por pares con estadística chilena de postventa.

## Temas nuevos que abrió esta ficha (para el backlog)
- `indice-postventa-minvu-resultados` — leer las publicaciones trimestrales del índice (si existen) y su efecto en registros de contratistas.
- `proyecto-ley-garantia-10-anos-instalaciones` — boletín, texto y estado del proyecto MINVU que extiende de 5 a 10 años.
- `estudio-siss-reclamos-instalaciones-domiciliarias` — fuente primaria del dato 87,5 % instalación (año, muestra, método).
- `manual-construccion-dunas-minvu-2025` — el otro manual presentado el 10-dic-2025 (socavones Viña del Mar).
- `ridaa-pruebas-alcantarillado-y-artefactos` — prueba de humo, bola y luz con detalle de obra (si no lo cubre instalaciones-especialidades).
- `condensacion-hongos-vivienda-social-ventilacion` — evidencia chilena sobre hongos en vivienda social y exigencias de ventilación (OGUC y reglamentación térmica).
- `tabiqueria-yeso-carton-fisuras-tolerancias` — fisuras en tabiques y cielos: causas, tolerancias CDT y protocolo.
