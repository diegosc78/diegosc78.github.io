---
title: 'LLM guardrails on CPU: Triton behind LiteLLM'
summary: A guardrail server for LiteLLM that detects prompt injection, jailbreaks and forbidden content with small quantized models served by Triton on plain CPUs.
date: '2026-09-04'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Generative AI
- LLMs
- Security
- Guardrails
- Containers
categories:
- Generative AI
links:
- type: code
  url: https://github.com/diegosc78/llm-guardrails
  label: Source code on GitHub
---

Putting an LLM gateway in front of users is easy; deciding what must never reach the model is harder. This project is a proof of concept of guardrails for [LiteLLM](https://github.com/BerriAI/litellm) that run on modest CPUs and are designed to add only a few tens of milliseconds to each request.

## What it checks

- **Prompt injection:** the ProtectAI DeBERTa v3 prompt-injection model, quantized to INT8 and exported to ONNX.
- **Jailbreak:** fast regular-expression heuristics plus Meta's Prompt-Guard-86M (INT8 ONNX), evaluated in parallel.
- **Forbidden content:** a multilingual MiniLM embedding model and a FAISS index of about 5,700 curated examples in 10 categories (Spanish, English and Portuguese). It is default-allow: a request is blocked only when its similarity to the blacklist exceeds a threshold.

## Architecture

```text
Client -> LiteLLM proxy (custom guardrail, pre-call hook)
              | three parallel HTTP calls
              v
         Triton Inference Server
              |-- injection  (DeBERTa v3, INT8)
              |-- jailbreak  (Prompt-Guard, INT8)
              `-- forbidden  (MiniLM + FAISS)
```

The three checks run in parallel from the pre-call hook of a LiteLLM custom guardrail, so the total latency is roughly that of the slowest model plus the RPC. The design budget is 30 to 60 ms on CPU.

## Design decisions

- **Everything is configurable.** Thresholds, enabling or disabling each check, the number of neighbours, the inference timeout and CPU or GPU execution are environment variables.
- **Fail-open or fail-closed.** A flag decides whether a model failure blocks the request or lets it through.
- **Policies are data.** The categories, curated seeds and dataset sources of the blacklist live in a YAML file, and the index is rebuilt with one command.
- **Honest benchmarks.** The benchmark targets print p50, p95 and p99 latencies and requests per second, with conservative defaults because small CPUs can freeze under heavy concurrency.
- **Ready for Kubernetes.** The models can be pushed to S3-compatible storage, and a Helm chart is the next iteration.

## Quick start

```bash
make prepare   # download the models, quantize them and build the FAISS index
make build && make up
make smoke     # benign and malicious prompts against the three checks
```

## What I learned

- **Small models are enough for a first line of defense.** Quantized INT8 models keep guardrails affordable without a GPU.
- **Default-allow needs tuning.** Thresholds and categories have to be measured against real traffic before enforcing them.
- **Test the gateway without a real LLM.** A mock model makes the benchmarks repeatable and free.
