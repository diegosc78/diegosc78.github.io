---
title: 'Orca y OpenCode en un contenedor: un servidor de programación multiagente'
summary: Una imagen Docker que empaqueta el orquestador multiagente Orca con OpenCode, Claude Code y OpenSpec, lista para ejecutarse sin pantalla como servidor de agentes de programación.
date: '2026-09-17'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Agentes IA
- OpenCode
- Claude
- SDD
- Contenedores
categories:
- IA generativa
links:
- type: code
  url: https://github.com/diegosc78/orca-opencode-server
  label: Código fuente en GitHub
---

Los agentes de IA para programar son más útiles cuando se pueden lanzar, supervisar y tirar con facilidad. Este repositorio empaqueta [Orca](https://github.com/stablyai/orca), un orquestador multiagente, junto con las herramientas que coordina en un único contenedor que funciona en cualquier sitio donde funcione Docker.

## Qué lleva dentro

- **Orca:** orquesta varios agentes de IA trabajando en paralelo.
- **OpenCode y Claude Code:** los agentes de programación que hacen el trabajo.
- **OpenSpec:** desarrollo guiado por especificaciones, de modo que cada cambio parte de una especificación escrita.
- **Python y Node.js:** para ejecutar y probar el código que generan los agentes.
- **Una pila de escritorio sin pantalla:** Orca se distribuye como AppImage de escritorio, así que la imagen incluye las librerías X11 y el renderizado por software que necesita para funcionar sin display.

## Cómo está construida

- **Un Dockerfile pequeño** sobre `python:3.14-slim`, con un usuario dedicado sin privilegios y sin credenciales incrustadas.
- **Todo está fijado.** Las versiones de Orca, OpenCode, Claude Code, OpenSpec y Node.js son argumentos de build, de modo que actualizar una herramienta es cambiar una línea y reconstruir.
- **Un único punto de entrada.** El contenedor arranca el servidor de Orca en el puerto 6768, y un volumen de trabajo conserva la salida de los agentes cuando el contenedor desaparece.

## Inicio rápido

```bash
docker build -t myorca-serve .
docker run -d --name myorca-serve -p 6768:6768 -v "$(pwd)/workspace:/workspace" myorca-serve
```

## Lo que he aprendido

- **Trata los entornos de agentes como desechables.** Un contenedor da a cada experimento un punto de partida limpio y reproducible.
- **Fija y parametriza.** Estas herramientas cambian muy rápido, y los argumentos de build hacen triviales las actualizaciones y las vueltas atrás.
- **Mantén los datos fuera.** Montar el espacio de trabajo separa lo que debe sobrevivir de lo que puede reconstruirse en cualquier momento.
