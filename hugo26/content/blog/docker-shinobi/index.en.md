---
title: A lighter, multi-arch Docker image for Shinobi Video
summary: A leaner and more modern Docker image of the Shinobi video-surveillance software for ARM64 and x86, built for a Kubernetes cluster that mixes architectures.
date: '2021-04-02'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Video surveillance
- Containers
- Multi-arch
- Open source
categories:
- Containers
links:
- type: code
  url: https://github.com/diegosc78/docker-shinobi
  label: Source code on GitHub
---

Shinobi is an open-source video-surveillance system. I wanted to run it on my home Kubernetes cluster, which mixes Raspberry Pi, rock64 and Intel boards, and I could not find an image that fitted: so I built my own, published as `ponte124/shinobi` on Docker Hub.

## What is different

- **Multi-arch.** It targets ARM64 and x86 and is built with `buildx` from a simple Makefile.
- **Docker-friendly.** Fewer layers, aggregated commands and a layout that makes the most of the build cache.
- **Newer bases.** When last reviewed it used a newer Node.js and a newer Debian than the official image, for fewer vulnerabilities and better performance.
- **Slim.** No database server inside (you bring your own MariaDB), no git and some useless files pruned for runtime.
- **A bit less insecure.** The runtime sits on a hardened base image and ships without a bunch of libraries and shell tools.
- **MQTT plugin included.** It is handled by the image's init script.

## Quick start

```bash
git clone https://github.com/diegosc78/docker-shinobi
docker-compose up -d && docker-compose logs -f
```

The first start may fail because the database is not ready yet; wait a moment and restart the Shinobi container.

## Keeping it up to date

The repository keeps a short bumping checklist: review the official Dockerfiles, check the latest stable MQTT package, download, build and test with Docker Compose. It is an old-style Makefile on purpose, so anyone can rebuild the image with one command.

## What I learned

- **An image is a living artifact.** A checklist makes bumping versions safe and repeatable.
- **Contribute upstream when you can.** The goal was never to maintain a fork forever, but to have the improvements adopted by the official project.
- **Be honest in the README.** It is not an optimal image and comes with no warranty, and saying so up front is part of the documentation.
