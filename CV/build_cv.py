#!/usr/bin/env python3
"""Genera el CV en PDF: fuentes -> HTML+CSS -> Chrome headless.

Fuentes (se fusionan; ninguna es "la única"):
  JsonResume/jsonresume-*.json    estructura: fechas, roles, tecnologías, skills, certificados
  hugo26/content/projects/*       cliente y estado de cada proyecto
  hugo26/content/events/*         formación impartida
  RxResume/*.json                 cursos, trabajos fin de carrera, premios
  hugo26/static/uploads/*.jpg     foto
  CV/cv-extra.<lang>.json         texto editorial: logros, selección y orden

Uso:
  python3 CV/build_cv.py [--lang en] [--theme light|dark] [--no-pdf]
Salida: CV/out/CV_DiegoSoutoCatoira_<lang>[_<theme>].{html,pdf}
"""
import argparse
import base64
import html
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CVDIR = ROOT / "CV"
OUT = CVDIR / "out"

COUNTRIES = {"ES": "Spain"}

# Iconos (Feather, MIT) para la columna lateral
ICONS = {
    "mail": '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
    "github": '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>',
    "box": '<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/>',
}
PROFILE_ICON = {"linkedin": "linkedin", "github": "github", "dockerhub": "box"}


# ---------------------------------------------------------------- utilidades
def esc(s):
    return html.escape(str(s), quote=True)


def md(s):
    """Escapa y aplica **negrita**."""
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(s))


def latest(pattern):
    files = sorted(ROOT.glob(pattern))
    if not files:
        sys.exit(f"No encuentro fuentes para {pattern}")
    return files[-1]


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def year(s):
    return str(s)[:4]


def period(start, end, present):
    s = year(start)
    if not end:
        return f"{s} – {present}"
    e = year(end)
    return s if e == s else f"{s} – {e}"


def cap(s):
    return s[:1].upper() + s[1:] if s else s


def icon(name):
    return (
        '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
    )


def hugo_page(path):
    """Front matter YAML + hechos '* **Clave:** valor' del cuerpo."""
    text = Path(path).read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    fm = yaml.safe_load(m.group(1)) or {}
    facts = {k.strip().lower(): v.strip() for k, v in re.findall(r"^\* \*\*(.+?):\*\*[ \t]*(.*)$", m.group(2), re.M)}
    return fm, facts


# ---------------------------------------------------------------- carga
def load_sources(lang):
    jr = load_json(latest("JsonResume/jsonresume-*.json"))
    rx = load_json(latest("RxResume/*.json"))
    extra = load_json(CVDIR / f"cv-extra.{lang}.json")

    projects = {}
    for d in sorted((ROOT / "hugo26/content/projects").iterdir()):
        f = d / f"index.{lang}.md"
        if f.is_file():
            projects[d.name] = hugo_page(f)

    events = []
    for d in sorted((ROOT / "hugo26/content/events").iterdir()):
        f = d / f"index.{lang}.md"
        if f.is_file():
            events.append(hugo_page(f)[0])
    return jr, rx, extra, projects, events


# ---------------------------------------------------------------- modelo
def build_project(spec, jr_projects, hugo, ui):
    jp = None
    if "match" in spec:
        key = spec["match"].lower()
        hits = [p for p in jr_projects if key in p["name"].lower()]
        if len(hits) != 1:
            sys.exit(f"match '{spec['match']}' -> {len(hits)} proyectos en JsonResume")
        jp = hits[0]
    fm, facts = hugo.get(spec.get("id"), ({}, {}))

    if spec.get("period"):
        per = spec["period"]
    elif jp:
        per = period(jp["startDate"], jp.get("endDate"), ui["present"])
    else:
        per = year(fm.get("date", ""))
    if spec.get("role"):
        role = spec["role"]
    elif jp and jp.get("roles"):
        role = " / ".join(jp["roles"])
    else:
        role = cap(facts.get("my role in the project", ""))
    client = spec.get("client") or cap(facts.get("client", ""))
    return {
        "title": spec.get("title") or fm.get("title", ""),
        "period": per,
        "role": role,
        "client": client,
        "blurb": spec.get("blurb", ""),
        "bullets": spec.get("bullets", []),
        "text": spec.get("text", ""),
        "tech": spec.get("tech") or (jp or {}).get("keywords") or fm.get("tech_stack") or [],
    }


def build_experience(jr, extra, ui):
    ex = extra["experience"]
    groups, earlier = {}, []
    for w in jr["work"]:
        key = f"{w['position']}|{w['startDate']}"
        if w["name"] in ex["groups"]:
            ov = ex["roles"].get(key)
            if ov is None:
                sys.exit(f"Falta '{key}' en experience.roles de cv-extra")
            groups.setdefault(w["name"], []).append(
                {
                    "title": w["position"],
                    "start": w["startDate"],
                    "period": period(w["startDate"], w.get("endDate"), ui["present"]),
                    "scope": ov["scope"],
                    "bullets": ov["bullets"],
                }
            )
        else:
            text = ex["earlier"].get(key)
            if text is None:
                sys.exit(f"Falta '{key}' en experience.earlier de cv-extra")
            earlier.append(
                {
                    "company": w["name"],
                    "title": w["position"],
                    "start": w["startDate"],
                    "period": period(w["startDate"], w.get("endDate"), ui["present"]),
                    "location": w.get("location", ""),
                    "text": text,
                }
            )
    for name, roles in groups.items():
        roles.sort(key=lambda r: r["start"], reverse=True)
    earlier.sort(key=lambda r: r["start"], reverse=True)
    return groups, earlier


def photo_data_uri(jr):
    name = Path(jr["basics"].get("image", "")).name or "diego-souto-catoira.jpg"
    path = ROOT / "hugo26/static/uploads" / name
    im = Image.open(path).convert("RGB")
    w, h = im.size
    # recorte cuadrado centrado en la cara (fracciones de la foto original)
    box = (int(w * 0.075), 0, int(w * 0.875), int(h * 0.80))
    im = im.crop(box).resize((480, 480), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=84, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


# ---------------------------------------------------------------- HTML
def chips(items):
    if not items:
        return ""
    return '<div class="chips">' + "".join(f'<span class="chip">{esc(t)}</span>' for t in items) + "</div>"


def render_side(jr, rx, extra, ui, photo):
    b = jr["basics"]
    loc = b["location"]
    place = ", ".join(x for x in [loc.get("city"), loc.get("region"), COUNTRIES.get(loc.get("countryCode"), "")] if x)
    site = re.sub(r"^https?://", "", b["url"]).rstrip("/")

    contact = [
        ("mail", f'<a href="mailto:{esc(b["email"])}">{esc(b["email"])}</a>'),
        ("phone", f'<a href="tel:{esc(b["phone"].replace(" ", ""))}">{esc(b["phone"])}</a>'),
        ("pin", esc(place)),
        ("globe", f'<a href="{esc(b["url"])}">{esc(site)}</a>'),
    ]
    for p in b["profiles"]:
        net = p["network"]
        contact.append(
            (PROFILE_ICON.get(net.lower(), "globe"), f'<a href="{esc(p["url"])}">{esc(net)} · {esc(p["username"])}</a>')
        )
    contact_html = "".join(f"<li>{icon(i)}<span>{v}</span></li>" for i, v in contact)

    skills = {s["name"]: s for s in jr["skills"]}

    def group(spec):
        s = skills.get(spec["from"]) or sys.exit(f"Skill '{spec['from']}' no existe en JsonResume")
        label = spec.get("label", s["name"])
        return f'<div class="sk"><b>{esc(label)}</b><span>{esc(" · ".join(s["keywords"]))}</span></div>'

    tech_html = "".join(group(s) for s in extra["skills"]["technical"])
    methods = extra["skills"]["methods"]
    methods_html = group({**methods, "label": methods.get("label", ui["methods"])})
    soft_html = f'<div class="sk"><span>{esc(" · ".join(extra["skills"]["soft"]))}</span></div>'

    langs_html = "".join(
        f'<li><b>{esc(l["language"])}</b><span>{esc(l["fluency"])}</span></li>' for l in jr["languages"]
    )

    return f"""
<aside class="side">
  <div class="photo"><img src="{photo}" alt="{esc(b['name'])}"></div>
  <h2>{esc(ui['contact'])}</h2>
  <ul class="contact">{contact_html}</ul>
  <h2>{esc(ui['skills'])}</h2>
  {tech_html}
  <h2>{esc(ui['methods'])}</h2>
  {methods_html}
  {soft_html}
  <h2>{esc(ui['languages'])}</h2>
  <ul class="list inline">{langs_html}</ul>
</aside>"""


def render_facts(jr, rx, extra, ui):
    """Certificaciones | formación | intereses (bloque final a tres columnas)."""
    certs = sorted(jr["certificates"], key=lambda c: str(c["date"]), reverse=True)
    cert_meta = extra.get("certifications", {})

    def cert_li(c):
        meta = next((m for k, m in cert_meta.items() if k.lower() in c["name"].lower()), {})
        cid = ""
        if meta.get("id"):
            label = f'{esc(ui["cert_id"])} {esc(meta["id"])}'
            cid = f'<em class="cid"><a href="{esc(c["url"])}">{label}</a></em>' if c.get("url") else f'<em class="cid">{label}</em>'
        return f'<li><b>{esc(c["name"])}</b><span>{esc(c["issuer"])} · {year(c["date"])}</span>{cid}</li>'

    certs_html = "".join(cert_li(c) for c in certs)

    rx_edu = {e["area"]: e for e in rx["sections"]["education"]["items"]}
    edu_html = ""
    for e in jr["education"]:
        thesis = re.sub(r"<[^>]+>", "", rx_edu.get(e["area"], {}).get("description", ""))
        level = extra.get("education_levels", {}).get(e["area"], "")
        edu_html += (
            f'<li><b>{esc(e["studyType"])}, {esc(e["area"])}</b>'
            f'<span>{esc(e["institution"])} · {year(e["startDate"])} – {year(e["endDate"])}</span>'
            + (f'<em class="lvl">{esc(level)}</em>' if level else "")
            + (f"<em>{esc(thesis)}</em>" if thesis else "")
            + "</li>"
        )
    for a in rx["sections"]["awards"]["items"]:
        if not a.get("hidden"):
            edu_html += f'<li><b>{esc(a["title"])}</b><span>{esc(a["awarder"])}</span></li>'

    nkw = extra.get("interests_max_keywords", 3)
    interests_html = "".join(
        f'<li><b>{esc(i["name"])}</b><span>{esc(" · ".join(i["keywords"][:nkw]))}</span></li>' for i in jr["interests"]
    )

    return f"""
<div class="facts">
  <section><h3>{esc(ui['certifications'])}</h3><ul class="list">{certs_html}</ul></section>
  <section><h3>{esc(ui['education'])}</h3><ul class="list">{edu_html}</ul></section>
  <section><h3>{esc(ui['interests'])}</h3><ul class="list">{interests_html}</ul></section>
</div>"""


def render_project_featured(p):
    sub = " · ".join(x for x in [p["role"], p["client"]] if x)
    bullets = "".join(f"<li>{md(x)}</li>" for x in p["bullets"])
    return f"""
<article class="proj">
  <div class="row"><span class="t">{esc(p['title'])}<span class="sub"> — {esc(sub)}</span></span><span class="d">{esc(p['period'])}</span></div>
  <p class="blurb">{md(p['blurb'])}</p>
  {'<ul class="b">' + bullets + '</ul>' if bullets else ''}
  {chips(p['tech'])}
</article>"""


def render_project_other(p):
    sub = " · ".join(x for x in [p["role"], p["client"]] if x)
    return f"""
<li class="oth">
  <div class="row"><span class="t">{esc(p['title'])}</span><span class="d">{esc(p['period'])}</span></div>
  <div class="sub">{esc(sub)}</div>
  <p>{md(p['text'])}</p>
  {chips(p['tech'])}
</li>"""


def render_main(jr, rx, extra, projects, events, ui):
    b = jr["basics"]
    groups, earlier = build_experience(jr, extra, ui)

    kpis = "".join(f'<div class="kpi"><b>{esc(k["value"])}</b><span>{esc(k["label"])}</span></div>' for k in extra["kpis"])

    exp_html = ""
    for company, roles in groups.items():
        starts = [year(r["start"]) for r in roles]
        has_open = any(r["period"].endswith(ui["present"]) for r in roles)
        ends = [r["period"].split("–")[-1].strip() for r in roles]
        span = f"{min(starts)} – {ui['present'] if has_open else max(ends)}"
        roles_html = "".join(
            f"""
  <div class="role">
    <div class="row"><span class="t">{esc(r['title'])}</span><span class="d">{esc(r['period'])}</span></div>
    <div class="scope">{esc(r['scope'])}</div>
    <ul class="b">{''.join(f'<li>{md(x)}</li>' for x in r['bullets'])}</ul>
  </div>"""
            for r in roles
        )
        exp_html += f"""
<div class="company">
  <div class="row"><span class="co">{esc(company)}</span><span class="d">{esc(span)}</span></div>
  <div class="sub">{esc(extra['experience']['groups'][company]['meta'])}</div>
  {roles_html}
</div>"""

    earlier_html = "".join(
        f"""
<li>
  <div class="row"><span class="t">{esc(e['company'])}<span class="sub"> — {esc(e['title'])}, {esc(e['location'])}</span></span><span class="d">{esc(e['period'])}</span></div>
  <p>{md(e['text'])}</p>
</li>"""
        for e in earlier
    )

    pj = extra["projects"]
    featured = "".join(render_project_featured(build_project(s, jr["projects"], projects, ui)) for s in pj["featured"])
    other = "".join(render_project_other(build_project(s, jr["projects"], projects, ui)) for s in pj["other"])

    courses = next(c for c in rx["customSections"] if c["title"] == "Courses")["items"]
    picked = []
    for needle in extra["training"]["select"]:
        hit = next((c for c in courses if needle.lower() in c["company"].lower()), None)
        if hit is None:
            sys.exit(f"Curso '{needle}' no existe en RxResume")
        picked.append((year(hit["dates"]["start"]), hit["company"]))
    picked.sort(key=lambda x: x[0], reverse=True)
    training_html = "".join(f"<li><span>{esc(t)}</span><em>{y}</em></li>" for y, t in picked)

    topics, years = [], []
    for e in events:
        topics.append(re.sub(r"\.\s*(Session|Edition)\s*\d+\s*$", "", e["title"]))
        years.append(year(e["date"]))
    topics = list(dict.fromkeys(topics))
    delivered = (
        f'<p class="delivered"><strong>{esc(ui["training_delivered"])} '
        f'({len(events)} sessions, {min(years)}–{max(years)}):</strong> {esc(" · ".join(topics))}</p>'
        if events
        else ""
    )

    page1_main = f"""
<main class="main">
  <header class="hero">
    <h1>{esc(b['name'])}</h1>
    <div class="headline">{esc(extra['headline'])}</div>
    <div class="tagline">{esc(extra['tagline'])}</div>
  </header>
  <p class="summary">{md(extra['summary'])}</p>
  <div class="kpis">{kpis}</div>

  <h2>{esc(ui['experience'])}</h2>
  {exp_html}
  <h3>{esc(ui['earlier'])}</h3>
  <ul class="plain tight">{earlier_html}</ul>
</main>"""

    rest = f"""
<div class="rest">
  <h2>{esc(ui['projects'])}</h2>
  {featured}

  <h2>{esc(ui['other_projects'])}</h2>
  <ul class="plain two">{other}</ul>

  <h2>{esc(ui['training'])}</h2>
  <ul class="courses">{training_html}</ul>
  {delivered}

  {render_facts(jr, rx, extra, ui)}
</div>"""
    return page1_main, rest


def render_html(lang, theme):
    jr, rx, extra, projects, events = load_sources(lang)
    ui = extra["ui"]
    css = (CVDIR / "cv.css").read_text(encoding="utf-8")
    page1_main, rest = render_main(jr, rx, extra, projects, events, ui)
    side = render_side(jr, rx, extra, ui, photo_data_uri(jr))
    body = f'<div class="page1">{side}{page1_main}</div>{rest}'
    return f"""<!doctype html>
<html lang="{lang}" class="{theme}">
<head>
<meta charset="utf-8">
<title>{esc(jr['basics']['name'])} — CV</title>
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


# ---------------------------------------------------------------- PDF
def html_to_pdf(html_path, pdf_path):
    chrome = next((shutil.which(c) for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not chrome:
        sys.exit("No encuentro Chrome/Chromium")
    with tempfile.TemporaryDirectory() as profile:
        cmd = [
            chrome,
            "--headless",
            "--disable-gpu",
            f"--user-data-dir={profile}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not pdf_path.is_file():
        sys.exit(f"Chrome no generó el PDF:\n{r.stderr[-1500:]}")


def check_layout(pdf_path, lang_ui):
    """La portada debe caber en 1 página: la página 2 ha de empezar en 'Selected projects'."""
    r = subprocess.run(["pdftotext", "-f", "2", "-l", "2", "-layout", str(pdf_path), "-"], capture_output=True, text=True)
    first = next((ln.strip() for ln in r.stdout.splitlines() if ln.strip()), "")
    pages = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout)
    print(f"Páginas: {pages.group(1) if pages else '?'}")
    if first.upper() != lang_ui["projects"].upper():
        print(f"AVISO: la portada desborda (la página 2 empieza con: {first!r})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en")
    ap.add_argument("--theme", default="light", choices=["light", "dark"])
    ap.add_argument("--no-pdf", action="store_true")
    a = ap.parse_args()

    OUT.mkdir(exist_ok=True)
    stem = f"CV_DiegoSoutoCatoira_{a.lang}" + ("" if a.theme == "light" else f"_{a.theme}")
    html_path, pdf_path = OUT / f"{stem}.html", OUT / f"{stem}.pdf"
    html_path.write_text(render_html(a.lang, a.theme), encoding="utf-8")
    print("HTML:", html_path)
    if not a.no_pdf:
        html_to_pdf(html_path, pdf_path)
        print("PDF: ", pdf_path, f"({pdf_path.stat().st_size / 1024:.0f} KB)")
        check_layout(pdf_path, load_json(CVDIR / f"cv-extra.{a.lang}.json")["ui"])


if __name__ == "__main__":
    main()
