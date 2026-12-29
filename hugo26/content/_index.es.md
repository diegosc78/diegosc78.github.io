---
# Leave the homepage title empty to use the site title
title: ''
summary: ''
date: 2026-12-29
type: landing

sections:
  - block: resume-intro
    content:
      # Perfil definido en data/authors/me.yaml + data/es/authors/me.yaml
      username: me
      text: ''
      button:
        text: Descargar CV
        url: uploads/CV_DiegoSoutoCatoira.pdf
      headings:
        about: Presentación
    design:
      background:
        gradient_mesh:
          enable: true
      name:
        size: md
      avatar:
        size: medium
        shape: circle
  - block: stats
    id: impact
    content:
      title: Impacto en cifras
      text: Adopción corporativa de IA, estrategia tecnológica y ejecución de un vistazo
      items:
        - statistic: "4500+"
          description: Usuarios del programa de adopción de IA corporativa
          sub_metric: En varias compañías y países
          icon: hero/user-group
        - statistic: "30+"
          description: Agentes de IA a medida
          sub_metric: Más de 20 MCPs y 3 copilotos
          icon: hero/cpu-chip
        - statistic: "100+"
          description: Partners tecnológicos gestionados
          sub_metric: Alianzas y evaluación de productos
          icon: hero/building-office
        - statistic: "20+"
          description: Años en el sector TI
          sub_metric: De programador a gerente de proyectos y estrategia tecnológica
          icon: hero/calendar-days
    design:
      layout: cards
  - block: markdown
    id: about
    content:
      title: ''
      subtitle: ''
      text: |-
        Actualmente soy Responsable de Estrategia Tecnológica y partners dentro de la Dirección de Tecnología de Altia, estableciendo las líneas maestras para evolucionar y mantener a la vanguardia a más de 3000 profesionales. En particular, desde hace 2 años lidero los dos principales programas de adopción interna de IA generativa dentro de la compañía.

        En el pasado también he colaborado en otros ámbitos transversales: herramientas corporativas, responsable de formación, mejora de procesos, unidad de riesgos globales y, desde luego, gestionando proyectos TIC.

        Como gerente de proyectos, he trabajado durante más de 15 años en proyectos de todo tipo: consultoría, desarrollo de software, implantación de sistemas, soporte-mantenimiento,... dedicando ahora una parte importante de mi tiempo al asesoramiento, la preventa y la elaboración de propuestas de valor, y participando activamente en procesos y órganos de mejora interna de la compañía, tanto de calidad como tecnológicos o de estrategia.

        Siempre aprendiendo cosas nuevas e intentando transmitir a mis equipos valores de profesionalidad, responsabilidad y pasión por las cosas bien hechas.
    design:
      columns: '1'
  - block: portfolio
    id: projects
    content:
      title: Proyectos
      subtitle: Proyectos destacados liderados
      count: 0
      filters:
        folders:
          - projects
      buttons:
        - name: Todos
          tag: '*'
        - name: Smart cities
          tag: Smart cities
        - name: Admón electrónica
          tag: e-Admon
        - name: Tarjetas
          tag: Smart Cards
        - name: GIS
          tag: GIS
        - name: Analítica de datos
          tag: BI
        - name: Gestión de activos
          tag: GMAO
        - name: Interoperabilidad
          tag: SOA
        - name: Apps web
          tag: Apps web
        - name: Consultoría
          tag: Consultoría
        - name: Portales
          tag: CMS
        - name: Contenedores
          tag: Contenedores
        - name: Cloud
          tag: Cloud
        - name: IA
          tag: IA generativa
      default_button_index: 0
    design:
      columns: 3
      fallback_icon: code-bracket
  - block: resume-skills
    id: skills
    content:
      title: Competencias
      username: me
    design:
      columns: 2
  - block: resume-education
    id: education
    content:
      title: Formación
      username: me
  - block: resume-interests
    id: interests
    content:
      title: Intereses
      username: me
  - block: collection
    id: courses
    content:
      title: Cursos
      subtitle: Siempre aprendiendo algo nuevo
      text: ''
      count: 8
      filters:
        folders:
          - publications
    design:
      view: date-title-summary
  - block: collection
    id: talks
    content:
      title: Transmitiendo conocimiento
      subtitle: 'Formación impartida: workshops y cursos'
      text: ''
      count: 3
      filters:
        folders:
          - events
    design:
      view: article-grid
  - block: collection
    id: posts
    content:
      title: Artículos
      subtitle: Posts sobre temas de interés
      text: ''
      page_type: blog
      count: 4
      order: desc
    design:
      view: article-grid
  - block: contact-info
    id: contact
    content:
      title: Contacto
      subtitle: Contacta conmigo para cualquier cosa en la que pueda ayudar. Mejor por correo o por teléfono.
      connect_title: Contacto
      text: Estoy abierto a hablar de nuevos proyectos, oportunidades o, simplemente, a charlar.
      email: diego.souto@gmail.com
      phone: "(+34) 654598409"
      social:
        - icon: brands/linkedin
          url: https://www.linkedin.com/in/diegosouto
        - icon: brands/github
          url: https://github.com/diegosc78
      prospective:
        title: Agendar una reunión
        text: Reserva un hueco directamente en mi calendario.
        button:
          text: Ver disponibilidad
          url: https://calendly.com/diegosouto
      show_form: false
---
