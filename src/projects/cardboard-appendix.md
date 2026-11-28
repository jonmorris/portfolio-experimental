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

<!-- Hero to capture: the current rulebook reading view on a phone and a desktop, side by side. -->

A rulebook has two jobs. Before the game it teaches you, front to back. During the game it has to answer one question fast, and that's the job it's bad at. I designed [Cardboard Appendix](https://www.cardboardappendix.com) for the second one. I make every design decision, and an AI coding agent writes the code. Making it look like a plain page of text took permission for every game, a publishing system that can't change a word, and dropping a design I liked. Whether players reach for it before the book is what I'm testing next.

## My role

It started in 2017 as teaching notes for my game group and became a proper site in 2023. I built the first versions by hand, a PHP site with every rulebook retyped. Today the coding agent builds it and runs the text extraction.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/cardboard-appendix/ca-indonesia.png" alt="An Indonesia game page from the earlier site, with links to a PDF rulebook, digital rulebook, player aid, teaching script, rules refresher, glossary, rules updates, common mistakes and strategy">
    <img src="/assets/cardboard-appendix/ca-indonesia-nav.png" alt="The earlier site's menu for Indonesia, with chapters in one column and the digital rulebook's sections in another">
  </div>
  <figcaption>The earlier version. Each game had a long list of documents I'd have had to write myself. The current site starts from the official rules.</figcaption>
</figure>

## The problem

Learning a game and looking up a rule are different kinds of reading. Learning is front to back, with time to build the whole picture. A lookup mid-game is the opposite: you jump in partway, you need one answer, and the game is on hold until you find it.

Printed rulebooks are built for learning, and at the table they fail in specific ways. There's one copy. Some games split the rules across several books, so first you work out which one. A PDF helps if it's searchable, but some are pictures of pages, and on a phone you're pinching and scrolling sideways. Every decision below comes from designing for the lookup first.

## Constraints

Every game needs permission from its publisher or designer. Most said yes, on the condition that the official rules are never behind a paywall, which suits me. The text has to be exact, because one wrong word changes a ruling. And every rulebook is laid out differently, without the original art files to work from.

## Decisions

### I picked the feature before the problem

Early versions split each rulebook into pages by section, with next and previous buttons. Sections run from one paragraph to fifty, so the pages were lopsided, and in one book I lumped the short end sections onto a single page, which broke my own rule.

I'd paginated because I wanted to build next and previous. I chose the mechanism before checking it suited the content, and it made lookups worse. So each rulebook became one long page, which also lets the browser's find-in-page search the whole book. Before I built site search, that was the only search, and plenty of people will keep using it. Next and previous came back as jumps between sections. The cost is page weight once the images are in, and I haven't solved that.

<!-- Image to capture: the paginated version beside the one long page. -->

### Landing on the answer, and knowing you're there

A lookup needs two things: getting to the right passage, and trusting you're in the right game and document when you get there. An early spec had a pinned navigation bar plus a previous and next bar at the bottom. On a phone that's two fixed bars eating a short screen. I went with an outline in the sidebar, a section bar that sticks to the top of the page, and a header that slides away as you scroll down. Rules that mention another rule link straight to it.

Testing changed three details. Search now opens at the matching section instead of the top of the page, it says so when nothing matches, and the section bar names the game and document you're reading.

<!-- Image to capture: a search landing on a section on a phone, with the section bar visible. -->

### One publishing system for rulebooks that are all different

I launched with one game, plain text in one column in the printed order, to find out whether anyone wanted rules on a website before building a component system for books that each work differently. That system is the current work. What already exists is the pipeline every rulebook goes through before it's allowed live.

An AI writes an extraction script for each rulebook that turns the print layout into one clean text file. AI tools kept trying to tidy the rules, shortening and rephrasing them, so the official text is now locked against edits. Text damaged in scanned pages gets flagged and checked against the original rather than fixed by guesswork, and a rulebook can't go live with a flag open.

Images were harder. Pulling them out of PDFs mostly failed, so there's a tool that finds the artwork on each page, renders it, and puts it all on one sheet so crops can be fixed in a single pass. A figure doesn't show until its content is confirmed, after placeholder art once made it into a rulebook. Each rulebook is scored on readiness, question by question, and has to pass before it goes live. I see it all in an admin view, and readers get a public status page.

The cost has been time. Every time the process improved, the earlier rulebooks had to be rerun, and for the first batch I'm not sure it beat typing them by hand. I'm partway through what I hope is the last full rerun.

<!-- Image to capture: the content admin. -->

## Where it stands

What's shipped:

- 20 games live in beta
- Thousands of visits so far, though I can't yet tell how many were people

What I've learned: people like it, but it's new and they don't quite know what to do with it yet. [[Two or three specific things you saw players do in casual testing.]]

What's still to prove: the worst case is someone reaches for the site, can't find the rule, goes back to the book, and has lost more time than if they'd never tried. So the measures that matter are how fast people find a rule, whether they get it right, how often they give up, and whether they'd pick the site over the book next time. Next is a redesign of the layout and navigation, then testing at the table against those.

## What I'd do differently

Look at the content before choosing the mechanism. Pagination was a detour I could have skipped.

Explain the why to the AI. Early on I fenced it in with rules, and it guessed whenever a rule came without a reason. Giving it the goal and how I'll judge the result works better, and it turns out that's how I should brief people too.
