# Brief · Mapa de permisos de los 107 conectores de Alertín (8-dic-2026)

## Para qué
En la consola de conectores de Alertín, al apretar un conector se abre un panel con **todos los permisos que Alertín
le pide a ese software** para trabajar en la obra. Ese panel tiene que ser el mejor del mercado: preciso, con fuente,
y entendible para un jefe de terreno. Tu trabajo es averiguar, para cada software de tu lote, **cómo funciona de
verdad** y **qué permisos necesita Alertín** (mínimo privilegio: solo lectura salvo que se justifique).

Alertín = el agente de obra del equipo del Hack CChC 2026. Lee las plataformas de la obra por MCP y responde por la
radio y por WhatsApp. **Alertín propone; una persona decide.** No escribe en las plataformas salvo propuestas que un
humano aprueba. Nunca mencionar Metabuild, MBC ni BIMY en lo que escribas.

## Fuentes, en este orden (todas las que puedas)
1. La ficha del Mapa ConTech (`ficha`, `desc`, `links` en `insumo-107.json`).
2. El sitio del proveedor: producto, precios/planes, **centro de ayuda / documentación / API / integraciones /
   Zapier / Make / marketplace de apps**, política de privacidad (dice qué datos maneja).
3. **YouTube — lo más importante.** El video de la ficha (si hay) y buscá más: demos del proveedor, webinars,
   tutoriales de usuarios. Buscar: `yt-dlp --flat-playlist --print '%(id)s | %(title)s | %(uploader)s' "ytsearch8:<producto> tutorial"`
   (probá también «demo», «cómo usar», «plataforma», nombre de la empresa). Para **mirar** un video:
   `bash ~/Developer/metabuild/alertin-hack/conocimiento/tools/ver_video.sh <url> /private/tmp/claude-501/s/189867667334/scratchpad/videos/<slug> 12`
   y después **abrí con Read** los `escena_*.jpg` / `parejo_*.jpg` (y `subs.txt` si hay). Describí lo que se ve en
   pantalla: menús, módulos, roles, pantallas de usuarios/permisos, configuración de integraciones. Hasta 3 videos por
   software; si YouTube responde 429, esperá 30 s y seguí; si falla igual, seguí con web. Al terminar borrá la carpeta
   de cuadros de ese software (no se guardan imágenes de terceros en el repo).
4. LinkedIn de la empresa y noticias (para saber quién lo usa, tamaño, integraciones anunciadas).
5. Capturas en la web (help center, App Store/Google Play, Capterra/G2) si muestran pantallas de roles o permisos.

## Qué averiguar por software
- Qué hace, en una línea de obra (no de marketing).
- Quién lo usa en la obra (oficina técnica, jefe de terreno, capataz, bodeguero, prevencionista, RR.HH., mandante/ITO).
- **Cómo se accede a sus datos**: API pública documentada · API para partners · webhook · exportación (Excel/CSV/IFC/PDF)
  · integración Zapier/Make · sin acceso (solo por acuerdo). Tipo de autenticación (OAuth 2.0, API key, token de
  usuario, SSO). URL de la documentación. ¿Existe ya un servidor MCP (oficial o comunitario)? Buscalo.
- **Modelo de roles de la plataforma**: qué roles tiene (admin de empresa, admin de proyecto, usuario, invitado,
  solo lectura…), **quién puede autorizar una integración** (solo el administrador de la empresa, el admin de proyecto o
  cada usuario), y si los permisos se dan por proyecto/obra.
- **Permisos que pediría Alertín**, cada uno con: `id`, `etiqueta` (español simple, ej. «Ver planos y láminas»),
  `nivel` (lectura · propuesta · escritura · admin), `alcance` (por obra / por empresa / personal), `sensible` (true si
  toca datos personales, salud, sueldos, ubicación, biometría, finanzas), `para_que` (qué pregunta de obra responde
  Alertín con eso, ej. «¿qué dice el plano del muro C-4?»), `scope_tecnico` si existe (ej. `data:read`). Entre 3 y 8
  permisos por software, ordenados de más a menos útil.
- **Datos personales** (Ley 19.628 y Ley 21.719 —vigente desde el 15-oct-2027 por Ley 21.855—): ¿maneja datos de
  trabajadores (RUT, asistencia, geolocalización, salud, biometría)? Si sí, qué consentimiento o rol exige.
- Lo que **viste en pantalla** (de videos o capturas), con la URL fuente.
- Confianza: `V` = lo viste en una fuente; `I` = inferido. **Nunca inventes un scope, endpoint o rol**: si no lo
  encontraste, ponelo como `I` y decí por qué lo inferís, o dejá `null`.

## Salida (obligatoria)
Un archivo JSON por lote en `~/Developer/metabuild/alertin-hack/conocimiento/permisos/lotes/lote-<N>.json`, lista de
objetos con este esquema exacto:

```json
{
  "id": 0, "n": "Nombre como en insumo", "web": "https://…",
  "que_hace": "…", "usuarios_obra": ["oficina técnica", "…"],
  "acceso": {"tipo": "api_publica|api_partner|webhook|export|zapier|acuerdo", "auth": "OAuth 2.0|API key|token|SSO|null",
             "doc_url": "…|null", "mcp": "url de un MCP existente|null", "conf": "V|I"},
  "roles_plataforma": [{"rol": "Administrador de empresa", "puede": "…"}],
  "quien_autoriza": "Administrador de la empresa en <plataforma> | admin de proyecto | cada usuario",
  "por_obra": true,
  "permisos": [{"id": "leer_planos", "etiqueta": "Ver planos y láminas", "nivel": "lectura", "alcance": "por obra",
                "sensible": false, "para_que": "…", "scope_tecnico": "…|null", "conf": "V|I"}],
  "datos_personales": {"hay": false, "tipo": [], "nota": "…"},
  "pantallas": [{"fuente": "url", "que_se_ve": "…"}],
  "videos": [{"url": "…", "titulo": "…", "canal": "…", "visto": true}],
  "fuentes": [{"url": "…", "tipo": "web|docs|api|youtube|linkedin|noticia|tienda", "fecha": "2026-12-08"}],
  "conf_global": "alta|media|baja", "notas": "…"
}
```
Escribí el archivo **a medida que avanzás** (cada 3-4 software), para no perder trabajo. Al final, un resumen de
5 líneas: cuántos con API pública, cuántos con MCP existente, cuántos videos miraste, y los 3 hallazgos más útiles.
