# Generador del CV (PDF)

HTML + CSS renderizado a PDF con Chrome headless. Sin dependencias de Node; solo Python 3 con `PyYAML` y `Pillow`, y `google-chrome` (o `chromium`).

```bash
python3 CV/build_cv.py                 # CV/out/CV_DiegoSoutoCatoira_en.pdf (tema claro)
python3 CV/build_cv.py --theme dark    # variante con lateral oscuro (CV/out/..._en_dark.pdf)
python3 CV/build_cv.py --no-pdf        # solo el HTML, para depurar en el navegador
```

## De dónde sale cada dato

| Fuente | Aporta |
|---|---|
| `JsonResume/jsonresume-*.json` (el más reciente) | contacto, fechas, roles, tecnologías, skills, certificados, idiomas, intereses |
| `hugo26/content/projects/*` | cliente de cada proyecto |
| `hugo26/content/events/*` | formación impartida |
| `hugo26/static/uploads/*.jpg` | foto (se recorta y comprime) |
| `RxResume/*.json` | cursos, proyectos fin de carrera, premio |
| `CV/cv-extra.<lang>.json` | **texto editorial**: resumen, KPIs, logros con cifras, tecnologías destacadas, selección y orden de proyectos; además nivel EQF/MECES de los estudios e IDs de las certificaciones (que no están en ninguna otra fuente) |

Para cambiar qué proyectos salen, su orden o sus logros, se edita `cv-extra.en.json`. Los datos "de hecho" (fechas, roles, skills) se corrigen en su fuente.

## Maquetación

- Página 1: portada a dos columnas, a sangre. Debe caber entera: si desborda, el script avisa (`AVISO: la portada desborda`).
- Páginas 2+: ancho completo.
- Fuente: IBM Plex Sans (instalada en el sistema; Chrome la incrusta en el PDF).
