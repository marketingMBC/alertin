# Glosario · detección de defectos en hormigón con visión

- **Nido de piedra / cangrejera (honeycomb, Kiesnest, «rockpocket» en dacl10k)**: zona con árido grueso sin pasta y oquedades por mal vibrado o fuga de lechada. Fuente: moldajes-y-hormigon.md; Kuhnke et al. arXiv 2208.02313.
- **Poro superficial (bughole)**: pequeño cráter en la cara del hormigón por aire atrapado contra el moldaje; cosmético en general. Fuente: Yao et al. 2019, DOI 10.1155/2019/8582963.
- **Desconchado (spalling)**: pérdida de trozos del recubrimiento, a menudo por corrosión o impacto. Fuente: Zhang et al. 2020, DOI 10.1111/mice.12500.
- **Armadura expuesta (exposed rebar)**: barra visible por recubrimiento insuficiente, nido o desconchado. Fuente: CODEBRIM, arXiv 1904.08486.
- **Junta fría**: plano de discontinuidad entre dos hormigonados por demora; no conformidad si no estaba planificada. Fuente: moldajes-y-hormigon.md.
- **Recubrimiento**: espesor de hormigón entre la barra y la cara; lo garantizan las calugas (separadores) y se mide con pachómetro. Fuente: moldajes-y-hormigon.md [I].
- **Pachómetro / detector de armaduras**: equipo electromagnético que ubica barras y estima recubrimiento sin romper. Fuente: [I].
- **Fisurómetro / tarjeta de fisuras**: regla o lupa graduada para medir el ancho de una fisura en terreno; referencia para validar el ancho que estima un modelo. Fuente: [I].
- **Desaplome**: desviación de la vertical de un muro o pilar; se mide con plomada, topografía o nube de puntos, no con una foto. Fuente: Bosché 2010, DOI 10.1016/j.aei.2009.08.006.
- **Exactitud (accuracy)**: proporción de aciertos totales; engaña si hay pocas imágenes con defecto. Fuente: Dorafshan et al. 2018, DOI 10.1016/j.conbuildmat.2018.08.011.
- **Precisión / recall**: de lo que el modelo marcó, cuánto era defecto / de los defectos reales, cuántos encontró. Fuente: Kuhnke et al. arXiv 2208.02313.
- **IoU y mIoU**: superposición entre la zona marcada por el modelo y la real (promediada por clase en mIoU). dacl10k reporta mIoU 0,42. Fuente: arXiv 2309.00460.
- **Cambio de dominio (domain shift)**: caída de desempeño cuando las fotos de uso difieren de las de entrenamiento (de puentes o internet a obra chilena). Fuente: Kuhnke et al. arXiv 2208.02313.
- **GSD / mm por píxel**: tamaño real que representa un píxel; sin él no se mide ancho de fisura. Fuente: arXiv 2610.14274; Kim y Cho 2019.
- **Candidato (alerta)**: detección automática que un humano debe confirmar; Alertín nunca la presenta como dictamen. Fuente: ficha deteccion-defectos-hormigon-vision.md.
- **CC BY-NC / «Other (Non-Commercial)»**: licencias que prohíben uso comercial; CODEBRIM además prohíbe lucrar con modelos entrenados con sus datos. Fuente: zenodo.org/records/2620293.
