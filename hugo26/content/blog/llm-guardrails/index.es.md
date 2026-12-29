---
title: 'Guardarraíles para LLM en CPU: Triton detrás de LiteLLM'
summary: Un servidor de guardarraíles para LiteLLM que detecta prompt injection, jailbreaks y contenido prohibido con modelos pequeños cuantizados, servidos por Triton en CPUs normales.
date: '2026-09-04'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- IA generativa
- LLMs
- Seguridad
- Guardarraíles
- Contenedores
categories:
- IA generativa
links:
- type: code
  url: https://github.com/diegosc78/llm-guardrails
  label: Código fuente en GitHub
---

Poner una pasarela de LLM delante de los usuarios es fácil; decidir qué no debe llegar nunca al modelo es más difícil. Este proyecto es una prueba de concepto de guardarraíles para [LiteLLM](https://github.com/BerriAI/litellm) que corren en CPUs modestas y están diseñados para añadir solo unas pocas decenas de milisegundos a cada petición.

## Qué comprueba

- **Prompt injection:** el modelo de ProtectAI basado en DeBERTa v3, cuantizado a INT8 y exportado a ONNX.
- **Jailbreak:** heurísticas rápidas con expresiones regulares más Prompt-Guard-86M de Meta (INT8 ONNX), evaluadas en paralelo.
- **Contenido prohibido:** un modelo de embeddings MiniLM multilingüe y un índice FAISS con unos 5.700 ejemplos curados en 10 categorías (español, inglés y portugués). Es "permitir por defecto": una petición solo se bloquea cuando su similitud con la lista negra supera un umbral.

## Arquitectura

```text
Client -> LiteLLM proxy (custom guardrail, pre-call hook)
              | three parallel HTTP calls
              v
         Triton Inference Server
              |-- injection  (DeBERTa v3, INT8)
              |-- jailbreak  (Prompt-Guard, INT8)
              `-- forbidden  (MiniLM + FAISS)
```

Las tres comprobaciones se ejecutan en paralelo desde el hook previo a la llamada de un guardarraíl personalizado de LiteLLM, de modo que la latencia total es aproximadamente la del modelo más lento más la RPC. El presupuesto de diseño es de 30 a 60 ms en CPU.

## Decisiones de diseño

- **Todo es configurable.** Los umbrales, activar o desactivar cada comprobación, el número de vecinos, el timeout de inferencia y la ejecución en CPU o GPU son variables de entorno.
- **Fail-open o fail-closed.** Un parámetro decide si el fallo de un modelo bloquea la petición o la deja pasar.
- **Las políticas son datos.** Las categorías, las semillas curadas y las fuentes de datos de la lista negra viven en un YAML, y el índice se reconstruye con un solo comando.
- **Benchmarks honestos.** Los objetivos de benchmark imprimen latencias p50, p95 y p99 y peticiones por segundo, con valores por defecto prudentes porque las CPUs pequeñas pueden bloquearse con mucha concurrencia.
- **Preparado para Kubernetes.** Los modelos pueden subirse a almacenamiento compatible con S3, y un chart de Helm es la siguiente iteración.

## Inicio rápido

```bash
make prepare   # download the models, quantize them and build the FAISS index
make build && make up
make smoke     # benign and malicious prompts against the three checks
```

## Lo que he aprendido

- **Los modelos pequeños bastan como primera línea de defensa.** Los modelos INT8 cuantizados mantienen los guardarraíles asequibles sin GPU.
- **Permitir por defecto exige ajuste.** Hay que medir umbrales y categorías con tráfico real antes de aplicarlos.
- **Prueba la pasarela sin un LLM real.** Un modelo simulado hace que los benchmarks sean repetibles y gratuitos.
