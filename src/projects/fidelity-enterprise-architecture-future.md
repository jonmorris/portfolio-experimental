---
title: "Demystifying enterprise architecture"
name: "Fidelity Enterprise Architecture"
type: case-study
year: 2026
displayYear: "2025-2026"
sortYear: 2026
role: "Principal UX Designer"
skills: ["Product Strategy", "UX Design", "UI Design", "Information Architecture", "Design Systems"]
summary: "An internal tool that tells people across Fidelity which technologies they're allowed to use. I'm the only designer on it, and I'm moving its whole UI onto Fidelity's design system myself, in code, with AI."
order: 0
permalink: false
eleventyExcludeFromCollections: true
---
<!--
UNPUBLISHED DRAFT (permalink: false). The "six months on" version of the Fidelity case study,
agreed 2026-12-22. Swap it in for fidelity-enterprise-architecture.md only once the work has
shipped, and fill every [[placeholder]] with what actually happened. Don't publish it with
placeholders, and don't fill them with targets.
-->


Before a team at Fidelity uses a piece of technology, someone has to check whether it's approved. This internal tool is where they check. It maps the company's technology by capability and shows whether each tool is approved.

I joined in July 2025 as the only designer on it. What I found was a product with no source of truth for its UI. Pages had been designed on top of screenshots of other pages, until no two looked quite alike. My job, as it's turned out, is to give it one. That meant moving the whole product onto Fidelity's company-wide design system, and doing a lot of that work myself, in code.

The product is internal and confidential, so there are no real screens here. The diagrams are redrawn with made-up labels.

## My role

I own the UI and interaction design across the whole product, and more and more I'm working in the code too. I sit between the product team and the developers.

I started with three development teams. That's now one, and a full-time researcher joined me around July 2026.

## No source of truth

Before I arrived, the product was designed fast. When a change didn't exist in Figma, the designer took a screenshot of the live site, designed on top of it and handed that over. It kept up with an agile team, but nothing tied one page to the next. Figma stopped matching the product, and there was never a design system holding it together.

You can see it in the pages. Listing pages look different depending on the category. Detail pages each differ in their own way, because new requirements went wherever there was room.

I couldn't stop and fix it at first. The team needed designs at the same speed, so for most of my first year I worked the same way.

The clearest example is the small label that says whether you're allowed to use something. On most pages it's the most important thing there. When I tried changing it in the code, I found it was styled in five different places, so its text colour and padding changed from page to page.

[[Diagram: the approval label as it appears in five places, then as one component. Redrawn, made-up labels.]]

The obvious fix was to rebuild the whole product in Figma and hand that over. I decided against it. The live site had drifted away from every Figma file before, and a full redesign in Figma would likely go the same way, out of date before it shipped. So the source of truth goes in the code instead. Each component gets one definition, used everywhere and changed in one place. There's one kind of button, and nobody makes a new one. Figma stays for exploring ideas.

## Moving to the design system as one designer

Fidelity has a company-wide design system, FDS, run by another team. The product still uses an older one. At the simplest level, blue becomes green, with new type and new components.

My first try, about a year ago, went the usual way. I learned FDS and gave the developers designs, and they started using FDS's coded components. It went slowly, other work came first and it stalled. The product kept looking the old way.

This winter I came back to it with a second question attached. With AI in the picture, what's the best way to get a design to the developers? Today they paste screenshots of Figma into Copilot, and tools that connect Figma straight to code aren't available to us. I tried a few answers, from lightest to heaviest:

- Figma Make. It was a bit better, and the developers liked it, but I wasn't sure it would stretch to the whole product.
- A simple coded prototype. I'd design in Figma, rebuild it in VS Code and hand that over as a sharper reference.
- Doing it myself, in the real code.

I went with the far end, but kept it safe. I copied the product's repo and I'm building a new front end on top of it in FDS, in VS Code with Copilot. Because it sits on the real code, it works the way the product actually works, so there's much less for the developers to translate. I don't expect my code to go straight into production. At the least, it's the most exact reference they've had.

[[Diagram: the ways a design can reach the developers, from a screenshot to a front end built on the real code.]]

The timing made it cheap to try. The end of the year is quiet, with a code freeze, and I'd finally got access to the code. About 16 hours in, I have the page templates and a good likeness of the whole site in FDS. There's a lot of refining still to do. If it fails, we learn what not to do. If it works, it could change how design gets to the developers.

The open question is whether the developers take to it. If they do, the next step is working in the real repo on feature branches. I'd make each UI change with whatever tool fits, and the developers would take it from there to production.

## Where it stands

As of [[month and year]]:

- [[How far the FDS front end got: built, adopted by the developers, merged, or dropped, and why.]]
- [[Whether UI changes now reach the developers as feature branches, and how that's gone.]]
- [[Detail pages, homepage and search results: what shipped.]]
- [[What the researcher's work showed, and what it changed.]]

[[What changed, with real numbers if there are any: for example, whether the approval label is now one component everywhere, and how many page layouts were consolidated.]]

## What I'd do differently

In the fall of my first year I proposed a full redesign. I said it would take six months, which was honest at the time, since I had to fit it around everything else I was doing. We went with small agile changes instead.

Looking back, I'd have built the redesign first and shown it, instead of asking. Even an unfinished version would have been easier to sell than a six-month estimate, and most of the work would already be done. It would still have needed iterating, of course. Now that I'm more established, and with AI in the mix, I think I could do it a lot faster.
