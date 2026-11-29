---
title: "A rulebook for everyone at the table"
name: "Cardboard Appendix"
type: case-study
year: 2026
displayYear: "2023-2026"
sortYear: 2026
role: "Founder & Designer"
link: "https://www.cardboardappendix.com"
skills: ["Product Strategy", "UX Design", "UI Design", "Information Architecture", "Content Design"]
summary: "A free library of official board game rules: searchable, cross-linked and readable on a phone. 20 games are live in beta."
order: 0
---

<figure class="cs-figure cs-figure--wide">
  <img src="/assets/cardboard-appendix/ca-indonesia-desktop.png" alt="Indonesia's rulebook on Cardboard Appendix at desktop width: an outline of sections on the left with 3. Mergers highlighted, the Mergers rules in the reading column, and previous and next cards on the right naming 2. Bid for Turn Order and 4. Acquisitions">
  <figcaption>Indonesia's rulebook on a desktop. The outline tracks where you are, and previous and next name the sections either side.</figcaption>
</figure>

A rulebook has two jobs. Before the game it teaches you, front to back. During the game it has to answer one question fast, and that's the job it's bad at. I designed [Cardboard Appendix](https://www.cardboardappendix.com) for the second one. That meant designing for a moment when attention belongs to the game, for trust, because one wrong word breaks it, and for scale, across rulebooks that are all laid out differently.

## My role

I own all of it: the product direction, the interaction design and information architecture, the agreements with publishers, and the process that gets each rulebook onto the site. It started in 2017 as teaching notes for my game group and became a proper site in 2023. I built the first versions by hand, a PHP site with every rulebook retyped. Now an AI coding agent builds to my direction and runs the text extraction.

## The problem

Learning a game and looking up a rule are different kinds of reading. Learning is front to back, with time to build the whole picture. A lookup mid-game is the opposite: you jump in partway, you need one answer, and the game is on hold until you find it.

Printed rulebooks are built for learning, and at the table they fail in specific ways. There's one copy. Some games split the rules across several books, so first you work out which one. A PDF helps if it's searchable, but some are pictures of pages, and on a phone you're pinching and scrolling sideways.

The site's competition is the book already on the table. If someone tries the site, can't find the rule and goes back to the book, they've lost more time than if they'd never tried. So my working assumption is that being faster on average isn't enough. It has to be reliable, or people won't reach for it twice.

## Designing for a moment

At the table the site is an interruption, and the game is what everyone's there for. The best lookup is the shortest one.

### I picked the feature before the problem

Early versions split each rulebook into pages by section, with next and previous buttons. Sections run from one paragraph to fifty, so the pages were lopsided, and in one book I lumped the short end sections onto a single page, which broke my own rule.

I'd paginated because I wanted to build next and previous. I chose the mechanism before checking it suited the content, and it made lookups worse. So each rulebook became one long page, which also lets the browser's find-in-page search the whole book. Next and previous came back as jumps between sections. The cost is page weight once the images are in, and I haven't solved that.

<!-- Image to capture: the paginated version beside the one long page. -->

### Landing on the answer, and knowing you're there

A lookup needs two things: getting to the right passage, and trusting you're in the right game and document when you get there. On a phone, a bar sticks to the top naming the game, edition, document and section, and how far through the rulebook you are. At the bottom, previous and next name the sections on either side, so you can step through without opening the outline. Rules that mention another rule link straight to it.

Testing changed three details. Search now opens at the matching section instead of the top of the page, it says so when nothing matches, and the top bar names the game and document. Search also looks inside the game you're in first, with every game a tap away.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/cardboard-appendix/ca-indonesia-phone-search.png" alt="Search open on a phone over Indonesia's rulebook, with merger typed in, Searching Indonesia shown with an Every game option, and one result: 3. Mergers, under Playing the game">
    <img src="/assets/cardboard-appendix/ca-indonesia-phone-section.png" alt="The phone after choosing the result: the Mergers section at the top of the screen, a bar above it reading Indonesia, First edition, Rulebook, Playing the game 5 of 10, and previous and next at the bottom naming 2. Bid for Turn Order and 4. Acquisitions">
  </div>
  <figcaption>Looking up mergers in Indonesia on a phone. The result opens at the section itself, with the game, edition and document named above it.</figcaption>
</figure>

## Designing for trust

A neatly presented wrong rule is worse than an awkward right one. One wrong word changes a ruling, and I'd expect a single wrong answer to cost more trust than any feature can win back.

That starts with the publishers. Every game is on the site with permission from its publisher or designer. Most said yes on the condition that the official rules are never behind a paywall, which suits me.

Automation was the biggest risk. An AI writes an extraction script for each rulebook that turns the print layout into one clean text file, and AI tools kept trying to tidy the rules, shortening and rephrasing them. That's the one thing this product can't do, so the official text is now locked against edits. Text damaged in scanned pages gets flagged and checked against the original rather than fixed by guesswork. A figure doesn't show until its content is confirmed, after placeholder art once made it into a rulebook.

<figure class="cs-figure">
<svg viewBox="0 0 450 474" width="100%" role="img" aria-labelledby="ca-pipeline-title" style="max-width:450px;font-family:inherit"><title id="ca-pipeline-title">The publishing pipeline: official rulebook, text extraction, image extraction, checked against the original, readiness check, live. A rulebook that fails the readiness check goes back to be checked again.</title><defs><marker id="ca-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--fg-muted)"/></marker><marker id="ca-arrow-accent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--accent)"/></marker></defs><rect x="10" y="10" width="330" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="33" style="fill:var(--fg);font-size:14px;font-weight:600">Official rulebook</text><text x="24" y="52" style="fill:var(--fg-muted);font-size:12px">A PDF, used with permission</text><line x1="175.0" y1="64" x2="175.0" y2="86" style="stroke:var(--fg-muted)" marker-end="url(#ca-arrow)"/><rect x="10" y="90" width="330" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="113" style="fill:var(--fg);font-size:14px;font-weight:600">Text extraction</text><text x="24" y="132" style="fill:var(--fg-muted);font-size:12px">A script per rulebook, wording locked</text><line x1="175.0" y1="144" x2="175.0" y2="166" style="stroke:var(--fg-muted)" marker-end="url(#ca-arrow)"/><rect x="10" y="170" width="330" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="193" style="fill:var(--fg);font-size:14px;font-weight:600">Image extraction</text><text x="24" y="212" style="fill:var(--fg-muted);font-size:12px">Artwork found and cropped</text><line x1="175.0" y1="224" x2="175.0" y2="246" style="stroke:var(--fg-muted)" marker-end="url(#ca-arrow)"/><rect x="10" y="250" width="330" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="273" style="fill:var(--fg);font-size:14px;font-weight:600">Checked against the original</text><text x="24" y="292" style="fill:var(--fg-muted);font-size:12px">Flags resolved, figures confirmed</text><line x1="175.0" y1="304" x2="175.0" y2="326" style="stroke:var(--fg-muted)" marker-end="url(#ca-arrow)"/><rect x="10" y="330" width="330" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="353" style="fill:var(--fg);font-size:14px;font-weight:600">Readiness check</text><text x="24" y="372" style="fill:var(--fg-muted);font-size:12px">Scored question by question</text><line x1="175.0" y1="384" x2="175.0" y2="406" style="stroke:var(--fg-muted)" marker-end="url(#ca-arrow)"/><rect x="10" y="410" width="330" height="54" rx="6" style="fill:var(--bg-card);stroke:var(--border-strong)"/><text x="24" y="433" style="fill:var(--fg);font-size:14px;font-weight:600">Live</text><text x="24" y="452" style="fill:var(--fg-muted);font-size:12px">Published on the site</text><path d="M340 357.0 H364 V277.0 H344" style="fill:none;stroke:var(--accent)" marker-end="url(#ca-arrow-accent)"/><text x="370" y="321.0" style="fill:var(--accent);font-size:12px">not ready</text></svg>
  <figcaption>What every rulebook goes through before it goes live. Nothing reaches readers with an open flag or an unconfirmed figure.</figcaption>
</figure>

The cost has been time. Every time the process improved, the earlier rulebooks had to be rerun, and for the first batch I'm not sure it beat typing them by hand. I'm partway through what I hope is the last full rerun.

## Designing for scale

Every publisher lays rules out differently: inline icons, asides, diagrams, odd tables, sometimes only scans of the page, and never the original art files. I want every game to work the same way for the reader, with one set of components that handles all of them and no one-off styling for a single game.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/cardboard-appendix/ca-indonesia.png" alt="An Indonesia game page from the earlier site, with links to a PDF rulebook, digital rulebook, player aid, teaching script, rules refresher, glossary, rules updates, common mistakes and strategy">
    <img src="/assets/cardboard-appendix/ca-indonesia-nav.png" alt="The earlier site's menu for Indonesia, with chapters in one column and the digital rulebook's sections in another">
  </div>
  <figcaption>The earlier version. Each game had a long list of documents I'd have had to write myself. The current site starts from the official rules.</figcaption>
</figure>

I launched with one game, plain text in one column in the printed order, to find out whether anyone wanted rules on a website before building that system. It's the current work. So far side notes, tables and figures are shared blocks: the same side-note component carries an aside in Arcs and in High Frontier 4 All, and figures come in a few sizes depending on what they show. Wide tables are where it still falls short on a phone.

<figure class="cs-figure cs-figure--wide">
  <img src="/assets/cardboard-appendix/ca-components.png" alt="Three phone screenshots side by side: a shaded side note in the Arcs rulebook, a four-column table in the Pax Renaissance rulebook that runs off the right edge, and a card illustration in the High Frontier 4 All appendix">
  <figcaption>Three rulebooks on a phone, one set of components: a side note in Arcs, a table in Pax Renaissance and a card figure in High Frontier 4 All. The table shows what's unsolved: it doesn't fit the screen.</figcaption>
</figure>

There are thousands of new games a year. Covering even a small share of them would take far more capacity than one person has, which is why the extraction work matters even before it pays off.

## Where it stands

What's shipped:

- 20 games live in beta
- Thousands of visits so far, though I can't yet tell how many were people

What I've learned: people like it, but it's new and they don't quite know what to do with it yet. [[Two or three specific things you saw players do in casual testing.]]

What's still to prove: visits don't tell me much. What I want is someone at the table reaching for their phone instead of the book. The measures that get at that are how fast people find a rule, whether they get it right, how often they give up, and whether they'd pick the site again. The layout and navigation shown here are the redesign. Next is testing it with players at the table.

## What I'd do differently

Explain the why to the AI. Rules without reasons left it guessing. The goal and how I'll judge the result work better, and that's how I should brief people too.

Look at the content before choosing the mechanism. Pagination was a detour I could have skipped.

Name the job before designing the screen. Seeing that a rulebook's second job, the lookup, was the one worth designing for is what the rest of the site is built on.
