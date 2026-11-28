---
title: "Rulebooks you can actually look things up in"
name: "Cardboard Appendix"
type: side
year: 2026
displayYear: "2023-2026"
sortYear: 2026
role: "Founder & Designer"
link: "https://www.cardboardappendix.com"
skills: ["Product Strategy", "UX Design", "UI Design", "Information Architecture", "Content Design"]
summary: "Board game rulebooks as searchable web pages, so everyone at the table can look up a rule on their own phone. My own project, live in beta, designed by me and built with an AI coding agent."
order: 0
---

<!-- Hero to capture: a rulebook page on a phone and on a desktop, side by side. -->

It looks like I copy-pasted a PDF into [Cardboard Appendix](https://www.cardboardappendix.com). Getting it to look that simple meant asking publishers for permission, building an extraction process that doesn't change a single word of the rules, and redesigning the core of it more than once. It's live in beta with [[number of games]] games. Whether people will actually reach for it instead of the rulebook is still the open question.

<!-- First image in the body: the content admin, to show the work behind the plain pages. -->

## My role

It's my own project. I started it properly in 2023, though the idea goes back to 2017, when I was writing teaching notes for my game group. On the first versions I did everything: the design, a hand-built PHP template system, and retyping every rulebook by hand. Now I set the direction and make the design decisions, and Claude, an AI coding agent, writes the code and runs the extraction. Every game on the site is there with permission from its publisher or designer.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/cardboard-appendix/ca-indonesia.png" alt="An Indonesia game page from the earlier site, with links to a PDF rulebook, digital rulebook, player aid, teaching script, rules refresher, glossary, rules updates, common mistakes and strategy">
    <img src="/assets/cardboard-appendix/ca-indonesia-nav.png" alt="The earlier site's menu for Indonesia, with chapters in one column and the digital rulebook's sections in another">
  </div>
  <figcaption>The earlier, hand-built version. Every game had a long list of document types, most of which I'd have had to write myself. The current site starts with the official rules and builds out from there. [[Confirm these are the earlier site.]]</figcaption>
</figure>

## The problem

Rulebooks are written to teach you the game before you play. Most of the time, though, they get used during the game, to look something up, and they're bad at that. There's one copy for the whole table. Some games split the rules across several books, so first you have to work out which book. A long rulebook you only learn your way around by muscle memory, usually during a long first game. A PDF helps a bit, if it's searchable. Some are just pictures of pages. On a phone it's pinching, zooming and scrolling sideways.

I make websites, and this is just a document. So the idea was simple: make the rules a responsive, accessible, searchable site, and everyone at the table has every book.

There's a second part I haven't built yet. For heavy games like Indonesia I write my own teaching scripts and notes, so I don't get rusty between plays. Some games ship with that kind of thing (Root does it well), but most don't. Doing that across lots of games is the next phase, once the official rules are in good shape.

## Constraints

Each game needs permission from its publisher or designer. Most have said yes, on the condition that the official rules are never behind a paywall, which is how I'd want it anyway. A few hesitate, because having the rules online might let people play without buying the game. Asking was stressful at first. My fallback plan was a site built only on my own content.

The rules have to be exact. One wrong word can change a ruling, and after one error nobody trusts the site. Every rulebook is laid out differently, some PDFs are only images, and I don't have the original art files. It's a side project, so it runs on my own time. And I pick the games: ones I have permission for and want to play. Those tend to be heavy and complex, because they're the ones you actually need to look things up in. Nobody needs the rules to poker.

## Decisions

I launched with one game and one rulebook, as plain text in one column, in the same order as the printed book. That was the minimum: rulebook text, live, so I could find out whether a rulebook as a website made sense at all, and then build it out in public. Everything below came after that. Right now I'm partway through a redesign of the core of it (content layout, navigation and taxonomy) before adding more features.

### One long page, after I talked myself out of pages

Early on I split each rulebook into pages by section, with next and previous buttons. It felt organised. It was also arbitrary. Some sections are one paragraph and some are fifty. In one rulebook I ended up lumping all the short sections at the end onto one page, which broke the logic I'd made up in the first place.

Really, I'd picked the mechanism before I looked at whether it made sense. I wanted to build next and previous, so the rulebook got paginated. Once I admitted that, it was pretty clear I was making the experience worse because of a feature I wanted to build. I pulled pagination out and made each rulebook one long page.

One page also means the browser's find-in-page covers the whole rulebook. Before I built site search, that was the search. Even now, I think a lot of people looking for a keyword will just hit find. Next and previous came back later, this time jumping between sections on the same page. The cost is page weight once a rulebook has a lot of images, and I still have to deal with that.

<!-- Image to capture: a rulebook as one long page, or the section-to-section next and previous. -->

### Getting around without going back

At the table you jump between a game's documents a lot: the rulebook, the summary, the glossary, the index. I wanted you to be able to do that without hitting back or returning to the game's overview. When you're in a game, the main navigation adds that game's documents under the site's own menu, and the sidebar lists them next to the table of contents.

That's more than one way to the same place, on purpose. Some people will go back to the overview anyway, some will go to the main menu, and I'd rather they find it however they look. What I haven't decided is whether the main menu still needs the game's documents now that the sidebar and table of contents do that job. It might be cleaner to keep it for the site as a whole.

### Plain text first, components later

Every rulebook is its own snowflake: inline icons, asides, diagrams, odd tables. The goal is a set of content components that works for all of them, with no one-off styling for a single game. I haven't figured that out yet. For now almost everything sits in line, in one column. That was fine for the first question, which was whether anyone would use it at all. Images and asides are next, and plenty of rulebooks on the site don't have their images yet.

### Typing rulebooks or teaching AI to do it

At first I retyped and checked every rulebook by hand. That doesn't scale to thousands of games, so I built an AI extraction process. It writes a script for each rulebook that turns the print layout into one clean text file, and every mistake teaches it something, like the time it put spaces between the letters.

A person with the rulebook in front of them can just do this. They know what an aside is and where a diagram goes. Their limit is typing speed and hours in the day. The AI has to be taught every one of those things. I'd bet it ends up faster than one person. For the rulebooks I've done so far, I'm not sure it was. For the text-heavy ones I could have copy-pasted and cleaned up the layout junk by hand.

What made it slow is that every time the process got better, the earlier rulebooks needed rerunning. It was never one extraction and done. I'm in the middle of a rerun of everything right now, and it's taken several days. My hope is that this gets it close to a 1.0, the next rulebook goes smoothly, and the old ones are good enough to leave alone.

AI tools also kept trying to tidy up the rules by shortening them, summarising them or fixing the grammar. For official rules that's the worst thing it could do, so I added protections that lock the official text. They've held up.

### What makes it worth opening

Search, everyone at the table having a copy of every book, and rules that link to the rules they mention. Those are the things a website can do that a printed rulebook can't. Bookmarks come after that. Later, the site's own teaching content and tools like calculators and card references, things that don't exist anywhere else. Once the basics are solid, I think those are what will set it apart.

## Where it stands

It's live, in beta, with [[number of games]] games. I've shown it to people and tested it casually with players, and the feedback has been positive. People are interested, but it's new and they don't quite know what to do with it yet. It's had thousands of visits, probably a lot of real people around the world, though I don't know how many were bots. A new host was blocking search engines for a while. That's fixed and pages are being indexed again.

I haven't set up proper analytics. It's a side project I'm building for myself, not a commercial product, so that hasn't been the priority. I'll get to it.

The big question is still open: is this a viable tool? The worst case is someone reaches for the site, can't find the rule, goes back to the rulebook, and has now lost more time than if they'd never tried. I want to find the point where people reach for the site first. There are also thousands of new games a year, and covering even a small share of them would take a lot more capacity than one person has.

## What I'd do differently

Look at the content before picking the mechanism. I'd have skipped the pagination detour.

Give the AI the reasons along with the rules. I started out boxing it in with constraints, and the dead ends almost always came from too little context or rules with no reasons behind them, which left it guessing. Now I give it the goal, the context and how I'll judge the result, ask what it thinks it can do, and give it more room. It turns out that's how I should brief people too, and it's made me better at it.

Every version taught me a lot, and each one was a lot better than the last.
