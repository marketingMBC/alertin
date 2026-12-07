# BIMY · UI kit · HANDOFF para desarrollo

28-nov-2026 · MEBY · Diseñador (IA) · **diseño de referencia, no código de producto**. Se declara el 15-dic como
estado inicial del Hack CChC (18-20 dic). Sin revisión de Sol ni OK de Rodrigo. Todos los datos son ficticios.

## 0. Qué hay en esta carpeta

| Ruta | Qué es |
|---|---|
| `index.html` | Índice navegable con miniaturas |
| `pantallas/NN-*.html` | 16 pantallas, una por archivo, responsive (escritorio y 390 px). La 16 tiene dos archivos: `16-ajustes.html` (oscuro) y `16-ajustes-claro.html` (variante clara para que Sol elija) |
| `capturas/NN-*-1440.png` · `-390.png` | Capturas verificadas con chromium headless |
| `componentes.html` | Hoja de componentes con variantes y estados |
| `tokens.json` · `tokens.css` (= `assets/tokens.css`) | Tokens de color, tipografía, espacio, radios, sombras |
| `assets/bimy.css` | Componentes en CSS plano (clases `.btn`, `.chip`, `.card`…). Se puede portar a Tailwind/React tal cual |
| `assets/bimy.js` | Interacción de referencia (selector, pausa, filtros, Conectar). **No** es lógica de producto |
| `flujos/FLUJOS-WHATSAPP-Y-RADIO.md` | Guiones exactos de BIMY por radio y WhatsApp |
| `src/build.py` | Genera todo lo anterior y `wireframes/v2/index.html`. Cambiar contenido aquí, no en el HTML |
| `src/capturas.sh` | Rehace las capturas (`zsh ui-kit/src/capturas.sh`) |

Marca: Metabuild BIM. Negro `#000000`, superficie `#191C1E`, ámbar `#FFB551`, naranja `#FE9A48`, arena `#FFD99E`,
naranja fuerte `#FF7A34`. **Montserrat 100 %, cero monoespaciado** (también GUID y cifras: `tabular-nums`). Sobre naranja
o ámbar el texto va **negro** (blanco da 2,11:1). Sin logos de marcas de terceros: nombres en tipografía.

## 1. Mapa de pantallas y navegación

```
01 Entrada (Google) → 02 Obra y rol → 03 Obra en vivo ─┬─ 04 Detalle de elemento (clic en un eje)
                                                       ├─ 05 Conversaciones
                                                       ├─ 09 Aprobaciones (badge = pendientes)
                                                       ├─ 11 Alertas (badge = abiertas)
                                                       ├─ 07 Dispositivos ── 06 Estación de radio
                                                       ├─ 08 Integraciones (diálogo Conectar)
                                                       ├─ 10 Bitácora
                                                       └─ 12 Configuración
13 Vista mandante · ITO (otro shell, solo lectura)
14 Pausa (botón fijo en la barra lateral en todas las pantallas)
15 Estados vacío / cargando / error / sin conexión (referencia)
16 Ajustes de BIMY (shell propio estilo Instinct, barra inferior flotante: Obra · Conversaciones · Aprobaciones · Ajustes)
```

Shell: barra lateral de 248 px con logo, selector de obra, navegación, supervisor (jefe de terreno) y **«Pausar
BIMY» siempre visible**. En ≤ 760 px pasa a cabecera con navegación horizontal desplazable. Rol terreno (capataces,
subcontratos) **no tiene web**: solo radio y WhatsApp.

## 2. Por pantalla: datos, origen y acciones

Origen: **MB** = Metabuild BIM (Supabase, RLS con sesión) · **IFC** = modelo (GUID) · **CC** = Calidad Cloud (si
llega la clave) · **RAD** = estación base de radio · **WA** = WhatsApp Cloud API · **CAM** = pipeline de visión ·
**AUTH** = Google.

| # | Pantalla | Datos (campo → origen) | Acciones |
|---|---|---|---|
| 01 | Entrada | — | `Continuar con Google` (OAuth AUTH) → si 0 obras: estado «sin obras» |
| 02 | Obra y rol | obras invitadas `{id, nombre, invitado_por}` → MB · rol confirmado → MB | elegir obra, elegir rol (lo confirma OT), `Entrar` |
| 03 | Obra en vivo | avance físico y programado → MB · estado por eje `{eje, estado, fuentes[], actualizado}` → MB (desde CAM/WA/Bicho) · conciliación por fuente → MB · fuentes `{tipo, estado, última}` → MB · alertas abiertas → MB · última consulta radio → RAD · bodega (secundaria) → CAM | clic en eje → 04 · `Ver todas` → 11 · `Revisar` → 09 |
| 04 | Detalle de elemento | `IfcSlab`, **GUID**, nombre → IFC · estado y fechas por etapa → MB · evidencias `{fuente, hora, foto_url, texto, confianza}` → MB · historial → bitácora MB | `Corregir estado` (crea fila nueva, nunca edita), `Ver en el modelo`, `Pedir foto a terreno` (WA) |
| 05 | Conversaciones | mensajes `{canal, hora, emisor_rol, texto, confianza?, adjuntos}` → RAD + WA | filtro Todas/Radio/WhatsApp |
| 06 | Estación de radio | canal, frecuencia, potencia, modo VOX/PTT, internet, cobertura → RAD · cola `{estado, texto}` → RAD · transcripciones → RAD | `Probar audio`, `Silenciar BIMY en la radio` |
| 07 | Dispositivos | `{tipo, nombre, ubicación, estado, regla_cuando_actua, lee, puede_mandar, nivel, solo_lectura}` → MB | cambiar nivel (1-4; OT propone, JT aprueba), `Editar regla` |
| 08 | Integraciones | catálogo (estático, del research 08) · conexiones `{proveedor, permisos, estado, última_sync, error}` → MB | filtros por categoría, `Conectar` (clave u OAuth, **solo lectura por defecto**), `Probar conexión`, `Pedir acceso` (borrador; envía una persona), `Subir archivo` (IFC/BCF/Excel), `Reintentar` |
| 09 | Aprobaciones | borrador EP `{periodo, partidas[{nombre, medido, avance}], monto, evidencias[]}` → MB (+ CC si hay) · compra `{ítem, cant., motivo, foto}` → MB | `Aprobar`, `Corregir` (texto libre → BIMY recalcula) |
| 10 | Bitácora | `{hora, actor_tipo, actor, rol, qué, evidencia_url}` → MB (append-only) | filtro, `Exportar CSV` |
| 11 | Alertas | `{tipo, condición, zona, hora, fuente, estado, imagen_difuminada}` → MB/CAM | `Confirmar condición` / `Descartar` (solo Prevención), `Ver eje` |
| 12 | Configuración | checklist (modelo, programa, dispositivos, personas, radio) → MB · roles → MB · consentimientos WA → MB | `Invitar persona`, asignar jefe de terreno |
| 13 | Mandante · ITO | avance, EP aprobado por JT con evidencia → MB | `Aprobar EP`, `Observar` |
| 14 | Pausa | estado de pausa, motivo → MB | `Pausar ahora` (confirmación), `Reanudar` (solo JT o administración) |
| 15 | Estados | — | referencia de vacío, cargando (≤ 10 s y luego error), error, sin conexión |
| 16 | Ajustes de BIMY | ver § 2b | ver § 2b |

Pantallas con datos de ejemplo que hay que crear en el hack: IFC propio (VIKA), `marcadores.json`, programa en
MS Project/Excel. El registro de avance por elemento en MB **hoy tiene 0 filas**: se declara así.

## 2b. Pantalla 16 · Ajustes de BIMY (estilo Instinct)

Referencia pedida por Rodrigo el 28-nov: ajustes de la app Instinct «literal, pero con construcción». Mucho aire,
título de 56 px (40 px en 390), filas separadas por línea de 1 px, botones píldora, barra inferior flotante. Es un
**shell propio** (`.aj`), no la barra lateral: sirve como app del jefe de terreno en el teléfono. Mantiene «Pausar
BIMY» arriba a la derecha (regla 3) y además en Gestión; los dos botones se sincronizan.

| Sección | Fila | Datos (campo → origen) | Acción |
|---|---|---|---|
| Contactar a BIMY | Radio | `{canal, banda, estacion_base}` → RAD (canal 7 FRS, «Oficina de faena») | abre 06 |
| | WhatsApp | número de la obra → WA (ficticio `+56 9 1234 5678`) | abre 05 / `wa.me` |
| | Correo | buzón de la obra → MB (ficticio `obra.lasacacias@bimy.ejemplo`) | `mailto:` |
| | Llamada de voz | mismo número de WhatsApp; BIMY aplica las reglas de la radio | `tel:` (por construir) |
| Tu cuenta | Nombre | `{nombre, correo}` → AUTH (Google; no se edita aquí) | — |
| | Rol | rol confirmado → MB (lo confirma la oficina técnica) | — |
| | Obra | obra activa → MB | `Cambiar` → 02 |
| Conectores | En esta obra / Disponibles | `{proveedor, estado, permisos[leer, escribir_con_aprobacion], ultima_sync}` → MB · catálogo estático (`AJ_CONNS` en `build.py`, del research 08) | ver tabla de botones |
| Control de datos | Usar los datos para mejorar BIMY | `mejora_opt_in` bool → MB, **apagado por defecto** | toggle (JT o administración) |
| | Difuminar rostros y patentes | siempre `true`; **no es un ajuste**, es regla fija | toggle bloqueado con candado y texto |
| | Retención de imágenes | `retencion_dias` ∈ {30, 90, 180} → MB (90 de ejemplo) | píldoras; fotos de un EP aprobado quedan con el EP |
| Gestión | Pausar BIMY | igual que 14 | `Pausar BIMY` / `Reanudar BIMY` |
| | Exportar bitácora | → MB (append-only) | `Exportar` (CSV, igual que 10) |
| | Borrar datos externos | copia local de lo traído desde conectores → MB | `Borrar` con confirmación; **no** borra la bitácora ni nada en el otro sistema |

Botón según estado honesto (regla 7). Nadie dice «integrado»; solo Metabuild BIM aparece conectado.

| Conector | Monograma | Estado | Botón |
|---|---|---|---|
| Metabuild BIM | isotipo propio | Conectado · nativo · íconos Lee + Escribe con tu aprobación | `Desconectar` |
| Calidad Cloud · iConstruye · Autodesk (Revit, AutoCAD, Navisworks vía la nube de Autodesk) · Procore · Talana · GeoVictoria | CC · iC · AD · PC · TA · GV | API pública verificada (GeoVictoria: versión por confirmar; Procore: sandbox por confirmar) | `Conectar` (abre el diálogo de 08) |
| ArchiCAD · Revit y Navisworks de escritorio | AC · RV | Por archivo IFC (NWC/NWD: formato cerrado, lector por confirmar) | `Subir archivo` |
| Dalux · Foco en Obra · Buk | DX · FO · BK | Por acuerdo con el proveedor | `Pedir acceso` (borrador; envía una persona) |
| iBuilder | iB | Por mapear | `Pedir acceso` |

Monogramas de dos letras en Montserrat 800 sobre `surface-2`: **nunca logos de terceros**.

**Variante clara (propuesta, decide Sol).** Tokens inferidos de la paleta BIM, no están en el manual; se aplican con
la clase `.theme-claro`. Medido (WCAG 2.1, 28-nov):

| Token claro | Valor | Contraste sobre `#FFFFFF` |
|---|---|---|
| `bg` | `#FFFFFF` | — |
| `surface` / `surface-2` | `#F5F3EF` / `#ECE9E3` | — |
| `fg` | `#000000` | 21,0:1 |
| `fg-muted` | negro 70 % (`#4D4D4D`) | 8,45:1 |
| `fg-faint` | negro 58 % (`#6B6B6B`) | 5,33:1 (5,18:1 sobre `#F5F3EF`) |
| Ámbar `#FFB551` como texto | — | 1,75:1 **NO PASA**: en claro el ámbar y el naranja solo van de relleno con texto negro (9,93:1) |

Toggle encendido: naranja con perilla negra en oscuro; negro con perilla blanca en claro (naranja sobre blanco da
2,11:1, no pasa 3:1 de componente). Logo en claro: `bim-horizontal-positivo.svg` (copiado de `ai-agents/brand/logos/bim/`).

## 3. Reglas que la UI hace cumplir (no son opcionales)

1. **BIMY propone, el jefe de terreno aprueba.** Toda acción con efecto (EP, compra, mover a Bicho, escribir en un
   sistema externo) nace como borrador con estado «Espera tu OK». Sin respuesta, no pasa nada.
2. **Sin jefe de terreno asignado, BIMY solo observa** (estado en 12 y 15).
3. **Pausar BIMY** visible en todas las pantallas del shell; al pausar, todos los dispositivos se comportan como
   «Observa», las aprobaciones se congelan y la franja arena aparece en todas las vistas.
4. **Nada de identificar personas.** Alertas = condición de zona. Imágenes con bordes difuminados. Radio = «voz sin
   identificar». Asistencia y productividad solo por cuadrilla. Sin audio de cámaras ni biometría. Nada para sancionar.
5. **Registrar solo con dos fuentes o confirmación humana.** Si las fuentes no coinciden: estado «En duda» y BIMY
   pregunta. Nunca un número estimado.
6. **BIMY no recibe armaduras** ni cubica desde una imagen: el texto de 04 lo dice.
7. **Texto honesto en conectores.** Cinco estados y nada más: «Metabuild BIM (nativo)», «API pública verificada ·
   lista para conectar», «Por exportación (Excel/IFC/BCF)», «Por acuerdo con el proveedor», «Por mapear». Prohibido
   «integrado» o «conectado» sin una conexión real probada en esa obra. Solo lectura por defecto.
8. **Bitácora append-only:** nada se edita ni se borra; una corrección es una fila nueva con quién la hizo.
9. **Radio:** confirma antes de registrar, pide repetir bajo 0,6 de confianza, nunca dice datos sensibles, nunca
   transmite en el canal de la grúa.
10. **Datos ficticios rotulados** con `.ficticio` en toda demo pública.

### 3b. Reglas que vinieron de la base de conocimiento (28-nov)

| Regla | Pantalla / flujo | Fuente (ficha en `conocimiento/fichas/`) |
|---|---|---|
| **Tres prioridades de alerta.** Crítica: por radio; si nadie responde en 2 min, llamada; a los 5 min, al siguiente de la cadena. Urgente: WhatsApp con botones. Informativa: resumen de las 07:30 | 11 Alertas · flujo §5 | `ciencia/fatiga-alertas-diseno-alarmas` |
| **Tope de alertas por turno y rol:** prevencionista 6 · jefe de terreno 5 · bodeguero 4 · capataz 3 · administrador 2 · gerente de proyecto 0 (solo resumen). Lo que pasa del tope va al resumen | 11 Alertas · 12 Configuración | ídem |
| **Medir si se ignoran las alertas** por rol y por regla, nunca por persona | 10 Bitácora · 15 Estados | ídem |
| **Alertas solo con regla geométrica medible** (borde ≥1,8 m sin protección, radio de giro de grúa, excavación, línea eléctrica). Nunca «previene accidentes» | 11 Alertas · textos | `industria-chile/informe-isp-graves-fatales-2021-2025` |
| **EPP solo como tasa por zona y hora** en el resumen diario; jamás alerta individual ni para sancionar | 03 Obra en vivo · resumen | `ciencia/protocolo-dataset-epp-chile` |
| **Fotos de avance «como documento»** en WhatsApp (como imagen pierde EXIF); BIMY lo pide en el primer mensaje. La foto original se guarda aparte (el snapshot BCF va ≤1.500 px) | 05 Conversaciones · flujos WhatsApp | `oficio/evidencia-digital-protocolos-bcf` |
| **La aprobación del jefe de terreno es un evento del servidor**, no un comentario BCF (los comentarios se editan) | 09 Aprobaciones · 10 Bitácora | ídem |
| **Bitácora con hash encadenado; no prometer «fecha cierta».** En producto: sello de tiempo RFC 3161 diario de la raíz por obra + sello inmediato de hitos discutibles; actas clave con firma avanzada de persona. La bitácora no reemplaza el Libro de Obras | 10 Bitácora · textos legales | `normativa/sello-tiempo-firma-avanzada-evidencia-obra`, `normativa/peritaje-judicial-defectos-construccion` |
| **IFC con GlobalId estable** entre exportaciones (activar la opción en Revit/Archicad); si cambia, el registro por elemento se rompe | 04 Elemento · 08 Integraciones | `oficio/evidencia-digital-protocolos-bcf` |
| **Tolerancias: «no medible» antes que «cumple».** Con teléfono o LiDAR (±1 cm) solo avance y errores gruesos; tolerancias de mm piden regla o láser | 04 Elemento | `industria-chile/manual-tolerancias-cdt-edificaciones` (cifras pendientes de re-verificar) |
| **Recepción de partida en obras MINVU va por Libro de Inspección**, no por Libro de Obras | 09 Aprobaciones · textos | `oficio/manual-ito-minvu-autocontrol-cartillas` |
| **Red de faena propia** (router con antena exterior + WiFi/LoRa a subterráneos); la red de telecom del edificio (Ley 20.808) no se usa para la faena; nada de repetidores celulares sin revisión de `legal` | 07 Dispositivos | `oficio/ley-20808-telecomunicaciones-edificios` |

## 4. Prioridades para el hack

| Prioridad | Pantallas | Por qué |
|---|---|---|
| **Camino crítico de la demo** | 03 Obra en vivo · 04 Elemento · 05 Conversaciones · 09 Aprobaciones · 14 Pausa · 01-02 Entrada | «Un avance, tres ojos» → borrador de EP aprobado por el jefe de terreno, con pausa visible |
| Crítica si pasa el ensayo del 19-dic | 06 Estación de radio | Momento radio (hoy hay 1 radio FRS; faltan 2 legales) |
| Importante | 07 Dispositivos · 08 Integraciones (lámina + Procore sandbox o Calidad Cloud real) · 10 Bitácora · 15 Estados | Responde las 5 preguntas del webinar CChC |
| Condicionada | 11 Alertas | Solo si el momento de riesgo pasa el ensayo del sábado 22:00 |
| Opcional | 12 Configuración · 13 Mandante/ITO · 16 Ajustes | Se puede mostrar estático |

## 5. Componentes (ver `componentes.html`)

| Componente | Clases | Variantes y estados |
|---|---|---|
| Botón | `.btn` | `-primary` · `-secondary` · `-ghost` · `-danger` · `-sm` · `-full` · `:disabled` · `.is-loading` · `.btn-google` |
| Chip de estado | `.chip` | `-ok` · `-warn` · `-error` · `-wait` · `-off` · conectores `-native` `-api` `-file` `-deal` `-map` |
| Estado de elemento | `.st` | `-pendiente` · `-moldaje` · `-fierro` · `-hormigon` · `-duda` |
| Tarjeta | `.card` | `.is-selected` · `.card-inset` · `.callout` · `.callout-ok` · `.callout-neutral` |
| Tarjeta de elemento | `.el` | normal · `.is-conflict` · hover |
| Burbuja de chat | `.msg` | `-user` · `-bimy` · `.is-pending` · `.is-error` · con `.photo` · con `.doc` · `.quick` · `.sys` |
| Registro de conversación | `.log` | radio (con `.wave` y `.conf`) · WhatsApp |
| Fila de bitácora | `.audit` | BIMY · persona (`.is-human`) · dispositivo |
| Selector de autonomía | `.seg[data-seg]` | nivel 1-4 · `data-readonly` (deshabilita Sugiere y Actúa) |
| Tarjeta de conector | `.conn` | 5 estados · Top 10 · oculta por filtro |
| Campo / diálogo | `.field` `.input` `dialog.dlg` | normal · foco · `.is-error` · clave / OAuth · resultado de prueba |
| Cargando | `.sk` | respeta `prefers-reduced-motion` |
| Ajustes (16) | `.aj` `.aj-row` `.aj-conn` `.aj-act` `.mono` `.aj-perm` `.aj-pills` | fila con ícono · sin ícono (`.aj-row-noic`, `.aj-kv`) · conector conectado (con `.aj-perm`) · estado `.aj-st-native/-api/-file/-deal/-map` |
| Toggle | `.tg[role=switch]` | `aria-checked` true/false · `disabled` = bloqueado (siempre con candado y texto) |
| Barra inferior flotante | `.tabbar` | activo `.on` (naranja, texto negro) · badge · en 390 ocupa el ancho menos 24 px |
| Tema claro | `.theme-claro` | sobrescribe `--bimy-*`; solo propuesta |

Accesibilidad: objetivos táctiles ≥ 44 px; foco visible ámbar; selectores con `role="radiogroup"`; textos de estado
siempre con palabra, no solo color.

## 6. Pendiente

- Revisión de Sol (marca, tema claro de la pantalla 16 frente al oscuro, colores de estado `#7CFCCB`/`#FF5A4E` que vienen de los tokens de video).
- Botón oficial de Google (la «G» monocroma es un marcador).
- Validar con un jefe de terreno real el vocabulario de estados (moldaje / fierro / hormigón) y los guiones de radio.
- Que la oficina técnica del equipo confirme los campos de EP (formato real de estado de pago de una constructora).
