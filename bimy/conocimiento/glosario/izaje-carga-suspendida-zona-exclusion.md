# Glosario · Zona de exclusión bajo carga suspendida y visión en grúa

- **Zona de caída (fall zone)**: área donde es razonablemente previsible que caiga material de la carga ante un accidente; incluye pero no se limita a lo que está directamente bajo la carga. Definición de 29 CFR 1926.1401 (EE. UU., referencia extranjera; en Chile se habla de «zona de exclusión bajo la carga»). eCFR, leído 27-nov-2026.
- **Zona de exclusión (zona acordonada)**: área demarcada bajo la carga y en el radio de giro con carga donde no puede haber personas durante el izaje. Colbún Estándar Cero Fatalidad n.º 6 vía ficha `prevencion-riesgos-obra`.
- **Radio de giro**: círculo que barre la pluma de la grúa torre; va en el plano de emplazamiento del permiso (OGUC 5.1.3). Ficha `grua-torre-regulacion-operacion`.
- **Traslado / enganche / recepción**: fases de la maniobra; en traslado nadie bajo la carga, en enganche y recepción el estrobador puede estar en la zona (OSHA 1926.1425 lo permite expresamente). Práctica de obra y eCFR.
- **Izaje ciego (blind lift)**: izaje en que el gruero no ve la carga ni el punto de destino y depende del señalero o de una cámara. Shapira et al. 2014: 28 % del área de una grúa estudiada era invisible desde la cabina.
- **Cámara de gancho (load-view camera)**: cámara montada en el bloque del gancho mirando hacia abajo; ayuda en izajes ciegos. Sutjaritvorakul 2020; Crosby BlokCam (vendedor).
- **Cámara de carro / de punta de pluma**: cámara en el carro (grúa torre) o en la punta de la pluma (grúa móvil) que ve la carga y su proyección en el piso. Suzuki & Miura 2025; research 09 «cámara B».
- **Construction top**: la losa en ejecución bajo la grúa, donde trabajan las personas que reciben la carga; término de Wang et al. 2025 (arXiv 2506.18938).
- **Homografía del piso**: transformación que lleva píxeles de la imagen a coordenadas de planta suponiendo que todo está en un plano; sirve para la figura en el piso, no para la carga en altura (paralaje). [I] método estándar de visión.
- **ArUco**: marcador cuadrado blanco y negro que una cámara ubica con precisión y sin entrenamiento; en la demo marca las esquinas de la losa, el gancho y la base de las figuras. [I] biblioteca OpenCV.
- **Peligro relacional**: peligro que depende de la relación geométrica y temporal entre dos objetos (persona y carga) y no de detectar cada uno. SynthSite, arXiv 2607.16351.
- **Persistencia e histéresis**: exigir que la condición dure N cuadros antes de alertar y salir con un margen mayor que el de entrada, para que la alarma no parpadee. [I] diseño de alarmas.
- **Fatiga de alertas**: cuando las falsas alarmas llevan a ignorar o desactivar el sistema. Chan, Louis & Albert 2020, doi 10.3390/s20030806.
- **Vientos (cuerdas guía)**: cuerdas amarradas a la carga para orientarla sin tocarla ni ponerse debajo. Colbún vía ficha `prevencion-riesgos-obra`.
- **BlokAlert**: baliza y sirena en el gancho que activa el rigger con un control remoto; no detecta personas. Folleto Crosby 04-26 (vendedor).
