---
title: Kubernetes. Automation, Scaling and Application Management in Containers
authors:
- me
date: 2020-11-30
publishDate: 2020-11-30
publication_types:
- course
publication:
  name: Altia
abstract: Kubernetes. Automation, Scaling and Application Management in Containers
summary: Kubernetes. Automation, Scaling and Application Management in Containers - ALTIA - 2020
tags:
- DevOps
- Containers
featured: false
image:
  caption: ''
  focal_point: ''
  preview_only: false
---

## Course details

* Organization: Altia
* Date: 2020-12
* Duration: 25h
* Mode: live online
* Certificate: available

## Syllabus

SESSION 1. INTRODUCTION

* Course introduction
* Context and historical background
* Virtualization vs. paravirtualization. Origin and technological basis of containers
* What Docker is. Key concepts. Life cycles
* Installation and basic commands
* Registry and Docker Hub
* Dockerfiles and the image build and publish process
* Container networking and docker-compose (and best practices)
* Introduction to orchestration: docker-swarm and Kubernetes
* Conclusions. What it can be useful for
* Hands-on workshop with Docker only: web front end + application server + database

SESSION 2. K8S BASICS

* What it is and what it is for
* Architecture and components
* How it works internally
* Applicability: what it is suited for and what it is not
* K8S object types and their relationships: pods, deployments, statefulsets, services, ingress, namespaces, ...
* Creating basic YAML descriptors: specs, probes, similarity to docker-compose, ...
* Labels, selectors and annotations
* Installation for testing (minikube / microk8s)
* Connecting to a K8S cluster and basic CLI commands: get, apply, ...
* Replicas and scaling
* Planned workflow for versioning and zero-downtime updates
* Hands-on workshop: Deploying and playing with a simple app (e.g. apache/nginx)

SESSION 3. YAML DESCRIPTORS IN MORE DETAIL

* Configuration: ConfigMaps and Secrets. Files, envs, certificates
* Deployments: Deployments and StatefulSets. Probes, requests and limits, affinities and tolerations ...
* Persistence: PersistentVolumes, Claims, StorageClass. Types of provisioners.
* Networking: Services and Ingress-nginx
* Other: CronJobs
* Best practices and common mistakes to avoid
* Helm charts
* More convenient working tools: vscode+icepanel...
* Hands-on workshop: Installing a Helm chart

SESSION 4. Installation, configuration and basic administration

* Hands-on workshop: Installing and configuring a real cluster including dashboard, ingress, helm
* Monitoring: prometheus / ELK
* Lens
* Certificates: cert-manager and Let's Encrypt
* Secure private registry
* Scaling automation
* Continuous integration: from git to K8S
* Backup recommendations
* Common failures. Troubleshooting.

SESSION 5. Final practice

* Hands-on workshop: From the Dockerfile to the Helm chart for a sample app that has a bit of everything: config, storage, HTTPS ingress, a cron job
