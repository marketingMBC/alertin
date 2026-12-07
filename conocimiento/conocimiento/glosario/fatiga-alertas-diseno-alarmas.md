# Glosario · Fatiga de alarmas y diseño de alertas
Fecha: 2026-11-28 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/ciencia/fatiga-alertas-diseno-alarmas.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso técnico o diseño sin fuente escrita verificada. No repite términos ya definidos en otros glosarios (fatiga de alertas, valor predictivo positivo, precisión, recall, F1, persistencia e histéresis).

- **Alarma (IEC 62682)**: medio audible o visible que indica al operador una falla de equipo, desviación del proceso o condición anormal que requiere una respuesta oportuna; si no hay respuesta definida, no es alarma. [V] IEC 62682 3.1.7 citada en ABB/IChemE 2021.
- **Prioridad de alarma**: importancia relativa según la gravedad de la consecuencia y el tiempo disponible para responder. [V] IEC 62682 3.1.22 citada en ABB/IChemE 2021.
- **Pirámide de prioridades (80/15/5)**: reparto orientativo de las alarmas en baja ≈80 %, media ≈15 % y alta ≈5 %, para que las altas sigan llamando la atención. [V] HSE CHIS6.
- **Filosofía de alarmas**: documento que fija qué es alarma, prioridades, colores, sonidos, responsables, metas e indicadores de un sistema. [I] término de ISA-18.2 / IEC 62682.
- **Racionalización**: revisar alarma por alarma su causa, consecuencia, acción, dueño y tiempo de respuesta, y eliminar las que no tienen acción. [V] HSE CHIS6 («eliminar alarmas sin respuesta definida»).
- **Avalancha de alarmas (alarm flood)**: más de 10 alarmas en 10 minutos para un operador; la meta es estar así menos de 1 % del tiempo. [V] ABB/IChemE 2021.
- **Alarma permanente o estancada (standing / stale)**: la que sigue activa mucho tiempo (por ejemplo más de 24 h) sin resolverse; meta < 5 (IEC) o < 10 (EEMUA). [V] ABB/IChemE 2021.
- **Alarma parpadeante (chattering)**: entra y sale de alarma repetidamente en poco tiempo; la meta es cero. [V] ABB/IChemE 2021.
- **Alarma molesta (nuisance alarm)**: alarma que suena sin requerir acción y entrena a ignorar el sistema. [V] HSE CHIS6 («tune alarm settings on nuisance alarms»).
- **Banda muerta (deadband)**: margen que la variable debe recuperar antes de que la alarma se apague, para que no parpadee. [V] HSE CHIS6.
- **Archivado temporal (shelving)**: silenciar una alarma por un tiempo, con autor, motivo y vencimiento. [I] término ISA-18.2; meta de cero supresiones no autorizadas [V] ABB/IChemE 2021.
- **Supresión por estado**: no presentar alarmas esperables en un estado conocido (equipo fuera de servicio, fin de turno). [V] HSE CHIS6.
- **Acuse (acknowledge)**: confirmación de que la persona recibió la alerta; no equivale a haber actuado. [I]
- **Escalamiento**: pasar la alerta a la siguiente persona de una cadena cuando no hay acuse en el plazo de su prioridad. [I]
- **Resumen (digest)**: mensaje único y programado que agrupa todo lo informativo del día. [I]
- **Presupuesto o tope de interrupciones**: número máximo de alertas que interrumpen a un rol por turno; lo que excede baja al resumen y obliga a revisar reglas. [I] derivado de Google SRE cap. 6 y 11.
- **Página (page)**: en operación de software, alerta que interrumpe a una persona de guardia; debe ser urgente, accionable y requerir criterio. [V] Google SRE cap. 6.
- **Probability matching**: tendencia a responder a las alarmas en la misma proporción en que se cree que son verdaderas. [V TLDR] Bliss, Gilson & Deaton 1995.
- **Efecto «que viene el lobo» (cry wolf)**: pérdida de confianza en un aviso después de muchas falsas alarmas. [I] nombre usual en factores humanos.
- **Habituación**: caída de la respuesta del cerebro ante un aviso repetido; se mide ya desde la segunda exposición. [V TLDR] Anderson et al. 2015.
- **Ventana de atención al cliente (WhatsApp)**: período de 24 h que abre una respuesta del usuario; fuera de ella solo se pueden enviar plantillas aprobadas. [I] documentación de Meta vía buscador.
- **Límite de mensajería (WhatsApp)**: número de usuarios distintos a los que un negocio puede escribir fuera de la ventana en 24 h móviles; parte en 250. [V] developers.facebook.com, 28-nov-2026.
- **Derecho a desconexión**: al menos 12 horas continuas en 24 sin obligación de responder, para trabajo a distancia con horario libre y teletrabajo excluido de jornada. [V] Código del Trabajo art. 152 quáter J.
