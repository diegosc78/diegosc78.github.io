---
title: 'Paperless-ngx with a native document parser: a minimal overlay'
summary: An overlay that adds a Rust-based parser to Paperless-ngx so Office documents and text PDFs are ingested without Tika or a JVM, while keeping upstream upgrades cheap.
date: '2026-12-11'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Document management
- Containers
- DevOps
- Open source
categories:
- Containers
links:
- type: code
  url: https://github.com/diegosc78/paperless-ngx-anydoc
  label: Source code on GitHub
---

[Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) is my document management system. By default it relies on Apache Tika, a Java service, to read Word, Excel or PowerPoint files. I wanted fewer moving parts, so I replaced that step with a native parser and, crucially, I did it without maintaining a traditional fork.

## Why an overlay and not a fork

- **The repository does not contain Paperless-ngx.** It only contains my delta: new files, four small patches (about 110 lines in total) and a Makefile.
- **Upgrades stay cheap.** The Makefile downloads an official release, applies the delta, verifies it and builds the Docker image.
- **The footprint is deliberately minimal.** Only four upstream files are patched (parser registry, settings, docs and the example configuration); everything else is new or generated.

## What the parser does

- **Native extraction.** `AnydocDocumentParser` reads Word, Excel, PowerPoint, OpenDocument, RTF, EPUB and PDFs with native text in-process, using Rust libraries (`anydoc` and `pdf-inspector`). No OCR, no Tika and no JVM involved.
- **Opt-in and graceful.** It is enabled with `PAPERLESS_ANYDOC_ENABLED=true`. With an optional Gotenberg endpoint it also generates the PDF preview of Office files; if Gotenberg does not answer, the document is still ingested, just without preview.
- **Explicit limits.** `.eml` files still need Tika, Office metadata is not extracted, and scanned or mixed PDFs go through the usual OCR.

## Upgrading to a new upstream release

```bash
make status        # is there a release newer than the validated one?
make upgrade       # download, apply, verify and save
make image smoke   # Docker image and a test inside the container
```

At the time of writing the overlay is validated against Paperless-ngx v3.6.0, and a weekly GitHub Action warns about new upstream releases and about patches that stop applying. When a patch fails, only that file is left with conflict markers, and the documentation explains what each patch is meant to do so it can be redone by hand.

## What I learned

- **Keep the delta, not the fork.** A small, verified overlay is easier to maintain than a long-lived fork.
- **Write documentation for two kinds of readers.** The maintenance guide has a "if you are an LLM, go straight to the step by step" shortcut, because upgrades are meant to be runnable by an AI coding agent as well as by me.
- **Make failures explicit.** Every failure mode of the upgrade has a row in a table saying what it means and what to do.
