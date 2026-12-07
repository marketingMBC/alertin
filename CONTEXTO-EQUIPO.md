# Contexto del equipo · al 7-dic-2026

Fuente: reuniones grabadas del 5 y 6 de diciembre, la presentación de Martín «Cerebro de Obra» (5-dic), la postulación
enviada y la aclaración de Rodrigo del 7-dic sobre el modelo de Alertín.

## Equipo

| Quién | Aporta |
|---|---|
| **Rodrigo** | Constructor civil UC con años en terreno. Orquestación de agentes de IA y conectores MCP |
| **Vicente** | Desarrollo de software, IA agéntica, arquitecturas escalables. Tiene un *edge gateway* que recibe señales Bluetooth (lo desarrolla con un profesor) |
| **Martín** | Hardware: el «cerebro» del walkie (componentes, presupuesto, riesgos), prompt para Blueprint, contacto para impresión 3D en la universidad |

Se acordó potenciar a cada uno en su área. Rodrigo puso 100-200 mil pesos para componentes y no le pide gasto a nadie.
El equipo es independiente: lo que se construye es de los tres.

## Decisiones

1. **Track «Agentes para la obra».** Nos casamos con esa idea. Se puede cambiar de track al llegar (hasta las ~17:00 del primer día).
2. **Estados de pago es el siguiente paso**, no el centro: más adelante, un subagente de estados de pago usaría la evidencia de avance.
3. **El hardware se empieza ya** y llega listo al hack, para que las 36 horas sean de software y demo.
4. **Demo con control de acceso simple y que funcione.** Las preguntas del jurado sobre autenticación se preparan aparte.
5. **Respuesta en la demo por Telegram o WhatsApp.** Rodrigo ya tiene un número de WhatsApp verificado en Meta (un chip cuesta ~7 mil pesos). Martín sugiere Telegram por rapidez. El proveedor de WhatsApp está por definir.
6. **Postulación enviada** con el equipo completo (3 integrantes).

## El producto (versión 7-dic)

- **Alertín es EL agente de obra**: el módulo que se conecta a cualquier walkie existente + el agente que conversa con la gente.
- **Cómo se conecta**: login con Google → autenticación por proyecto (obra) → conectores MCP de solo lectura a las
  plataformas que la obra ya usa (Mapa ConTech de la CChC: `conocimiento/research/08` y `landing/`) → Alertín funciona.
- **Subagentes por especialidad** (fierro, moldaje, hormigón, tabiquería…): Alertín los crea a partir de los planos y de
  lo que explica la gente de la obra, y cada uno interactúa en tiempo real con las plataformas de la obra vía MCP.
- **El conocimiento lo ponen las personas:** nos juntamos con el equipo de obra, el maestro explica una vez, se graba, una
  persona lo revisa y queda como conocimiento del subagente de esa especialidad.
- **Alertín propone; una persona decide.** Lo que cambia algo en la obra queda como propuesta hasta que alguien la aprueba.
- Caso para contar: **la practicante en su primer día**, que no conoce la obra y sale sola a terreno con la radio.

## Hardware (presentación de Martín)

- Módulo por radio ≈ **US$59** (estimado): ESP32-S3 + códec, relé, regulador, cargador, microSD, transformador, LED, ferritas; carcasa PETG con junta y tapa USB-C; LiPo 2.000 mAh; cables Kenwood macho y hembra; 2 botones industriales de 22 mm.
- Prototipo completo **US$85** con notebook como estación, o **~US$200** con Raspberry Pi 5 (Pi 5 + fuente + UPS ≈ US$115).
- Riesgos: falla del paso directo (si el módulo falla, la radio debe seguir funcionando), LiPo con calor, carcasa.
- Tres reglas de diseño: el módulo **no transmite** por radio; las radios de obra necesitan permiso de frecuencia (Subtel); hay que cuidar la ley de datos personales (Ley 21.719, vigente desde el 15-oct-2027).

## Preguntas abiertas

| Pregunta | Opciones sobre la mesa |
|---|---|
| ¿Cómo se autentica cada usuario en terreno? | Login con Google para la cuenta; en la radio: contraseña por dispositivo · QR diario · **NFC** · huella · Face ID · voz. Para la demo: lo más simple (NFC o PIN). Biometría: no (riesgo legal) |
| ¿Módulo en el cinturón o dentro de la radio? ¿Parlante o audífono? | Martín apuesta por un módulo de cinturón con clip |
| ¿Qué servidor para el prototipo? | Notebook (barato) o Raspberry Pi 5 (~US$200) |
| ¿Qué pasa sin señal? | Cola en microSD + estación de obra que sincroniza; o la radio llega a un receptor que el cerebro escucha sin internet |
| ¿Qué proveedor de WhatsApp? | A definir (o Telegram para la demo) |
| ¿Qué plataformas conectamos en la demo? | Dos o tres conectores MCP de solo lectura del catálogo de `landing/` (por ejemplo, el modelo IFC y una plataforma de calidad) |
| ¿Existe una política o norma que vete el celular en obra? | Por confirmar (sustenta el «por qué radio») |

## Tareas abiertas

- [ ] Rodrigo · compartir este repo (hecho al publicarlo) y el video explicativo nuevo (en producción).
- [ ] Martín · subir su presentación y el resultado de Blueprint a `conocimiento/hardware/`.
- [ ] Todos · mandar su usuario de GitHub para darles acceso.
- [ ] Probar una primera versión del hardware con una radio barata antes del hack.
- [ ] Investigar permisos de frecuencia y efecto del módulo en la ley de datos personales.
- [ ] Confirmar si Víctor («Bicho») se suma.
- [ ] Acuerdo escrito de propiedad intelectual antes del 18-dic.
- [ ] Declarar lo preparado el 15-dic.
