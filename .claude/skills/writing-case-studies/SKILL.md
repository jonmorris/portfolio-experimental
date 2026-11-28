---
name: writing-case-studies
description: Write, rewrite or review a product design case study for Jon's portfolio, telling the real, constrained project honestly instead of a polished tour of "the UX process". Use whenever the task is drafting or revising a page in src/projects/, turning a docs/case-study-material/ file into a case study, critiquing a case study, or planning what a project's write-up should say, even if the words "case study" aren't used (e.g. "write up Better Trail", "turn the Dickies notes into a page").
---

# Writing case studies

A hiring manager with 20 years in UX put it this way: case studies are usually
"the same cookie cutter polished finely tuned gift wrapped process you will
never have the time to actually produce on the job". What they want instead is
"THAT project": the one with no documentation, a broken current version, two
sprints and requirements still being written, where you had to cut corners.
The full post is in `references/hurricane-project.md`; read it once before a
first draft.

So the job of a case study is not to prove Jon knows the standard process.
Reviewers already know it. The job is to show **how Jon thinks and decides when
the conditions are bad**: what was broken, what box he was in, what he chose,
what he gave up, and what happened. Polish that hides the mess removes the only
thing worth reading.

This sits on top of the repo's existing rules, not beside them:

- **Structure:** `docs/case-study-template.md` (decisions first, ADR-0019).
  Follow its spine, frontmatter and figure patterns. Don't restate them here.
- **Phase:** `CLAUDE.md` says we're in discovery. Never judge whether a project
  belongs by how thin its current page is.

## Workflow

### 1. Gather what exists

For the project's slug, read, in this order:

1. `docs/case-study-material/<slug>.md`: the raw material, mapped to the
   template, with Jon's grill answers and open questions. This is the main
   source.
2. `src/projects/<slug>.md`: the current page, if any.
3. `src/previous case studies/`: earlier versions (CONVENTIONS.md asks for this).
4. `docs/catalog.md`: dates, role, employer.

If there's no material file, say so and offer to build one first. Writing from
the old page alone reproduces the polished version this skill exists to avoid.

If the product is live, check the material against it before relying on it.
Notes go stale: the Cardboard Appendix notes described navigation that a later
redesign had replaced, and the case study briefly claimed the site did the
opposite of what it does. When a note and the live product disagree, describe
the product and ask Jon about the note.

### 2. Find the hurricane

Before writing a word of the draft, write down (for yourself, or to Jon) the
answers to these. They are the story; everything else is support.

- **What was actually broken or missing** when Jon arrived? (No docs, a bad
  current product, undefined workflows, unclear owners, manual processes.)
- **What was the box?** Time, team size, budget, tech, politics, a client who
  wanted something else, requirements that changed mid-flight.
- **What did Jon skip or cut, and why?** Research that didn't happen, testing
  done with five colleagues, a design system that was a Figma page. Name it.
- **What were the two or three hard calls?** Options on the table, the one
  chosen, the one rejected, what that cost.
- **What happened after?** Shipped, partly shipped, killed, unknown. Evidence,
  even if it's only directional.
- **What would he do differently** now, with hindsight, not as a ritual?

Where the material doesn't answer one, **ask Jon, one question per message**,
with a suggested answer he can accept with "yes". Don't fill the gap yourself.
Questions that tend to get at what really happened:

- "What was the 'you're kidding, right?' moment on this one?"
- "What did you have to ship before you felt ready?"
- "What did the process actually look like, week by week, not as it should have?"
- "Who disagreed with you, and how did it end?"
- "What's the part you'd leave out if you were polishing it? Why?"

That last one usually points straight at what belongs in.

### 3. Read the writing guide

Read `docs/research/case-study-writing-guide.md` in full before every draft.
It's the research on how strong case studies are structured and written, and on
writing well in general (McPhee, Zinsser, Graham, Saunders, Pinker). Structure
comes from `docs/case-study-template.md`; the guide is how to write inside it.

The first Cardboard Appendix draft failed in exactly the ways the guide warns
about. It transcribed Jon's interview answers instead of choosing from them,
filled the template section by section so facts repeated, and gave minor
details the same weight as the decisions. The next two steps exist to stop
that.

### 4. Decide the story with Jon, before drafting

Don't pick the points alone. Lay out every point the material could support as
a numbered list, mark which you'd keep and which you'd cut, and ask Jon which
he'd keep (one question). On Cardboard Appendix, three drafts went out before
this step was done with him, and several things that made it in (the content
admin, the public status page) were ones he didn't want discussed at all.

Organise the body around two or three design challenges, each holding the
decisions that answer it. Cardboard Appendix ended up as "designing for a
moment", "designing for trust" and "designing for scale". Don't organise it as
a chronology, or as one section per feature. Technology, AI included, goes
inside the challenge it serves (on Cardboard Appendix, extraction belongs to
trust), never as a section of its own. Internal tools and operational detail
stay out unless Jon asks for them.

Then write this down (for yourself) before any prose. If you can't, you're not
ready to draft.

- **One sentence:** what this case study is about, as you'd say it to a
  non-designer.
- **Two or three decisions** that carry it. Each needs the situation, the
  options, the choice and why, and what it cost. Prefer one about scope (what
  wasn't designed), one about a sacrifice, and one where the brief or Jon's own
  first idea turned out wrong.
- **The cut list.** Everything true in the material that won't go in, and why.
  Most of the material should be on it. McPhee: writing is selection.
- **Where each fact lives.** Every fact appears once, in the section where it
  does the most work. Decide that now, not while drafting.

### 5. Draft, then edit hard

Draft fast to the template, following the guide's rules: a top block that
works alone (problem, what shipped, the result, plus role, team and year);
open on the situation with a concrete fact, no preamble; process only where it changed a decision;
each decision told as a chain of reasoning with its trade-off; numbers pulled
out of paragraphs; with no metrics, use the honest alternatives in the guide's
rule 14, never an invented number; headings as short takeaways, not generic labels.

Parts that went wrong on Cardboard Appendix until they were set like this:

- **The top block explains the project:** what it is, the problem, what Jon
  owned, and the shape of what follows. Not a scene, not a teaser. Keep the
  open question for the end.
- **Don't repeat the page's own labels.** The site already shows the project
  name and "side project", so the summary doesn't say "my own project".
- **Role leads with what Jon owns** (product direction, interaction design and
  IA, partner agreements, the publishing process), then who built what. An AI
  coding agent stays out of the opening.
- **Results in three parts:** what's shipped, what's been learned, what's
  still to prove. Name the measures that would show it working. Never defend
  the lack of data ("it's a personal project, so no analytics").
- **Mark hypotheses as working assumptions.** "It has to work every time" is a
  principle, not a finding; say "my working assumption is…".

Length: aim for about 600 to 1,000 words. The guide's sources range from a few
hundred (Meta, Taylor) to about 2,000 (Simon Pan); the top block carries the
skimmer, the body earns its length with reasoning, never with description.

Then run the guide's editing checklist (section 5) on the draft, all of it,
including cutting a further third and checking nothing was lost. The two
checks that matter most here: mark every fact that appears twice and keep the
better one, and ask of every paragraph whether the reader would miss it.

Show what was actually made, rough work included: whiteboard photos, a quick
wireframe, a spreadsheet, a Slack-thread decision. A messy original with an
honest caption beats a version redrawn for the portfolio. If an image was
recreated after the fact, the caption says so.

### 6. Check it against the honesty rules

- **Nothing invented.** No metrics, quotes, research, personas or sketches that
  didn't exist. Unknowns stay as `[[placeholder]]` for Jon, never guesses.
- **No process theatre.** Cut any step named only because "the UX process" has
  it (empathize/define/ideate, a persona nobody used, a journey map made for the
  case study). If a method appears, say what it changed.
- **"I" for Jon, "we" for the team**, and be clear which is which.
- **Say what was cut** and what didn't work. Name what didn't move in the
  outcome.
- **Say when it was written** if it matters: an old project written up years
  later shouldn't read like a live diary.
- **No generic-app framing.** If it reads like a bootcamp capstone (clean
  problem, tidy personas, happy ending), find the real constraint and lead
  with it.

### 7. Check it's in Jon's voice

Your default prose will read as AI, and you won't be able to tell by reading it
back, because to you it sounds natural. So don't rely on "sounds right". Do this:

1. Before drafting, read `references/voice.md` (hard rules, tone, persona,
   what Jon does) and `references/exemplars.md` (five passages he wrote).
2. After drafting, run the tell check and rewrite every hit:
   `python3 .claude/skills/writing-case-studies/scripts/check_tells.py <draft>`
   It reads `references/banned.txt`. A hit is a reason to rewrite the
   sentence, not just swap the word for a synonym.
3. Then reread against the loose patterns in `voice.md` that a script can't
   catch (lists of three, punchy closing lines, every constraint turned into a
   win), and against the exemplars: would this paragraph sit next to them
   without standing out?

### 8. Add evidence, then stop rewriting

Once the narrative holds up, more words stop helping and evidence starts. On
Cardboard Appendix an outside review went from 6.7 to 8.8 out of 10; the last
gains came from screenshots and a diagram, not copy. In order of value:

1. **The current product,** as the hero.
2. **The key flow** the case study argues about (there, a lookup on a phone:
   search, then landing on the section).
3. **A diagram for any system** the reader would otherwise reconstruct from
   paragraphs (there, the publishing pipeline).
4. **Examples across different content,** including what's unsolved (there,
   three rulebooks through one set of components, with the table that doesn't
   fit a phone left in on purpose).

If the product is public, capture the screenshots yourself with Playwright:
desktop at 1440 wide with `deviceScaleFactor: 2`, phones with
`devices['iPhone 13']`. Wait out animations (a sliding header leaves a blank
band), check any "you are here" highlight matches what's on screen, and crop
out fixed bars that aren't the point. Save to `src/assets/<slug>/` and record
the source URLs in the material file. Draw diagrams as inline SVG using the
site's colour variables, and check them in dark, light and at phone width.

Never stand in for evidence only Jon has. Testing observations stay as one
visible `[[placeholder]]` until he gives them.

When Jon has the page reviewed elsewhere, the reviewer may see a cached copy
of the live page. Give the raw GitHub URL pinned to the merge commit:
`https://raw.githubusercontent.com/jonmorris/portfolio-experimental/<sha>/src/projects/<slug>.md`.

## Output

- A rewrite goes in `src/projects/<slug>.md` with the template's frontmatter.
  Keep anything there that's still right; don't silently drop Jon's wording.
- At the end, list for Jon: open `[[placeholders]]`, claims you couldn't source,
  and anything you cut from the old page and why.
- A review (not a rewrite) is a short list: where the page is polishing over the
  real story, what's missing from the hurricane questions, and what to cut.
- If the work changes how case studies are written in general, update
  `docs/case-study-template.md` or add an ADR, per `CLAUDE.md`.
