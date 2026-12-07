# Glosario · Protocolo de dataset de EPP en obra chilena
Fecha: 2026-11-28 · Autor: Investigación asistida por IA · [V] = leído en la fuente citada el 28-nov-2026 · [I] = uso habitual, sin fuente primaria leída

- **Dataset**: conjunto de imágenes con sus etiquetas (cajas y clases) para entrenar o evaluar un detector. [I]
- **Licencia de código vs licencia de imágenes**: la licencia de un repositorio (MIT, Apache-2.0) cubre el software; no cede derechos sobre fotos bajadas de buscadores. Caso SHWD. [V] README SHWD.
- **CC BY 4.0**: licencia que permite uso comercial y modificación con atribución; no licencia derechos de imagen ni de privacidad. [V] research 05/06.
- **CC BY-NC-SA 4.0**: como la anterior, pero prohíbe el uso comercial y obliga a compartir igual. Caso SH17. [V] README SH17.
- **eval-only**: carpeta con datasets que solo sirven para medir el modelo, nunca para entrenar el que se vende. [V] research 05 §3.
- **mAP (mean average precision)**: precisión promedio de un detector sobre todas sus clases; mAP50 exige 50 % de superposición de la caja, mAP50-95 promedia umbrales más estrictos. [I]
- **Recall (exhaustividad)**: fracción de los objetos reales que el detector encuentra. SH17 llega a 65 %. [V] README SH17.
- **Cambio de dominio**: caída del rendimiento cuando el modelo se usa en imágenes distintas a las de su entrenamiento (otra obra, otro país, otra cámara). [I]
- **Anonimización en el dispositivo (en el borde)**: difuminado irreversible de rostros, nombres en casco y chaleco y patentes en la cámara o el gateway, antes de guardar o subir. [V] research 06 §3.4.
- **Seudonimización**: reemplazar la identidad por un código que permite reidentificar; sigue siendo dato personal (art. 2 l Ley 21.719). [V] vía ficha ley-21719.
- **Indicador agregado por zona**: conteo o tasa por sector de obra y franja horaria («losa 5, 10:00-11:00: 1 de 9 sin casco visible»), sin identificar personas. [I] regla de Alertín.
- **Alta visibilidad en torso**: prenda reflectante en el torso (chaleco, chaqueta con cinta); definición útil para no depender del chaleco clásico. Clase `no_vest` de Construction-PPE. [V] docs Ultralytics.
- **Cubrenuca / legionario**: extensión de tela del casco o gorro que protege nuca y orejas de la radiación UV; cambia la silueta del casco. [I] ver ficha ds18-certificacion-epp-isp.
- **Re-identificación (re-ID)**: seguir a la misma persona entre cuadros o cámaras; equivale a identificar y queda fuera de Alertín. [V] vía lit-safety-vision ref. 12.
- **Autoetiquetado**: etiquetas generadas por un modelo (por ejemplo SAM 2) que una persona revisa. [V] docs Ultralytics, research 05.
