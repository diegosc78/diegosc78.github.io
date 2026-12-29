# CV web (HugoBlox kit) - flujo local con Docker. Ver Dockerfile.dev (Hugo 0.173.2 extended, Node 24, Go 1.23)
# y Dockerfile (imagen de producción con nginx). `make help` lista los objetivos.
#
# Nota: con Docker rootless el "root" del contenedor equivale a tu usuario del host, así que los ficheros
# que se generan en este directorio siguen siendo tuyos. No uses --user.

IMAGE ?= cv-hugo26-dev
NAME  ?= hugo26-dev
CACHE  = -e HUGO_CACHEDIR=/cache/hugo -e GOPATH=/cache/go -e GOCACHE=/cache/gocache -e npm_config_store_dir=/cache/pnpm-store -v hugo26-cache:/cache
RUN    = docker run --rm $(CACHE) -v "$(CURDIR)":/work $(IMAGE)

# Imagen de producción (nginx + public/)
DOCKER_IMAGE ?= ponte124/cvweb
DOCKER_TAG   ?= $(shell date +%y.%-m.%-d)
NGINX_IMAGE  ?= dhi.io/nginx:1.30-alpine3.24

.PHONY: help image serve stop logs build deps modules validate docker-build docker-test docker-push

help:            ## lista los objetivos
	@grep -hE '^[a-z-]+:.*##' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/' | expand -t 16

image:           ## construye la imagen de desarrollo (solo hace falta la primera vez o al cambiar versiones)
	docker build --load -t $(IMAGE) - < Dockerfile.dev

# OJO: el servidor escribe en /tmp/dev-public (dentro del contenedor), NO en public/. Este kit renderiza a disco
# (Tailwind se aplica en una fase diferida que relee los HTML), así que si compartiera public/ con `make build`
# -que la limpia antes de generar- el servidor devolvería 500: "renderDeferred: open .../index.html: no such file".
serve: stop      ## servidor de desarrollo con recarga en http://localhost:1313
	docker run -d --name $(NAME) -p 127.0.0.1:1313:1313 $(CACHE) -v "$(CURDIR)":/work $(IMAGE) \
	  hugo server --bind 0.0.0.0 --baseURL http://localhost:1313/ --disableFastRender -d /tmp/dev-public
	@echo "-> http://localhost:1313   (make logs | make stop)"

stop:            ## para el servidor de desarrollo
	-@docker rm -f $(NAME) >/dev/null 2>&1

logs:            ## sigue el log del servidor de desarrollo
	docker logs -f $(NAME)

deps:            ## instala/actualiza dependencias npm (respetando los rangos de package.json)
	$(RUN) sh -c 'pnpm install && pnpm update'

modules:         ## actualiza los módulos Hugo del kit (go.mod / go.sum)
	$(RUN) sh -c 'hugo mod get -u ./... && hugo mod tidy'

build:           ## genera el sitio estático en public/ (incluye índice de búsqueda Pagefind)
	$(RUN) sh -c 'hugo --gc --minify --cleanDestinationDir && pnpm run pagefind'

validate:        ## comprueba que cada contenido ES tiene su pareja EN bien formada (requiere python3 + pyyaml en el host)
	python3 scripts/validate-i18n.py content

docker-build:    ## imagen de producción LOCAL (amd64) con el contenido de public/ (haz antes `make build`)
	@test -f public/index.html || { echo "Falta public/: ejecuta antes 'make build'"; exit 1; }
	docker build --pull --load -t $(DOCKER_IMAGE):$(DOCKER_TAG) --build-arg NGINX_IMAGE=$(NGINX_IMAGE) --build-arg VERSION=$(DOCKER_TAG) .

docker-test:     ## prueba rápida de la imagen local en http://127.0.0.1:18080 (200 en páginas clave, 404 en lo inexistente)
	@docker rm -f cvweb-test >/dev/null 2>&1 || true
	@docker run -d --rm --name cvweb-test -p 127.0.0.1:18080:8080 $(DOCKER_IMAGE):$(DOCKER_TAG) >/dev/null
	@sleep 2; fail=0; \
	for u in / /es/ /experience/ /es/experiencia/ /blog/k8shomelab/ /es/blog/k8shomelab/ /privacy/ /es/terms/ \
	         /uploads/CV_DiegoSoutoCatoira.pdf /es/uploads/CV_DiegoSoutoCatoira.pdf /uploads/diego-souto-catoira.jpg /llms.txt /sitemap.xml /pagefind/pagefind-entry.json; do \
	  c=$$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:18080$$u); printf '  %-42s %s\n' $$u $$c; [ "$$c" = 200 ] || fail=1; done; \
	c=$$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:18080/no-existe/); printf '  %-42s %s (esperado 404)\n' /no-existe/ $$c; [ "$$c" = 404 ] || fail=1; \
	docker rm -f cvweb-test >/dev/null; \
	if [ $$fail = 0 ]; then echo "OK"; else echo "FALLO"; fi; exit $$fail

docker-push:     ## sube la imagen multi-arquitectura (amd64+arm64) a Docker Hub (requiere docker login)
	docker buildx build --pull --platform linux/amd64,linux/arm64 -t $(DOCKER_IMAGE):$(DOCKER_TAG) --build-arg NGINX_IMAGE=$(NGINX_IMAGE) --build-arg VERSION=$(DOCKER_TAG) --push .
