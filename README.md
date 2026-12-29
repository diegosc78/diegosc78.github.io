# MI CURRÍCULUM WEB

## OBJETIVOS

Tener mi CV personal en web publicado en:

- Github pages [diegosc78.github.io](https://diegosc78.github.io)
- Mi homelab k8s [diegosouto.duckdns.org](https://diegosouto.duckdns.org/)
- Otros portales de CVs basados en formato JSON (pe. rxresu.me, jsonresume.org)

## ÍNDICE

- [Fuentes del CV (JSON): jsonresume.org y rxresu.me](#jsonresumeorg)
- [La web (Hugo)](#la-web-hugo)
  - [Resumen](#resumen) · [Estructura del repositorio](#estructura-del-repositorio) · [Contenido](#contenido-cómo-está-organizado-y-cómo-añadir-cosas)
  - [Cambios respecto a la plantilla descargada](#cambios-respecto-a-la-plantilla-descargada)
  - [Desarrollo local](#desarrollo-local) · [Construir](#construir-la-versión-estática) · [Desplegar](#desplegar)
  - [Actualizaciones (procedimiento)](#actualizaciones-procedimiento) · [Trampas conocidas](#trampas-conocidas) · [TO DO](#to-do)

## JSONRESUME.ORG

- Fuente [JSON](./JsonResume/jsonresume-20261229.json)
- Visible en <https://jsonresume.org/@diegosc78>
- Editor en <https://jsonresume.org/dashboard/editor> (autenticarse con github). Tema "Sidebar"
- Al darle a publicar se publica en [GIST](https://gist.github.com/diegosc78/)

## RXRESU.ME

- Fuente [JSON](./RxResume/Diego-Souto-Catoira-Resume-20261229.json)
- Visible en <https://rx.cv/diego.souto/cv>
- Editor visual web en <https://rxresu.me/dashboard/resumes> (autenticarse con github)
- Instrucciones de publicación en <https://docs.rxresu.me/product-guides/making-your-resume-publicly-available>
- Generar PDF: En el editor visual web, opción generar PDF. A veces no incluye bien la foto. Probar pequeños cambios en CV y reintentar.
- El PDF que usa la web **ya no sale de aquí**: se genera desde HTML con [`CV/`](./CV) (ver [PDFs, foto y favicon](#pdfs-foto-y-favicon)).
  Este PDF de RxResume ocupaba 9 páginas.

> **OJO con la foto:** en ambos JSON la foto es la URL de la web publicada
> `https://diegosc78.github.io/uploads/diego-souto-catoira.jpg` (fichero `hugo26/static/uploads/diego-souto-catoira.jpg`, 800×800, 136 KB).
> Es una URL estable (sin hash ni redirecciones), pero **solo existe tras publicar la web**. No mover ni renombrar ese fichero sin actualizar la URL
> en los JSON **y** en los CV ya publicados en rxresu.me y jsonresume.org (cada portal guarda su propia copia).

## LA WEB (HUGO)

### Resumen

- **Qué es:** web estática bilingüe (inglés por defecto en `/`, español en `/es/`) con el CV, proyectos, cursos recibidos,
  formación impartida y artículos. Código en [hugo26/](./hugo26).
- **Producto base:** plantilla **academic-cv** de **HugoBlox** (<https://github.com/HugoBlox/hugo-theme-academic-cv>, licencia MIT),
  que se apoya en módulos Go del kit (<https://github.com/HugoBlox/kit>) fijados por commit en `hugo26/go.mod`.
  Descargada en agosto de 2026 con `npx hugoblox create site --template academic-cv`; la comparé el 29-dic-2026 con la plantilla
  upstream y no había cambios posteriores salvo la carpeta `.github` (que no se usa).
- **Toolchain (todo dentro de Docker, no hay que instalar nada en el host salvo Docker):** Hugo extended 0.173.2, Node 24, Go 1.23,
  pnpm 10.14, Tailwind 4, Pagefind 1.5 (buscador). Las versiones están fijadas en [`hugo26/Dockerfile.dev`](./hugo26/Dockerfile.dev)
  y en `hugo26/package.json` / `pnpm-lock.yaml`.
- **Docker en mi equipo es rootless:** el "root" del contenedor equivale a mi usuario, así que los ficheros generados son míos. No usar `--user`.
- Tema visual **Coffee** (claro "Latte" / oscuro "Americano") fijo, sin selector de temas; tipografía Montserrat + Roboto.
- La versión anterior de la web (Wowchemy) solo se conserva en el historial de git (último commit que la contiene: `28eb4fc`).

### Estructura del repositorio

```text
README.md                 ESTE documento
assets/                   material gráfico original (logos de organizaciones, insignias, icono CV). No lo usa Hugo directamente
JsonResume/               fuente JSON del CV para jsonresume.org
RxResume/                 fuente JSON del CV para rxresu.me + copia del PDF generado ahí (ya no es el de la web)
CV/                      generador del PDF del CV (HTML+CSS → Chrome headless). Ver CV/README.md
hugo26/                   PROYECTO HUGO (todo lo siguiente es relativo a esta carpeta)
├── Makefile              flujo de trabajo: `make help`
├── Dockerfile.dev        entorno de desarrollo/build (Hugo + Node + Go fijados)
├── Dockerfile            imagen de producción: nginx (hardened) + public/
├── .dockerignore         solo deja entrar public/ en el contexto de la imagen
├── hugoblox.yaml         versión de Hugo y destino de despliegue que declara la plantilla
├── netlify.toml          de la plantilla; sin uso (se publica en GitHub Pages / homelab)
├── go.mod, go.sum        módulos Hugo del kit HugoBlox (fijados por commit)
├── package.json, pnpm-lock.yaml   Tailwind, Pagefind, Preact
├── config/_default/
│   ├── hugo.yaml         baseURL, idioma por defecto, salidas (llms.txt), política de seguridad de Hugo
│   ├── languages.yaml    idiomas: en (por defecto) y es
│   ├── params.yaml       identidad, tema, tipografía, cabecera, pie, SEO (valores en inglés)
│   ├── params.es.yaml    solo lo que cambia en español (se fusiona con params.yaml)
│   ├── menus.en.yaml / menus.es.yaml     menú de navegación por idioma
│   └── module.yaml       módulos Hugo importados
├── content/              TODO el contenido (ver siguiente apartado)
├── data/
│   ├── authors/me.yaml          datos del autor neutros respecto al idioma (nombre, estado)
│   ├── en/authors/me.yaml       textos EN: rol, bio, enlaces, intereses, formación, experiencia, skills, idiomas, certificaciones
│   ├── es/authors/me.yaml       ídem en español
│   └── fonts/montserrat-roboto.yaml   paquete de tipografía propio
├── i18n/en.yaml, es.yaml        textos de interfaz propios (sobrescriben los del kit)
├── layouts/_partials/
│   ├── hbx/blocks/              BLOQUES PROPIOS: resume-intro, resume-education, resume-interests, responsibility-cards
│   └── hooks/head-end/person-jsonld.html   datos estructurados schema.org/Person
├── assets/media/             icon.png (favicon), authors/me.jpg (foto)
├── static/uploads/           PDF del CV (generado con CV/) y foto para los portales de CV (se sirven en /uploads/)
├── static/es/uploads/        el mismo PDF (el CV es solo en inglés; se sirve en /es/uploads/)
├── assets/css/hbx/blocks/site-overrides/style.css   ajustes de estilo propios (el kit los incorpora a Tailwind solo)
├── scripts/                  validate-i18n.py + i18n-glossary.json (validación EN/ES y glosario de etiquetas), blog-card.py (imagen de artículo)
├── public/                   SALIDA de `make build` (no se versiona)
└── resources/, node_modules/, hugo_stats.json    cachés generadas (no se versionan)
```

### Contenido: cómo está organizado y cómo añadir cosas

**Cada contenido es una carpeta (page bundle) con una versión por idioma y las imágenes compartidas:**

```text
content/projects/2024_myassistant/
├── index.en.md        inglés
├── index.es.md        español
└── featured.png       imagen compartida por los dos idiomas
```

| Qué | Dónde | Notas |
| :-- | :-- | :-- |
| Proyectos (portfolio) | `content/projects/<año>_<nombre>/` | `tags` alimentan los filtros de la home; `tech_stack`, `status`, `links` salen en la tarjeta |
| Cursos recibidos | `content/publications/<aaaamm>_<entidad>_<curso>/` | tipo `course` (etiqueta en `i18n/`); la institución va en `publication.name` |
| Formación impartida | `content/events/...` | `event_start` / `event_end` |
| Artículos | `content/blog/<nombre>/` | admite diagramas Mermaid (bloque ```` ```mermaid ````); enlace al repo con `links: [{type: code, url: ..., label: ...}]`; imagen `featured.jpg` de 1200×630 (los artículos de proyectos github usan una tarjeta generada con `python3 scripts/blog-card.py <slug> "<etiqueta>" "<chip1,chip2,chip3>"`, que necesita Chrome y Pillow en el host) |
| Páginas legales | `content/privacy.{en,es}.md`, `content/terms.{en,es}.md` | enlazadas desde el pie (`params*.yaml` → `footer.text`) |
| Home | `content/_index.{en,es}.md` | lista de **bloques** (`sections`) en orden: intro, cifras, texto, proyectos, skills, formación, intereses, cursos, formación impartida, artículos, contacto |
| Experiencia | `content/experience.{en,es}.md` | en español la URL es `/es/experiencia/` (`slug`) |
| Perfil, experiencia, estudios, skills, idiomas, certificaciones | `data/authors/me.yaml` + `data/{en,es}/authors/me.yaml` | el kit fusiona el YAML del idioma sobre el neutro |

**Para añadir un proyecto, curso, evento o artículo:**

1. Copia una carpeta existente del mismo tipo como plantilla y cambia el nombre.
2. Edita `index.es.md` y `index.en.md` (misma estructura línea a línea; el cuerpo en markdown) y sustituye la imagen `featured.*`.
3. **Etiquetas:** usa exactamente las de [`hugo26/scripts/i18n-glossary.json`](./hugo26/scripts/i18n-glossary.json) (ES→EN). Los botones de filtro de la
   home comparan el texto de la etiqueta, así que `Contenedores` en español debe ser `Containers` en inglés. Si necesitas una etiqueta nueva, añádela al glosario.
4. `cd hugo26 && make validate` comprueba que cada `*.es.md` tiene su `*.en.md` y que claves, etiquetas, estados y estructura coinciden
   (requiere `python3` y `pyyaml` en el host).
5. `make serve` y revisar ambos idiomas.

#### PDFs, foto y favicon

- PDF del CV (solo en inglés): se genera con `python3 CV/build_cv.py` (ver [`CV/README.md`](./CV/README.md): fuentes, maquetación y cómo editar el contenido)
  y se copia **el mismo fichero** a `hugo26/static/uploads/CV_DiegoSoutoCatoira.pdf` y a `hugo26/static/es/uploads/CV_DiegoSoutoCatoira.pdf`.
  **Mismo nombre en las dos carpetas a propósito:** el botón "Download CV" (cabecera y presentación)
  usa la ruta relativa `uploads/CV_DiegoSoutoCatoira.pdf` y el kit antepone `/es/` en la versión española.
  (Hasta el 29-dic-2026 era el PDF exportado de rxresu.me y uno de 10 MB; el actual son 3 páginas y ~260 KB.)
- Foto: dos ficheros con propósitos distintos. `hugo26/assets/media/authors/me.jpg` (original, 1919×2221) es la que usa **la propia web** (el kit busca
  `assets/media/authors/<slug>.*` y genera versiones optimizadas con hash). `hugo26/static/uploads/diego-souto-catoira.jpg` es una copia ligera cuadrada con
  **nombre fijo** para los portales de CV (ver el aviso de la foto en las fuentes JSON). Si cambia la foto, actualizar las dos.
- Favicon: `hugo26/assets/media/icon.png` (símbolo CV; el original está en `assets/icon_cv.png`).

### Cambios respecto a la plantilla descargada

| Área | Qué se cambió | Dónde |
| :-- | :-- | :-- |
| Versiones | Hugo 0.162.0 → **0.173.2**; Node 22 → 24 (Hugo ≥ 0.161 ejecuta Tailwind con permisos de Node); dependencias npm al día dentro de sus rangos; Pagefind fijado a `~1.5` (ver [trampas](#trampas-conocidas)) | `hugoblox.yaml`, `netlify.toml`, `package.json`, `pnpm-lock.yaml` |
| Entorno | Toolchain en Docker (`Dockerfile.dev` + `Makefile`) en lugar de la imagen `hugo-blox-dev` de la plantilla (no accesible); `.devcontainer` reconstruido sobre el mismo Dockerfile (**sin probar**) | `Dockerfile.dev`, `Makefile`, `.devcontainer/` |
| Idiomas | De monolingüe inglés a **EN (por defecto) + ES**; contenido por sufijo de fichero; menús y parámetros por idioma; textos de interfaz propios | `config/_default/languages.yaml`, `params.es.yaml`, `menus.*.yaml`, `i18n/`, `content/` |
| Identidad y SEO | Nombre, descripción, tagline, copyright, nota para crawlers de IA; **`llms.txt`** activado (`LLM` en `outputs.home`); enlaces legales en el pie; datos estructurados **schema.org/Person** | `params*.yaml`, `hugo.yaml`, `layouts/_partials/hooks/head-end/person-jsonld.html` |
| Aspecto | Tema **Coffee** por defecto y **selector de temas desactivado**; paquete de tipografía propio Montserrat + Roboto; botón fijo "Download CV" en la cabecera; favicon y foto propios | `params.yaml`, `data/fonts/montserrat-roboto.yaml`, `assets/media/` |
| Seguridad de Hugo | `security.exec.allow` permite Tailwind (si no, el build falla: `"tailwindcss" is not whitelisted`); claves de imagen por formato (las planas están obsoletas desde Hugo 0.163) | `config/_default/hugo.yaml` |
| Bloques propios | `resume-intro` (copia de `resume-biography-3` **sin** Education/Interests), `resume-education`, `resume-interests` (esas secciones, ahora independientes y reordenables), `responsibility-cards` (sustituye a `focus-areas`, que solo enseña 3 temas) | `layouts/_partials/hbx/blocks/` |
| Datos | Perfil, experiencia, estudios, skills, idiomas y certificaciones en `data/` (neutro + por idioma) | `data/authors`, `data/en`, `data/es` |
| Contenido | **Eliminado todo el contenido demo** (blog, cursos, eventos, proyectos, publicaciones, diapositivas, `resume.pdf`, avatar de ejemplo) y sustituido por el propio | `content/`, `static/`, `assets/media/` |
| Despliegue | Añadidos `Dockerfile` + `.dockerignore` (imagen nginx) y los objetivos `docker-*` del Makefile | `Dockerfile`, `.dockerignore`, `Makefile` |
| Estilos | CSS propio mínimo: código en línea sin las comillas invertidas decorativas de Tailwind Typography | `assets/css/hbx/blocks/site-overrides/style.css` |
| Herramientas | `scripts/validate-i18n.py` y glosario de etiquetas; `scripts/blog-card.py` (imagen destacada de artículos) | `scripts/` |
| Limpieza | Eliminado el hook `github-button.html` (cargaba un script externo para el botón de estrellas de la demo); `README.md` de la plantilla (publicitario) sustituido por uno breve | `layouts/`, `README.md` |

### Desarrollo local

Requisitos: Docker (y `docker login dhi.io` solo para la imagen de producción). Desde `hugo26/`:

```bash
make image    # 1ª vez, o al cambiar versiones: construye el entorno de desarrollo (Dockerfile.dev)
make serve    # servidor con recarga en http://localhost:1313  (inglés en /, español en /es/)
make logs     # ver el log del servidor      ·   make stop  # pararlo
make help     # todos los objetivos
```

- La primera vez descarga los módulos del kit (volumen Docker `hugo26-cache`, que cachea módulos Go, Hugo y pnpm).
- `make serve` escribe en `/tmp/dev-public` **dentro del contenedor**, no en `public/`: así `make build` puede ejecutarse con el servidor arrancado.
- VS Code: la carpeta `hugo26/.devcontainer` usa el mismo Dockerfile (sin probar). La vía verificada es el Makefile desde el host.

### Construir la versión estática

```bash
cd hugo26
make build     # hugo --gc --minify (limpia public/) + índice de búsqueda Pagefind
```

Resultado en `hugo26/public/` (no se versiona): ~70 MB, 216 páginas en inglés y 214 en español.

### Desplegar

#### 1. GitHub Pages ([diegosc78.github.io](https://diegosc78.github.io))

Pages está configurado en modo "legacy": sirve la **raíz de la rama `gh-pages`**, que contiene directamente el contenido de `public/`
(no hay workflow propio; GitHub ejecuta su "pages build and deployment" al recibir el push). La rama no comparte historia con `master`.

```bash
cd hugo26 && make build && cd ..
git fetch origin
git worktree add -B gh-pages /tmp/cv-pages origin/gh-pages            # copia de trabajo de la rama de publicación
rsync -a --delete --exclude '.git' hugo26/public/ /tmp/cv-pages/      # (si algún día hay CNAME, añadir --exclude CNAME)
git -C /tmp/cv-pages add -A
git -C /tmp/cv-pages commit -m "tag $(date +%y.%-m.%-d)"
git -C /tmp/cv-pages push origin gh-pages
git worktree remove --force /tmp/cv-pages
# comprobar el despliegue (tarda 1-2 min):
gh api repos/diegosc78/diegosc78.github.io/pages/builds/latest --jq '.status + " " + .commit[0:7]'
```

Vuelta atrás: hacer push de `gh-pages` al commit anterior (`git log gh-pages`). El `baseURL` es `https://diegosc78.github.io/`.

#### 2. Homelab (imagen Docker + Helm)

La web del homelab es **la misma salida estática** servida por una imagen propia `docker.io/ponte124/cvweb`, desplegada con el chart
`helm-cvweb` (namespace y release `cvweb`; vive en el repo privado del homelab, `k8slab/helm-cvweb`). Es HTML estático **dentro de la imagen**:
no hay sidecar ni sincronización con git, así que cada cambio de la web requiere una imagen nueva con tag nuevo (el chart usa `IfNotPresent`).

```bash
cd hugo26
make build            # 1. HTML estático actualizado
make docker-build     # 2. imagen local ponte124/cvweb:<AA.M.D> (tag = fecha de hoy; DOCKER_TAG=... para otro)
make docker-test      # 3. la arranca en 127.0.0.1:18080 y comprueba 200 en páginas clave y 404 en lo inexistente
docker login          # 4. (credenciales de ponte124 en Docker Hub)
make docker-push      #    sube amd64+arm64
```

5. En el repo privado del homelab (`k8slab/helm-cvweb`): subir `image.tag` en `values-cvweb-celerons.yaml` **y** `appVersion` en `Chart.yaml`
   (si el chart no cambia no hace falta subir `version`), y desplegar:

   ```bash
   helm upgrade -f values-cvweb-celerons.yaml --dry-run=server -n cvweb cvweb .     # ensayo
   helm upgrade -f values-cvweb-celerons.yaml -n cvweb cvweb . --rollback-on-failure --wait
   helm rollback -n cvweb cvweb <revisión>                                           # si algo va mal (helm history -n cvweb cvweb)
   ```

**Imagen base (elegida el 29-dic-2026): `dhi.io/nginx:1.30-alpine3.24`** (nginx 1.30.9, rama *stable*). Es una Docker Hardened Image: sin root
(uid 65532), escucha en el **8080** (lo que espera el chart), ~17 MB, sin shell ni busybox, amd64 y arm64. Frente a la `nginx:1.30.9-alpine3.24`
oficial: construida más tarde (18-dic vs 9-dic), OpenSSL 3.5.10 vs 3.5.9, y sin `busybox`, donde Trivy encontraba 9 vulnerabilidades altas con parche
disponible en la oficial (13 en la imagen que había desplegada antes). *Ojo:* Trivy no puede escanear las DHI (no llevan base de datos de paquetes,
`OS=none`), así que un "0 vulnerabilidades" no es una comprobación válida; la garantía es la política de parcheo continuo de DHI. `nginx-unprivileged`
estaba desactualizada. Para la rama *mainline* (1.31): `make docker-build NGINX_IMAGE=dhi.io/nginx:1.31-alpine3.24`.

### Actualizaciones (procedimiento)

Hacer siempre en este orden y, tras cada paso, `make build` + `make validate` + `make serve` y mirar ambos idiomas.

1. **Hugo.** Cambiar la versión en tres sitios: `ARG HUGO_VERSION` en `Dockerfile.dev`, `build.hugo_version` en `hugoblox.yaml` y `HUGO_VERSION` en `netlify.toml`.
   `make image && make build`. Leer los avisos `deprecated` (Hugo retira cosas cada pocos meses) y las notas de versión de Hugo.
   El kit declara una versión mínima de Hugo en su módulo (`hugoVersion.min`): si la subes por debajo, falla.
2. **Módulos del kit (HugoBlox).** `make modules` (hace `hugo mod get -u` y `hugo mod tidy`; cambia `go.mod` y `go.sum`). Revisar `git diff go.mod`
   y las novedades en <https://github.com/HugoBlox/kit/releases>. Los módulos van fijados por commit: **no se actualizan solos**.
3. **Dependencias npm.** `make deps` (respeta los rangos de `package.json`). **No relajar `pagefind` de `~1.5`** sin comprobar antes que `pagefind --version` funciona
   en mi CPU (ver trampas).
4. **Node y Go.** Están en `Dockerfile.dev` (`node:24-bookworm`, `golang:1.23-bookworm`). Hugo necesita un Node reciente (opciones `--permission` / `--allow-addons`):
   subir a la siguiente LTS cuando salga y `make image`.
5. **Comparar con la plantilla upstream** (para enterarse de claves nuevas en la configuración):

   ```bash
   git clone --depth 1 https://github.com/HugoBlox/hugo-theme-academic-cv /tmp/tpl
   diff -r /tmp/tpl/config/_default hugo26/config/_default      # claves nuevas en params.yaml, hugo.yaml...
   diff /tmp/tpl/hugoblox.yaml hugo26/hugoblox.yaml; diff /tmp/tpl/package.json hugo26/package.json; diff /tmp/tpl/go.mod hugo26/go.mod
   ```

   Qué mirar: parámetros nuevos o renombrados en `params.yaml` (esquema "hugoblox 2.0"), cambios en la política de seguridad de Hugo (`security`) y cambios de API de los bloques.
6. **Bloques propios.** `resume-intro` es una **copia** de `resume-biography-3` del kit sin dos secciones: si el kit lo mejora hay que replicarlo a mano. Compararlo tras actualizar módulos:

   ```bash
   cd hugo26
   docker run --rm -v hugo26-cache:/cache cv-hugo26-dev sh -c 'cat /cache/hugo/modules/filecache/modules/pkg/mod/github.com/!hugo!blox/kit/modules/blox@*/blox/resume-biography-3/block.html' \
     | diff - layouts/_partials/hbx/blocks/resume-intro/block.html
   ```

   (`resume-education` e `resume-interests` salen de ese mismo bloque; `responsibility-cards` es nuevo, no deriva de ninguno.)
7. **Imagen nginx.** Los parches de la misma rama se recogen con solo reconstruir (`make docker-build` usa `--pull`). Para cambiar de rama editar `NGINX_IMAGE`
   (Makefile y `Dockerfile`). Comprobar que el tag existe: `docker buildx imagetools inspect dhi.io/nginx:<tag>`. Ramas: *stable* = minor par (1.30), *mainline* = impar (1.31).
   Después `make docker-test` y, para ver novedades de seguridad de la oficial como referencia, `docker run --rm aquasec/trivy image nginx:<tag>`.
8. **Al terminar:** actualizar esta documentación si cambió algo (versiones, rutas) y desplegar según el apartado anterior.

### Trampas conocidas

- **GitHub Pages ignora los ficheros que empiezan por `_`** (Jekyll, que corre por defecto): la hoja de estilos de este kit se llama `css/_entry.<hash>.css`, así que sin un
  `.nojekyll` en la raíz de `gh-pages` la web se publica **sin estilos** (la home carga, pero con 404 en el CSS). Por eso existe `hugo26/static/.nojekyll`, que Hugo copia a `public/`.
  Al desplegar, no basta con ver 200 en la home: comprobar también el CSS (`curl -sI https://diegosc78.github.io$(curl -s https://diegosc78.github.io/ | grep -oE '/css/_entry[^"]+\.css' | head -1)`) o abrir la web.
- **Pagefind 1.6.0 se cuelga** con "instrucción ilegal" (SIGILL) en mi CPU (sin AVX2/BMI2); la 1.4 y la 1.5 funcionan. Por eso `~1.5` en `package.json`.
- **Tipografías de Google no cargaban:** para fuentes no variables con varios pesos, el kit pide `wght@700,600` (comas, orden descendente) y Google Fonts responde 400.
  Solución: `variable: true` en el paquete de fuentes (`data/fonts/montserrat-roboto.yaml`). Los paquetes del kit `geometric` y parte de `developer`/`editorial` tienen el mismo problema.
- **Tailwind bloqueado por Hugo:** sin `security.exec.allow` con `^tailwindcss$` el build falla; además exige Node ≥ 22.
- **`make serve` y `make build` no deben compartir `public/`** (si lo hacen, el servidor devuelve 500: `renderDeferred: open .../index.html: no such file`). Ya está resuelto en el Makefile;
  vuelve a pasar si arranco `hugo server` a mano apuntando a `public/` y luego ejecuto `make build`.
- **Los PDF van por ruta relativa al idioma** (ver [PDFs](#pdfs-foto-y-favicon)): no cambiar `uploads/...` por una URL absoluta o el español serviría el PDF inglés.
- **Bloque de contacto:** "Click to copy", "Send a message" y "Call me" están escritos a fuego en inglés en el bloque `contact-info` del kit (también en la versión española).
  Arreglarlo exige sobrescribir ese bloque en `layouts/_partials/hbx/blocks/`.
- **CSS propio:** el kit solo incorpora a Tailwind los ficheros `assets/css/hbx/blocks/<carpeta>/style.css` (el nombre debe ser `style.css` y estar en una subcarpeta; un `.css` suelto se ignora **sin avisar**).
  Dos fallos que me costaron tiempo: (1) escribir `**/` dentro de un comentario CSS (contiene `*/` y lo cierra antes de tiempo: el resto del fichero queda inservible); (2) las reglas del kit y de Tailwind Typography
  están en capas (`components` y `utilities`) y en CSS gana la capa posterior sin importar la especificidad, así que para sobrescribirlas hace falta una regla **sin capa** (como la de `site-overrides/style.css`).
  Comprobar siempre en el navegador el estilo calculado, no solo que la regla aparezca en la hoja.
- **`llms.txt` del kit** solo emite directivas para crawlers (contacto, nota, permisos), no un resumen del sitio.
- Las fuentes se piden a Google Fonts desde el navegador del visitante (igual que antes). Con la fuente `system` del kit no habría peticiones externas.

### TO DO

- TRANSMITIENDO CONOCIMIENTO:
  - Añadir sobre sesiones divulgativas sobre ia generativa
- WEB:
  - Web nueva publicada el 29-dic-2026 en GitHub Pages y en Docker Hub (`ponte124/cvweb:26.12.29`). Cambian las URLs respecto a la web anterior
    (`/project/...` → `/projects/...`, `/post/...` → `/blog/...`, `/talk/...` → `/events/...`, y el español pasa a `/es/`); no hay redirecciones.
  - **Desplegar en el homelab** la imagen `26.12.29` (paso 5 de [Homelab](#2-homelab-imagen-docker--helm): `image.tag` y `appVersion` en `k8slab/helm-cvweb`, `helm upgrade`).
  - **Tras publicar**, actualizar la URL de la foto en los CV de rxresu.me y jsonresume.org (`https://diegosc78.github.io/uploads/diego-souto-catoira.jpg`) y comprobar que se ve.
  - Cabecera de la home: queda espacio vacío bajo la presentación al haber movido Education/Interests; ajustable.

