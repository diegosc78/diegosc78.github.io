#!/usr/bin/env python3
"""Genera la imagen destacada (1200x630, estilo Coffee) de un artículo del blog.

Uso (desde hugo26/):
    python3 scripts/blog-card.py <slug> "<etiqueta superior>" "<chip1,chip2,chip3>" [--repo <nombre>|--repo ""] [--out fichero.jpg]

Ejemplo:
    python3 scripts/blog-card.py k8s-inspector "Kubernetes debugging toolbox" "krr,HolmesGPT,k9s"

Escribe content/blog/<slug>/featured.jpg (o --out). El texto es neutro respecto al idioma (nombre del proyecto, etiqueta técnica y chips),
porque la imagen la comparten las versiones EN y ES del artículo. Por defecto el pie muestra github.com/diegosc78/<slug>;
con --repo "" no se muestra pie.
Requisitos en el host: google-chrome (modo headless) y Pillow. Las fuentes se cargan de Google Fonts (hace falta red).
"""
import argparse
import html
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800&family=Roboto+Mono:wght@400&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;
background:linear-gradient(135deg,#2b1709 0%,#6b3a12 55%,#d97706 130%);position:relative}
.glow{position:absolute;right:-160px;top:-160px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(255,200,120,.35),rgba(255,200,120,0) 65%)}
.wrap{position:absolute;left:84px;right:84px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.kicker{font-weight:500;font-size:30px;letter-spacing:.14em;text-transform:uppercase;opacity:.85;margin-bottom:22px}
h1{font-weight:800;font-size:@FS@px;line-height:1.05;letter-spacing:-.01em;word-break:break-word}
.chips{margin-top:44px;display:flex;gap:16px}.chip{font-weight:700;font-size:26px;padding:10px 24px;border-radius:999px;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.35)}
.foot{position:absolute;left:84px;bottom:46px;font-family:'Roboto Mono',monospace;font-size:24px;opacity:.8}</style></head><body><div class="glow"></div>
<div class="wrap"><div class="kicker">@KICKER@</div><h1>@NAME@</h1><div class="chips">@CHIPS@</div></div>
@FOOT@</body></html>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("kicker")
    ap.add_argument("chips", help="chips separados por comas")
    ap.add_argument("--repo", default=None, help="repo de GitHub para el pie (por defecto el slug; vacío = sin pie)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    name = a.slug
    fs = 96 if len(name) <= 16 else 78 if len(name) <= 21 else 64
    repo = a.slug if a.repo is None else a.repo
    foot = f'<div class="foot">github.com/diegosc78/{html.escape(repo)}</div>' if repo else ""
    chips = "".join(f'<span class="chip">{html.escape(c.strip())}</span>' for c in a.chips.split(",") if c.strip())
    page = (TEMPLATE.replace("@FS@", str(fs)).replace("@KICKER@", html.escape(a.kicker)).replace("@NAME@", html.escape(name))
            .replace("@CHIPS@", chips).replace("@FOOT@", foot))

    out = Path(a.out) if a.out else Path(__file__).resolve().parent.parent / "content" / "blog" / a.slug / "featured.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src, png = Path(tmp) / "card.html", Path(tmp) / "card.png"
        src.write_text(page, encoding="utf-8")
        cmd = ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
               f"--user-data-dir={tmp}/profile", "--window-size=1200,630", "--virtual-time-budget=8000",
               f"--screenshot={png}", f"file://{src}"]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
        if not png.exists():
            sys.exit("Chrome no generó la captura")
        Image.open(png).convert("RGB").save(out, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"{out}  ({out.stat().st_size // 1024} KB)")


main()
