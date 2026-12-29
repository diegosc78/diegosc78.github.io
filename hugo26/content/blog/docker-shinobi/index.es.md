---
title: Una imagen Docker más ligera y multi-arquitectura de Shinobi Video
summary: Una imagen Docker más ajustada y moderna del software de videovigilancia Shinobi para ARM64 y x86, construida para un clúster Kubernetes que mezcla arquitecturas.
date: '2021-04-02'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Videovigilancia
- Contenedores
- Multi-arquitectura
- Open source
categories:
- Contenedores
links:
- type: code
  url: https://github.com/diegosc78/docker-shinobi
  label: Código fuente en GitHub
---

Shinobi es un sistema de videovigilancia de código abierto. Quería ejecutarlo en mi clúster Kubernetes doméstico, que mezcla placas Raspberry Pi, rock64 e Intel, y no encontré una imagen que encajara: así que construí la mía, publicada como `ponte124/shinobi` en Docker Hub.

## Qué la diferencia

- **Multi-arquitectura.** Apunta a ARM64 y x86 y se construye con `buildx` desde un Makefile sencillo.
- **Amigable con Docker.** Menos capas, comandos agrupados y una organización que aprovecha al máximo la caché de build.
- **Bases más nuevas.** En la última revisión usaba un Node.js y un Debian más recientes que la imagen oficial, para tener menos vulnerabilidades y mejor rendimiento.
- **Ligera.** Sin servidor de base de datos dentro (aportas tu propio MariaDB), sin git y con algunos ficheros inútiles eliminados para la ejecución.
- **Un poco menos insegura.** La ejecución se apoya en una imagen base endurecida y no incluye un montón de librerías ni herramientas de shell.
- **Plugin MQTT incluido.** Lo gestiona el script de inicio de la imagen.

## Inicio rápido

```bash
git clone https://github.com/diegosc78/docker-shinobi
docker-compose up -d && docker-compose logs -f
```

El primer arranque puede fallar porque la base de datos aún no está lista; espera un momento y reinicia el contenedor de Shinobi.

## Mantenerla al día

El repositorio guarda una breve lista de comprobación para actualizar versiones: revisar los Dockerfile oficiales, comprobar el último paquete MQTT estable, descargar, construir y probar con Docker Compose. Es un Makefile de estilo antiguo a propósito, para que cualquiera pueda reconstruir la imagen con un solo comando.

## Lo que he aprendido

- **Una imagen es un artefacto vivo.** Una lista de comprobación hace que actualizar versiones sea seguro y repetible.
- **Contribuye a upstream cuando puedas.** El objetivo nunca fue mantener un fork para siempre, sino conseguir que el proyecto oficial adopte las mejoras.
- **Sé honesto en el README.** No es una imagen óptima y se ofrece sin garantía, y decirlo desde el principio forma parte de la documentación.
