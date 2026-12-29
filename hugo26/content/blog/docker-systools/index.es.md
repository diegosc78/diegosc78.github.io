---
title: 'docker-systools: una caja de herramientas de diagnóstico para contenedores y Kubernetes'
summary: Una imagen basada en Ubuntu, deliberadamente grande y llena de herramientas de red, sistema y Kubernetes, para depurar problemas desde dentro del entorno donde ocurren.
date: '2021-04-01'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Contenedores
- Kubernetes
- DevOps
- Diagnóstico
categories:
- Contenedores
links:
- type: code
  url: https://github.com/diegosc78/docker-systools
  label: Código fuente en GitHub
---

Cuando algo falla dentro de un clúster, el primer problema es que el contenedor que falla no tiene herramientas. `docker-systools` es lo contrario de una imagen mínima: una caja de herramientas completa basada en Ubuntu que ejecuto junto al problema, en Docker o en un pod de Kubernetes, para mirarlo desde dentro.

## Qué lleva dentro

| Área | Herramientas |
| :-- | :-- |
| Clientes y diagnóstico de red | ssh, telnet, socat, netcat, ping, traceroute, mtr, nmap, whois, dig |
| Monitorización de red | iftop, tcpdump, tshark, tcptrack, iperf3, ss, ethtool |
| HTTP | curl, wget, lynx, mitmproxy |
| Contenedores y Kubernetes | kubectl, helm, k9s, dive, skopeo, ctop |
| Clientes de bases de datos | mysql, psql, sqlite3, redis-cli |
| Sistema y depuración | htop, lsof, strace, jq, openssl, vim, nano |

## Elige qué incluir

- **Interruptores de build.** Tres argumentos de construcción deciden si se incluyen las herramientas de contenedores y Kubernetes, los clientes de bases de datos y las herramientas de control de versiones.
- **Multi-arquitectura.** Se construye sobre la imagen oficial de Ubuntu, así que funciona allí donde funcione esa imagen, ARM64 incluido.

## Inicio rápido

```bash
docker run -it --rm --net host ponte124/docker-systools bash
kubectl apply -f k8s-dksystools-deploy.yaml
```

## Lo que he aprendido

- **Es una herramienta para diagnosticar, no para producción.** La imagen ni es pequeña ni es segura, y el README lo dice con claridad: úsala solo si sabes lo que haces.
- **Tenla a mano.** Tener las mismas herramientas en todas partes vale más que instalarlas en cada máquina, en mitad de una incidencia.
- **Especializa con el tiempo.** Para una caja de herramientas más orientada a Kubernetes y con asistente de IA, mira [k8s-inspector](../k8s-inspector/).
