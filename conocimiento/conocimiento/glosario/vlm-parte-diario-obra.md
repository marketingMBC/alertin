# Glosario · VLM para el parte diario de obra
Fecha: 2026-11-27 · Autor: Investigación asistida por IA · [V] = definido o usado así en la fuente citada (resumen leído el 27-nov-2026) · [I] = uso habitual en la disciplina o en obra chilena, sin fuente primaria leída. Términos ya definidos en otros glosarios (VLM, alucinación, few-shot, CoT, F1, precisión, recall, LLM-as-judge, Libro de Obras, parte diario/tarja) no se repiten.

- **Parte diario generado por IA**: borrador del informe del día (actividades, dotación, maquinaria, materiales, clima, hallazgos) que arma un LLM o VLM desde video, fotos o mensajes; en la literatura se valida en una obra o en laboratorio, sin exactitud por campo. En Chile lo firma el jefe de terreno y no reemplaza al Libro de Obras. [V] Xiao et al. 2024, doi 10.1016/j.autcon.2024.105874.
- **Registro fotográfico (photolog)**: conjunto de fotos de obra del día con su pie de foto, base del parte y de la recuperación de imágenes. [V] Jung et al. 2024, VisualSiteDiary, doi 10.1016/j.autcon.2024.105483.
- **Captioning (pie de foto automático)**: tarea en que el modelo describe una imagen con una frase; en obra se usa para EPP, peligros de caída y ergonomía. [V] Li et al. 2026, doi 10.1016/j.autcon.2026.106790.
- **VQA (pregunta y respuesta visual)**: se le hace una pregunta al modelo sobre una imagen («¿el trabajador del borde tiene arnés?»); ConstructionSite10k la usa para infracciones a reglas de seguridad. [V] Chen & Zou 2025, arXiv:2508.11011.
- **Grounding visual (anclaje)**: ubicar en la imagen el elemento del que habla el texto (recuadro o máscara); sin anclaje, una frase del parte no se puede verificar. [V] arXiv:2508.11011.
- **POPE**: método que mide alucinación de objetos con preguntas sí/no, incluidos objetos ausentes pero frecuentes o co-ocurrentes. [V] Li et al. 2023, arXiv:2305.10355.
- **Sesgo de co-ocurrencia**: tendencia del VLM a nombrar objetos que suelen aparecer juntos (casco con trabajador, andamio con fachada) aunque no estén en la foto. [V] arXiv:2305.10355.
- **HallusionBench**: benchmark de 346 imágenes y 1.129 preguntas con grupos control que separa la alucinación de lenguaje de la ilusión visual; GPT-4V, 31,42 % por par. [V] Guan et al. 2023, arXiv:2310.14566.
- **Fidelidad (faithfulness)**: fracción de lo que responde el sistema que está respaldada por la fuente recuperada; CARES obtuvo 0,74. [V] Yang et al. 2026, arXiv:2609.19429.
- **Set-of-Mark (SoM)**: técnica de prompt que superpone marcas numeradas sobre regiones de la imagen para que el modelo hable de cada una por separado. [V] Pu et al. 2024, doi 10.22260/isarc2024/0130.
- **Detección guiada (detection-guided prompting)**: un detector (p. ej. YOLO) ubica personas y máquinas y esas cajas se pasan como texto al VLM; subió F1 de 34,5 % a 50,6 %. [V] Adil et al. 2026, arXiv:2604.05210.
- **sVLM (VLM chico)**: modelo de visión y lenguaje de menos de unos 4 mil millones de parámetros, más rápido y barato, con más alucinación en escenas complejas. [V] arXiv:2604.05210.
- **LoRA (adaptación de bajo rango)**: ajuste fino que entrena una fracción mínima de los parámetros (0,25 % en Qwen3-VL-8B) para especializar el modelo en peligros de obra. [V] Ye et al. 2026, doi 10.3390/buildings16224498.
- **Vocabulario abierto (open-vocabulary)**: detector que busca cualquier clase descrita en texto sin entrenarla (OWLv2); rinde menos que un detector chico ajustado a la obra. [V] Abdalwhab et al. 2025, arXiv:2501.09267; Choi & Greer 2024, arXiv:2410.12225.
- **ASR (reconocimiento automático del habla)**: transcripción de audio a texto (Whisper y similares); puede inventar frases, sobre todo con pausas largas. [V] Koenecke et al. 2024, arXiv:2402.08021.
- **Hamming loss**: proporción de etiquetas mal asignadas en una clasificación con varias etiquetas por imagen; SiteShield, 0,04. [V] Wang et al. 2025, arXiv:2510.04145.
- **Abstención**: respuesta «no se puede determinar con esta foto»; en un parte con evidencia es preferible a inventar. [I]
- **Tasa de edición**: proporción de campos del borrador que el jefe de terreno corrige antes de firmar; métrica práctica propuesta para medir a Alertín. [I]
