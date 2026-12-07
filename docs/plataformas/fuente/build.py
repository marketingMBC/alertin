#!/usr/bin/env python3
"""Arma plataformas.html autocontenido desde plantilla.html (fuentes y logos del kit brand/ en base64)
y exporta los PNG con chrome-headless-shell. Uso: python3 build.py"""
import base64, pathlib, subprocess, glob, os, shutil
AQUI = pathlib.Path(__file__).resolve().parent
SALIDA = AQUI.parent
BRAND = pathlib.Path.home() / "Developer/metabuild/ai-agents/brand"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def avatar(slug):
    tmp = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / f"{slug}-144.png"
    subprocess.run(["sips", "-Z", "144", str(BRAND / f"agents/avatar/{slug}-512.png"), "--out", str(tmp)], check=True, capture_output=True)
    return "data:image/png;base64," + b64(tmp)
html = (AQUI / "plantilla.html").read_text()
rep = {
  "{{FONT_MONTSERRAT}}": b64(BRAND / "design-systems/bim/fonts/montserrat-latin-wght-normal.woff2"),
  "{{FONT_STACK}}": b64(BRAND / "design-systems/agents/fonts/stack-sans-notch-normal-200-700-latin.woff2"),
  "{{LOGO_AGENTS}}": "data:image/svg+xml;base64," + b64(BRAND / "logos/agents/agents-horizontal-negativo.svg"),
  "{{LOGO_BIM}}": "data:image/svg+xml;base64," + b64(BRAND / "logos/bim/bim-horizontal-negativo.svg"),
  "{{AVATAR_BIMY}}": avatar("bimy"),
}
for k, v in rep.items(): html = html.replace(k, v)
assert "{{" not in html, "quedó un marcador sin reemplazar"
out = SALIDA / "plataformas.html"; out.write_text(html)
shell = sorted(glob.glob(str(pathlib.Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-arm64/chrome-headless-shell")))[-1]
for escala, nombre in ((1, "plataformas-1920x1080.png"), (2, "plataformas-3840x2160@2x.png")):
    subprocess.run([shell, "--headless", "--disable-gpu", "--hide-scrollbars", f"--force-device-scale-factor={escala}",
                    "--window-size=1920,1080", "--virtual-time-budget=4000", f"--screenshot={SALIDA / nombre}",
                    out.as_uri() + "?fijo=1"], check=True, capture_output=True)
print("ok", out)
