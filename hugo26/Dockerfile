# Imagen de producción del CV: HTML estático (carpeta public/, generada con `make build`) servido por nginx.
#
# Base: Docker Hardened Image (dhi.io) de nginx, rama ESTABLE 1.30 sobre Alpine.
#   - sin root (uid 65532) y escucha en 8080 (es lo que espera el chart de Helm del homelab),
#   - ~17 MB, sin shell ni busybox, reconstruida de forma continua con los últimos parches,
#   - publicada para amd64 y arm64.
# Requiere `docker login dhi.io` (credenciales de Docker Hub).
#
# Para usar la rama mainline:  make docker-build NGINX_IMAGE=dhi.io/nginx:1.31-alpine3.24
# Para recoger parches de la misma rama: reconstruir (el Makefile usa --pull).
ARG NGINX_IMAGE=dhi.io/nginx:1.30-alpine3.24
FROM ${NGINX_IMAGE}

ARG VERSION=dev
LABEL org.opencontainers.image.title="cvweb" \
      org.opencontainers.image.description="CV de Diego Souto Catoira (HTML estático bilingüe, nginx)" \
      org.opencontainers.image.source="https://github.com/diegosc78/diegosc78.github.io" \
      org.opencontainers.image.version="${VERSION}"

COPY public/. /usr/share/nginx/html/
