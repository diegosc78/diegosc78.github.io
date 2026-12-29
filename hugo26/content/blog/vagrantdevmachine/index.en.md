---
title: Vagrant development machines, since 2016
summary: Reproducible Lubuntu virtual machines for development, defined with Vagrant and VirtualBox and kept in a repository since 2016.
date: '2016-03-20'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- DevOps
- Virtual machines
- Vagrant
- Open source
categories:
- DevOps
links:
- type: code
  url: https://github.com/diegosc78/vagrantdevmachine
  label: Source code on GitHub
---

A development environment that took a day to set up is a development environment nobody wants to rebuild. Since 2016 I have kept the machines I use for development as code: each one is a Vagrant definition for VirtualBox that can be created, provisioned and destroyed with a single command.

## Why disposable machines

- **Reproducible.** The machine is defined in a `Vagrantfile` and a few provisioning scripts, not in my memory.
- **Disposable.** If it gets messy, I destroy it and create it again.
- **Documented by construction.** The scripts are the list of what is installed.

## Requirements

- **Vagrant** 2.3.4 or later.
- **VirtualBox** 7.0 or later, with the guest additions image.

## The life cycle

```bash
vagrant up          # create and provision the machine
vagrant provision   # re-run the provisioning scripts
vagrant destroy     # throw it away
```

Before the first start I review the `Vagrantfile` (memory, CPUs and so on). After the first boot, restart the machine and check that the screen resizes properly; if it does not, install the guest additions manually.

## Available machines

- **lubuntu-empty-2024:** a basic Lubuntu in Spanish with some tools, based on Ubuntu 22.04 LTS, with a graphical desktop. A 2026 version of the same machine is also in the repository.
- **lubuntu-javadev-2019 and lubuntu-jenkins-docker-2018:** older machines that are no longer maintained, kept for reference and marked as such.

## What I learned

- **Mark what is no longer maintained.** Keeping old machines is useful as long as the README says use them at your own risk.
- **Version everything.** Having the history since 2016 shows how a development environment evolves.
- **Keep a short list of what is missing.** The to-do file asks for externalizing what gets installed into variables and removing useless applications such as games.
