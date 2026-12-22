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

14. **Decision: getting the product onto FDS, and how designs reach the developers** (Jon, 2026-12-22, "the uncut gem, we can refine it"). Jon asked to keep out anything that reads as complaining about Fidelity; this entry is written neutrally for that reason.
   - **The situation:** the product has to move to FDS, Fidelity's company-wide design system, which another team owns. Jon is the only designer. Old look versus new, in short: blue versus green, plus new type and other changes.
   - **First attempt, about a year ago** (Jon has been there about a year and a half): Jon learned FDS and handed the dev team a lot of material; they began using FDS's coded components. Progress was slow, the UI still looks the old way, and it stalled as other work took priority.
   - **The reframe:** Jon combined the migration with a second question: with AI tools, what's the best way to deliver designs to developers? Today developers take Figma screenshots into Copilot, their standard tool. Direct Figma-to-code connections aren't available in this environment.
   - **Options tried, on a spectrum:**
     - **Figma Make:** slightly better; the dev team liked it. Jon wasn't convinced it was viable at scale (credits for the whole product).
     - **A simple HTML prototype:** design in Figma, bring it into VS Code, reshape it in code, hand that over as a better reference for Copilot.
     - **Furthest end:** Jon implements the changes himself.
   - **What he's doing now:** he duplicated the product's repo and, in VS Code with Copilot, is redesigning the whole site in FDS directly in code: a new front end on top of the real repo, so it reflects exactly how the application is built and works. Going "pretty well".
   - **Target, at minimum:** full redesign status. The whole UI in FDS, working largely as it does today (new colours and fonts, some simple layout changes).
   - **Why this way:** it's much closer to what the real application needs, so less translation and less work for the dev team. Jon expects his code won't go straight into the repo; at the least it's a far better reference.
   - **Longer term, if it holds up:** Jon works directly in the real repo on feature branches. For each change he uses whatever tool fits (Figma Make, or code directly for a simple change), makes the UI change, and the dev team takes it from there to production-ready.
   - **Cost and timing** (Jon, 2026-12-22): an end-of-year experiment. It's a slow period with a code freeze, and the access setup Jon needed inside Fidelity had kept it on the back burner. Now there's time, so it isn't at the cost of other work. Jon sees little downside: if it fails, they learn what not to do. Upside: it could solve the handoff problem outright, or greatly raise his throughput.
   - **Progress so far:** about 16 hours over a few days. A good facsimile of the site in FDS. He's building the scaffolding (page templates); a lot of refinement is still to come.
   - **Open:** whether the dev team embraces it, and whether it's actually more useful to them.

15. **The underlying problem: there's no source of truth for the UI** (Jon, 2026-12-22). Much of what Jon said here he marked as not printable; what's below is the neutral substance. Keep blame of the previous designer and the dev team out of the page.
   - **What he inherited:** the previous way of working was fast and agile. A change that didn't exist in Figma was designed on top of a screenshot of the live site and handed over. Fast, but no source of truth: no design system, and the Figma files don't reflect the product.
   - **What that produced:** layouts that differ for no reason. Listing pages differ by category; detail pages each differ in their own ways; requirements were added to pages wherever there was room.
   - **Why he couldn't fix it at first:** the speed expected of him meant continuing to work the same way. No time to build a design system or rework the UI.
   - **Example, the disposition pills** (the labels showing whether an item can be used): styled in five different places, so text colour and padding varied from page to page. Jon found this when he tried redesigning the homepage and the pills in the real repo, and Copilot explained why they differed.
   - **His answer: move the source of truth into code.** Standardise the UI there: one definition per component, locked so it isn't changed on the fly ("we have buttons; don't make a new kind of button"). Use Figma where it helps. Later, perhaps rebuild the design in Figma for parity with the code, if direct Figma-to-code connections are approved.
   - **What he wants to avoid:** busywork, such as a full Figma redesign that's out of date as soon as it's built because the live site drifts from it.
   - **Future way of working:** Jon delivers a UI change as a feature branch in code. Even if developers rework it, the reference for how it should look is exact.
   - **Jon's framing:** he needs to get control of the UI, and without direct Figma-to-code tools, working in code is how. "What they're doing is chaos and I can fix it, so I'm going to try to fix it" (not for print as worded).


16. **What I'd do differently** (Jon, 2026-12-22): in the fall of his first year (2025) he proposed a full redesign and estimated six months, honestly, given his whole workload. The team chose agile, incremental changes instead. He wishes he'd done the redesign without asking first: a finished design, or at least something, even needing iteration, would have been easier to sell, and the work would largely be done. Now that he's more established, and with AI, he thinks he could do it much faster.

## Open questions

- The two or three decisions that carry the story: situation, options, choice, cost.
- Research: what specific findings changed a design?
- Detail pages: what's changing and why (parked, item 12).
- The decision where the obvious choice was wrong (parked, item 7).
