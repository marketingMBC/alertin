# Catálogo de dispositivos BIMY · fichas para promoción

**ORBI (casa ORBI) · 28-nov-2026 · v0.1 · borrador.** Texto base para landing, deck, video y artifact. Lo que se
promete lo decide BIMY; el copy final, `marketing`; la marca, `disenador` con Sol. **Sin precios de venta**
(`ventas` con Rodrigo). Cada ficha lleva su **estado honesto**; ese estado se dice igual en cualquier pieza.

**Estados posibles:** `Prototipo funcional` (existe y anda, medido) · `Prototipo de demo` (anda en una maqueta, no en
obra) · `En diseño` (hay diseño técnico, no hay aparato) · `A medida` (se diseña por proyecto).

**Lo que ninguna ficha dice** (`PLAN.md` §1): «se autoentrena», «se integra a cualquier software», «controla cualquier
máquina», «previene accidentes», «siempre online en el -3», «primeros en Chile», «gemelo digital», «reconoce tu voz»,
cifras fuera de CEREBRO §6c.

**Cómo se conectan todos:**

```
 BIMY Radio ─┐
 BIMY Cam Pluma ─┤  WiFi de obra · 4G · LoRa (texto)   ┌─────────────────┐    ┌──────────────────────┐
 BIMY Cam Terreno ─┼───────────────────────────────────>│ Gateway de obra │───>│ Metabuild BIM        │
 Bicho ─┤                                               │ (oficina faena) │    │ + pasarela MCP BIMY  │
 Robots a medida ─┘                                     └─────────────────┘    │ + Metabuild Agents   │
                                                                               │   (WhatsApp de BIMY) │
                                                                               └──────────────────────┘
                     una persona aprueba todo lo que BIMY propone · todo queda en la bitácora
```

---

## 1. BIMY Radio

**El walkie-talkie que sabe con quién habla.**

| | |
|---|---|
| **Qué hace** | Aprietas el botón y le preguntas a BIMY lo que necesitas de tu obra: «¿qué dice el detalle de la viga del eje B, piso 8?». BIMY responde por la radio en segundos y, si es largo o es un plano, te lo manda a tu WhatsApp. |
| **Para quién** | Capataces, jefe de obra, jefe de terreno, prevencionista, bodega. Una radio por persona en turno. |
| **Cómo sabe quién eres** | La radio está asignada a la obra y al inicio del turno acercas tu credencial (NFC) o marcas tu PIN. BIMY responde con **tus** permisos: el capataz ve lo de su frente; el administrador, además, costos y contratos. |
| **Privacidad** | No graba el canal; solo escucha cuando aprietas el botón para hablarle. El audio se borra al transcribir. Lo sensible nunca se dice en voz alta: va a tu WhatsApp. |
| **Cómo se conecta** | WiFi de la obra o 4G; en subterráneos, repetidores por piso y cola: si no hay señal, guarda tu pregunta y la envía apenas puede. |
| **Se actualiza** | Por el aire, con firmware firmado por MBC y vuelta atrás automática si algo falla. |
| **Cómo se ve** | Blanco cálido, esquinas redondas, un anillo de luz que respira cuando te escucha y gira cuando piensa. Un botón grande, usable con guantes. |
| **Lo que no hace** | No reemplaza la radio de la grúa ni el canal de emergencia. No da órdenes de maniobra. No reconoce tu voz. |
| **Estado** | **En diseño.** Prototipo v0 en preparación para el Hack CChC (18-20 dic 2026), sobre placa de desarrollo; versión de obra en 2027. Detalle: `RADIO-INTELIGENTE.md`. |
| **También funciona con** | Las radios FRS que la obra ya tiene, para preguntas generales por un canal propio (nunca el de la grúa). |

---

## 2. BIMY Cam Pluma

**El avance de la obra gruesa visto desde arriba.**

| | |
|---|---|
| **Qué hace** | Una cámara en la pluma de la grúa torre mira la losa desde arriba y BIMY reconoce cuánto está con moldaje, con fierro y hormigonado, y lo compara con el modelo BIM del piso. Una segunda cámara en el carro sigue el gancho y da un **aviso complementario** si hay una persona bajo la carga. |
| **Para quién** | Jefe de terreno, oficina técnica, administrador (avance y borrador de estado de pago). |
| **Cómo se conecta** | Energía solar con batería propia (no toca el tablero de la grúa) y enlace WiFi punto a punto a la oficina de faena; las alertas se calculan en la obra y a internet sube solo el aviso. |
| **Quién la instala** | Solo personal de la empresa de la grúa, con la grúa detenida. MBC entrega el kit armado y probado en tierra. Nada se conecta al limitador ni al control de la grúa. |
| **Privacidad** | Mide zonas, no personas; difumina rostros; sin audio; nunca para sancionar. |
| **Lo que no hace** | No reemplaza al rigger, al señalero ni la zona de exclusión. No es un sistema anticolisión certificado. |
| **Estado** | **En diseño** para obra (research 09 §2.1). **Prototipo de demo** en preparación para el hack: cámara fija bajo una mini-grúa impresa sobre maqueta de losa. |

---

## 3. BIMY Cam Terreno

**Los ojos de BIMY en cada piso, en la bodega y en los accesos.**

| | |
|---|---|
| **Qué hace** | Tres formas de mirar: **cámara 360° en el casco** de quien recorre el piso (avance de terminaciones contra BIM, antes de cerrar cielos y tabiques); **cámaras fijas** en bodega (conteo de materiales con marcadores) y accesos; **fotos por WhatsApp** del equipo para incidencias. |
| **Para quién** | Oficina técnica, bodega, jefe de obra. |
| **Cómo se conecta** | Las 360 se descargan en la oficina; las fijas, por cable de red con energía (PoE) o WiFi al gateway de obra. |
| **Privacidad** | Difuminado de rostros antes de guardar; fuera de baños, comedores y vestidores; señalizadas y en el reglamento interno. |
| **Lo que no hace** | No mide productividad de personas (solo agregado por cuadrilla). No cubica desde una imagen. |
| **Estado** | **En diseño** para obra (research 09 §2.2 y §2.6). Bodega: **prototipo de demo** en preparación (`hack-prep/DEMO-BODEGA.md`). |

---

## 4. Bicho

**El robot que se parcha solo.**

| | |
|---|---|
| **Qué hace** | Robot de cuatro ruedas con cámara, micrófono y parlante. Si le pides algo que no sabe hacer, escribe su propio código con Claude, se lo instala por WiFi y lo prueba; si falla, vuelve solo a la versión anterior. En obra: un ojo más que recorre (por ejemplo, la bodega o un piso) y le cuenta a BIMY lo que ve. |
| **Cómo se conecta** | WiFi hacia un relé en internet; panel bicho·dev para ver sensores, versiones y lo que aprendió. |
| **Estado** | **Prototipo funcional** de hackatón (Platanus Hack 26, 21-22 nov 2026). Según registro interno del 23-nov ganó el track Hardware: **verificar antes de publicarlo**. En la demo del Hack CChC es **ojo extra**, no camino crítico (consejo 27-nov). |
| **Lo que no hace** | No está listo para obra (sin carcasa para polvo, sin escaleras). En obra, lo que aprende no se instala sin revisión humana. |
| **Ojo antes de promocionar** | Bicho es del **equipo team-39** (cinco personas) y tiene **su propio manual de marca** (`marca/MARCA.md`, estilo Cristal claro): se presenta con su marca y con el OK del equipo; MBC no lo firma como producto propio sin ese acuerdo. |

---

## 5. Robots a medida

**Si la tarea se repite, se puede automatizar.**

| | |
|---|---|
| **Qué hace** | MBC diseña con el cliente un robot o un dispositivo para una tarea concreta de su obra o su planta: recorrer y fotografiar, medir temperatura de losas, contar en bodega, inspeccionar un espacio confinado. Se parte de piezas probadas (chasis impreso, cámara, sensores de Bicho y de BIMY Cam) y todo se conecta a BIMY. |
| **Cómo se trabaja** | Diagnóstico de la tarea → prototipo de laboratorio → prueba en una obra con criterio de terminado medido → decisión de escalar. |
| **Lo que no hace** | No opera maquinaria de obra ni se conecta a sus controles. No trabaja sin una persona responsable. |
| **Estado** | **A medida.** No hay unidades en obra hoy. |

---

## Estilo para las fichas

Fondo crema con manchas difusas, placas de vidrio, tinta casi negra y un acento, como Cristal claro de Bicho; logo,
tipografía y acento de cada ficha según su marca (BIMY con el manual de Metabuild BIM; Bicho con el suyo). Fotos reales
de Bicho: las del repo sin rostros (`docs/robot/`, `contexto/medios/`); las con personas, solo con OK (`kit-demo.md`).
