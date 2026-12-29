---
title: 'docker-systools: a troubleshooting toolbox for containers and Kubernetes'
summary: A deliberately big Ubuntu-based image full of network, system and Kubernetes tools, to debug problems from inside the environment where they happen.
date: '2021-04-01'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Containers
- Kubernetes
- DevOps
- Troubleshooting
categories:
- Containers
links:
- type: code
  url: https://github.com/diegosc78/docker-systools
  label: Source code on GitHub
---

When something fails inside a cluster, the first problem is that the failing container has no tools. `docker-systools` is the opposite of a minimal image: a comprehensive Ubuntu-based toolbox that I run next to the problem, in Docker or in a Kubernetes pod, to look at it from the inside.

## What is inside

| Area | Tools |
| :-- | :-- |
| Network clients and diagnostics | ssh, telnet, socat, netcat, ping, traceroute, mtr, nmap, whois, dig |
| Network monitoring | iftop, tcpdump, tshark, tcptrack, iperf3, ss, ethtool |
| HTTP | curl, wget, lynx, mitmproxy |
| Containers and Kubernetes | kubectl, helm, k9s, dive, skopeo, ctop |
| Database clients | mysql, psql, sqlite3, redis-cli |
| System and debugging | htop, lsof, strace, jq, openssl, vim, nano |

## Choose what to include

- **Build switches.** Three build arguments decide whether the container and Kubernetes tools, the database clients and the version-control tools are included.
- **Multi-architecture.** It builds on the official Ubuntu image, so it works wherever that image does, ARM64 included.

## Quick start

```bash
docker run -it --rm --net host ponte124/docker-systools bash
kubectl apply -f k8s-dksystools-deploy.yaml
```

## What I learned

- **This is a tool for troubleshooting, not for production.** The image is neither small nor secure, and the README says so clearly: use it only if you know what you are doing.
- **Keep it handy.** Having the same tools everywhere beats installing them on each machine, in the middle of an incident.
- **Specialize over time.** For a more Kubernetes-oriented toolbox with an AI assistant, see [k8s-inspector](../k8s-inspector/).
