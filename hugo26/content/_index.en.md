---
# Leave the homepage title empty to use the site title
title: ''
summary: ''
date: 2026-12-29
type: landing

sections:
  - block: resume-intro
    content:
      # Profile defined in data/authors/me.yaml + data/en/authors/me.yaml
      username: me
      text: ''
      button:
        text: Download CV
        url: uploads/CV_DiegoSoutoCatoira.pdf
      headings:
        about: About me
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
      title: Impact in numbers
      text: Corporate AI adoption, technology strategy and delivery at a glance
      items:
        - statistic: "4500+"
          description: Users in the corporate AI adoption program
          sub_metric: Across several companies and countries
          icon: hero/user-group
        - statistic: "30+"
          description: Custom AI agents
          sub_metric: Plus 20+ MCPs and 3 copilots
          icon: hero/cpu-chip
        - statistic: "100+"
          description: Technology partners managed
          sub_metric: Alliances and product evaluations
          icon: hero/building-office
        - statistic: "20+"
          description: Years in IT
          sub_metric: From developer to program manager and technology strategy
          icon: hero/calendar-days
    design:
      layout: cards
  - block: markdown
    id: about
    content:
      title: ''
      subtitle: ''
      text: |-
        I am currently Technology Strategy and Partners Manager within Altia's Technology Directorate, setting the guidelines to keep more than 3,000 professionals at the forefront. For the past two years I have led the company's two main internal generative AI adoption programs.

        In the past I have also worked across other cross-cutting areas: corporate tools, training management, process improvement, the global risks unit and, of course, managing ICT projects.

        As a program manager I have spent more than 15 years on projects of every kind: consulting, software development, systems implementation, support and maintenance. Today I devote a significant part of my time to advisory work, pre-sales and building value propositions, and I take an active part in the company's internal improvement processes and bodies, in quality, technology and strategy alike.

        I am always learning new things and trying to instill in my teams the values of professionalism, responsibility and a passion for work well done.
    design:
      columns: '1'
  - block: portfolio
    id: projects
    content:
      title: Projects
      subtitle: Featured projects I have led
      count: 0
      filters:
        folders:
          - projects
      buttons:
        - name: All
          tag: '*'
        - name: Smart cities
          tag: Smart cities
        - name: e-Government
          tag: e-Government
        - name: Smart cards
          tag: Smart cards
        - name: GIS
          tag: GIS
        - name: Data analytics
          tag: BI
        - name: Asset management
          tag: CMMS
        - name: Interoperability
          tag: SOA
        - name: Web apps
          tag: Web apps
        - name: Consulting
          tag: Consulting
        - name: Portals
          tag: CMS
        - name: Containers
          tag: Containers
        - name: Cloud
          tag: Cloud
        - name: AI
          tag: Generative AI
      default_button_index: 0
    design:
      columns: 3
      fallback_icon: code-bracket
  - block: resume-skills
    id: skills
    content:
      title: Skills
      username: me
    design:
      columns: 2
  - block: resume-education
    id: education
    content:
      title: Education
      username: me
  - block: resume-interests
    id: interests
    content:
      title: Interests
      username: me
  - block: collection
    id: courses
    content:
      title: Courses
      subtitle: Always learning something new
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
      title: Sharing knowledge
      subtitle: 'Training delivered: workshops and courses'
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
      title: Articles
      subtitle: Posts on topics of interest
      text: ''
      page_type: blog
      count: 4
      order: desc
    design:
      view: article-grid
  - block: contact-info
    id: contact
    content:
      title: Contact
      subtitle: Get in touch for anything I can help with. Email or phone work best.
      connect_title: Contact
      text: I am always open to discussing new projects, opportunities or just having a chat.
      email: diego.souto@gmail.com
      phone: "(+34) 654598409"
      social:
        - icon: brands/linkedin
          url: https://www.linkedin.com/in/diegosouto
        - icon: brands/github
          url: https://github.com/diegosc78
      prospective:
        title: Book a meeting
        text: Book a slot directly in my calendar.
        button:
          text: See availability
          url: https://calendly.com/diegosouto
      show_form: false
---
