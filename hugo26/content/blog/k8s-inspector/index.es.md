---
title: 'k8s-inspector: una caja de herramientas de depuración con asistente de IA para clústeres domésticos'
summary: Una imagen Docker con todo lo necesario para depurar y afinar un clúster Kubernetes, desde las herramientas clásicas de línea de comandos hasta el ajuste de recursos y el diagnóstico asistido por LLM, sin guardar ninguna credencial.
date: '2026-10-03'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Kubernetes
- Contenedores
- Observabilidad
- LLMs
- DevOps
categories:
- Contenedores
links:
- type: code
  url: https://github.com/diegosc78/k8s-inspector
  label: Código fuente en GitHub
---

Mantener un clúster Kubernetes en casa significa ser el único operador de guardia. Esta imagen reúne en un contenedor las herramientas que más uso, añade unos scripts que eliminan pasos repetitivos y conecta [HolmesGPT](https://github.com/robusta-dev/holmesgpt) para que un LLM ayude con el diagnóstico.

## Qué lleva dentro

| Herramienta | Para qué sirve |
| :-- | :-- |
| kubectl, helm, k9s, stern, kubectx y kubens | Operar y explorar el clúster, seguir logs de varios pods |
| plugins de kubectl (neat, tree, df-pv, resource-capacity, lineage) | Manifiestos limpios, jerarquía de objetos, uso de volúmenes, capacidad por nodo |
| popeye, kube-score, kubeconform y trivy config | Informe de buenas prácticas del clúster, calidad y validación de manifiestos |
| krr (Robusta KRR) | Recomendaciones de requests y limits calculadas a partir de métricas de Prometheus |
| holmes (HolmesGPT) | Diagnóstico asistido por LLM usando kubectl, logs y Prometheus |

## Scripts que ahorran tiempo

- **`health`:** un resumen rápido de nodos, consumo, pods no sanos, reinicios altos y últimos avisos.
- **`krr-report` y `krr-diff`:** guardan un informe de ajuste de recursos con fecha y muestran qué recomendaciones han cambiado desde el anterior.
- **`holmes-ask`:** pregunta al clúster en lenguaje natural, por ejemplo si algún pod tiene problemas.
- **`pf` y `netshoot`:** un port-forward en segundo plano a Prometheus o Grafana, y un contenedor efímero de depuración de red.

## Seguro por defecto

- **Sin credenciales en la imagen.** El kubeconfig se monta en solo lectura y la API key del LLM se pasa por variables de entorno.
- **Acceso de solo lectura recomendado.** El repositorio incluye un manifiesto para una cuenta de servicio de solo lectura, de modo que la caja de herramientas no pueda modificar el clúster.
- **Sin root.** El contenedor se ejecuta con un usuario sin privilegios.

## Inicio rápido

```bash
cp .env.example .env        # add your LLM API key and model
docker compose run --rm inspector
```

## Lo que he aprendido

- **Ajustar recursos es un hábito, no algo puntual.** Los informes con fecha y un comando de diferencias lo convierten en rutina.
- **Un LLM funciona mejor con las herramientas adecuadas.** HolmesGPT es mucho más útil cuando puede ejecutar kubectl, leer logs y consultar Prometheus.
- **Empaqueta tu caja de herramientas.** Tener las mismas herramientas en todas partes vale más que instalarlas en cada máquina.
