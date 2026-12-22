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

<figure class="cs-figure">
<svg viewBox="0 0 460 250" width="100%" role="img" aria-labelledby="fea-label-title" style="max-width:460px;font-family:inherit"><title id="fea-label-title">The approval label before and after. Before, it was styled in five places, so its colour, text colour, padding and corners differ on the homepage, search, listing, detail and subscription pages. After, one component is used on every page and looks the same everywhere.</title><defs><marker id="fea-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--fg-muted)"/></marker></defs><text x="10" y="18" style="fill:var(--fg);font-size:13px;font-weight:600">Before: styled in five places</text><rect x="11.0" y="41.0" width="78" height="22" rx="11" style="fill:var(--accent);"/><text x="50" y="56.3" text-anchor="middle" style="fill:var(--accent-fg);font-size:12px;font-weight:600">Approved</text><text x="50" y="84" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Homepage</text><rect x="105.0" y="43.0" width="70" height="18" rx="3" style="fill:var(--accent);"/><text x="140" y="56.0" text-anchor="middle" style="fill:var(--fg);font-size:11px;font-weight:600">Approved</text><text x="140" y="84" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Search</text><rect x="188.0" y="39.0" width="84" height="26" rx="13" style="fill:none;stroke:var(--accent);"/><text x="230" y="56.3" text-anchor="middle" style="fill:var(--accent);font-size:12px;font-weight:600">Approved</text><text x="230" y="84" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Listing</text><rect x="276.0" y="41.0" width="88" height="22" rx="0" style="fill:var(--accent);"/><text x="320" y="56.0" text-anchor="middle" style="fill:var(--accent-fg);font-size:11px;font-weight:400">Approved</text><text x="320" y="84" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Detail page</text><rect x="372.0" y="42.0" width="76" height="20" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong);"/><text x="410" y="56.3" text-anchor="middle" style="fill:var(--fg);font-size:12px;font-weight:600">Approved</text><text x="410" y="84" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Subscriptions</text><line x1="230" y1="100" x2="230" y2="134" style="stroke:var(--fg-muted)" marker-end="url(#fea-arrow)"/><text x="10" y="160" style="fill:var(--fg);font-size:13px;font-weight:600">After: one component, used everywhere</text><rect x="11.0" y="183.0" width="78" height="22" rx="11" style="fill:var(--accent);"/><text x="50" y="198.3" text-anchor="middle" style="fill:var(--accent-fg);font-size:12px;font-weight:600">Approved</text><text x="50" y="226" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Homepage</text><rect x="101.0" y="183.0" width="78" height="22" rx="11" style="fill:var(--accent);"/><text x="140" y="198.3" text-anchor="middle" style="fill:var(--accent-fg);font-size:12px;font-weight:600">Approved</text><text x="140" y="226" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Search</text><rect x="191.0" y="183.0" width="78" height="22" rx="11" style="fill:var(--accent);"/><text x="230" y="198.3" text-anchor="middle" style="fill:var(--accent-fg);font-size:12px;font-weight:600">Approved</text><text x="230" y="226" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Listing</text><rect x="281.0" y="183.0" width="78" height="22" rx="11" style="fill:var(--accent);"/><text x="320" y="198.3" text-anchor="middle" style="fill:var(--accent-fg);font-size:12px;font-weight:600">Approved</text><text x="320" y="226" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Detail page</text><rect x="371.0" y="183.0" width="78" height="22" rx="11" style="fill:var(--accent);"/><text x="410" y="198.3" text-anchor="middle" style="fill:var(--accent-fg);font-size:12px;font-weight:600">Approved</text><text x="410" y="226" style="fill:var(--fg-muted);font-size:11px;text-anchor:middle">Subscriptions</text></svg>
<figcaption>The approval label, redrawn with made-up pages. Before, every page had its own version. After, there's one, and changing it changes it everywhere.</figcaption>
</figure>

The obvious fix was to rebuild the whole product in Figma and hand that over. I decided against it. The live site had drifted away from every Figma file before, and a full redesign in Figma would likely go the same way, out of date before it shipped. So the source of truth goes in the code instead. Each component gets one definition, used everywhere and changed in one place. There's one kind of button, and nobody makes a new one. Figma stays for exploring ideas.

## Moving to the design system as one designer

Fidelity has a company-wide design system, FDS, run by another team. The product still uses an older one. At the simplest level, blue becomes green, with new type and new components.

My first try, about a year ago, went the usual way. I learned FDS and gave the developers designs, and they started using FDS's coded components. It went slowly, other work came first and it stalled. The product kept looking the old way.

This winter I came back to it with a second question attached. With AI in the picture, what's the best way to get a design to the developers? Today they paste screenshots of Figma into Copilot, and tools that connect Figma straight to code aren't available to us. I tried a few answers, from lightest to heaviest:

- Figma Make. It was a bit better, and the developers liked it, but I wasn't sure it would stretch to the whole product.
- A simple coded prototype. I'd design in Figma, rebuild it in VS Code and hand that over as a sharper reference.
- Doing it myself, in the real code.

I went with the far end, but kept it safe. I copied the product's repo and I'm building a new front end on top of it in FDS, in VS Code with Copilot. Because it sits on the real code, it works the way the product actually works, so there's much less for the developers to translate. I don't expect my code to go straight into production. At the least, it's the most exact reference they've had.

<figure class="cs-figure">
<svg viewBox="0 0 480 314" width="100%" role="img" aria-labelledby="fea-handoff-title" style="max-width:480px;font-family:inherit"><title id="fea-handoff-title">Ways a design can reach the developers, from lightest to heaviest: a screenshot of Figma pasted into Copilot, which is how it works today; Figma Make; a coded prototype rebuilt in VS Code; and a front end in the new design system built on a copy of the real code, which is what I am trying.</title><defs><marker id="fea-arrow2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--fg-muted)"/></marker></defs><rect x="10" y="10" width="404" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="33" style="fill:var(--fg);font-size:14px;font-weight:600">Screenshot of Figma</text><text x="24" y="52" style="fill:var(--fg-muted);font-size:12px">Pasted into Copilot. How it works today.</text><line x1="212" y1="64" x2="212" y2="86" style="stroke:var(--fg-muted)" marker-end="url(#fea-arrow2)"/><rect x="10" y="90" width="404" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="113" style="fill:var(--fg);font-size:14px;font-weight:600">Figma Make</text><text x="24" y="132" style="fill:var(--fg-muted);font-size:12px">A bit better. Hard to stretch to the whole product.</text><line x1="212" y1="144" x2="212" y2="166" style="stroke:var(--fg-muted)" marker-end="url(#fea-arrow2)"/><rect x="10" y="170" width="404" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="193" style="fill:var(--fg);font-size:14px;font-weight:600">Coded prototype</text><text x="24" y="212" style="fill:var(--fg-muted);font-size:12px">Designed in Figma, rebuilt in VS Code.</text><line x1="212" y1="224" x2="212" y2="246" style="stroke:var(--fg-muted)" marker-end="url(#fea-arrow2)"/><rect x="10" y="250" width="404" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--accent);stroke-width:2"/><text x="24" y="273" style="fill:var(--accent);font-size:14px;font-weight:600">Front end on the real code</text><text x="24" y="292" style="fill:var(--fg-muted);font-size:12px">FDS, built in a copy of the repo. What I'm trying.</text><line x1="436" y1="16" x2="436" y2="298" style="stroke:var(--fg-muted)" marker-end="url(#fea-arrow2)"/><text x="0" y="0" transform="translate(456 157) rotate(90)" text-anchor="middle" style="fill:var(--fg-muted);font-size:12px">closer to the real product</text></svg>
<figcaption>The ways I tried getting a design to the developers, from lightest to heaviest. Redrawn, and simplified.</figcaption>
</figure>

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
