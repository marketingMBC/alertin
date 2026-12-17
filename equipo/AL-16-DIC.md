# Al 16-dic-2026 · lo que salió del lab y del grupo

Fuente: grupo de WhatsApp «Hackathon 2026» (5 al 16-dic) y artifacts de Martín. **La reunión de Granola del 16-dic
todavía no está leída** (el conector pide iniciar sesión): cuando esté, se suma aquí.

## Decidido

| Tema | Decisión | Quién | Fecha |
|---|---|---|---|
| Placa | ESP32 clásica del kit (WROOM, USB-C), sin comprar otra | Martín | 15-dic |
| Formato | Módulo de cintura separado de la radio, carcasa impresa en el lab (RC522 ~198 g · PN532 v5 80×110×32,5 mm) | Martín | 15-dic |
| Audio | Sin parlante: audífono de una oreja por jack 3,5 mm (radio + Alertín). Público: parlante bluetooth en el laptop | Martín | 15-dic |
| Micrófono | I2S (INMP441 recomendado; SPH0645 / ICS-43434 alternativas). **Lo compró el profe Felipe** | Martín · profe Felipe | 16-dic |
| NFC | RC522 azul del profe; PN532 rojo solo opcional (Curicó) | Martín | 15-dic |
| Red demo | ESP32 → wifi → laptop como gateway | Martín | 15-dic |
| Compras | La mayoría las pone el profe; no hace falta transferir | Martín | 15-dic |
| Repo | Un solo repo privado nuevo (`alertin`), se trabaja en `dev` | Rodrigo | 16-dic |

## Abierto (decidir antes del 18)

| Tema | Opciones | Nota |
|---|---|---|
| **Cómo se activa** | Botón CONSULTA/REPORTE (hoy) · palabra clave («Alertín, una consulta…», «quiero reportar…») · cuando suena el pitido de la radio | Palabra clave y pitido implican micrófono abierto todo el turno. El pitch hoy dice «no escucha el canal»: si cambia, cambia el pitch |
| **Privacidad** | Aviso al trabajador + cláusula en el contrato de que se graban conversaciones en la jornada (Ley 21.719) | Regla del equipo: lo que Alertín dice que hace es lo que hace. Nada de decir «solo palabras clave» si escucha todo |
| Optoacoplador PC817 | Conseguir para el cable a la radio | Pedido de Martín 15-dic |
| Audífono HX210 | No hay SSM-55A en Chile: demo por wifi, cable opcional | |
| PTT de la radio | No probar hasta aclarar la licencia | |
| Placa RC522 | Medir 39×60 mm con pie de metro antes de imprimir | |
| Lentes inteligentes | Idea de Rodrigo 7-dic (Blueprint) | Tercer dispositivo del guion |
| Acceso al repo | Martín pidió invitación a su correo personal | GitHub invita por usuario: pedirle su usuario |

## Pendientes con dueño

- [ ] Martín · pasar `organigrama-obra-alertin.md` (16-dic, 39 kB) a `equipo/`.
- [ ] Martín · usuario de GitHub para la invitación.
- [ ] Rodrigo · iniciar sesión en Granola (`/mcp`) para sumar la reunión del 16-dic.
- [ ] Todos · decidir la activación y ajustar `pitch/PITCH.md` (respuesta «¿Cuándo actúa?»).
- [ ] Todos · acuerdo de propiedad intelectual y declaración de lo preparado.

## Links del grupo

- Repo de preparación: https://github.com/marketingMBC/alertin-hack
- Landing: https://alertin.cl · Conectores: https://conectores.alertin.cl · Prototipo: https://conectores.alertin.cl/app
- Materiales y armado (Martín): https://claude.ai/artifact/AV5vQuksEYdTCWZgkwgrFP
- Cerebro de Obra, investigación y hardware (Martín): https://claude.ai/artifact/JAaDfzMkA9wznK7q1BnNHE
- Lentes, Blueprint: https://www.blueprint.io/s/LKmtksVtpd-hsSygyX5maeWbMgxUzbEhkhVfMoQ0OTo
- Micrófono I2S (MercadoLibre): https://meli.la/1VuApin
