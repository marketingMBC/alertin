# Landing de Alertín (Hack 2026 CChC)

Sitio estático de una sola página. Parte de `../bimy/landing/v3-conectores/` (lista estilo Instinct y conectores), rebrandeada a Alertín y sin la escena 3D.

## Archivos

| Archivo | Qué es |
|---|---|
| `src.html` | Fuente de la página (estilos y lógica). Lleva `__CONN__` donde se inyectan los conectores. |
| `conectores.json` | 107 conectores: las 79 fichas de Chile de mapacontech.cl más 28 plataformas fuera del mapa. Estado: `api` (API pública), `export` (por exportación), `acuerdo` (por acuerdo); `sv: 1` = estado por confirmar. |
| `build.py` | Arma `index.html` autocontenido: `python3 build.py` |
| `index.html` | Lo que se publica. No editar a mano: regenerar con `build.py`. |
| `vercel.json` | Cabeceras de seguridad y CSP (sin conexiones salientes salvo Google Fonts). |
| `.vercelignore` | Deja fuera la fuente y este README. |

## Reglas que no se rompen

- El modal «Conectar» es una **demostración**: no tiene campos de usuario ni contraseña, no imita ningún login y no hace ninguna llamada. «Simular conexión» solo guarda el estado en `localStorage` del navegador.
- Nada se describe como «integrado»: el copy dice «conectable» o «en el roadmap».
- Monogramas de texto, nunca logos de terceros.

## Fuentes

- Fichas del Mapa ConTech: `https://www.mapacontech.cl/sitemap.xml` (79 URL `/soluciones/ch-*`, leídas el 6-dic-2026); la categoría es el campo «Servicios Asociados» de cada ficha.
- Estado de cada API: `../bimy/research/08-mapa-contech-integraciones.md` (27-nov-2026).

## Desplegar

Raíz del proyecto en Vercel = esta carpeta, sin build (framework «Other»). Regenerar `index.html` antes de cada deploy si cambió `src.html` o `conectores.json`.
