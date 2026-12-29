---
title: 'Paperless-ngx con un parser de documentos nativo: un overlay mínimo'
summary: Un overlay que añade a Paperless-ngx un parser basado en Rust para ingerir documentos de ofimática y PDFs con texto sin Tika ni JVM, manteniendo baratas las actualizaciones de upstream.
date: '2026-12-11'
image:
  caption: ''
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Gestión documental
- Contenedores
- DevOps
- Open source
categories:
- Contenedores
links:
- type: code
  url: https://github.com/diegosc78/paperless-ngx-anydoc
  label: Código fuente en GitHub
---

[Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) es mi sistema de gestión documental. Por defecto depende de Apache Tika, un servicio Java, para leer archivos de Word, Excel o PowerPoint. Quería menos piezas en movimiento, así que sustituí ese paso por un parser nativo y, sobre todo, lo hice sin mantener un fork tradicional.

## Por qué un overlay y no un fork

- **El repositorio no contiene Paperless-ngx.** Solo contiene mi delta: ficheros nuevos, cuatro parches pequeños (unas 110 líneas en total) y un Makefile.
- **Las actualizaciones siguen siendo baratas.** El Makefile descarga una release oficial, le aplica el delta, lo verifica y construye la imagen Docker.
- **La huella es deliberadamente mínima.** Solo se parchean cuatro ficheros de upstream (registro de parsers, ajustes, documentación y la configuración de ejemplo); todo lo demás es nuevo o generado.

## Qué hace el parser

- **Extracción nativa.** `AnydocDocumentParser` lee en proceso Word, Excel, PowerPoint, OpenDocument, RTF, EPUB y PDFs con texto nativo, usando librerías Rust (`anydoc` y `pdf-inspector`). Sin OCR, sin Tika y sin JVM.
- **Opcional y tolerante.** Se activa con `PAPERLESS_ANYDOC_ENABLED=true`. Con un endpoint opcional de Gotenberg genera además la vista previa PDF de los documentos de ofimática; si Gotenberg no responde, el documento se ingiere igualmente, solo que sin vista previa.
- **Límites explícitos.** Los `.eml` siguen necesitando Tika, no se extraen los metadatos de ofimática y los PDFs escaneados o mixtos pasan por el OCR de siempre.

## Actualizar a una nueva release de upstream

```bash
make status        # is there a release newer than the validated one?
make upgrade       # download, apply, verify and save
make image smoke   # Docker image and a test inside the container
```

Cuando escribo esto, el overlay está validado contra Paperless-ngx v3.6.0, y una GitHub Action semanal avisa de nuevas releases de upstream y de parches que dejan de aplicarse. Si un parche falla, solo ese fichero queda con marcadores de conflicto, y la documentación explica qué pretende cada parche para poder rehacerlo a mano.

## Lo que he aprendido

- **Quédate con el delta, no con el fork.** Un overlay pequeño y verificado es más fácil de mantener que un fork de larga vida.
- **Escribe la documentación para dos tipos de lector.** La guía de mantenimiento tiene un atajo "si eres un LLM, ve directo al paso a paso", porque las actualizaciones están pensadas para que pueda ejecutarlas un agente de IA de programación además de yo.
- **Haz explícitos los fallos.** Cada modo de fallo de la actualización tiene una fila en una tabla que dice qué significa y qué hacer.
