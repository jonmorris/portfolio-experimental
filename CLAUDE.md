# CLAUDE.md

Project-specific conventions (naming, structure, patterns) are documented in CONVENTIONS.md. Follow them.

**Design canon:** For any design, layout, typography, color, or motion decision, consult
`DESIGN_INSPIRATION.md` *first* and weight it *above* general research or generic best-practice
defaults. When that file conflicts with outside research, the canon wins unless I say otherwise.

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

## Project phase: discovery

We're early: gathering, researching and exploring, not yet refining. No project
or case study has been written to the current template, so:

- **Never judge a project by its current content.** Word count, missing
  images or a thin page say nothing about whether it belongs; it hasn't been
  written yet. Don't rank, cut or exclude on that basis.
- **Widen before narrowing.** Collect options and lay them out. Ask only when a
  real fork needs Jon's call, and keep targets tentative.
- **Ask short, simple questions,** one at a time.

## Running records

`docs/adr/` and `docs/CASE-STUDY.md` are repo-only records (never built or
shipped). Keep them current *in the same commit* as the work:

- **When a change makes a decision worth recording**, add an ADR to `docs/adr/`
  in the format in the `domain-modeling` skill's `ADR-FORMAT.md` (mattpocock-skills plugin) (next number,
  `NNNN-slug.md`). Only for decisions that are hard to reverse, surprising
  without context, and a real tradeoff. A reversed decision gets a new ADR that
  marks the old one superseded. See `docs/agents/domain.md`.
- **When a change is worth telling**, add or amend a `docs/CASE-STUDY.md` module
  and add a row to its *Log of additions*.

## Agent skills

### Issue tracker

GitHub Issues on `jonmorris/portfolio-experimental`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: root `GLOSSARY.md` + `docs/adr/`. See `docs/agents/domain.md`.

## Status note

Whenever you finish a piece of work here, however small, write this project's
Status note: `status/portfolio-experimental.md` in the private repo `jonmorris/dispatch`,
following `status/README.md` there. The owner approves in advance pushing that
one file to `main` in `dispatch`. If the session doesn't have `dispatch`, ask to
add it, unless nobody is there to answer.

Then end your message with one of these lines:

- `Status note: saved.`
- `Status note: not saved, because <reason>.` Then give the note itself, for the
  owner to pass on.

Keep the note's content out of this project's files, commits, pull requests,
issues and comments.
