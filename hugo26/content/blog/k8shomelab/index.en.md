---
title: My home Kubernetes lab
summary: A low-power x86 cluster that runs around fifty self-hosted workloads, managed as code with Helm, with scheduled upgrades, backups and observability.
date: '2026-12-29'
image:
  caption: 'Part of the lab: fanless x86 mini PCs and a network storage box'
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Containers
- Kubernetes
- DevOps
- Observability
categories:
- Containers
---

What began as a handful of Raspberry Pis to learn Kubernetes has become the platform that runs a good part of my digital life at home. I treat it like a small production environment: everything is code, every change is planned and nothing stateful lives without a backup. This is a high-level tour of how it is built and what running it has taught me.

## Why a home lab

- **Learn by operating.** Upgrades, storage, certificates and backups only become real when you have to keep them running.
- **Own my services.** Documents, media, home automation and workflow automation run on hardware I control.
- **Experiment.** It is the place where I try platform, observability and AI-agent ideas before they get anywhere near my day job.

## The cluster in numbers

| Metric | Value |
| :-- | :-- |
| Nodes | 4 x86 mini PCs (4 vCPU and 16 GB of RAM each) |
| Namespaces | 34 |
| Helm releases | 52 |
| Running pods | about 90 |
| Persistent volumes | 54 |
| Base system | Ubuntu LTS and CRI-O |

The hardware is deliberately modest: fanless, low-power Intel Celeron-class mini PCs and a network storage box, sitting on a shelf at home. The first version of this lab mixed Raspberry Pi and Intel boards of different architectures; today it is a single, homogeneous x86 cluster, which removed a whole class of "this image has no arm build" problems.

## Architecture at a glance

```mermaid
flowchart TB
    user["Browser and LAN clients"] --> gw["Gateway API<br/>NGINX Gateway Fabric and cert-manager TLS"]
    subgraph k8s["Kubernetes cluster"]
        gw --> apps["About 50 Helm releases<br/>one namespace per domain"]
        apps --> db[("Databases<br/>PostgreSQL, MariaDB, Dragonfly")]
        apps --> st[("Storage<br/>NFS, local-path")]
        obs["Observability<br/>Prometheus, Grafana, Gatus, Diun"] -.-> apps
    end
    db --> s3[("S3-compatible store<br/>RustFS")]
    etcd["etcd snapshots"] --> s3
    s3 --> off["Off-cluster copy"]
    st --> off
```

## The platform stack

| Layer | Choice |
| :-- | :-- |
| Cluster | Vanilla Kubernetes installed with kubeadm |
| Networking | Calico (CNI) and MetalLB (bare-metal load balancer) |
| Traffic entry | Gateway API with NGINX Gateway Fabric; certificates automated by cert-manager |
| Storage | NFS provisioner (default) and local-path for node-local data |
| Databases | CloudNativePG (PostgreSQL), MariaDB Operator and Dragonfly (Redis-compatible) |
| Object storage | RustFS, S3-compatible, used mainly as a backup target |
| Observability | Prometheus, Alertmanager and Grafana (kube-prometheus-stack) plus Gatus for status checks |
| Updates | Diun notifies me when a new image version is published |

## How it is operated

- **Everything is code.** A private Git repository holds one Helm chart or values file per product, plus the runbooks. Nothing is configured by hand on the cluster.
- **One base chart, shared conventions.** My own library chart (adapted from Bitnami's nginx chart) gives every in-house chart the same defaults. A short list of rules applies to every deployment: liveness and readiness probes, an explicit storage class, low resource requests with generous limits, non-root containers with a dedicated service account, graceful termination and update notifications.
- **SQLite gets a safety net.** Applications built on SQLite get a Litestream sidecar for continuous replication.
- **Scripts and linting.** Helper scripts check cluster health, plan upgrades (an n8n workflow keeps a table of upstream versions up to date) and lint every deployment against those rules.
- **Upgrades on a schedule.** Components are reviewed roughly twice a year: backup, dry-run, upgrade, verify, with a documented rollback. A table tracks the current and the available version of everything.
- **Written for humans and AI agents.** Runbooks and skills (upgrade plan, health check, lint) are structured so an AI coding agent can follow them step by step, with explicit confirmation points before anything destructive.

## Backups and resilience

- Etcd snapshots, database backups (PostgreSQL with continuous WAL archiving) and the important volumes are backed up daily to S3-compatible storage, with a retention window.
- A second copy leaves the cluster entirely, onto separate network storage.
- Nodes are replaceable, state is not. The few workloads that depend on specific hardware are pinned on purpose, and that dependency is documented as a known risk.
- Restore procedures are written down next to the backup jobs.

## What runs on it

- **Documents and knowledge:** document management with OCR, notes, tasks, calendars and contacts.
- **Media:** music, e-books and audiobooks.
- **Home automation:** openHAB, an MQTT broker and Z-Wave integration.
- **Automation and AI:** n8n workflows, a self-hosted meta-search engine and web crawler, and an AI agent runtime.
- **Personal finance** and other small utilities.
- **A copy of this very website,** served as a static container.

## Lessons learned

1. **Boring technology wins.** kubeadm, NFS and Helm are not fashionable, but they are easy to reason about and easy to recover.
2. **Know your single points of failure** and write them down instead of pretending they do not exist.
3. **On small CPUs,** low requests and generous limits keep the scheduler honest.
4. **Conventions plus automated linting beat memory.** The lab stays consistent even when I come back to it after months.
5. **A backup does not exist until you have restored it,** so restore procedures live next to the backups.
6. **Documentation is part of the system.** If an engineer, or an AI agent, cannot follow it, it is not finished.
