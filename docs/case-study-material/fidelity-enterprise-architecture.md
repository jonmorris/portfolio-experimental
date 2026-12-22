# Fidelity Enterprise Architecture: case-study material

Raw material for a case-study write-up. Unjudged; gaps are questions, not verdicts.

**Template:** `docs/case-study-template.md` (type: case-study)

**Sources**

- `src/projects/fidelity-enterprise-architecture.md`: current portfolio page (Eleventy markdown)
- `src/previous case studies/fidelity.php`: earlier page ("Making Complex Architecture Discoverable and Usable"). Its image captions are Better Trail's (catalog conflict #23), so it has no real Fidelity images.
- `docs/catalog.md`: Fidelity rows (architecture tool; metrics/analytics; greenfield product)
- **Jon**: grill session, 2026-12-18 (below)

---

## Snapshot

- **Role:** Principal UX Designer, Fidelity Investments, Jul 2025 – present (catalog, resume).
- **Product:** an internal enterprise architecture tool built on a capability tree. It tracks which technologies are in use across the company and whether each is approved ("disposition"), and helps people find the data tied to them. (md, php)
- **Team:** design support for three agile development teams. (md, php)
- **Confidential:** internal product; Jon still works there.

## Grill session, 2026-12-18

1. **Scope.** The page covers the architecture tool only, not the metrics/analytics side or the greenfield product.
2. **What can be shown.** No real screens or data. Use a few simplified diagrams redrawn from scratch with generic labels (e.g. the capability tree's structure, navigation before and after). Captions say they're recreated.
3. **What was broken on arrival** (Jon: "that's about right"): no design system, so each of the three teams built its own UI; navigation didn't match how people looked things up, so finding whether a tool was approved was hard; accessibility had never been checked. The old page: "midway through its lifecycle and lacked rigorous UX foundations".
4. **The story.** Not one fix. Jon is redesigning the whole application himself, with a little research help, working heavily with AI.
5. **State of the work.** In progress. Jon asked to write it as if finished, six months on. Agreed instead:
   - **Published page:** the redesign described in the present tense as design work (structure, design system, AI workflow), no outcomes that haven't happened, plus one line saying it's rolling out.
   - **Future draft, unpublished:** the "six months on" version, kept as a draft to swap in once the work ships, with real results filled in then.

6. **How AI fits** (Jon: "yes, roughly" to a suggestion): AI turns rough flows into working coded prototypes and design-system components rather than static mockups; that's how one designer covers the whole application for three teams. Refined by item 8: Jon is doing the design-system migration himself in code, in VS Code with Copilot.
7. **A decision where the obvious choice was wrong:** parked; Jon wants to think about it. The suggestion put to him (not confirmed): the capability tree as main navigation versus starting from a search by tool name.
8. **Where it stands** (Jon, 2026-12-18):
   - **Design system:** moving the product from its old design system to Fidelity's company-wide one (FDS). Jon is testing working in code himself, doing the full FDS transition in VS Code with Copilot.
   - **Research assistant chatbot:** the team is currently optimizing it.
   - **Homepage:** next, enhance it so it's more navigable.
   - **Detail pages:** redesign in progress.
   - **Search results:** future, redesign them to be clearer.
   - **Subscriptions:** just shipped, users can subscribe to individual items and to capabilities.

9. **The old design system** (Jon, 2026-12-18): a legacy design system used across Fidelity, not one Jon built. The current page's "created and maintained a dedicated design system" needs correcting.

10. **Team, and how it changed** (Jon, 2026-12-18):
   - **As of about July 2026:** three dev teams. One for the main site, one for the metrics side, and one for the software bill of materials (SBOM), an entirely separate website and tool whose data the main product partly pulls in.
   - **Then:** the SBOM team moved to another group and off Jon's plate. At the same time a full-time researcher joined Jon's team.
   - **Recently:** the two remaining dev teams combined into one ("which is great").
   - **Above the dev team:** a product team. Jon floats between both.
   - **Jon in code:** over the past year he has been getting set up as a developer, with repo access, working in code; also using Figma's agents and Figma Make.
   - The product's internal name is left out of this file on purpose: the repo is public.

11. **The researcher's work** (Jon: "yes, roughly", 2026-12-18): research has shaped the chatbot, the new detail-page designs and findability in general. The suggestion he accepted roughly: interviews or usability sessions that shaped the detail-page and homepage redesigns, such as finding that people arrive looking for one specific tool. Specific methods and findings: `[[?]]`.

12. **Detail pages:** parked (Jon: "it's complicated", come back with more time). Suggestion put to him, not confirmed: lead with whether the tool is approved, what to use instead and who owns it.

13. **How design reviews changed: agency proof versus trust** (Jon, 2026-12-22, offered as "the first thing that comes to mind"; he's unsure it belongs in the case study and will also think of a product decision).
   - **At agencies:** clients needed a lot of proof before implementing anything. A fairly waterfall process: research (competitive, user), an audit of the site, findings and recommendations, approval, then a design phase of iterations and reviews. Every review had a presentation explaining what was done, what was found, what changed and why.
   - **Why Jon relied on it:** it became the source of truth for why the project was where it was. Example: when the main client stakeholder changed mid-project and the new person asked "what are you all doing here?", the opening "meta slides" restated the objective, the goals and what was being changed and why. They might not be convinced, but the work stood on a foundation.
   - **His habit:** he built the presentation from the start of the project as the working source-of-truth document, so it turned into the presentation naturally rather than being assembled from notes at the end.
   - **At Fidelity:** he started doing the same. His manager interrupted and cut to the chase; he wanted the details. Jon was frustrated at first: the manager would see the end result and ask questions the presentation would have answered. Design reviews were 30 minutes; Jon wanted at least an hour; the manager refused.
   - **The shift:** Jon moved to the manager's way. It was "kind of fine", and a lot less work. After it happened once more, Jon asked in a one-on-one whether he just wanted the end result. The manager: he trusts that Jon knows what he's doing, wants to see the best thing Jon could come up with, doesn't need to see how he got there, and knows that if something needs questioning, the other work exists and they can look at it.
   - **Where Jon landed:** what felt like friction turned out fine. The original way still has merit: much of that work has to happen anyway and was always useful. He'd still like to add some documentation of design decisions, and how they were reached, to the process.

## Open questions

- The two or three decisions that carry the story: situation, options, choice, cost.
- Research: what specific findings changed a design?
- Detail pages: what's changing and why (parked, item 12).
- The decision where the obvious choice was wrong (parked, item 7).
