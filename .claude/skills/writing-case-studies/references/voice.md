# Voice

How Jon writes, taken from his own handwritten pages: the old case studies in
`src/previous case studies/` and the 2025 posts in `src/posts/`. Read this with
`exemplars.md` before drafting, then run the check in step 5 of SKILL.md.

You can't fix AI-sounding prose by trying to "sound natural". To the model, its
default style already feels natural. So this file works in three layers:
hard rules (what never appears), a description of the voice (what to aim for),
and exemplars (what it actually looks like). You need all three.

The guide has two parts: **All writing** applies to anything published under
Jon's name (case studies, posts, About). **By category** adds what changes for
work case studies and side projects.

---

## All writing

### Hard rules

These come first because they're the easiest to break without noticing.

- **No em dashes or en dashes** used as punctuation. Use a period or a comma.
  Jon sometimes uses a spaced hyphen ("grungy - that's just part of their
  brand"). Don't swap every dash for that. Rewrite the sentence instead.
- **No semicolons.** Jon never uses them.
- **No "it's not X, it's Y"** and no "not just X, but Y". Say what it is.
- **No bold labels at the start of sentences or bullets** ("**Outcome:** …").
  That's how agents write status reports, not how Jon writes a page.
- **No shorthand.** No arrows (→), no slashes joining words ("and/or",
  "design/build"), no dropped articles, no abbreviations he wouldn't say out
  loud. Write full sentences with the context a stranger needs.
- **No résumé voice, anywhere.** Jon doesn't like it in case studies, on
  the About page, or even on his actual résumé. See "Résumé voice" below.
- **No words or phrases from `banned.txt`.** That file is the list; the script
  checks it.

Patterns too loose for a script, which also count as tells:

- Every list has exactly three items.
- Every paragraph ends on a short summary line ("And that mattered.").
- A rhetorical question that the next sentence answers.
- Signposting ("Let's dig in", "In this case study I'll walk through…").
- Every constraint becomes "an opportunity". Every outcome is a success.
- Symmetric pros/cons boxes for every option, whether or not the choice was
  close.
- Headings written to be clever. Jon's headings are plain: "Card Backs",
  "Games That Won't End", "Final Designs (For Now)".

### Tone

Four scales. Jon sits near the middle on most of them, so don't push any to
the end.

- **Warm or authoritative:** a little toward warm. He sounds sure when he
  explains a decision, and warm when he talks about people.
- **Formal or conversational:** clearly conversational. Contractions, "I think",
  "pretty", "a bit". Not chatty or slangy.
- **Straightforward or polite:** straightforward. He says what was weak. He's
  also fair and gives credit ("this redesign is not meant to criticize the
  original design in any way").
- **Playful or serious:** mostly serious, with a dry joke now and then. One or
  two a page, never in a row.

### Persona

Jon, a senior product designer who has worked at agencies and in-house (see
`docs/catalog.md` for specifics; don't invent any). Outside work he builds
mechanical keyboards, redesigns card games and makes small websites when the
internet annoys him. He writes like he's telling another designer about a
project over a beer: what happened, what he tried, what he'd change. He owns
his mistakes, gives credit to other people, and gets a bit worked up about bad
design in everyday life.

There's no public figure to point at yet. If Jon names one, add it here.

### Reading level

About eighth grade: short, common words, one idea per sentence most of the
time. Design terms are fine where a hiring manager knows them (wireframe,
heuristic evaluation, PDP). Explain anything else in plain words.

ASD-STE100 (Simplified Technical English) was considered and not adopted as a
whole. It would flatten Jon's voice. Two of its rules still help: one idea
per sentence, and always use the same word for the same thing.

### What Jon does

- **Starts from a real moment.** "I was in the middle of baking something, I
  needed a liquid measurement converted." Not a mission statement.
- **Thinks out loud, and revises as he goes.** "Or maybe this is just saying
  that the same level of polish, of thought, shouldn't be applied to
  everything."
- **Uses everyday comparisons.** A dive bar that's too clean. Dribbling practice
  in basketball. A musician who looks up every note.
- **Names his weak spots.** "I think this is one of the weakest parts of v1
  aesthetically."
- **Hedges when he's unsure, then says what's next.** "I think this is a good
  R2 solution, I want to further test if this is effective."
- **Owns his part.** "If you've ever complained about feedback from a client or
  stakeholder (I have)…"
- **Uses lists for things that are lists**, and works through real numbers when
  a point needs them (the Monopoly Deal first-turn example).
- **Labels things honestly.** "Final Designs (For Now)."

### Résumé voice

Some of Jon's older client pages slip into it: "This work not only supported
day-to-day delivery but also enabled faster stakeholder decision-making and
set the product up to scale effectively for the long term." Jon dislikes this
voice everywhere, not only in case studies. It's the polished version the Reddit
post warns about, and it says nothing a reader can check.

How to spot it:

- Claims about impact with nothing behind them ("enabled faster
  decision-making", "set the product up to scale").
- Verbs from a job listing: drove, spearheaded, delivered, partnered with,
  owned (as a boast), championed.
- Abstract nouns where a thing should be: "usability initiatives", "UX
  foundations", "day-to-day delivery".
- A whole role squeezed into one long sentence of achievements.

The fix is to say what happened, in his words: what was there when he arrived,
what he made, who used it, and what changed, with an example. **His
side-project pages are the model for the voice, client work included.** The
older client pages are not exemplars, even though he wrote them.

Don't copy his typos or his longest run-on sentences. Keep the looseness, but
fix clear errors.

---

## By category

### Titles

Jon's two favourite titles, from his own pages:

- "The perfect 40% keyboard doesn't exist..." (Leviathan Mech)
- "Exactly the answer you came for" (The Pamphlet)

What they have in common:

- A plain sentence a person would actually say, in Jon's voice. Not a tagline.
- About the frustration that started the project, or what the reader gets.
  Not a list of features or a summary of the whole case study.
- Specific to the domain ("40%"), with a bit of dryness. The Pamphlet one is
  a dig at SEO recipe sites without naming them.
- Short, five or six words. The project name is shown separately, so the
  title doesn't repeat it.

Twenty titles from well-regarded portfolios (`docs/research/case-study-titles.md`)
back this up, and add a few things:

- The site shows the project name above the title, so the title is the
  headline on a two-part card. It doesn't need the name.
- Strong headlines are one of three kinds. Pick the one the project can
  honestly support:
  - **A real result**, only with a real number: "Cutting MVP timelines from
    six weeks to two".
  - **The work, verb first**, naming what was hard: "Shipping a full AI
    product as a team of one".
  - **What it is, as a point of view**: "A more caring computer". Jon's two
    favourites are closest to this kind, and so is the one he called the
    strongest so far for Cardboard Appendix: "A rulebook for everyone at the
    table". He rejected verb-first options for it ("Putting rulebooks online
    without changing a word", "Rebuilding rulebooks for the middle of the
    game").
- Plain and declarative. No puns, no cleverness for its own sake.
- The writing guide's first rule says a title should say what the work did,
  and that a bare product name wastes the line. Jon prefers point-of-view
  titles, and his preference wins. The guide's point still holds: never use
  the bare project name as the title.

What fails: ad copy ("Rulebooks you can actually look things up in"), jokey
lines that need the case study to make sense, generic process labels
("Redesigning the mobile app"), "Bringing X into the digital age",
"Revolutionizing X", "Enabling X with AI", a result-first headline when there's
no real number, and anything that tries to fit the whole thesis in.

How to get there. On Cardboard Appendix, nearly every title Claude offered was
rejected, over four rounds. The causes were guessing before knowing what good
looked like, defaulting to slogans and wordplay for short copy, and padding
every set to three with options Claude didn't believe in. So:

1. Before writing any, reread Jon's two favourites, the one he kept, and
   `docs/research/case-study-titles.md`.
2. Write a long list privately, 15 or more, then cut hard.
3. Keep only titles that pass all of these: it would sit next to "A more
   caring computer" and Jon's favourites without standing out; a person would
   say it out loud; it makes sense without reading the case study; it has no
   pun or slogan rhythm.
4. Show Jon only the ones you'd defend, even if that's one or two. Never pad a
   set to make it look like a choice.

### Work case studies

- Past tense for what happened. Present tense for what's true now.
- "I" for what Jon did, "we" for the team, and make clear which is which.
- Sound as sure as the evidence is. If the outcome is "the client was happy and
  we never saw numbers", say that.
- Confidentiality notes are one plain sentence. No apology.
- Captions sound like Jon talking about the image ("The first wildcard. You
  couldn't tell what was on the other end once it was tucked under a stack.").
  Not "Figure 3: Wildcard exploration".

### Side projects

- Say up front that it's self-started, and why ("The keyboard I wanted didn't
  exist").
- More room for humor and personal detail than client work.
- Don't dress it up with research or metrics it didn't have. "I tested it with
  friends" is enough.
