---
title: Laboratorio casero de Kubernetes
summary: Un clúster x86 de bajo consumo que ejecuta unas cincuenta cargas autoalojadas, gestionado como código con Helm, con actualizaciones planificadas, copias de seguridad y observabilidad.
date: '2026-12-29'
image:
  caption: 'Parte del laboratorio: mini PCs x86 sin ventilador y un equipo de almacenamiento en red'
  focal_point: ''
  preview_only: false
authors:
- me
tags:
- Contenedores
- Kubernetes
- DevOps
- Observabilidad
categories:
- Contenedores
---

Lo que empezó como un puñado de Raspberry Pi para aprender Kubernetes se ha convertido en la plataforma que sostiene buena parte de mi vida digital en casa. La trato como un pequeño entorno de producción: todo es código, cada cambio se planifica y nada con estado vive sin copia de seguridad. Este es un recorrido de alto nivel por cómo está construido y qué me ha enseñado operarlo.

## Por qué un laboratorio en casa

- **Aprender operando.** Actualizaciones, almacenamiento, certificados y copias de seguridad solo se vuelven reales cuando tienes que mantenerlos funcionando.
- **Tener mis propios servicios.** Documentos, multimedia, domótica y automatización de flujos de trabajo corren en hardware que controlo.
- **Experimentar.** Es el sitio donde pruebo ideas de plataforma, observabilidad y agentes de IA antes de que se acerquen a mi trabajo diario.

## El clúster en cifras

| Métrica | Valor |
| :-- | :-- |
| Nodos | 4 mini PCs x86 (4 vCPU y 16 GB de RAM cada uno) |
| Namespaces | 34 |
| Releases de Helm | 52 |
| Pods en ejecución | unos 90 |
| Volúmenes persistentes | 54 |
| Sistema base | Ubuntu LTS y CRI-O |

El hardware es deliberadamente modesto: mini PCs Intel de clase Celeron, sin ventilador y de bajo consumo, y un equipo de almacenamiento en red, sobre una estantería de casa. La primera versión de este laboratorio mezclaba placas Raspberry Pi e Intel de distintas arquitecturas; hoy es un único clúster x86 homogéneo, lo que eliminó toda una clase de problemas del tipo "esta imagen no tiene build para arm".

## Arquitectura de un vistazo

```mermaid
flowchart TB
    user["Navegador y clientes de la LAN"] --> gw["Gateway API<br/>NGINX Gateway Fabric y TLS con cert-manager"]
    subgraph k8s["Clúster Kubernetes"]
        gw --> apps["Unas 50 releases de Helm<br/>un namespace por ámbito"]
        apps --> db[("Bases de datos<br/>PostgreSQL, MariaDB, Dragonfly")]
        apps --> st[("Almacenamiento<br/>NFS, local-path")]
        obs["Observabilidad<br/>Prometheus, Grafana, Gatus, Diun"] -.-> apps
    end
    db --> s3[("Almacén compatible con S3<br/>RustFS")]
    etcd["Snapshots de etcd"] --> s3
    s3 --> off["Copia fuera del clúster"]
    st --> off
```

## La pila de plataforma

| Capa | Elección |
| :-- | :-- |
| Clúster | Kubernetes estándar instalado con kubeadm |
| Red | Calico (CNI) y MetalLB (balanceador para bare metal) |
| Entrada de tráfico | Gateway API con NGINX Gateway Fabric; certificados automatizados con cert-manager |
| Almacenamiento | Provisionador NFS (por defecto) y local-path para datos locales al nodo |
| Bases de datos | CloudNativePG (PostgreSQL), MariaDB Operator y Dragonfly (compatible con Redis) |
| Almacenamiento de objetos | RustFS, compatible con S3, usado sobre todo como destino de copias |
| Observabilidad | Prometheus, Alertmanager y Grafana (kube-prometheus-stack) más Gatus para comprobaciones de estado |
| Actualizaciones | Diun me avisa cuando se publica una nueva versión de una imagen |

## Cómo se opera

- **Todo es código.** Un repositorio Git privado guarda un chart de Helm o un fichero de valores por producto, además de los procedimientos. Nada se configura a mano en el clúster.
- **Un chart base y convenciones compartidas.** Mi propio chart de librería (adaptado del chart de nginx de Bitnami) da a todos los charts propios los mismos valores por defecto. Una lista corta de normas se aplica a cada despliegue: sondas de vida y disponibilidad, clase de almacenamiento explícita, peticiones de recursos bajas con límites holgados, contenedores sin root con cuenta de servicio propia, parada ordenada y avisos de actualización.
- **SQLite con red de seguridad.** Las aplicaciones basadas en SQLite llevan un sidecar de Litestream para replicación continua.
- **Scripts y análisis automático.** Unos scripts comprueban la salud del clúster, planifican las actualizaciones (un flujo de n8n mantiene al día una tabla de versiones de origen) y revisan cada despliegue contra esas normas.
- **Actualizaciones planificadas.** Los componentes se revisan más o menos dos veces al año: copia de seguridad, ensayo, actualización y verificación, con una vuelta atrás documentada. Una tabla recoge la versión actual y la disponible de todo.
- **Escrito para personas y agentes de IA.** Los procedimientos y las skills (plan de actualización, chequeo de salud, revisión de normas) están estructurados para que un agente de IA los siga paso a paso, con puntos de confirmación explícitos antes de cualquier acción destructiva.

## Copias de seguridad y resiliencia

- Los snapshots de etcd, las copias de las bases de datos (PostgreSQL con archivado continuo de WAL) y los volúmenes importantes se copian a diario a almacenamiento compatible con S3, con una ventana de retención.
- Una segunda copia sale por completo del clúster, hacia un almacenamiento en red independiente.
- Los nodos son reemplazables, el estado no. Las pocas cargas que dependen de hardware concreto están fijadas a propósito, y esa dependencia está documentada como un riesgo conocido.
- Los procedimientos de restauración están escritos junto a los trabajos de copia.

## Qué corre en él

- **Documentos y conocimiento:** gestión documental con OCR, notas, tareas, calendarios y contactos.
- **Multimedia:** música, libros electrónicos y audiolibros.
- **Domótica:** openHAB, un broker MQTT e integración Z-Wave.
- **Automatización e IA:** flujos de n8n, un metabuscador y rastreador web autoalojados, y un entorno de ejecución de agentes de IA.
- **Finanzas personales** y otras pequeñas utilidades.
- **Una copia de esta misma web,** servida como contenedor estático.

## Lecciones aprendidas

1. **La tecnología aburrida gana.** kubeadm, NFS y Helm no están de moda, pero son fáciles de razonar y de recuperar.
2. **Conoce tus puntos únicos de fallo** y déjalos por escrito en vez de fingir que no existen.
3. **En CPUs pequeñas,** peticiones bajas y límites holgados mantienen honesto al planificador.
4. **Las convenciones y el análisis automático ganan a la memoria.** El laboratorio se mantiene coherente aunque vuelva a él tras meses.
5. **Una copia de seguridad no existe hasta que la has restaurado,** así que los procedimientos de restauración viven junto a las copias.
6. **La documentación es parte del sistema.** Si una persona, o un agente de IA, no puede seguirla, no está terminada.
