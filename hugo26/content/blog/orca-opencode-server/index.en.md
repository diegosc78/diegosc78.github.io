---
title: 'Orca and OpenCode in one container: a multi-agent coding server'
summary: A Docker image that bundles the Orca multi-agent orchestrator with OpenCode, Claude Code and OpenSpec, ready to run headless as a coding-agent server.
date: '2026-09-17'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- AI agents
- OpenCode
- Claude
- SDD
- Containers
categories:
- Generative AI
links:
- type: code
  url: https://github.com/diegosc78/orca-opencode-server
  label: Source code on GitHub
---

AI coding agents are most useful when they can be launched, supervised and thrown away easily. This repository packages [Orca](https://github.com/stablyai/orca), a multi-agent orchestrator, together with the tools it coordinates into a single container that runs anywhere Docker runs.

## What is inside

- **Orca:** orchestrates several AI agents working in parallel.
- **OpenCode and Claude Code:** the coding agents that do the work.
- **OpenSpec:** spec-driven development, so each change starts from a written specification.
- **Python and Node.js:** to run and test the code the agents generate.
- **A headless desktop stack:** Orca is distributed as a desktop AppImage, so the image includes the X11 libraries and software rendering it needs to run without a display.

## How it is built

- **One small Dockerfile** on top of `python:3.14-slim`, with a dedicated non-root user and no credentials baked in.
- **Everything is pinned.** The versions of Orca, OpenCode, Claude Code, OpenSpec and Node.js are build arguments, so bumping a tool is a one-line change and a rebuild.
- **A single entry point.** The container starts the Orca server on port 6768, and a workspace volume keeps the agents' output after the container is gone.

## Quick start

```bash
docker build -t myorca-serve .
docker run -d --name myorca-serve -p 6768:6768 -v "$(pwd)/workspace:/workspace" myorca-serve
```

## What I learned

- **Treat agent environments as disposable.** A container gives each experiment a clean, reproducible starting point.
- **Pin and parametrize.** These tools move quickly, and build arguments make upgrades and rollbacks trivial.
- **Keep the data outside.** Mounting the workspace separates what must survive from what can be rebuilt at any time.
