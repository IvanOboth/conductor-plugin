---
name: conductor-gemini
description: Default recommended lead for new Conductor runs and automated epics in Antigravity with standalone Gemini 4 Neon (high) as orchestrator and primary builder, native Antigravity subagents and Python workflows for parallel work, subscription-clean cross-family lanes via ask-codex (GPT-6.3 Astra for heavy builds/migrations, architecture trials, code review and independent runtime checks of Neon work) and ask-claude (Opus high for UI/UX, visual design, 3D, modeling, rendering, architecture trials, surgical edits and critical review; optional Fable 5.2), and desktop-and-phone HTML report artifacts. Use for /conductor-gemini, $conductor-gemini, "conductor gemini", "Gemini-first orchestration", or Antigravity-led multi-lane builds.
---

# Conductor Gemini

Run the full Conductor workflow in Antigravity with **standalone Gemini 4 Neon High** (`gemini-4-neon-high`) as the orchestrator and primary builder. **Standalone Gemini 4 Neon (`high`) via `/conductor-gemini` is the default recommended lead for new Conductor runs and new automated epics** (existing Codex runs remain on GPT-6.3 Astra, Claude Code retains Opus, and resumed profiles and host constraints stay unchanged). For multi-lane `/conductor-gemini` runs, epic orchestration, high-stakes code, and all filmmaking work, keep the parent Antigravity session on **standalone Gemini 4 Neon High** (`gemini-4-neon-high`) — because `invoke_subagent` / `run_workflow` (`model="inherit"`) inherit the parent session's model selection and high-stakes/filmmaking lanes stay on standalone `Neon High`. On `agy` v1.6.2+ (verified against live `https://antigravity.google/docs/models.md` on 22 Dec 2026), **Gemini Helium (`gemini-helium-high`)** is the fast workhorse for bounded CRUD, mechanical sweeps, and test lanes — both as the default **Antigravity Orchestrator** executor (`Neon High` planner + `Helium High` executor when available, with Gemini Hydrogen as fallback; `agy` v1.6.2+ also supports `Neon` as an executor at lower effort, e.g. `Neon High` planner + `Neon Low` executor) and as an explicit parallel subagent or `ask-gemini` lane (see **The 3-layer stack** below). Gemini 4 Neon handles grounding, planning, work orders, core implementation, performance optimization & dead-code pruning, high-stakes writing, media inspection, 100% of filmmaking, integration, and final acceptance. Subscription-clean cross-family lanes go to **Claude Opus (`high`, `ask-claude`)** for **UI/UX, visual design, 3D, modeling, and rendering** (one implementation owner, independent critique, Fable 5.2 optional only), surgical existing-codebase slices, consequential architecture trials, and critical diff reviews; **GPT-6.3 Astra (`high`, `ask-codex`)** for heavy greenfield builds, cross-language migrations, consequential architecture trials, routine and critical code reviews, and independent runtime checks of Neon work; and **Fable 5.2 (`high`, `ask-claude`)** strictly as an optional second opinion or cold read.

**This profile exists to finish ambitious work on Google AI Ultra while keeping every provider subscription-clean.** Long-running migrations, multi-surface features, high-stakes client documents, media-heavy QA, vault work, and epics across sessions all belong here. Verification is part of the machinery that lets large work ship safely, not a reason to attempt less.

**The orchestrator never delegates three things: the plan, the work orders, the final review.** That holds in every profile.

## The 3-layer stack

Pick the lightest layer that matches the work's complexity and risk — do not over-orchestrate bounded lanes, and do not under-verify high-stakes forks:

| Layer | Role | Model setup & when to use *(verified on `agy` v1.6.2+)* |
|---|---|---|
| **1. Antigravity Orchestrator** | Within-lane `plan -> execute -> remand` loop | **Opt-in for bounded CRUD, mechanical sweeps, and test lanes:** on `agy` v1.6.2+, Antigravity Orchestrator (`Orchestrator (Neon)`) defaults to **Gemini Helium (`High`)** as its executor when available, with **Gemini Hydrogen** as fallback, and also supports **Gemini Neon** as an executor at lower effort (e.g. **`Neon High` planner + `Helium High` executor**, or **`Neon High` planner + `Neon Low` executor**) with automatic remand on test failure. In headless `agy -p` (`ask-gemini`), `--model gemini-pro-orchestrator-neon` (`Orchestrator (Neon)`) defaults to **`Neon High` planner + `Helium High` executor** (with Gemini Hydrogen as fallback and Neon also eligible as executor at lower effort) on `agy` v1.6.2+. **For epic orchestration, high-stakes code (money, payments, auth/RBAC, schema/data migrations, production data), and 100% of filmmaking: always use standalone `Gemini 4 Neon (High)` (`gemini-4-neon-high`), never Orchestrator.** |
| **2. `/conductor-gemini`** *(this skill)* | Multi-lane orchestration, parallel fan-out, and cross-family verification | Default recommended lead for new Conductor runs and automated epics: parent on **standalone `Neon High`** coordinating parallel `invoke_subagent` / `run_workflow` lanes (`Neon High` for complex/core work; **Gemini Helium** as the fast workhorse for bounded CRUD, mechanical sweeps, and test lanes) plus subscription-clean cross-family handoffs to **Opus (`high`, `ask-claude`)** for UI/UX, visual design, 3D, modeling, rendering, architecture trials, surgical edits and critical review (Fable 5.2 optional only), and **GPT-6.3 Astra (`high`, `ask-codex`)** for heavy builds, migrations, architecture trials, routine and critical code review, and independent runtime checks of Neon work. |
| **3. [`/council`](../council/SKILL.md)** | High-stakes multi-model audit & peer-review consensus | Use for hard architecture forks, ambiguous root causes, major design bets, or high-risk PRs where one reviewer is not enough. **Mode A (Review Council)** runs 3 independent families read-only in parallel (`Neon + Opus + Astra`) for `/10` PR scorecard rounds; **Mode B (Consensus Deliberation Council)** runs the **4-seat frontier panel (`Gemini 4 Neon + GPT-6.3 Astra + Claude Opus + Claude Fable 5.2`)** through blind Round 1 -> anonymized Round 2 peer review (`Proposal A–D`) -> Round 3 consensus verdict & dissent ledger. Never use `/council` for filmmaking (Gemini 4 Neon only) or trivial 1-file fixes. |

## Profile and shared authority

Set `profile: conductor-gemini` in the run and in every work order. This file owns model routing, fan-out transport, and review policy within the run. The mixed-model default assignments in [Conductor](../conductor/SKILL.md), the Codex-first assignments in [Conductor Core](../conductor-core/SKILL.md), and the single-family substitutes in [Conductor Claude](../conductor-claude/SKILL.md) do not override `profile: conductor-gemini`.

Read the current [shared Conductor source](../conductor/SKILL.md) for **What earns an agent**, **Sizing the fan-out**, **Review gates** (including **Review rounds: decide by round 2** and the significant-findings rule), **Closing step: run-report**, and the **Browser video evidence** block (**Choose evidence before recording**), and read [references/report-design.md](../conductor/references/report-design.md) for the **Report design contract** (including **Help Ivan understand**). Those shared contracts govern dispatch discipline, fan-out sizing, review round stops, report structure, and evidence selection without change. Reread the report design contract and the browser-evidence block from disk before authoring or revising any report.

## Subscription-clean transport rule (critical)

Every family bills to its own subscription. Never cross-bill a model onto the wrong quota pool:

- **Gemini 4 Neon (`high`, default; `xhigh` only to retry a thin `high` pass) and Gemini Helium (`high`, fast workhorse)** run natively in Antigravity on Ivan's **Google AI Ultra** subscription:
  - **Inline** for scouting (`read_file`, `run_command`), single-tool mutations, or tightly-coupled edits where subagents would thrash the same files.
  - **`invoke_subagent`** for 1–2 bounded parallel Gemini lanes (`model="inherit"` keeps `Gemini 4 Neon (High)` for core/complex work; select **Gemini Helium** for fast bounded CRUD, mechanical sweeps, and test lanes). Give parallel writers `workspace: "share"` (shared repo object store, isolated working tree) or `workspace: "branch"` (isolated clone); keep readers and verifiers on `workspace: "inherit"`.
  - **`run_workflow`** (Python `parallel()` / `pipeline()` over Gemini 4 Neon or Gemini Helium agents) for an enumerated work-list of 3+ independent items, staged build -> review pipelines, competing drafts, or fix-until-green loops.
  - When invoked headlessly from another harness, `ask-gemini` supports `gemini-4-neon-{low,medium,high,xhigh}` (default `ask-gemini -m gemini-4-neon-high --no-fallback`), `gemini-helium-{low,medium,high,xhigh}` (fast workhorse for bounded CRUD, mechanical sweeps, and test lanes), and `gemini-pro-orchestrator-neon` (`Orchestrator (Neon)`, defaulting to `Neon High` planner + `Helium High` executor with Gemini Hydrogen as fallback, and Neon also eligible as executor at lower effort on `agy` v1.6.2+). Add `--write` for writable lanes, and always pass `--no-fallback` so the wrapper never silently switches to the paid API (`\$3/\$15` per Mtok, no tools).
- **Claude Opus and Fable 5.2** MUST be dispatched exclusively via **`ask-claude`** (`ask-claude --plan -m opus`, `ask-claude --accept-edits -m opus`, `ask-claude --plan -m fable`) so they bill to Ivan's **Claude subscriptions** (Orca accounts). **NEVER** dispatch Claude through Antigravity `/swarm` Opus (which counts against Google AI Ultra quota), even if Claude accounts are exhausted — **GPT-6.3 Astra (`high`)** via `ask-codex` is the required Codex cross-family gate for Gemini-authored work (routine and critical alike), and Opus (`high`, `ask-claude`) is added on critical work when Claude accounts are available. If Claude accounts are exhausted, a passing Astra (`high`) review still clears critical work (labelled `cross-family (Astra); Opus skipped — Claude quota exhausted`); if both Astra and Opus are unavailable on a critical change, shipping is blocked. Keep `/swarm` strictly for interactive multi-agent Gemini boards if Ivan explicitly invokes `/swarm`.
- **Claude project commands.** Headless `--accept-edits` still asks for approval to run project scripts. For an authorized edit in an isolated, trusted checkout, inspect the scripts and pass one `--allow-command 'pnpm lint:tokens'` per required command. Include any required bench wrapper and arguments verbatim. Give the worker those same commands to run separately. Keep reviews on `--plan` without grants. If a command needs shell syntax or the checkout is untrusted, handle verification separately.
- **GPT-6.3 Astra (`high`)** runs via `ask-codex -m gpt-6.3-astra --effort high` on the ChatGPT Pro subscription. Always pass the model and effort. Reserve `--effort persistent` for explicit, bounded multi-hour autonomous runs.

## Full scope (all repositories)

`conductor-gemini` works across **all repositories** — product repositories, client personal-data runs, and the vault (`~/dev/ivan-oboth`). There are no personal-data or vault bans on Gemini 4 Neon (Ivan, 21 Nov 2026).

When working inside the vault (`~/dev/ivan-oboth`), follow vault git discipline strictly:

- **Interactive Antigravity `conductor-gemini` session:** run `git pull --ff-only` before starting edits and before pushing, commit only explicit paths (`git add <file1> <file2>`), and push at checkpoints directly in `~/dev/ivan-oboth`.
- **Headless `ask-gemini --write` lanes inside the vault:** write only the assigned files and leave all git mutations (`git add`, `git commit`, `git push`) to the orchestrator.
- Never run `git add -A`, `git stash`, `git reset`, or `git checkout` on the shared vault tree.

## Routing

| Work | Model (effort) | Transport and reason |
|---|---|---|
| Grounding, plan, work orders, integration, final acceptance | Gemini 4 Neon (`high`) | Native Antigravity parent; default recommended lead for new Conductor runs and automated epics |
| Consequential architecture plans (architecture trial) | Opus (`high`) + GPT-6.3 Astra (`high`) | Independent read-only proposals against the same brief (`ask-claude --plan -m opus` and `ask-codex -m gpt-6.3-astra --effort high`); Neon compares and logs results and picks one direction. Empirical trial only: no extra approval gate and no two writers |
| Performance optimization, CI speedups, dead-code pruning, and deep perf chasing | Gemini 4 Neon (`high`) first pass; escalate stuck bottlenecks to Opus 5.6 (`high`, optional `xhigh` only when stuck) | Neon handles fast first-pass perf optimization, CI speedups, and aggressive dead-code pruning (35% vs 9.5% vs Astra); escalate hard/plateaued performance chasing and compiler/runtime bottlenecks to Opus 5.6 (`ask-claude --accept-edits -m opus`) paired with GPT-6.3 Astra (`high`) cross-family review |
| Core implementation, refactors, terminal, CI, infra, tests | Gemini 4 Neon (`high`) | Inline, `invoke_subagent` (1–2 parallel slices, `workspace: "share"`/`"branch"` for writers), or `run_workflow` (3+ items / pipelines) |
| Bounded CRUD, mechanical sweeps, and parallel test lanes | Gemini Helium (`high`) or Antigravity Orchestrator (`Neon High` + `Helium High` / `Neon Low`) | Fast workhorse via `invoke_subagent`, `run_workflow`, `ask-gemini -m gemini-helium-high --no-fallback --write`, or `ask-gemini -m gemini-pro-orchestrator-neon --no-fallback --write`; keep high-stakes code on standalone `Gemini 4 Neon (high)` |
| High-level architectural adviser, Plan gate & Epic close (`sev:1`/`sev:2`/critical epics) | GPT-6.3 Astra (`high`) | `ask-codex -m gpt-6.3-astra --effort high` — genuine cross-family architectural insight on Neon plans/epics (relieves Fable weekly cap); on Epic close enforce blocking-only + Round-2 stop; fall back to Opus / Fable 5.2 if Codex is unavailable |
| Heavy greenfield builds and cross-language codebase migrations | GPT-6.3 Astra (`high`) or Gemini 4 Neon (`high`) | `ask-codex -m gpt-6.3-astra --effort high --worktree <branch>` (89.6% Vals Code Migration, 67.3% Terminal-Bench 4.1, ~2× faster wall-clock completion); include exact anchors for surgical edits to existing codebases |
| UI/UX, visual design, 3D, modeling and rendering | Opus 5.6 (`high`) | Leads even under Neon: `CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus` for direction and `ask-claude --accept-edits -m opus` (isolated checkout / exclusive files) for one implementation owner; explicitly supply Neon-written copy (or forbid invented filler/explanatory UI copy) and run a quick Neon copy scrub before shipping; pair with independent cross-family visual critique and Astra (`high`) code review/checks to catch Opus implementation rough edges; Fable 5.2 (`high`) optional only |
| Long-horizon autonomous backend rewrites / migrations (opt-in only) | GPT-6.3 Astra (`persistent`) | `ask-codex -m gpt-6.3-astra --effort persistent --worktree <branch>` (already live in `ask-codex`) ONLY as an explicit opt-in for bounded multi-hour backend rewrites or autonomous migrations with a time budget; burns Pro weekly quota fast — never default |
| High-stakes writing (counterparty mail, proposals, board/client documents) | Gemini 4 Neon (`high`) | Primary author (never Opus 5.6 for user-facing copy); optional second opinion / cold read via Fable 5.2 (`ask-claude --plan -m fable`) |
| Volume writing (internal docs, drafts, routine mail, UI copy) | Gemini 4 Neon (`high`) | Inline or `run_workflow` `parallel()`; user-facing writing and routine copy stay on Neon, never Opus 5.6 |
| Filmmaking (story rooms, scripts, dialogue, Seedance blocks, film audits) | Gemini 4 Neon (`high`) ONLY | Standing rule (21 Nov 2026): 100% Gemini 4 Neon; never route filmmaking to GPT-6.3 Astra, Opus, or Fable |
| Media inspection (screenshots, recordings, images, video, audio) | Gemini 4 Neon (`high`) | Native Antigravity `read_file` or `ask-gemini -m gemini-4-neon-high --no-fallback --file <path>`; keep all audio/video on Neon (Opus 5.6 still has no audio) |
| Routine cross-family diff review of Gemini-authored work | GPT-6.3 Astra (`high`) required | `ask-codex -m gpt-6.3-astra --effort high`. Use Opus at `high` if Astra is unavailable |
| Critical / architectural cross-family diff review of Gemini-authored work | GPT-6.3 Astra (`high`) + Opus (`high`) when available | Run in parallel. Follow step 3 for unavailable reviewers |
| Runtime verification | Fresh Neon (`high`) for web, CLI and logs | Separate Astra (`high`) for Neon-built work requiring independence, native devices via [mobile-app-testing](../mobile-app-testing/SKILL.md) and Codex-only tools via `codex-computer-use` |
| Optional high-stakes writing second opinion / cold read | Fable 5.2 (`high`) | `ask-claude --plan -m fable` (never Opus 5.6 for copy/writing) |
| Bounded high-volume classify / extract | Gemini 4 Neon (`high`) or GPT-6 Luna (`high`) | `run_workflow` `parallel()`, or `ask-codex -m gpt-6-luna --effort high`; orchestrator reads output before acting |

**Effort & guardrails.** Gemini 4 Neon defaults to `high`; use `xhigh` only to retry a thin `high` pass. **Gemini Helium** (`gemini-helium-{low,medium,high,xhigh}`) defaults to `high` for fast bounded CRUD, mechanical sweeps, parallel subagents, and test lanes (escalate to standalone `Gemini 4 Neon High` if a Helium lane stalls or touches high-stakes code). **GPT-6.3 Astra** defaults to `high` for builds, migrations, architecture trials, and all code reviews (`xhigh` only after a thin `high` pass; `--effort persistent` is already live in `ask-codex` as an explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget — never default). **Opus 5.6** defaults to `high` for UI/UX, visual design, 3D, modeling, rendering, architecture trials, surgical edits, and cross-family review; review lanes stay capped at `high`, optional `xhigh` is strictly for stuck deep performance chasing or architecture retries, and **never use Opus `max`** (slow/costly). Always put explicit time budgets and stop conditions on Opus 5.6 lanes (never unbounded "keep going until great" loops), keep all audio/video on Gemini 4 Neon (Opus 5.6 still has no audio), and never let Opus 5.6 invent user-facing UI copy (supply Neon-written copy and run a Neon copy scrub before shipping). Fable 5.2 runs at `high` when optionally invoked, never `xhigh` or `max` by default.

**Critical** means any of: it deploys to production or changes production data; it touches auth, payments, money, or personal data; it is a schema or data migration or otherwise hard to reverse; it is a client-facing deliverable (proposal, deck, flagship UI surface); or it changes the routing and agent configuration. Every `sev:1` item is treated as critical.

## Choosing the orchestration mode

Apply the shared **What earns an agent** gate first. Scout inline and give each worker a concrete deliverable. Follow the shared [parallel capacity rule](../conductor/SKILL.md#sizing-the-fan-out). Use live slots and queue overflow. A list of 12 or 15 independent assignments is valid. Three selects a workflow transport.

| Shape | Mode |
|---|---|
| Single-file edit, scouting, or coupled chain | **Inline** — **standalone `Neon High`** for epic orchestration, high-stakes code & film; opt-in Antigravity Orchestrator (`Neon High` planner + `Helium High` executor, or `Neon High` planner + `Neon Low` executor on `agy` v1.6.2+) for bounded CRUD/mechanical/test lanes |
| 1–2 bounded parallel lanes, or next step depends on judging the previous result | **`invoke_subagent`** (`workspace: "share"` or `"branch"` for parallel writers; `inherit` for readers; `Neon High` for core/complex work or **Gemini Helium (`High`)** for bounded CRUD/mechanical/test lanes) |
| Enumerated work-list of 3+ independent items, build -> review pipeline, competing drafts, or fix-until-green loop | **`run_workflow`** — Python `parallel()` / `pipeline()` over Gemini 4 Neon (or **Gemini Helium** for fast bounded CRUD/mechanical/test sweeps) agents |
| Cross-family diff review, runtime mechanics, or Claude taste / cold-read pass | Background shell command (`run_command`) calling `ask-codex` or `ask-claude` |
| High-risk PR `/10` multi-provider audit or ambiguous architecture / root-cause fork | **[`/council`](../council/SKILL.md)** — Mode A (fast 3-family review rounds) or Mode B (blind investigation + anonymized peer-review consensus) |

Do not poll background subagents, workflows, or commands in a loop: the harness notifies you automatically when they finish. Do independent work meanwhile or end your turn to wait for completion.

## The loop

Steps 1, 4, and 5 belong to the orchestrator and are never delegated.

**1. Plan — orchestrator.** Scout the code yourself with reads, greps, and git commands. Write precise work orders carrying exact file paths, line anchors, contracts, acceptance checks ("Done means: ..."), what NOT to touch, deliverable paths, and routing metadata (`profile: conductor-gemini`, `model`, `effort`, `reason`, `critical`, `review_family`).

For **consequential plans** (major architectural forks, multi-module contracts, consequential epics), run the **architecture trial**: send the **same neutral brief** to independent read-only **Opus (`high`, `ask-claude --plan -m opus`)** and **GPT-6.3 Astra (`high`, `ask-codex -m gpt-6.3-astra --effort high`)** proposals, compare both on concrete technical merits, log the comparison and chosen direction in the run record/report, and assign **one implementation owner**. The trial is an empirical comparison only — never an extra approval gate, never two competing writers.

Every dispatched order (subagent, workflow agent, `ask-codex`, or `ask-claude`) ends with a time budget ("aim to finish within 20 minutes", advisory; keep your own timeout) and the verbatim unattended-lane paragraph below. Never put it in the main loop, where Ivan may be there to answer:

> A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.

**2. Dispatch — parallel.** Launch independent lanes up to live capacity and refill free slots from the queue. Give every parallel write lane its own workspace (`workspace: "share"` / `"branch"`, or `ask-codex --worktree <branch>`, or exclusive file ownership for `ask-claude --accept-edits`). No two write lanes may share a file.

Cross-family CLI invocations (see [references/codex-cli.md](../conductor/references/codex-cli.md) for wrapper flags):

```bash
# Heavy build or migration lane via GPT-6.3 Astra (isolated worktree, ChatGPT Pro subscription)
ask-codex -m gpt-6.3-astra --effort high --worktree lane/<slug> --context <order.md> --output <scratchpad>/astra-build.md \
  "Execute this work order on the worktree branch. Commit your changes and return files changed, verification evidence, and anything unconfirmed."

# UI/UX, visual design, 3D, modeling or rendering lane via Opus (isolated checkout, Claude subscription)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --accept-edits -m opus --context <order.md> \
  "Execute this design/3D work order on your owned files. Return files changed, rendered evidence paths, and anything unconfirmed." > <scratchpad>/opus-design.md

# Review Gemini or Opus code in fresh context. Include the shared senior code review instructions in the order.
ask-codex -m gpt-6.3-astra --effort high --context <order.md> --output <scratchpad>/astra-review.md \
  "Review code, architecture and business logic against the order. Do not edit files. Give a verdict and proven blockers with file:line and a failing case. Separate non-blocking Design guidance in round 1. State material gaps."

# Cross-family diff review, architecture proposal or design critique via Opus (Claude subscription)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus --context <order.md> \
  "Review the diff against the acceptance criteria in the context file. Check architecture and business logic. Give file:line and a realistic failing case for each blocker. Separate first-round Design guidance from the verdict. Mark anything you could not confirm." > <scratchpad>/opus-review.md

# Optional second opinion / cold read via Fable 5.2 (Claude subscription)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m fable --context <brief-and-draft.md> \
  "Cold-read this draft against the brief. List only concrete defects in clarity, tone, accuracy, or reader action." > <scratchpad>/fable-cold-read.md
```

**3. Cross-verify — different family eyes.** Every change that ships gets cross-family review in fresh context (requirements and diff only, never the author's verdict, never self-approval):

- **Routine Gemini-authored changes:** Use **GPT-6.3 Astra (`high`)** in fresh context. If Astra is unavailable use Opus at `high`. For Claude/Opus-authored code (including Opus-led UI/UX, visual design, 3D, modeling and rendering builds) use **GPT-6.3 Astra (`high`)**, or fresh Gemini if Astra is unavailable. Split mixed diffs by author and check the integrated result. Apply the shared [senior code review](../conductor/SKILL.md#senior-code-review) instructions and report **Design guidance** separately from the merge verdict.
- **Critical / architectural Gemini-authored changes (or when requested):** **GPT-6.3 Astra (`high`)** is the required Codex cross-family gate, and **Opus (`high`, `ask-claude --plan -m opus`)** is added in parallel whenever Claude accounts are available. If Claude accounts are exhausted, a passing Astra (`high`) review still clears critical work (labelled `cross-family (Astra); Opus skipped — Claude quota exhausted`). If Astra is unavailable, a passing Opus (`high`) review clears it (`cross-family (Opus)`). If **both** Astra and Opus are unavailable on a critical change, **shipping is blocked** — never ship a critical change on Gemini self-review alone.
- **GPT-authored lanes:** Reviewed in fresh context by **Gemini 4 Neon (`high`)** (`cross-family (Gemini)`) and, on critical changes when Claude quota is available, **Opus (`high`)** (`cross-family (Gemini + Opus)`).
- **Runtime / UI verification.** Follow [runtime verification](../conductor/SKILL.md#runtime-verification). Use `ask-gemini -m gemini-4-neon-high --no-fallback --write` in a separate workspace for scoped checks and evidence only. Use a fresh `ask-codex -m gpt-6.3-astra --effort high` for independent checks of Neon work or native tools. Pair Opus-led UI/UX, visual design, 3D, modeling and rendering work with independent cross-family visual critique (Astra or Neon; Fable 5.2 optional only) — never self-approval, and a design critique never replaces independent code review or runtime assertions.
- **Review rounds: decide by round 2.** Follow the shared round-2 stop rule and significant-findings rule in [Conductor](../conductor/SKILL.md#review-gates-non-negotiable): round 1 lists blockers; round 2 reviews only the fixes and what they changed; from round 2 on, only significant findings block merge, and non-significant or out-of-scope items are dropped, not listed in a "Left as is" section or filed as issues; only an active production live fire outside the change gets at most two `LIVE-FIRE:` lines. Reviewers never file issues; the orchestrator owns the judgment. This stop rule is **especially mandatory** when GPT-6.3 Astra reviews, to prevent plausible-concern death loops.

Use honest coverage labels in every report:

| Label | Means |
|---|---|
| `cross-family (Astra + Opus)` | Both GPT-6.3 Astra (`high`) and Opus (`high`) reviewed Gemini-authored work in fresh context |
| `cross-family (Astra); Opus skipped — Claude quota exhausted` | GPT-6.3 Astra (`high`) cleared a critical change while Claude accounts were exhausted |
| `cross-family (Astra)` | GPT-6.3 Astra (`high`) via `ask-codex` reviewed Gemini- or Opus-authored work in fresh context |
| `cross-family (Gemini)` | Gemini 4 Neon (`high`) reviewed Astra- or Opus-authored work in fresh context |
| `cross-family (Opus)` | Opus (`high`) via `ask-claude` reviewed Gemini- or Astra-authored work in fresh context |
| `same-model, fresh context` | A separate Gemini 4 Neon lane reviewed a routine change in fresh context when neither Codex nor Claude could run (never used to clear a critical change) |
| `objective-gate` | Exact tests, typechecks, runtime assertions, or screenshots verified by the orchestrator |
| `orchestrator-only` | Inline work without a separate reviewer |

**4. Review and integrate — orchestrator.** Read every lane's report and actual diff (`git diff --stat` and the changed files). Merge isolated branches/workspaces yourself, resolve conflicts by hand, and run the full applicable test suite and checks before accepting. Rejected work returns as a revised work order naming what was wrong and what correct looks like.

**5. Publish the HTML report (mandatory deliverable).** Matching the shared Conductor contract, every `conductor-gemini` run builds or updates a self-contained, desktop-and-phone responsive HTML report under `<repo>/.conductor/reports/` (keyed `issue-<n>.html` or `<YYYY-MM-DD-slug>.html`; ensure `.conductor/` is gitignored) following [references/report-design.md](../conductor/references/report-design.md) — scaled concisely for small runs, and carrying full evidence, diagrams, and visual proof on larger runs:

- **Contents:** what was asked and built, decisions made and why, tests run (exact commands and results), cross-family review verdicts with honest coverage labels, and visual proof (screenshots or video strictly per the shared **Choose evidence before recording** gate — never record video of opening a static report).
- **Publish and verify (Bench):** run `~/bin/report-link.py <report-path>`, verify HTTP 200 and rendering at desktop and 390px phone widths at `https://bench.tailb5d047.ts.net/reports/<repo>/<file>.html`, and give Ivan the clickable URL labelled **private — Tailscale access required** — never a local disk path.
- **Close:** run `run-report` where available and authorized, and end your final reply with **Needs you**, **Changed**, **Found**.

## Long-horizon runs

Follow the shared **Long-horizon runs** contract in [Conductor](../conductor/SKILL.md#long-horizon-runs): persist the work-list to disk (`.conductor/work-list.md`), phase epics into waves (contract -> fan-out -> integrate/verify), checkpoint and commit at wave boundaries, and resume from committed branches plus the on-disk work-list rather than memory.
