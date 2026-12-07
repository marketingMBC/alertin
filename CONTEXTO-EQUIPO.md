# Contexto del equipo · al 6-dic-2026

Fuente: reuniones grabadas del 5 y 6 de diciembre, la presentación de Martín «Cerebro de Obra» (5-dic) y la postulación enviada.

## Equipo

| Quién | Aporta |
|---|---|
| **Rodrigo** | Constructor civil UC con años en terreno. Orquestación de agentes de IA. Plataformas propias en producción: Metabuild Agents (agentes por WhatsApp) y Metabuild BIM |
| **Vicente** | Desarrollo de software, IA agéntica, arquitecturas escalables. Tiene un *edge gateway* que recibe señales Bluetooth (lo desarrolla con un profesor) |
| **Martín** | Hardware: el «cerebro» del walkie (componentes, presupuesto, riesgos), prompt para Blueprint, contacto para impresión 3D en la universidad |

Se acordó potenciar a cada uno en su área. Rodrigo puso 100-200 mil pesos para componentes y no le pide gasto a nadie.

## Decisiones

1. **Track «Agentes para la obra».** Nos casamos con esa idea. Se puede cambiar de track al llegar (hasta las ~17:00 del primer día).
2. **Estados de pago es el siguiente paso**, no el centro: más adelante, un subagente de estados de pago usaría la evidencia de avance.
3. **El hardware se empieza ya** y llega listo al hack, para que las 36 horas sean de software y demo.
4. **Demo con control de acceso simple y que funcione.** Las preguntas del jurado sobre autenticación se preparan aparte.
5. **Respuesta en la demo por Telegram o WhatsApp.** Rodrigo ya tiene un número de WhatsApp verificado en Meta (un chip cuesta ~7 mil pesos). Martín sugiere Telegram por rapidez; WhatsApp ya opera en Metabuild Agents.
6. **Postulación enviada** con el equipo completo (BIMY · 3 integrantes).

## El producto (versión 6-dic)

- **Alertín** = el módulo que se conecta a cualquier walkie existente + el agente que conversa con la gente.
- **BIMY** = el agente que lee planos y el modelo de la obra en Metabuild BIM y le pasa a Alertín lo que necesita.
- **Agentes por especialidad** (fierro, moldaje, hormigón, tabiquería…): Alertín los arma a partir de los planos y de lo que explica la gente de la obra.
- **El conocimiento lo ponen las personas:** nos juntamos con el equipo de obra, explican el plano una vez, se graba y queda como conocimiento del agente.
- **Conectores**: el agente se conecta por MCP al software que la obra ya usa (Mapa ConTech de la CChC: `bimy/research/08`).
- Caso para contar: **la practicante en su primer día**, que no conoce la obra y sale sola a terreno con la radio.

## Hardware (presentación de Martín)

- Módulo por radio ≈ **US$59** (estimado): ESP32-S3 + códec, relé, regulador, cargador, microSD, transformador, LED, ferritas; carcasa PETG con junta y tapa USB-C; LiPo 2.000 mAh; cables Kenwood macho y hembra; 2 botones industriales de 22 mm.
- Prototipo completo **US$85** con notebook como estación, o **~US$200** con Raspberry Pi 5 (Pi 5 + fuente + UPS ≈ US$115).
- Riesgos: falla del paso directo (si el módulo falla, la radio debe seguir funcionando), LiPo con calor, carcasa.
- Tres reglas de diseño: el módulo **no transmite** por radio; las radios de obra necesitan permiso de frecuencia (Subtel); hay que cuidar la ley de datos personales (Ley 21.719, vigente desde el 15-oct-2027).

## Preguntas abiertas

| Pregunta | Opciones sobre la mesa |
|---|---|
| ¿Cómo se autentica cada usuario? | Contraseña por dispositivo · QR diario · **NFC** · huella · Face ID · voz. Para la demo: lo más simple (NFC o PIN). Biometría: no (riesgo legal) |
| ¿Módulo en el cinturón o dentro de la radio? ¿Parlante o audífono? | Martín apuesta por un módulo de cinturón con clip |
| ¿Qué servidor para el prototipo? | Notebook (barato) o Raspberry Pi 5 (~US$200) |
| ¿Qué pasa sin señal? | Cola en microSD + estación de obra que sincroniza; o la radio llega a un receptor que el cerebro escucha sin internet |
| ¿Nombre final? | Alertín (gusta por el doble sentido) · BIMY |
| ¿Existe una política o norma que vete el celular en obra? | Por confirmar (sustenta el «por qué radio») |

## Tareas abiertas

- [ ] Rodrigo · compartir este repo (hecho al publicarlo) y el video explicativo nuevo (en producción).
- [ ] Martín · subir su presentación y el resultado de Blueprint a `hardware/`.
- [ ] Todos · mandar su usuario de GitHub para darles acceso.
- [ ] Probar una primera versión del hardware con una radio barata antes del hack.
- [ ] Investigar permisos de frecuencia y efecto del módulo en la ley de datos personales.
- [ ] Confirmar si Víctor («Bicho») se suma.
- [ ] Acuerdo escrito de propiedad intelectual antes del 18-dic.
- [ ] Declarar lo preparado el 15-dic.
