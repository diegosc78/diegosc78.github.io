#!/usr/bin/env python3
"""Valida que cada contenido en español tenga su pareja en inglés bien formada.

Uso (desde hugo26/):   python3 scripts/validate-i18n.py [carpeta_o_fichero ...]     (por defecto: content)
O bien:                make validate

Para cada `*.es.md` comprueba que existe su `*.en.md` y que:
  - tienen las mismas claves de front matter y los mismos valores no traducibles (fechas, urls, tech_stack, ...),
  - las etiquetas (tags/categories) y el estado (status) siguen el glosario scripts/i18n-glossary.json,
  - el cuerpo conserva la estructura línea a línea (mismas viñetas, títulos y líneas en blanco).
Además avisa (sin fallar) si en el inglés queda texto que parece castellano.
Requiere Python 3 y PyYAML (`pip install pyyaml`). Sale con código 1 si hay fallos.
"""
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
GLOSSARY = json.load(open(HERE / "i18n-glossary.json", encoding="utf-8"))
ES_WORDS = re.compile(r"\b(el|la|los|las|del|para|con|una|por|que|se|como|más|sobre|entre|desde|hasta|sin)\b", re.I)
# Claves que pueden existir en un solo idioma a propósito (p. ej. la URL en español de la página de experiencia)
DIFFERENT_BY_DESIGN = {"slug"}
IDENTICAL = ("date", "publishDate", "event_start", "event_end", "event_all_day", "authors", "publication_types",
             "featured", "slides", "projects", "event_url", "tech_stack", "weight")


def split(text):
    m = re.match(r"---\n(.*?)\n---\n?(.*)", text, re.S)
    if not m:
        raise ValueError("sin front matter")
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def keyset(d, prefix=""):
    out = set()
    for k, v in d.items():
        out.add(prefix + k)
        if isinstance(v, dict):
            out |= keyset(v, prefix + k + ".")
    return out


def line_kind(line):
    s = line.strip()
    if not s:
        return "blank"
    if s.startswith("#"):
        return "h" + str(len(s) - len(s.lstrip("#")))
    if re.match(r"[\*\-\+] ", s):
        return "b%d" % (len(line) - len(line.lstrip()))
    if re.match(r"\d+\. ", s):
        return "n"
    return "p"


def check(es_path):
    fails, warns = [], []
    en_path = Path(str(es_path).replace(".es.md", ".en.md"))
    if not en_path.exists():
        return [f"falta {en_path.name}"], []
    try:
        es_fm, es_body = split(es_path.read_text(encoding="utf-8"))
        en_fm, en_body = split(en_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"no se puede interpretar: {exc}"], []

    a, b = keyset(es_fm) - DIFFERENT_BY_DESIGN, keyset(en_fm) - DIFFERENT_BY_DESIGN
    if a != b:
        fails.append(f"claves distintas: solo ES={sorted(a - b)} solo EN={sorted(b - a)}")
    for k in IDENTICAL:
        if k in es_fm and es_fm.get(k) != en_fm.get(k):
            fails.append(f"'{k}' debe ser idéntico (ES={es_fm.get(k)!r} EN={en_fm.get(k)!r})")

    la, lb = es_fm.get("links") or [], en_fm.get("links") or []
    if len(la) != len(lb) or [x.get("url") for x in la] != [x.get("url") for x in lb] \
            or [x.get("type") for x in la] != [x.get("type") for x in lb]:
        fails.append("links: distinto nº, urls o type")

    for k in ("tags", "categories"):
        ea, eb = es_fm.get(k) or [], en_fm.get(k) or []
        if len(ea) != len(eb):
            fails.append(f"{k}: distinto nº de elementos")
        bad = [(x, y) for x, y in zip(ea, eb) if GLOSSARY["tags"].get(x) != y]
        if bad:
            fails.append(f"{k} no sigue el glosario: {bad}")
    if "status" in es_fm and GLOSSARY["status"].get(es_fm["status"]) != en_fm.get("status"):
        fails.append(f"status debe ser {GLOSSARY['status'].get(es_fm['status'])!r}, es {en_fm.get('status')!r}")

    ls, le = es_body.strip("\n").split("\n"), en_body.strip("\n").split("\n")
    if len(ls) != len(le):
        fails.append(f"cuerpo: {len(ls)} líneas en ES vs {len(le)} en EN (debe mantenerse la estructura)")
    else:
        for i, (x, y) in enumerate(zip(ls, le), 1):
            if line_kind(x) != line_kind(y):
                fails.append(f"cuerpo línea {i}: estructura distinta ({line_kind(x)} vs {line_kind(y)})")
                break

    def residual(txt, where):
        for i, line in enumerate(txt.split("\n"), 1):
            clean = re.sub(r"https?://\S+|`[^`]*`|\([^)]*\)", " ", line)
            if len(ES_WORDS.findall(clean)) >= 2:
                warns.append(f"posible castellano en {where} l.{i}: {line.strip()[:90]}")

    residual(en_body, "cuerpo")
    for k in ("title", "summary", "abstract"):
        if isinstance(en_fm.get(k), str):
            residual(en_fm[k], k)
    return fails, warns


def main():
    args = sys.argv[1:] or ["content"]
    files = []
    for arg in args:
        p = Path(arg)
        files += sorted(p.rglob("*.es.md")) if p.is_dir() else [p]
    n_fail = n_warn = 0
    for f in files:
        fails, warns = check(f)
        n_fail += len(fails)
        n_warn += len(warns)
        if fails or warns:
            print(f"== {'/'.join(f.parts[-3:])}")
            for x in fails:
                print("   FALLO:", x)
            for x in warns:
                print("   aviso:", x)
    print(f"\n{len(files)} ficheros revisados | {n_fail} fallos | {n_warn} avisos")
    sys.exit(1 if n_fail else 0)


main()
