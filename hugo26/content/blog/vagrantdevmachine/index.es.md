---
title: Máquinas de desarrollo con Vagrant, desde 2016
summary: Máquinas virtuales Lubuntu reproducibles para desarrollo, definidas con Vagrant y VirtualBox y guardadas en un repositorio desde 2016.
date: '2016-03-20'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- DevOps
- Máquinas virtuales
- Vagrant
- Open source
categories:
- DevOps
links:
- type: code
  url: https://github.com/diegosc78/vagrantdevmachine
  label: Código fuente en GitHub
---

Un entorno de desarrollo que tardaba un día en prepararse es un entorno que nadie quiere reconstruir. Desde 2016 guardo como código las máquinas que uso para desarrollar: cada una es una definición de Vagrant para VirtualBox que se puede crear, aprovisionar y destruir con un solo comando.

## Por qué máquinas desechables

- **Reproducibles.** La máquina está definida en un `Vagrantfile` y unos pocos scripts de aprovisionamiento, no en mi memoria.
- **Desechables.** Si se ensucia, la destruyo y la creo de nuevo.
- **Documentadas por construcción.** Los scripts son la lista de lo que está instalado.

## Requisitos

- **Vagrant** 2.3.4 o posterior.
- **VirtualBox** 7.0 o posterior, con la imagen de las guest additions.

## El ciclo de vida

```bash
vagrant up          # create and provision the machine
vagrant provision   # re-run the provisioning scripts
vagrant destroy     # throw it away
```

Antes del primer arranque reviso el `Vagrantfile` (memoria, CPUs y demás). Tras el primer arranque, reinicia la máquina y comprueba que la pantalla se redimensiona bien; si no, instala las guest additions manualmente.

## Máquinas disponibles

- **lubuntu-empty-2024:** un Lubuntu básico en español con algunas herramientas, basado en Ubuntu 22.04 LTS, con escritorio gráfico. En el repositorio hay también una versión de 2026 de esta misma máquina.
- **lubuntu-javadev-2019 y lubuntu-jenkins-docker-2018:** máquinas antiguas que ya no se mantienen, conservadas como referencia y marcadas como tales.

## Lo que he aprendido

- **Marca lo que ya no se mantiene.** Conservar máquinas antiguas es útil mientras el README diga que se usen bajo tu responsabilidad.
- **Versiona todo.** Tener el historial desde 2016 muestra cómo evoluciona un entorno de desarrollo.
- **Mantén una lista corta de lo que falta.** El fichero de tareas pide externalizar a variables lo que se instala y eliminar aplicaciones inútiles como los juegos.
