# A project's type marks how deep the write-up goes, not who it was for

_Decided 2026-11-29._

`type` now takes `case-study` or `side`, labelled "case study" and "side project". It used to take `work` (client or employer) or `side` (self-initiated). Cardboard Appendix, a self-initiated project, is written up as fully as any client work, and hiring readers care more about how much a page will show them than about who paid for it. So the label tells the reader what kind of page they're opening, and who the work was for lives in the page's role and client details. ADR-0009 (one template, with side projects switching blocks off) still stands.

## Considered options

- **Keep `work` and `side`** and only change the labels: rejected, because Cardboard Appendix would then carry `type: work`, which says it was client work.
- **Rename "side project" too** (for example to "project"): left for later; "side project" still describes the lighter pages accurately.
