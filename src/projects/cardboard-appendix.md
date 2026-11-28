---
title: "A rulebook for everyone at the table"
name: "Cardboard Appendix"
type: side
year: 2026
displayYear: "2023-2026"
sortYear: 2026
role: "Founder & Designer"
link: "https://www.cardboardappendix.com"
skills: ["Product Strategy", "UX Design", "UI Design", "Information Architecture", "Content Design"]
summary: "A free library of official board game rules: searchable, cross-linked and readable on a phone. 20 games are live in beta."
order: 0
---

<!-- Hero to capture: a rulebook page on a phone and on a desktop, side by side. -->

Rulebooks are written to teach a game, but most of the time people open them mid-game to settle a question, and that's where they fail. I designed [Cardboard Appendix](https://www.cardboardappendix.com) around that moment. I make every design decision, and an AI coding agent writes the code. Getting it to look like a plain page of text took permission for every game, an extraction process that can't change a word, and dropping a design I liked. Whether players will reach for it before the book is still open.

<!-- First image in the body: the content admin, to show the work behind the plain pages. -->

## My role

It started in 2017 as teaching notes for my game group and became a proper site in 2023. I built the first versions myself, a PHP site with every rulebook retyped by hand. Now Claude, the coding agent, also runs the text extraction.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/cardboard-appendix/ca-indonesia.png" alt="An Indonesia game page from the earlier site, with links to a PDF rulebook, digital rulebook, player aid, teaching script, rules refresher, glossary, rules updates, common mistakes and strategy">
    <img src="/assets/cardboard-appendix/ca-indonesia-nav.png" alt="The earlier site's menu for Indonesia, with chapters in one column and the digital rulebook's sections in another">
  </div>
  <figcaption>The earlier version. Each game had a long list of documents I'd have had to write myself. The current site starts from the official rules.</figcaption>
</figure>

## The problem

At the table, a rulebook fails in a few specific ways. There's one copy. Some games split the rules across several books. A PDF helps if it's searchable, but some are just pictures of pages, and on a phone you're pinching and scrolling sideways.

I make websites, and a rulebook is just a document. A website can search, give everyone a copy, and link a rule to the rules it mentions. A book can't do any of that.

## Constraints

Every game needs permission from its publisher or designer. Most said yes, on the condition that the official rules are never behind a paywall, which suits me. The text has to be exact, because one wrong word changes a ruling. And every rulebook is laid out differently, without the original art files to work from.

## Decisions

### I shipped plain text first

I launched with one game: its rules in a single column, in the order of the printed book. No diagrams, no asides, none of the inline icons rulebooks lean on. I wanted to know whether anyone would use a rulebook on a website before building a content system for books that each work differently.

What I gave up is everything that depends on layout. Plenty of rulebooks on the site have no images yet. A set of components that handles every book without one-off styling is what I'm working on now.

### I picked the feature before the problem

Early versions split each rulebook into pages by section, with next and previous buttons. Sections run from one paragraph to fifty, so the pages were lopsided, and in one book I lumped the short end sections onto a single page, which broke my own rule.

I'd paginated because I wanted to build next and previous. I chose the mechanism before checking it suited the content, and it made the site worse. So each rulebook became one long page, which also lets the browser's find-in-page search the whole book. Before I built site search, that was the only search, and plenty of people will keep using it. Next and previous came back as jumps between sections. The cost is page weight once the images are in, and I haven't solved that.

<!-- Image to capture: a rulebook as one long page, or the section-to-section next and previous. -->

### Faster by hand, for now

Retyping and checking every rulebook doesn't work for thousands of games, so I built an AI extraction process. It writes a script for each rulebook that turns the print layout into clean text. AI tools kept trying to tidy the rules, shortening and rephrasing them, so the official text is now locked against edits.

I'm not sure it has saved time yet. A person reading the book knows what an aside is and where a diagram goes. The AI has to be taught each of those, and every time the process improved, the earlier books had to be rerun. I'm partway through a rerun of all of them now, hoping it's the last. Over the long run I'd bet on it beating one person typing.

## Where it stands

- 20 games live, in beta
- Thousands of visits, with no way yet to tell how many were bots
- Casual testing with players, and positive feedback

People like it but don't quite know what to do with it yet. There are no analytics, since it's a personal project, not a product I sell. Next is a redesign of the layout and navigation, then more testing at the table.

The worst case is someone reaches for the site, can't find the rule, goes back to the book, and has lost more time than if they'd never tried. Finding the point where people reach for the site first decides whether this is worth growing.

## What I'd do differently

Look at the content before choosing the mechanism. Pagination was a detour I could have skipped.

Explain the why to the AI. Early on I fenced it in with rules, and it guessed whenever a rule came without a reason. Giving it the goal and how I'll judge the result works better, and it turns out that's how I should brief people too.
