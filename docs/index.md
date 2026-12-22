---
template: home.html
description: "Amy Gray is a full-stack Lead Engineer who loves building intuitive, accessible products."
hide:
    - navigation
    - toc
skills:
    - name: "Front end"
      text: "I enjoy building the parts people use, and I like to keep them simple, with the clever logic in the back end. I build customer-facing features, from design systems and components up to routing, data fetching and the types that hold them together."
      tags:
          - "React"
          - "Next.js"
          - "TypeScript"
          - "Material UI"
          - "Storybook"
          - "Figma"
          - "Design systems"
    - name: "Back end"
      text: "I build APIs in .NET and TypeScript. I want them to be clear and predictable for the developers using them, even when there's a legacy database behind them that can't be changed."
      tags:
          - ".NET"
          - "C#"
          - "TypeScript"
          - "Hono"
          - "REST APIs"
          - "Azure"
          - "Terraform"
    - name: "Working with AI agents"
      text: "I use Claude Code every day. I tell it what to build, point out what's wrong and steer how it fixes it. I write the specifications, technical designs and decision records first, so engineers and agents work from the same written context."
      tags:
          - "Claude Code"
          - "Agentic workflows"
          - "Decision records"
          - "pen.dev"
          - "Cloudflare Workers"
    - name: "Quality"
      text: "I write tests at the right level, including Playwright automation, and use CI as a quality gate."
      tags:
          - "Jest"
          - "Playwright"
          - "CI/CD"
          - "Infrastructure as code"
    - name: "Product and UX"
      text: "I enjoy turning a vague problem into a backlog the team can start on tomorrow: user needs first, then stories small enough to release on their own."
      tags:
          - "Working with Product and UX"
          - "Requirements"
          - "Agile"
    - name: "Accessibility"
      text: "I build accessibly from the start, so it's part of the design rather than a fix at the end."
      tags:
          - "WCAG 2.2 AA"
          - "Semantic HTML"
          - "Keyboard and screen-reader testing"
roles:
    - title: "Lead Engineer"
      place: "AM (Adam Matthew Digital)"
      dates: "Nov 2023 – present"
      product: "Quartex: a multi-tenant platform that lets libraries, archives and museums put their digitised collections in front of the world."
      bullets:
          - "I lead a cross-disciplinary team of engineers, testers, UX specialists and product managers. The team was newly formed when I joined. I helped recruit our QA engineer and apprentices, and we're now shipping the Quartex rewrite."
          - "I split my time between leading people, staying hands-on in the code and planning delivery, so the team's effort lines up with what the business needs."
          - "I'm one of the lead engineers on the Quartex rewrite. I owned the front end for the first twelve months and now work across the whole stack. We run old and new side by side, so customers get the improvements page by page, including changes to meet WCAG 2.1 AA."
          - "I supported moving the front end, databases and APIs to Azure, using Container Apps, Table Storage, Terraform and GitHub Actions."
          - "Legacy platforms rarely come with complete documentation. I work with colleagues across disciplines to find out how the system behaves today, before we define what it should do next."
          - "With our UX designer, I defined an internal design system, then turned it into a customisable React theme wrapper, so Figma designs become components without a translation step."
          - "I worked with UX and engineering colleagues to triage the issues from an accessibility audit, then led the team that fixed them. That took our platform from 50% to 67% of criteria fully supported in its VPAT, a report on how well a product meets accessibility standards."
    - title: "Software Engineer"
      place: "FundApps"
      dates: "Nov 2022 – Nov 2023"
      product: "Compliance software that keeps asset managers, hedge funds and banks on the right side of regulators in over 100 jurisdictions."
      bullets:
          - "I built customer-facing features in React and TypeScript, with the .NET APIs behind them."
          - "Regulatory software is where I learned that a test suite is a feature, not overhead. We used Jest, React Testing Library and Selenium."
          - "I worked across teams to turn feature requests into specifications the team could build from."
    - title: "Software Engineer"
      place: "Nationwide Building Society"
      dates: "Mar 2022 – Nov 2022"
      product: "Internal systems for the mortgage teams, making applications quicker for colleagues and members."
      bullets:
          - "I made the case for paying down technical debt on an internal React app, and upgraded its tooling and tests while I was in there."
          - "I sat with the product owner, scrum master and the people who used it every day, then turned what we learned into a backlog of epics and stories."
          - "I was feature lead on a new work-management system, front to back: React, Bootstrap and TypeScript on .NET Core APIs."
    - title: "Full Stack Developer"
      place: "Good Energy"
      dates: "May 2020 – Dec 2021"
      product: "The systems behind Feed-in Tariff payment calculations for a renewable energy supplier."
      bullets:
          - "I built new tools for the Feed-in Tariff scheme that replaced manual spreadsheet work for the administration team."
          - "As feature lead I gathered requirements with product owners and analysts, wrote the epics and stories, and led refinement."
          - "I shipped in React, Redux, TypeScript and .NET Core through Azure Pipelines."
    - title: "Developer"
      place: "dc-activ"
      dates: "Oct 2019 – May 2020"
      product: "A new product management system acting as the API across the business's tools."
      bullets:
          - "I built and tested features in Vue.js and ASP.NET Core, and investigated bugs directly with the people hitting them."
          - "I wrote the documentation and did the support, so I know what happens to a feature after it ships."
    - title: "C# Developer"
      place: "Fleet Service GB"
      dates: "Feb 2018 – Sep 2019"
      product: "Internal systems that let the support team act as an extension of clients' own fleet departments."
      bullets:
          - "I owned a new API with external providers end to end: requirements, stories, build, documentation and user training."
          - "It let users organise vehicle rentals without a member of staff in the loop, in .NET MVC, Entity Framework, NUnit and SQL."
    - title: "Junior .NET Developer"
      place: "Clever Digit Media"
      dates: "Oct 2017 – Jan 2018"
      product: "Web applications in C#, .NET MVC and SQL."
      bullets:
          - "I built and maintained features on client web applications in C#, .NET MVC and SQL."
    - title: "Account Executive to Junior Developer"
      place: "TeamHaven"
      dates: "Nov 2011 – Sep 2017"
      product: "A SaaS company with web and mobile apps for field teams. I started in client services and left as a developer."
      bullets:
          - "I was the day-to-day contact for some of our largest clients."
          - "From 2013, I wrote custom client reports, tested the Android and iOS apps with the mobile team, redesigned the feature request process and trained the account managers to gather requirements."
          - "In 2015, a trainee developer role was created for me, and I became a junior developer after that. I already understood the product, so I could focus on how things were built."
projects:
    - name: "Design system package"
      status: "In progress"
      text: "I kept rebuilding the same basic components in every app, so I'm building my own reusable design system in React."
      post: "building-a-reusable-design-system"
    - name: "Move Maker"
      status: "Building the first version"
      text: "An app to help me through a home move, with tasks, inventory and documents in one place."
    - name: "PetFolio"
      status: "Research and design"
      text: "I've seen the problems from both sides: as a pet owner, and as a shelter volunteer using the shelter's systems. PetFolio is my idea for one product that works for both."
answers:
    - heading: "What I value"
      points:
          - name: "Respect"
            text: "I treat people with kindness and fairness, and I look for the value in each person."
          - name: "Feeling safe to speak up"
            text: "People do their best work when they can be themselves and ask anything."
          - name: "Growth"
            text: "I'm curious and always learning, and I like helping the people around me grow too."
          - name: "Quality"
            text: "What we ship should work well, be accessible and be useful to the people using it."
          - name: "Progress over perfection"
            text: "I'd rather ship in small slices that people can use sooner, and stop what isn't working, than wait for perfect."
    - heading: "How I got into engineering"
      paragraphs:
          - "I started in client services in 2011 and worked my way into engineering from there."
          - "I joined TeamHaven in client services, so I sat between customers and the product every day. I then moved into requirements and testing, working directly with the web and mobile engineers. That's where I learned to write down what a feature should do before anyone builds it, and to find out quickly when it doesn't."
          - "I started learning to code on the job so I could understand what I was specifying, and in 2015 a trainee developer role was created for me."
          - "Someone invested in me, so I try to do the same. I've supported apprentices into engineering, and I use pairing and code review to help people grow."
    - heading: "How I lead and mentor"
      paragraphs:
          - "Getting to know the people I work with comes first. I want to understand where someone is coming from before I decide what they need from me."
          - "Every question counts, and when something goes wrong, we look at what happened without blaming anyone."
          - "I mentor junior engineers and apprentices, and I try to match the work I hand over to what each person wants to get better at."
    - heading: "How I make decisions"
      paragraphs:
          - "I look for the solution that's right for the job now, which isn't always the perfect one. I weigh up what each option costs against what it gives us, and I'm comfortable choosing something good that we can ship and improve."
          - "For bigger decisions, I like to involve people early. I'll run a design session to explore the options, or write a request for comments (RFC) so everyone has time to think and respond. People often spot something I haven't, and the solution is better for it."
          - "Once we've settled on an approach, I record it in an architecture decision record (ADR): what we chose, why, and what it makes easier or harder. A decision is never final, so if things change, we can see what it was based on and think again."
    - heading: "How I work with product"
      paragraphs:
          - "I started out customer facing, not in engineering. I was the day-to-day contact for some of TeamHaven's largest clients, then gathered requirements and tested what we built."
          - "That still shapes how I work. I want to know who has the problem and what they're trying to do before we talk about solutions. Then I work with Product and UX to break it into stories that can each be built, tested and released on their own."
          - "I've also completed the Agile Project Manager Skills Bootcamp (OpenClassrooms, 2023), which gave me the vocabulary product managers use and a better understanding of the trade-offs they make."
    - heading: "How I work with AI agents"
      paragraphs:
          - "Working with an agent lets me move faster than ever, but I don't leave it to run unsupervised. I decide what gets built, I review what comes back, and I'm responsible for what ships."
          - "An agent follows the rules that are written down, not the ones I'd remember to mention. That's why I write the design and the decisions down before the code."
          - "In my personal projects I've set up a React single-page app and a Hono API on Cloudflare Workers, in one Nx monorepo with TypeScript types shared from end to end. I'm no designer, so I use pen.dev, connected to Claude Code inside VS Code, to work designs out before I build them. The design files live in the repository, and a unit test fails if the design library and the code theme disagree."
---

# I love building *intuitive, accessible* products.

I'm a full-stack engineer who turns ambiguous problems into simple software that works from end to end. The experience matters to me whoever it's for, whether that's someone using a page or a developer using an API. I work best in teams where product and engineering decide things together, and I like to stay close to the people who'll use what we ship.
