---
date: 2026-12-19
slug: building-a-reusable-design-system
tags:
    - Design systems
    - React
    - Storybook
    - Claude Code
hide:
    - toc
description: "How I built a reusable, accessible design system as a solo engineer working with an AI agent, and what I learned."
---

# Building a _reusable_ design system

If you're an engineer with ADHD, like me, you'll understand the need to constantly build new things. I love building applications, and I'm passionate about clean, intuitive, accessible user experiences. So many ideas led to so many apps, and I found myself rebuilding the same basic components in every repository. It was time to build my own reusable design system.

Each app had its own copy of every component, and of every fix. Now, a brand change, a theme fix or an accessibility fix is made once and reaches every app.

This post covers how I built it, how I keep it consistent, how I keep the costs down, and what I learned.

## What it had to do

Before starting on the exciting stuff, I outlined a number of constraints:

- **Accessible from the start:** WCAG 2.2 AA for every component.
- **Works with every stack I use:** I experiment with different front-end technologies regularly, so the same library had to work in my plain React single-page apps and in my Next.js apps with React Server Components.
- **A theme for each app:** Each app sets its own brand colours and font, in light and dark, without forking anything.
- **Light on the page:** One of my apps is a public site, where the first load matters most, so the design system had to keep what each page downloads small.
- **Low running costs:** It's a personal project, so it had to stay within the plans I already pay for.
- **Never break an app's build:** A lint, type or test problem in the shared code is caught in the design system's own pipeline, not in an app's.

## Decide first, then build

I'm a solo engineer, but I still felt it was important to record every significant choice before I built on it. It gives me a history of what I decided and why, for the inevitable moment I enter the AI void. Agentic workflows let us work faster than ever, and it's easy to get lost in the flow: the reasoning behind last month's decision, or even yesterday's, becomes a distant memory, and you find yourself rehashing choices you've already made.

Each decision record is short: the context, the options I considered, what I chose and why, and what it makes easier or harder.

!!! tip

    Write your first decision records before a single component exists. Rules are cheap to set before anything depends on them, and expensive afterwards!

Here are a few examples of the kind of decisions I recorded:

- **Which props does a component accept?** A fixed, named list, and a component's type doesn't extend the native element's props. The type is the API, so a change to the type is a change to the contract.
- **Where does a control's accessible name come from?** Every control takes a required `label`, and throws an error if it's empty. An icon-only button sets `hideLabel`, which keeps the label for screen readers. There's no `ariaLabel` prop, so the visible text and the accessible name can't drift apart.
- **When should an element be split from one component into two?** If a flag would change the value type, the events or the keyboard behaviour, it's two components, such as `Select` and `MultiSelect`. Otherwise it's one component, such as a single `Button` that can be icon-only.

## The stack

The stack was one of the biggest decisions. I spent a lot of time researching, investigating and, of course, documenting it.

- **React 19 and TypeScript:** Each app provides its own copy of React, so it never loads two, and TypeScript catches mistakes in how a component is used before the code runs.
- **Vite:** It builds each component with its own import path, so an app only downloads the components it uses.
- **pen.dev:** Designs kept in the same repository as the code.
- **A theme of CSS custom properties:** Each app's own brand colours and font, with contrast checked at build time.
- **Base UI with CSS Modules in SCSS:** Accessible behaviour with no styling of its own, and styles compiled at build time.
- **Storybook with Chromatic:** Every component documented and tested in one place, with visual changes shown before I merge.
- **Vitest and Playwright:** Every story runs as a test in real browsers.
- **GitHub Packages:** My packages stay private and live right next to the code.
- **Shared ESLint and Prettier configs:** My code rules and formatting are set once and reach every app.

### Designs: pen.dev

I am no designer, but years of collaboration with UX colleagues have taught me the importance of detailed design specifications, and working with agents has only reinforced it. A detailed design gives an agent the context to get a component right far more often, without me filling in the gaps over several rounds.

I wanted a tool that let me design quickly with an agent, right alongside my code. I considered Figma first. It's really good for building designs by hand, and its interface is thoughtfully made for that. But I've spent years building interfaces to a specification, not designing them from the ground up. I found the learning curve steep, and its AI tools less intuitive than pen.dev's.

So I chose [pen.dev](https://pen.dev), with Claude Code connected to it. It's designed to work with an agent: I direct the changes and review them as they land in pen.dev's editor inside VS Code, which makes for a very quick loop.

The design library is one file, kept in the repository alongside the theme and components. It's also published as part of the design system package, so my apps can import its components and use them when I design the apps themselves. And because my designs are in source control, I have their full history.

!!! warning "The catch"

    Reviewing changes in a pull request is hard. With only eight pages, the library is already over 18,300 lines of JSON. GitHub won't load a diff that size, and as far as I'm aware there's no integration that shows the rendered designs instead, so a design change is much harder to review than a code change. I'm working on a spike, a time-boxed experiment, to add a visual check to pull requests, so watch this space.

The most useful piece is a small script. It writes every theme value into the library as a design variable, and a unit test fails if the library and the theme ever disagree. The design library's theme values can't drift from the code without a failing test saying so.

<figure markdown="span" class="medium">
    ![The Stack page of the design library open in pen.dev's editor in VS Code, showing its foundation pages, layers and layout options](../../assets/design-system-pen-dev-view.png)
    <figcaption>The design library open in pen.dev's editor in VS Code.</figcaption>
</figure>

### Styling and theming: CSS Modules in SCSS, with CSS custom properties

I wanted each app to look like itself without me maintaining a fork for each one. Base UI components come with no styles, so I have complete styling freedom and no default theme to fight or override. Each of my components has its own stylesheet, compiled at build time and shipped within the package as one `components.css`. There are no runtime styles, so no styling library adds to what each page downloads, and apps don't need Sass.

Each app sets six brand colours for light and dark, all or nothing, plus an optional font. The design system owns everything else: about 25 groups of colour roles, a fixed type scale, spacing, radius, border widths and breakpoints.

Every role becomes a CSS custom property, such as `--palette-button-bg-primary`, and dark mode is a `data-mode="dark"` attribute on the page. Roles that sit on a brand colour, such as the text on a primary button, are calculated rather than chosen: whichever of a near-white and a near-black contrasts more.

<figure markdown="span" class="pair">
    ![The default light palette: brand colours and colour roles for text, dividers, backgrounds and focus](../../assets/design-system-theme-light.png)
    ![The default dark palette: the same brand colours and colour roles, adjusted for a dark page](../../assets/design-system-theme-dark.png)
    <figcaption>The default theme's brand colours and colour roles, in light and dark.</figcaption>
</figure>

Component styles take every value from the theme's Sass helpers, such as `theme.palette()` and `theme.spacing()`. An unknown name fails the Sass build, so a typo can't ship. The only literal values allowed are sizes the element owns, such as a 44-pixel minimum tap target. A unit test fails if a hex colour appears in any component stylesheet, so nothing can bypass the palette, and a re-skin changes only the theme.

### Components: Base UI

I compared wrapping Material UI, React Aria and Base UI. All three provide solid foundations for common web elements and how they behave.

I've used Material UI at work for a couple of years, but wrapping it would have put a runtime styling library, and its server-rendering setup, into every app. I wanted the design system to stay light.

React Aria was a much closer call. I tested React Aria and Base UI with NVDA, a free screen reader for Windows, and they came out level. Base UI won because its API is much closer to Material UI's, which I already know well, and it's built by the MUI team.

Base UI has a wide range of components ready to go out of the box, with no runtime styling. It handles keyboard navigation, focus management and screen reader support, which are hard to get right from scratch and key to my goal of WCAG 2.2 AA. It doesn't do everything: accessible names, contrast and layout are still up to me, which is where the theming above and the testing below come in.

### Testing: Storybook stories in real browsers, with Vitest and Playwright

For testing, I worked through three questions: what to test, where the tests run, and where they live.

**What to test:** Every component is tested for how it behaves: what a user can reach, press and type, and what the component announces and does in return. axe, an automated accessibility checker, scans every component against WCAG 2.2 AA. Chromatic takes screenshots of the stories most likely to show a visual break, in light and dark. Screen readers, touch and 200% text size still need a person, so I test those by hand against written test scripts.

**Where the tests run:** A simulated browser such as jsdom is fast, but it can't do real focus, pointer events or positioning, and Base UI relies on all three. Most of my tests would have ended up in a real browser anyway, so every component test runs in one.

**Where they live:** The setup I'm used to is a `Button.test.tsx` beside `Button.stories.tsx`, but Storybook can already run stories as tests, so I use that rather than maintaining a second set of files. Storybook's Vitest addon runs every story in real browsers through Playwright, so each state is set up once and serves as the documentation, the snapshot and the test. A new story gets the accessibility checks the moment it exists. Tests find controls by their role and label, the way a screen reader does, so a control without a proper name fails its test. Anything a story can't express, such as a component throwing an error when its `label` is empty, still goes in a `Button.test.tsx`.

Each component's stories also hold its documentation, a playground with controls for every prop, and guidance on when to use it. I configured Storybook's toolbar to switch between light and dark, list viewports from the theme's own breakpoints, and enlarge text to 200%, so I can check WCAG's text resizing in a couple of clicks.

!!! warning "The downsides"

    Real browsers are slower than a simulated one, and my tests depend on Storybook's story format, so moving away from Storybook would mean rewriting them.

#### A theme that checks its own contrast

Some checks run before a component even renders, and the one I'd recommend most is that the theme checks its own contrast. It lists every foreground and background pairing it uses, and building a theme that fails any of them throws an error listing every failure.

An app that picks a brand colour with poor contrast finds out at build time, with the exact pair to fix, rather than from an accessibility audit months later. The design system's own defaults go through the same check.

The implementation is quite simple. Each pairing in the list has a minimum: 4.5:1 for text and 3:1 for borders and icons, both from WCAG, plus my own 2:1 for dark-mode surfaces such as cards. The check uses the WCAG contrast formula, with no library, and runs on both palettes every time a theme is built.

!!! warning "The catch"

    It only checks the pairings it's given, so adding a new one to the list is part of building a component.

## Keeping it consistent

Every component should be built and checked the same way, whether I write it or Claude Code does, with me directing the work and reviewing what comes back. That only works if "done" is written down.

### Quality: guides and checks

Alongside the decision records, the repository has two guides, one for building a component and one for testing it, with every rule linked to the decision record behind it. I wrote them for myself, but they work just as well for an agent. When Claude Code builds a component, it works from the same guides I do, and its work goes through exactly the same checks as mine. When I review it, I check it against the guides rather than against whatever I happen to remember that day.

Not every rule was planned up front. Most came from reviewing stories and noticing something that looked complete but wasn't:

- **A story that exposed a real bug:** A Grid spacing story looked wrong, and the cause turned out to be in my Stack layout component: items in a row weren't stretching to the height of the tallest one.
- **Stories with only short text:** A layout looks fine with short labels and breaks with real content, so stories now include long text and a case that runs out of space.
- **Controls that did nothing:** Some stories showed a controls panel that couldn't change what was on screen, so controls are now off by default, and each story turns on only the ones that change what it shows.

Each time, I added the fix to the guide as a rule, so the next component starts from it.

The guides say what the rules are, and CI enforces the ones a machine can check. `main` only accepts a pull request once two checks pass:

- **verify:** Linting, formatting, type checks, unit tests, the build, a strict build of the docs, and a check that every changed package has a changeset, a short note describing the change for the changelog.
- **story tests:** Every story run as a test, including its accessibility scan, so an accessibility violation blocks the merge just like a broken test.

Chromatic adds a third check of its own: a visual change waits until I've approved it. This is how I meet my "never break an app's build" constraint: a problem is caught here, before it can reach an app.

### Releases: GitHub Packages

Each app upgrades on its own schedule, so every release has to tell it exactly what has changed.

- **Private packages on GitHub Packages:** Apps install exact versions, and Dependabot opens a pull request in each app when a new release comes out.
- **A changeset with every change:** I use Changesets, and CI fails a pull request that changes a package without one, so every release has a changelog written as the work happens.
- **I open the release myself:** I don't leave the release pull request to a bot, and it doesn't merge until the manual screen reader, touch and text size tests for each changed component have passed.
- **Versioning by what an app has to do:** Removing or renaming anything, or changing a type, default, element, role or keyboard behaviour, is a major release. Anything new, or a deliberate visual change, is a minor release. A fix back to documented behaviour is a patch.

## Looking back

### Keeping costs low: free tiers and the hardware I already have

Beyond the GitHub and Claude plans I already pay for, everything runs on free tiers and the hardware I already own, and that shaped more of my decisions than I expected.

Chromatic's free plan covers 5,000 snapshots a month, which sounds like plenty until every story is recorded in light and dark on every pull request. So snapshots are off unless a story opts in, and each build only records the stories a change affects. Chromatic can run accessibility scans too, but it bills each one as a snapshot, so axe runs in my own tests instead, as part of a CI run that happens anyway.

Pull requests run the tests in Chromium only, and I save the three-browser run for releases. Screen reader tests can be automated, but they need Windows or macOS CI machines, which cost roughly twice and ten times as much per minute as Linux, respectively. NVDA is free, so I run those tests myself before each release.

With a budget, I'd do a few things differently. A paid Chromatic plan would let me use more of its tools, not just snapshots. A paid pen.dev plan would lift the free tier's limits, which at the time of writing are five days of MCP usage and 25 image credits a month, so I could generate many more images for visual checks. And I'd automate the screen reader tests rather than running them by hand.

### What I learned

**A decision is never final.** My original plan was to use Material UI in all my apps. Exploring the alternatives turned that into a design system of my own that doesn't use Material UI at all. Other decisions changed as I learned more too, and the records made that easy: I could see exactly what each choice was based on, and what had changed since. Don't tie yourself to one way of doing things.

**Working with an agent makes documentation more valuable, not less.** Design specifications, decision records and guides were always good practice. With an agent, they're the difference between getting what I asked for and correcting it over several rounds.

**It doesn't have to be perfect.** Most of my rules came from noticing something that looked finished but wasn't. Build it, look at it properly, learn, and improve it.

Next up is that visual check for design pull requests. If you've solved it already, I'd love to hear how.
