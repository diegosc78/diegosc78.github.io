---
title: 'k8s-inspector: a debugging toolbox with an AI assistant for homelab clusters'
summary: A Docker image with everything needed to debug and tune a Kubernetes cluster, from classic CLI tools to resource right-sizing and LLM-assisted diagnosis, without storing any credentials.
date: '2026-10-03'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Kubernetes
- Containers
- Observability
- LLMs
- DevOps
categories:
- Containers
links:
- type: code
  url: https://github.com/diegosc78/k8s-inspector
  label: Source code on GitHub
---

Running a Kubernetes cluster at home means being the only operator on call. This image puts the tools I reach for most into one container, adds a few scripts that remove repetitive steps and plugs in [HolmesGPT](https://github.com/robusta-dev/holmesgpt) so an LLM can help with the diagnosis.

## What is inside

| Tool | What it is for |
| :-- | :-- |
| kubectl, helm, k9s, stern, kubectx and kubens | Operate and explore the cluster, follow logs across pods |
| kubectl plugins (neat, tree, df-pv, resource-capacity, lineage) | Clean manifests, object hierarchy, volume usage, capacity per node |
| popeye, kube-score, kubeconform and trivy config | Best-practice report for the cluster, quality and validation of manifests |
| krr (Robusta KRR) | Requests and limits recommendations computed from Prometheus metrics |
| holmes (HolmesGPT) | LLM-assisted diagnosis using kubectl, logs and Prometheus |

## Scripts that save time

- **`health`:** a quick summary of nodes, consumption, unhealthy pods, high restart counts and the latest warnings.
- **`krr-report` and `krr-diff`:** save a dated right-sizing report and show which recommendations changed since the previous one.
- **`holmes-ask`:** ask the cluster a question in plain language, for example whether any pod has problems.
- **`pf` and `netshoot`:** a background port-forward to Prometheus or Grafana, and an ephemeral network-debugging container.

## Safe by default

- **No credentials in the image.** The kubeconfig is mounted read-only and the LLM API key is passed through environment variables.
- **Read-only access recommended.** The repository includes a manifest for a read-only service account, so the toolbox cannot change the cluster.
- **Non-root.** The container runs as an unprivileged user.

## Quick start

```bash
cp .env.example .env        # add your LLM API key and model
docker compose run --rm inspector
```

## What I learned

- **Right-sizing is a habit, not a one-off.** Dated reports and a diff command turn it into a routine.
- **An LLM works better with the right tools.** HolmesGPT is far more useful when it can run kubectl, read logs and query Prometheus.
- **Package your toolbox.** Having the same tools everywhere beats installing them on each machine.
