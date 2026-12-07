# Glosario · captura-360-protocolo-obra

- **Recorrido 360° (site walk)**: caminata por la obra con una cámara 360° en el casco o en un bastón que graba video o fotos esféricas para documentar el estado de cada piso. Guías HoloBuilder/Multivista/Cintoo, 27-nov-2026.
- **Cámara 360°**: cámara de dos o más lentes ojo de pez que captura toda la esfera (p. ej. Insta360 X4, Ricoh Theta). Faqir et al. 2026, 10.2139/ssrn.6205388; Cintoo.
- **Imagen equirectangular**: formato estándar de la foto 360° desplegada en un rectángulo 2:1; deforma polos y bordes, por eso los detectores de cámara normal rinden menos. Chou et al. 2020, 10.1109/WACV45572.2020.9093262.
- **Cubemap**: forma de cortar la esfera 360° en seis vistas planas para pasarlas por un detector común. [I] práctica de visión por computador.
- **Ruta fija / recorrido fijo**: mismo punto de partida, orden y sentido en cada captura; condición para comparar semana a semana (vista dividida o «split view»). OpenSpace (vendedor).
- **SLAM visual**: localización y mapeo simultáneos con la cámara; estima la trayectoria del recorrido y una nube dispersa. Hwang, Bagh & Han 2026, 10.1061/JCEMD4.COENG-18279.
- **Cierre de lazo (loop closure)**: volver a pasar por un lugar ya visto para corregir la deriva acumulada del SLAM. Cintoo; Hwang 2026.
- **Marcador fiducial / punto de referencia**: marca impresa (p. ej. ArUco) con coordenadas medidas en el BIM que ancla el recorrido al modelo. Bagh, Hwang & Han 2026, 10.1061/9780784486436.075.
- **Time-lapse de obra**: cámara fija que toma fotos a intervalo regular y arma un video acelerado; útil para obra gruesa, fachada y logística, ciega al interior. OxBlue, EarthCam (vendedor).
- **Cámara en pluma**: cámara montada en la punta de la pluma de la grúa torre que mira la planta en ejecución desde arriba. Zhong et al., 10.29007/s3k8.
- **Puntos de control en terreno (GCP)**: puntos topográficos visibles que dan escala y coordenadas reales a una reconstrucción fotogramétrica. Zhong et al.
- **Difuminado / pixelado de caras (face blurring)**: enmascarar rostros en la imagen; si es irreversible y sin original guardado, anonimiza. FARO/HoloBuilder 27-mar-2026.
- **Anonimización**: procedimiento irreversible que impide vincular un dato a una persona; el dato anonimizado deja de ser personal. Ley 21.719 art. 2 letra k (rige 15-oct-2027).
- **Seudonimización**: separar la identidad con información adicional guardada aparte; sigue siendo dato personal. Ley 21.719 art. 2 letra l.
- **Dato biométrico**: dato de características físicas o conductuales que permite identificación única, como los rasgos faciales; sensible en la Ley 21.719 art. 16 ter. Corpus BCN.
- **RIOHS**: reglamento interno de orden, higiene y seguridad; donde la DT exige describir el control por cámaras. CdT art. 154; Ord. DT 408 (6-jun-2025).
- **Captura antes de cerrar**: registro fotográfico o 360° de instalaciones antes de cerrar cielo o tabique, para postventa y as-built. [I] práctica de obra.
