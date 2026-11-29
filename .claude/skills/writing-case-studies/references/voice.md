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

Use Jon's established style: a plain description of the design challenge or
the benefit to the user, understated, never clever. Decided 2026-11-29, after
point-of-view titles like "The verdict before the link" were rejected for
needing too much context and for shrinking a project to one decision.

Models, from his existing portfolio at https://jon-morris.com/ :

- "A simple, personalized way to shop for bedding sets" (the best of them)
- "Optimizing complex color selection"
- "Enabling makeup matching with AI"
- "Building trust in outdoor gear recommendations" (Better Trail)
- "A rulebook for everyone at the table" (Cardboard Appendix)

The rule:

- Describe the design challenge or what it does for the user.
- Plain language, not design terminology.
- Specific enough that it couldn't title a hundred other projects.
- About the whole project, not one interaction or decision inside it.
- No slogans, metaphors, puns or forced cleverness.
- No outcome that wasn't measured.
- The site shows the project name above the title, so the title doesn't
  repeat it, and the bare project name is never the title.

One exception: a side project can carry a little personality, as in "The
perfect 40% keyboard doesn't exist...". Client work stays plain.

What fails: anything that needs the case study to make sense ("The verdict
before the link"), ad copy ("Rulebooks you can actually look things up in"),
slogan rhythm, "Bringing X into the digital age", "Revolutionizing X", a
result-first headline without a real number, and anything that tries to fit
the whole thesis in.

How to get there. On Cardboard Appendix, nearly every title Claude offered was
rejected, over four rounds: it guessed before knowing what good looked like,
reached for slogans and wordplay, and padded every set to three. So:

1. Before writing any, reread the models above.
2. Write a long list privately, then cut hard.
3. Keep only titles that would sit in the list above without standing out,
   that a person would say out loud, and that make sense without the case
   study.
4. Show Jon only the ones you'd defend, even if that's one. Never pad a set.

`docs/research/case-study-titles.md` has twenty titles from other portfolios
for background; where they're cleverer than the models above, follow the
models.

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
