---
name: journey-review
description: Single entry point for reviewing or designing any multi-screen user workflow. Walk a persona's real job through a product, generate 3 competing single-page Nano Banana 3 workflow boards (default: 2 × Opus 5.6 + 1 × GPT-6.3 Astra) plus a Gemini 4 Neon UI copy & wording spec, compare and blend the best design, and hand the winning workflow to builders with Neon owning final UI wording and full verification. Use for "/journey-review", "workflow board", "give me workflow options", "Nano Banana workflow", "review this workflow", "design this workflow", "is this flow intuitive", "walk the salesperson's day", or "make the payment flow easier". Orchestrates bench-journey, bench-journey-review, ui-directions, and flow-wireframe under the hood so the user only needs to call this one skill.
disable-model-invocation: true
---

# Review a user journey

A feature map says where each screen is. A journey says what a person is trying to get done, across
screens, in the order their work happens. Most UX problems that matter live between screens: a
salesperson at an outlet has to collect cash before the app lets them print, has to leave the sale to
fix a quantity, re-types a customer the visit already knows, or cannot find how to take part payment.
No single screen looks wrong, yet the job is slow and confusing. This skill finds those problems,
finds their cause, designs the better flow and gets it built.

It sits on top of the project's verification skill (`.claude/skills/verify-<app>/`): the helper drives
the app and the feature map says where things are. It does not judge colours, spacing or one screen's
layout; hand that to `uiux-review`.

## 0. Inputs

- The project's verification skill and feature map. None: run `verify-skill-create` first.
- The journey: who (persona and where they are: in an outlet on a phone, at a depot desk), the job
  in their own words, how often they do it, and what is at stake (money, stock, a customer waiting).
- The product's own rules: `AGENTS.md`, any product contract (`docs/product-contract.md` in Mikono),
  domain rules that constrain order (an invoice before a receipt; stock issued before it is sold).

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
Read the code for each screen as you go (`how` for an unfamiliar subsystem): what the screen requires,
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

### Single-page coherent workflow boards (2 × Opus 5.6 + 1 × GPT-6.3 Astra → Nano Banana 3 + Neon Copy Spec)

When designing a new feature or rethinking a multi-step workflow where cross-screen coherence is the hard part (3–5 connected screens that complete one job), **never settle for a single shot** — generate **3 competing variations** plus a **Gemini 4 Neon UI copy spec** before writing code:

1. **Three independent architects design in parallel** on the exact same brief/critique, each from a genuinely different starting perspective (default: **2 × Opus 5.6 + 1 × GPT-6.3 Astra**; optional `--all-opus` or `--cross-family`):
   - **Variation A (Opus 5.6)** — Operational Clarity & Reconciliation Bridge
   - **Variation B (Opus 5.6)** — Split-Context Workspace & Rapid Drill-Down
   - **Variation C (GPT-6.3 Astra)** — Trend & Exception-First Comparison
   Each writes a structured workflow map, builder contract, and one self-contained fenced **Nano Banana 3** prompt.
2. **Nano Banana 3 renders 3 competing single-page boards in parallel** (`nb3`, `2K`/`4K`, `16:9` or `3:2`, optionally anchored via `--ref` to cleared, privacy-safe PNG/JPEG/WebP screenshots — never recordings or real customer PII). Each board puts **all 3–5 screens of that variation on ONE coherent page in ONE generation** with numbered step headers, transition arrows, locked design tokens, and reconciled fictional figures.
3. **Gemini 4 Neon (`high`) owns real in-app UI copy & wording (`copy-spec-neon.md`):** Text inside Nano Banana 3 boards is visual layout guidance only — never copy vague wording from images into production. **Gemini 4 Neon** authors the authoritative UI copy spec (headings, labels, filter chips, button verbs, empty/quiet/error/incomplete states, export scope descriptions) and **reviews/tightens the actual UI copy in code** before shipping so applications stay direct, concrete, and unambiguous.
4. **Compare side by side, pick/blend the best, then hand to builders**: show all 3 competing boards in a side-by-side HTML comparison, pick the winning structure + borrow the strongest elements from the other two, and pass the blended spec + boards + `copy-spec-neon.md` (`builder-handoff.md`) directly to **Opus 5.6** and/or **GPT-6.3 Astra** for implementation, with **Gemini 4 Neon** finalizing all user-facing copy (live code owns exact data, arithmetic, permissions, and domain rules).

On the bench, run this directly via `bench-journey-review` (always using cleared, synthetic/privacy-safe PNG/JPEG/WebP `--ref` screenshots):
- **Default (2 × Opus 5.6 + 1 × GPT-6.3 Astra + Neon copy spec from a brief):** `bench-journey-review --brief feature-brief.md [--ref existing.png]` (or `--feature "<description>"`)
- **Default from a cleared synthetic Ardia recording:** `bench-journey-review --synthetic-reviewed "$RUN" --concept [--ref existing.png]`
- **Optional modes:** `--all-opus` (3 × Opus 5.6), `--cross-family` (Opus 5.6 + Astra + Neon), or `--single-board` (1 fast Opus 5.6 board)

For each journey with material friction, sketch two or three alternative flows (one that keeps the
current screens and only reorders or pre-fills; one that merges or removes steps; one bolder if the
constraint allows it). Judge them against the yardstick, the domain rules and the product contract,
and pick one with the reason. Write the chosen flow as a target ledger: the same columns, fewer
overhead steps. For non-trivial UI, produce either the single-page coherent Nano Banana 3 workflow board above or a `flow-wireframe` in the project's design language.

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
