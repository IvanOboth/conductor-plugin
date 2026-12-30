---
name: journey-review
description: Review and redesign real user journeys, including dashboards and multi-screen workflows. Preserve essential information, compare clickable prototypes and verify the built experience against the chosen reference. Use for /journey-review, workflow boards, journey audits, design comparisons and end-to-end usability checks.
---

# Review a user journey

A feature map says where each screen is. A journey says what a person is trying to get done, across
screens, in the order their work happens. Most UX problems that matter live between screens: a
salesperson at an outlet has to collect cash before the app lets them print, has to leave the sale to
fix a quantity, re-types a customer the visit already knows, or cannot find how to take part payment.
No single screen looks wrong, yet the job is slow and confusing. This skill finds those problems,
finds their cause, designs the better flow and gets it built.

It sits on top of the project's verification skill (`.claude/skills/verify-<app>/`): the helper drives
the app and the feature map says where things are. For redesigns this skill owns the comparison between the chosen design and the working application.
Use a separate visual reviewer and keep that verdict distinct from code review.

## 0. Inputs

- The project's verification skill and feature map. None: run `verify-skill-create` first.
- The journey: who (persona and where they are: in an outlet on a phone, at a depot desk), the job
  in their own words, how often they do it, and what is at stake (money, stock, a customer waiting).
- The product's own rules: `AGENTS.md`, any product contract (`docs/product-contract.md` in Mikono),
  domain rules that constrain order (an invoice before a receipt; stock issued before it is sold).

### Start with ordinary work

Write the brief in the user's terms before naming components. What do people check on most
visits, what do they need before acting, and what is rare? Mark frequency as an assumption
unless someone observed or reported it. Walk one routine day with no exceptions and no second
record selected. Someone should be able to read the operation, understand a figure and reach
the normal next step from that state. Give the first screen to that work.

When a user likes an example, record why. Seeing a whole fleet progress is different from
pinning two trucks. Comparing a build with a reference is a review method. It creates no
requirement for comparison controls in the product. Give optional tools space in proportion
to their use. Before adding a repeated control, identify the decision it changes, the evidence
for that decision and the information it would displace. Remove it from the ordinary path if
the task works as well without it. Apply this test again for each journey.

For example, a storekeeper may need physical stock, commitments and available units for one
product. Show how these amounts relate, where issued stock went and what is due in. Keep
incoming supply separate from available stock. Use a trend only with a meaningful time series,
consistent units, a stated period and honest gaps. Verify it against the underlying report.

### Preserve the information people rely on

Before drawing a screen, inventory what this role reads, compares and acts on. Agree which facts
must be visible together at rest, which are one interaction away and which belong in a separate
workflow. Record scope, units, time basis, source, permissions and what a missing value means.
Trace every existing fact and capability to its destination. Explain any proposed removal.

Use the five-second question to check emphasis. People also need to browse, compare and notice
unexpected changes. A dashboard should still be useful when the task queue is empty. Keep the
underlying operation visible on a busy day. Avoid filling a dashboard with an inbox, explanatory
prose or repeated cards of equal weight. Choose a table, diagram, comparison or control only when
it helps this job. An actual inbox can focus on its queue.

### Does this feel made for the person using it?

Judge character separately from accuracy, coverage and ease of use. For a report, review
or workspace, identify the detail that makes the work recognisable before reading the title.
Start with a relationship the person cares about. Decide how scale, rhythm, contrast, space,
illustration or interaction can make it easy to read and memorable. Keep familiar controls.

For example, the check-in, store and cashier times form a handoff trail across a returning
fleet. The same layout would tell a storekeeper little. A stock view can show exactly how
much of the physical stock is committed, with custody elsewhere and deliveries due kept
distinct. In a cash register, the alignment of a dated ledger and its reconciliation marks
may do more than an illustration. A quiet table can have character.

Ask an independent reviewer to hide the title mentally and swap in another department.
What would stop making sense? Point to the choice in the rendered screen, the specific
person it serves and what they can see or do because of it. If only labels, icon or colours
would change, reconsider the composition. A logo, greeting or ornamental chart alone
cannot pass this check. Personal relevance comes from the work and permitted context.
It never requires gathering more personal data.

For a redesign, record **character** as pass, rework or untested with visual evidence and
one sentence of reasoning per supported size and theme. Check an ordinary and a quiet
state. When the character disappears on a phone or in the other theme, revise that view.
Limit this design check to the surface in scope. A small bug fix can preserve a good design.

### Consistent, not identical

Ivan asked for this on 30 December 2026, after a talk by the designer Emmett Shine, and called
it "very, very important". One person speaks differently to a mother, a wife and a colleague
and is still one person. Our apps and their screens should do the same. Two failures count: screens that drift until they look
like different companies, and screens so alike that a driver, a cashier and a director all get
the same page with new labels.

| Stays the same everywhere | Changes with the person and the moment |
| --- | --- |
| What a word, a status and a colour mean | What opens the screen and what gets the most room |
| How to go back, save, correct and confirm | How much is shown at once, and how dense it is |
| How money, dates and units are written | The form: a ledger, a route, a count, a comparison |
| The type, ink and named motion values | Tone, help and pace: one hand in the sun, or a desk |
| The one idea the brand is built on | How that idea shows up in this piece of work |

Never vary the left column for character. A payment, an approval and a deletion must behave
the way people already learned, on every surface.

**Follow one record across the apps.** When the journey in scope crosses roles or apps, take one
order, truck or payment and walk it through each of them. It should be plainly the same record
each time: same name and number, and the same word for the same state. A payment waiting for
confirmation and a posted one keep different words. A figure matches or says why it changed. Each
person should see only the part they need, arranged for their job. When one app finishes its
part, the next should visibly pick it up.

**Check it with the screens side by side.** For a journey with one role and one app, compare with
a neighbouring screen or mark this check not applicable. Otherwise put the same record from two or three roles or
apps on one sheet, with logos and titles hidden. Ask a fresh reviewer two questions.

1. Do these come from the same company? If not, name what drifted.
2. Which job is each one for? If they cannot tell, the screens are identical and the
   composition needs work.

Both answers must hold. Report drift with the shared rule it broke, and put sameness in the
character verdict. For drift, correct the shared token, component or rule first and then the
screen, or the next screen will drift again. Shared fixes outside the request are proposals.
When you write a shared rule, add why it exists and when it applies. A rule without its
reason gets copied where it does not belong.

### Choose the outcome for each role

Answer these questions in the journey's goal and context for each role, including people who
receive the handoff. A preliminary brief can use source evidence while a feature map is pending.
Mark it as a desk review and reserve verification claims for observed runs.

- **Arrival.** What brought them here? What do they need to understand or accomplish?
  Check that different entry points select the same account, period and scope.
- **Reading.** For a report or overview, check whether the person can explain the result,
  comparison and any limits before opening details. Understanding can complete the visit.
  Keep notifications and approvals available separately. Test a quiet day without any tasks.
  Apply the operation checks below only where a real operation exists.
- **Defaults.** Which destination can the app safely choose? Identify facts the person must
  supply or authorize. Editable suggestions need confirmation before becoming recorded results.
- **Confirmation.** What proves the operation succeeded? Identify who can see it and how to
  correct it. Show pending, failed and committed states using actual events.
- **Stopping.** What can wait? Give the person a clear finish and a useful reason to return.
- **Recovery.** Try an interruption, an earlier unfinished task, a wrong account and a failed
  save. Preserve new drafts separately from retryable work. Choose one speed measure and one
  error measure now. Record a baseline in the walkthrough and compare it with the revised path.

Decide whether each role is a consumer recording their own activity or a business user acting on a
shared record. The two need different defaults, ownership, correction rules and measures. When you
build or verify a whole workflow, read
[`references/complete-workflows.md`](references/complete-workflows.md) for that comparison, the
interruption and correction checks, and worked examples.

## 1. Write the journey file

`features/journeys/<id>.md` next to the feature map, so the journey is maintained like a feature and
reused by verification and demo videos. Shape: [`references/journey-template.md`](references/journey-template.md).
Front matter `id`, `persona`, `surface`, `features` (the feature ids it crosses), `sources`. Then:

- `Goal and context`: the job, where and how often it happens, the stakes.
- `Steps the user expects`: the sequence as the person thinks of it, from domain knowledge and the
  product's own vocabulary, written before you look at the app. This is the yardstick.
- `Path in the app`: the routes, screens and controls the app makes them use today, in order.
- `Driving it with <harness>`: preconditions and the commands to walk it, stopping before any write
  the feature map does not mark safe.
- `Gotchas`: what invalidates a walk (demo data, persona gating, offline behaviour).

Give the journey an id no feature file uses. Register it in `features/README.md` under a `## Journeys`
heading (`- [Title](./journeys/<id>.md) covers …`), and make sure the project's checker understands
journeys: `python3 <skill>/scripts/feature_map_check.py --version` must report 4 or later; if it is
older, copy the current one from `verify-skill-create/scripts/` in the same pull request, so CI checks
the journey too. Then run the checker; it validates the journey's sections and the features it lists.

Write `Steps the user expects` first. If you write it after walking the app, the app's sequence leaks
into the yardstick and every flow looks intuitive.

## 2. Walk it and keep a step ledger

Walk the journey as the persona, on the surface they use (native app through `mobile-app-testing`
when that is where they work; the web helper otherwise). Record a ledger, one row per user action:
screen, action, input typed, taps or clicks, waits, decisions the user had to make, errors, back
navigation, and whether the step serves the goal (essential) or the app (overhead). Save a screenshot
per screen and, for a journey that will be redesigned, a recording: it is the "before" evidence.

When you read a feature or journey file, read its pending notes (`features/notes/<id>/`, or
`features/notes/journeys/<id>/`) and its `### Change notes` too: a pending note wins over the body.
Read the code for each screen as you go: what the screen requires,
what it defaults, what it validates, what it does on commit. Steps you cannot drive without writing
shared data are walked to the confirm button and completed from source, labelled so.

## 3. Find the friction

Compare the ledger with `Steps the user expects`. Look for, and cite the step and the code for each:

- **Order mismatch**: the app asks for things in a different order than the work happens.
- **Overhead steps**: steps that serve the system, not the job (choose a list before the only option,
  re-confirm a customer the visit already fixed, a modal that only says "OK").
- **Re-entry**: typing what the app already knows (customer, price, the amount just sold).
- **Dead ends and detours**: no way back without losing work; fixing a quantity means leaving the
  sale; the next action is hidden behind a menu.
- **Mode and surface switches**: jumping between tabs, apps or web and phone to finish one job.
- **Unclear state**: after a commit, the user cannot tell what happened (paid, partly paid, synced,
  printed), or two words name one thing.
- **Field conditions**: one hand, sunlight, slow or no network, a customer waiting; long forms,
  small targets and spinners hurt more here.
- **Error recovery**: a mistake (wrong product, wrong tender) has no simple undo before or after commit.
- **Gating**: the persona can see a step but not complete it, or the reverse.

Rate each finding by impact on the job (blocks, slows every time, slows sometimes, cosmetic) and how
often the journey runs. Count essential versus overhead steps; the ratio is the journey's baseline.

## 4. Find the cause

For the top findings, find why the flow is shaped that way before proposing a change: the data model
forces the order (a payment needs an invoice id), a component is shared with a desktop flow, a
permission check, an offline-sync constraint, or nobody designed it. A redesign that ignores a real
constraint will be rejected in review; a constraint that turns out to be an accident is the cheapest
fix of all.

## 5. Design the better flow

For a complete rethink or a repeated usability problem, use ui-directions and
[the redesign workflow](references/rethink.md) before selecting a layout. Start with the actual page and a question in the person's own words.
Carry the selected reference through every revision. Compare the full first view with it before accepting
the result. Choose the emphasis for this journey without prescribing a number of figures or panels.
Use the same user question and difficult example for every concept. Keep proposals separate
from authorized implementation. Score the implemented phone and desktop journeys separately.

### HTML-First Live Clickable Workflow Prototypes (Default — Zero Nano Banana)

When designing a new feature or rethinking a multi-step software workflow (3–5 connected screens that complete one job), **default to live clickable HTML/CSS/JS prototypes instead of static Nano Banana 3 images** (proven empirically on Mikono: real subpixel sans-serif typography, clickable state transitions/filters/drawers, exact arithmetic, Light/Dark switching, 390px phone verification, and near-1:1 token handoff to Tailwind/React/Expo at zero image-API cost):

1. **Competing blind architects build live clickable HTML apps in parallel** on the exact same brief/critique (default: **2 × Opus 5.6 + 1 × GPT-6.3 Astra** across distinct structural lenses; add **`--broad`** for a **6-seat flagship studio** adding **Fable 5.2** — `3 × Opus 5.6 + 2 × GPT-6.3 Astra + 1 × Fable 5.2` — on app-wide/flagship redesigns):
   - **Variation A (Opus 5.6)** — Operational Clarity & Reconciliation Bridge
   - **Variation B (Opus 5.6)** — Split-Context Workspace & Rapid Drill-Down
   - **Variation C (GPT-6.3 Astra)** — Routine work, supporting evidence and recovery
   Each outputs a complete, offline-safe single-file HTML/CSS/JS app under a neutral blind filename (`prototypes/option-*.html`) with working clicks/filters/drawers, honest quiet/empty/error states, and responsive `1440px` desktop + `390px` phone layouts.
2. **Browser-verify every prototype at `1440px` and `390px`** (`scrollWidth <= clientWidth`, real screenshots captured) and publish **`studio.html`** via `~/bin/report-link.py` so the owner can actually **launch and click through every live prototype** on desktop and phone before choosing or blending.
3. **Gemini 4 Neon (`high`) owns real in-app UI copy & wording (`copy-spec-neon.md`):** Neon authors the authoritative screen-by-screen UI copy spec (headings, labels, filter chips, button verbs, empty/quiet/error/incomplete states, export scope descriptions) and **reviews/tightens the actual UI wording in code** before shipping so applications stay direct, concrete, and free of vague filler.
4. **Selective Nano Banana 3 (`--nb3`, explicit opt-in ONLY):** Reserve Nano Banana 3 strictly for **marketing/landing hero artwork & transparent RGBA layers** (`scroll-craft`), **custom embedded illustrations/photography**, **film/video keyframes**, or when you specifically want a static raster moodboard/deck slide (`bench-journey-review --brief ... --nb3 --ref cleared-shot.png`). Never default to Nano Banana 3 for operational software UI.

On the bench, run this directly via `bench-journey-review`:
- **Default HTML-first (2 × Opus 5.6 + 1 × GPT-6.3 Astra + Neon copy spec + `studio.html`):** `bench-journey-review --brief feature-brief.md` (or `--feature "<description>"`)
- **Flagship 6-seat live HTML studio (`--broad` — adds Fable 5.2):** `bench-journey-review --brief feature-brief.md --broad`
- **From a cleared synthetic Ardia recording:** `bench-journey-review --synthetic-reviewed "$RUN" --concept`
- **Selective Nano Banana 3 raster boards (opt-in only):** add `--nb3 [--ref cleared-shot.png]`
- **Other overrides:** `--all-opus` (3 × Opus 5.6), `--cross-family` (Opus 5.6 + Astra + Neon), or `--single-prototype` (1 fast Opus 5.6 HTML app)

For each journey with material friction, sketch two or three alternative flows (one that keeps the
current screens and only reorders or pre-fills; one that merges or removes steps; one bolder if the
constraint allows it). Judge them against the yardstick, the domain rules and the product contract,
and pick one with the reason. Write the chosen flow as a target ledger: the same columns, fewer
overhead steps. For non-trivial UI, default to the **HTML-first live clickable workflow prototypes** above (superseding standalone `flow-wireframe`).

Money, stock and anything a client sees is a critical design surface: Opus at `high` leads the design pass with one implementation owner and an independent cross-family critique (Fable 5.2 optional only).

## 6. Fix or file

Sort the changes:

- **Fix now**: copy, defaults, pre-fills, ordering within a screen, a missing link or back path, a
  confirmation on a destructive action. Implement in the project's normal PR flow, update the feature
  and journey files in the same PR (`feature-map-update`), and re-walk the journey.
  For a change to saved state, write the state rows in `references/complete-workflows.md` first.
- **Propose**: merging or removing screens, changing the order the domain enforces, new components.
  File an issue with the before ledger, the target ledger, the alternatives considered, the wireframe
  and the acceptance checks. Follow the repo's rules on what needs the owner first.
- **Ask**: a product decision only the owner can make (a policy on credit, who may discount). Put
  it to them with your recommendation and what each answer changes.

## 7. Prove it and keep it proved

After a fix, walk the journey again and compare the ledgers: overhead steps removed, time, the
findings closed. Run the fault, correction, error and speed checks in
`references/complete-workflows.md` against the saved records. Record the after video next to the
before. Turn the journey's measurable facts into a flow contract with `build-flow-contract` (for
example: essential steps unchanged, overhead steps at most N, no re-entry of the customer, a receipt
reachable in one action after payment), so `run-flow-contract` catches a regression later.

### Design acceptance for implementation work

Apply the [built-screen comparison](references/rethink.md#accept-the-built-journey) to each
redesigned journey. Include the information inventory, chosen reference, rationale and difficult
example in every build and review order. Give one writer the implementation. A fresh visual
reviewer compares the rendered screens, and an independent reviewer checks the information
and task outcomes. Review the actual revision even when code checks pass.

A visual pass requires a character pass. If character needs rework or remains untested,
give visual quality the same verdict unless there is already a reason for rework. In the
review record, include the visible choice, the role it serves and its effect in `character_reason`.

Record pass, rework or untested for visual quality, character, information coverage and function separately
for each supported surface and theme. Hold a redesign when a required comparison is missing
or loses to the reference. Revisit grouping when a flaw survives a revision. Keep a proposal
or prototype at the proposal stage until a build is authorized and verified.

## Report

Lead with the job and the verdict for each journey (works, slows the user, blocks), then the
findings ranked by impact with their evidence, the before and target ledgers side by side, the
chosen redesign and why, what was fixed, what was filed and what needs a decision. On the bench,
publish a report page.

## Routing

- Lanes return the ledger and findings in their final message when the harness refuses report-like
  files from subagents; the orchestrator saves them.
- Walking and judging intuitiveness: Opus at `high` (taste and judgment); runtime mechanics on a
  device can go to GPT-6.3 Astra at `high` through `mobile-app-testing`, with Claude judging the screens.
- For UI/UX, visual design, 3D, modeling and rendering, Opus at `high` leads (even under Astra or Neon) with one implementation owner and independent cross-family critique; Fable 5.2 is optional only.
- Use Neon at `high` for independent implementation and Opus for surgical edits. Have a fresh
  GPT-6.3 Astra at `high` review either. For GPT-authored changes, use Neon or Opus. Apply the
  critical gate to money, stock and client-facing flows. Verify the implementation as well as the design.
