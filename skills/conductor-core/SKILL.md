---
name: conductor-core
description: Default lead for new unassigned Conductor runs, automated epics, and engineering leadership from every source (Slack, meeting, issue, etc.), plus compatibility alias for $conductor in Codex. GPT-6.3 Astra (high) scopes and owns engineering, plan, work orders, integration and final acceptance; Opus 5.6 (high) leads UI/UX, visual design, 3D, modeling and rendering, partners on consequential architecture comparison, and reviews the chosen plan before coding on consequential/critical epics; Gemini 4 Neon (high) owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews, and plain-language communication passes.
---

# Conductor in Codex

Use `$conductor` in Codex. `$conductor-core` is a compatibility alias. Both use this one policy and keep the existing profile ID so checkpoints and older work orders resume correctly.

**GPT-6.3 Astra (`gpt-6.3-astra`, `high`) via `$conductor` (`conductor-core`) is the default lead for new unassigned Conductor runs, automated epics, and engineering leadership from every source (Slack, meeting, issue, etc.).** Astra scopes and owns engineering, the plan, work orders, integration and final acceptance. Existing hosts and explicit overrides stay intact: Codex runs stay on GPT-6.3 Astra (`high`), Claude Code keeps Opus 5.6 (`high`) via `/conductor` (or `/conductor-claude`), and explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via [Conductor Gemini](../conductor-gemini/SKILL.md) (`/conductor-gemini`).

- **Opus 5.6 (`high`)** leads **UI/UX, visual design, 3D, modeling, and rendering** even under Astra (one implementation owner, independent critique, **Fable 5.2 optional only**), serves as Astra's **independent architecture partner**, and supplies the required **fresh independent Opus review of the actual chosen plan before coding on consequential or critical epics regardless of severity** (author-independent: Astra checks Opus-authored plans). Compare independent Astra and Opus proposals on a common brief for consequential architecture (log results, pick one direction, one implementation owner, no two writers). Require an **integrated cross-family check before closing** consequential or critical epics.
- **Gemini 4 Neon (`high`)** owns **independent investigation**, **bounded parallel builds** (isolated worktrees by default), **runtime replay** (web, CLI and logs), **eligible cross-family reviews** (never self-reviewing Neon-authored work), and the **plain-language communication pass** (**what people can do now**, **limitations**, **next decision**, **evidence**) on the epic plan and on material progress/close. Keep unrelated specialist roles including Gemini Helium, writing/copy scrubs, media inspection, and 100% filmmaking. Respect explicit model limits and use the subscription launchers below.

**Core exists to finish ambitious work, not to economise on it.** Long-running migrations, ops and automation lanes, multi-module features, epics that span sessions. Review and verification are part of that machinery, not its point. Core has no artificial worker cap for exactly this reason: the run is sized by the work.

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

For a measurable improvement goal with an open solution, follow [measured discovery](../conductor/references/measured-discovery.md). The parent lists the questions and selects fixes. Measurement workers return evidence only.

## Profile and shared authority

Set `profile: conductor-core` in the run and each work order. This file owns Core's model routing, fan-out and review policy. The mixed-model routing tables, historical model rankings, required Claude taste passes and mandatory other-family gates in the sibling Conductor skill do not apply to Core. This includes model defaults in bundled agents and supporting skills; carry the Core profile when invoking them and use their task procedures without importing conflicting routing defaults. User instructions and actual tool permissions still govern the task.

Read the current [shared Conductor source](../conductor/SKILL.md) for **What earns an agent**, **Sizing the fan-out**, **One source, installation paths**, **Closing step: run-report** and **Choose evidence before recording**, and the [report design reference](../conductor/references/report-design.md) for the **Report design contract** (including **Help Ivan understand**). The dispatch gate there is unchanged by Core: scouting is the parent's own work, every worker returns a named artifact, and an item that is a single tool call runs inline however many there are. These remain the single source for report structure, explanation, delivery and evidence selection. Apply the Core review policy below wherever those shared sections call for Claude visual judgment. Resolve relative references from the canonical source directory, not a personal discovery bootstrap. Reread the shared report and evidence sections before authoring or revising and publishing a report.

On other hosts, existing host defaults and explicit overrides stay intact: **GPT-6.3 Astra (`high`)** via `$conductor` / `conductor-core` is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.); Claude Code retains Opus 5.6 (`high`) in its mixed-model `conductor` profile; explicit Antigravity runs retain standalone Gemini 4 Neon (`high`) via [Conductor Gemini](../conductor-gemini/SKILL.md); and [Conductor Claude](../conductor-claude/SKILL.md) stays the Claude-only profile on Opus and Fable 5.2. Do not silently change unrelated sessions, scheduled jobs or global model settings. A continued Core run retains its profile across compaction, checkpoints and worker handoffs unless the user changes it.

## Parent and transport

**Astra should finish the requested outcome.** Treat the request as permission to take the ordinary steps needed to deliver it. When the next step is clear and within scope, do it, verify the result and report what you did. For example, a request to implement, test and merge includes opening the pull request, fixing failed checks and verifying the merge. Ask only when a specific rule requires consent, essential information is unavailable or a consequential choice has no safe default. State exactly what blocks you and continue independent work.

Launch the parent in Codex on `gpt-6.3-astra` at `high` (requires Codex CLI 0.177.x+; verified live on `0.177.3`, where `gpt-6.3-astra` is priority 1 with `272K` default / `872K` max context under ChatGPT login, `text/image/audio` inputs, `multi_agent_version: v2`, and `persistent` / `ultra` efforts). The parent owns grounding, the plan, work orders, integration and final acceptance. A skill cannot switch the already-running parent model. If invoked from Claude Code or Antigravity, explain that the current parent consumes that host's capacity; use its Codex bridge for workers, and preserve a resumable handoff for a GPT-6.3 Astra Codex parent rather than promising Codex-native continuity from that session.

From a Codex parent, dispatch every family subscription-cleanly:

- **Claude project commands.** Run Opus implementation work with `ask-claude --write -m opus` in a trusted, isolated checkout. This grants full shell and file access for that run. Keep using the required test and build wrappers. Use `--plan` for reviews. For deliberately limited edits, use `--accept-edits` with optional `--allow-command` grants.
- **Codex lanes (ChatGPT Pro subscription):** Use native collaboration agents (`multi_agent_v2`) where they can select the requested model and effort; otherwise pass both model (`gpt-6.3-astra` or `gpt-6-luna`) and effort explicitly on every launch via `ask-codex -m <model> --effort <level>` or `codex exec -m <model> -c model_reasoning_effort=<level>`. Account homes default to `gpt-6.3-astra`, so omitting `-m` silently burns Astra quota on Luna lanes. Use a fresh or scoped context when selecting worker effort instead of a full-history fork.
- **Antigravity / Gemini 4 Neon & Gemini Helium lanes (Google AI Ultra subscription):** Dispatch via **`ask-gemini -m gemini-4-neon-high --no-fallback`** (read-only by default for cross-family diff reviews, `--write` for authorized implementation, scoped runtime checks or writing, `--file <path>` for video/audio/image reads). On `agy` v1.6.2+, `ask-gemini` supports `gemini-4-neon-{low,medium,high,xhigh}`, `gemini-helium-{low,medium,high,xhigh}` (fast workhorse for bounded CRUD, mechanical sweeps, and parallel test lanes), and `gemini-pro-orchestrator-neon` (`Orchestrator (Neon)`, defaulting to `Neon High` planner + `Helium High` executor with Gemini Hydrogen as fallback, and Neon also eligible as executor at lower effort). Always pass `--no-fallback` so it never silently switches to the paid API (`\$3/\$15` per Mtok, no tools).
- **Claude Opus / Fable 5.2 lanes (Claude subscriptions via Orca):** Dispatch via **`ask-claude --plan -m opus`** (UI/UX, visual design, 3D, modeling and rendering direction, architecture trial proposals, cross-family diff review, UI taste critique, surgical analysis), **`ask-claude --write -m opus`** (authorized exclusive-ownership UI/3D, surgical implementation, or stuck deep performance chasing escalation), or **`ask-claude --plan -m fable`** (strictly optional design perspective, high-stakes cold read or stuck-architecture second opinion). Note: `ask-claude` has no `--effort` flag and inherits `CLAUDE_CODE_EFFORT_LEVEL` / the Claude home's `effortLevel` (`high` on the bench); unset any lower `CLAUDE_CODE_EFFORT_LEVEL` or pass `CLAUDE_CODE_EFFORT_LEVEL=high` explicitly when launching from an altered shell. **Opus 5.6** defaults to `high` (review lanes stay capped at `high`; optional `xhigh` ONLY for stuck deep perf chasing or architecture retries; **never `max`** — slow/costly), always gets explicit time budgets and stop conditions (never unbounded "keep going until great" loops), never handles audio/video (keep those on Neon — Opus 5.6 still has no audio), and never invents user-facing UI copy (supply Neon-written copy and run a Neon copy scrub). Do not use Claude wrapper agents merely to start Codex workers, and do not launch bundled mixed-profile lane names (`verify-lane`, `write-lane`, `design-lane`) directly under Core.

```bash
# Cross-family diff review of Astra-authored work via Antigravity / Gemini 4 Neon (Google AI Ultra)
ask-gemini -m gemini-4-neon-high --no-fallback --context <order.md> --output <scratchpad>/neon-review.md \
  "Review the diff against the acceptance criteria in the context file. Read-only: do not edit files. Check architecture and business logic. Give file:line and a realistic failing case for each blocker. Separate first-round Design guidance from the verdict."

# Writable performance / dead-code / refactor / high-stakes writing lane via Gemini 4 Neon
ask-gemini -m gemini-4-neon-high --no-fallback --write --context <order.md> --output <scratchpad>/neon-lane.md \
  "Execute the scoped work order in the context file. Touch only the owned paths and return measured before/after evidence."

# Cross-family diff review, architecture proposal or visual critique via Claude Opus (Claude subscription; pin effortLevel=high against altered shells)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus --context <order.md> \
  "Review the diff against the acceptance criteria in the context file. Check architecture and business logic. Give file:line and a realistic failing case for each blocker. Separate first-round Design guidance from the verdict." > <scratchpad>/opus-review.md

# Fresh web, CLI or log verifier. Use a new isolated checkout of the exact candidate (outside the vault).
git worktree add --detach "$verify_dir" "$candidate_sha" && (
  cd "$verify_dir" && ask-gemini -m gemini-4-neon-high --no-fallback --write \
    --context "$verify_order" --output "$verify_report" \
    "Run only the assigned checks. Try a realistic counterexample. Write evidence only to the assigned paths. No source edits or commits."
)
```

Use absolute verification order and evidence paths. Skip the writer wrapper’s `--worktree` option for verification because it asks for a commit. After checking the result, remove only the clean verification checkout you created.

Use the harness's real concurrency and completion mechanisms. Only the Claude harness has Claude Agent/Workflow APIs; Antigravity has `invoke_subagent` / `run_workflow`; Codex has native `multi_agent_v2` collaboration agents plus background shell processes (`ask-gemini`, `ask-claude`, `ask-codex`). Orca supplies terminals and worktrees, not model selection. One owner per writable file, mutable fixture, browser or device; serialize overlapping writes or isolate worktrees. Preserve existing dirty changes and stop only owned processes.

## Choosing the team

After scouting, choose the team automatically. A goal with `$conductor` is sufficient. Keep small or tightly coupled edits in the parent. For substantial independent implementation, dispatch **one or more standalone Neon workers** in parallel by default. Split backend, infrastructure, tests, refactors or other modules by contract and ownership. “Use a Neon team” prefers Neon for all independent implementation. Respect explicit limits such as “Astra and Neon only”. Report a blocked required assignment instead of silently substituting another model.

Keep planning, integration and acceptance with the Codex parent. Route UI/UX, visual design, 3D, modeling, and rendering to Opus (`high`), and add Opus for a surgical edit or an independent critique where it helps. Give another Astra a separate architecture or migration slice when warranted. No standing requirement to involve every provider. For Neon or Opus code, use a fresh GPT-6.3 Astra reviewer at `high` with the [senior code review](../conductor/SKILL.md#senior-code-review) instructions. Split review by author on mixed diffs. Never count the parent integrating a worker’s patch as independent review.

For each parallel Neon writer, choose a unique branch and separate order, report and JSON paths. Run each command as a separate background job from the same repo at the agreed committed base. Example for one worker with shell variables set by the parent:

```bash
ask-gemini -m gemini-4-neon-high --no-fallback --write --worktree "$branch" --base "$base_sha" \
  --context "$order" --output "$report" --json "$record" "Implement the owned slice and commit only assigned files."
```

Check `ask-gemini --help` before first use on a host. If it lacks `--worktree`, create a separate checkout with `git worktree add -b "$branch" "$dir" "$base_sha"` and run the same writer inside it without `--worktree` or `--base`, using absolute artifact paths. Use a separate checkout for Opus writers too. For a second Astra use `ask-codex -m gpt-6.3-astra --effort high --worktree "$branch" --base "$base_sha"`. Keep reviews read-only. Worktrees isolate edits, not credentials or quotas. Account selection can reuse the same account. Never create vault worktrees.

Wait for each job and check its exit, report, branch, dirty files and diff against the base. Inspect partial results before resuming the same branch. Integrate accepted commits, run combined checks, preserve evidence and remove only clean, integrated worktrees you own.

### When the user asks to rethink a UI

For a UI rethink, overhaul, reimagination, world-class redesign or repeated usability failure, start with journey-review and ui-directions before coding. Follow [the redesign workflow](../journey-review/references/rethink.md) for independent concepts, paired phone and desktop views, and separate acceptance checks. Reuse an approved concept. A narrow repair or critique stays scoped.

### UI/UX, visual design, 3D, modeling and rendering

**Opus 5.6 (`high`) leads UI/UX, visual design, 3D, modeling, and rendering even under an Astra parent.** Give Opus the brief, constraints, references, target screens, explicit time budget and stop conditions (`CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus` for direction/critique, and `ask-claude --write -m opus` in an isolated checkout with exclusive file ownership for implementation). **No Opus 5.6 user-facing copy:** explicitly supply Neon-written copy in the work order (or forbid invented filler/explanatory UI copy) and run a quick Gemini 4 Neon copy scrub before shipping. Keep **one implementation owner** — never two competing writers on the same surface. Pair the work with **independent cross-family critique** of the rendered desktop, phone or 3D output (Astra or fresh Gemini 4 Neon; never self-approval) and keep **GPT-6.3 Astra (`high`) independent code review/checks** to catch Opus's implementation rough edges. **Fable 5.2 (`high`) is optional only** — use it only when you want an extra contrasting direction or second perspective (`CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m fable`), never as a default or required gate. Keep routine UI changes proportional. Filmmaking stays 100% with Gemini 4 Neon.

```bash
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus \
  --context "$design_brief" "Propose the visual/UX or 3D direction, concrete structure, and key trade-offs. Do not edit files." > "$design_report"
```

If Claude is unavailable under Core, record the limitation, use Astra or Neon with a fresh cross-family visual critique, and state the gap honestly without relabelling. A design critique never replaces independent code review (fresh Astra `high` on Opus-authored code) or runtime assertions.

### Architecture trial and pre-coding plan review

For **consequential architecture** (major architectural choices, cross-module contracts, consequential epics), run an **architecture trial**: send the **same common neutral brief** to independent read-only **GPT-6.3 Astra (`high`)** and **Opus 5.6 (`high`, `CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus`)** proposals. Compare both proposals on concrete technical merits, choose the winning direction (or explicit synthesis), and **log the comparison and outcome** in the run's work-list/report so routing evidence accumulates. Keep **one implementation owner** (never two writers implementing competing architectures in parallel).

**Required fresh independent Opus plan review before coding (regardless of severity):** Before wave 1 / coding on any **consequential or critical epic** (regardless of severity — even `sev:3`/`sev:4` or unlabeled — as well as `sev:1`/`sev:2` epics), send the **actual chosen plan** (chosen architecture, shared contracts, slice list, acceptance checks, and risks) to a **fresh independent Opus 5.6 (`high`)** session (`CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus`) with requirements and the chosen plan only. Even if Opus submitted a Round-1 architecture proposal, the pre-coding plan review runs in a fresh context against the *actual chosen plan* so Opus checks the concrete engineering plan before code is written. Keep author-independent reviews: if Opus itself authored the plan in a Claude-hosted run, fresh GPT-6.3 Astra (`high`) checks it. Before closing any consequential, critical, `sev:1`, or `sev:2` epic, run an **integrated cross-family check** over the combined diff against acceptance (fresh Gemini 4 Neon `high` and/or Opus 5.6 `high` on Astra-led epics, blocking-only + Round-2 stop).

### Plain-language communication pass (Gemini 4 Neon)

On the **epic plan** and on **material progress or close**, run a **Gemini 4 Neon (`high`)** (`ask-gemini -m gemini-4-neon-high --no-fallback`) plain-language communication pass before publishing or sending the update. Every pass covers four items clearly without jargon:
1. **What people can do now** (concrete capabilities live or unlocked)
2. **Limitations** (what is not built yet, known constraints, caveats)
3. **Next decision** (what Ivan or stakeholders need to decide next, or "None")
4. **Evidence** (diffs, tests, runtime replay results, screenshots/recordings, review verdicts)

## Routing

| Work | Model | Effort and reason |
|---|---|---|
| Grounding, engineering scope, plan, work orders, integration, final acceptance | `gpt-6.3-astra` | `high` — default lead for new unassigned Conductor runs, automated epics, and engineering leadership from every source (Slack, meeting, issue, etc.), plus Codex `$conductor` / `$conductor-core` runs |
| Consequential architecture comparison (architecture trial) | `gpt-6.3-astra` + `opus` | `high` — independent read-only proposals on a common neutral brief (`ask-claude --plan -m opus` and Astra); parent compares, logs results, picks one direction with one implementation owner (no two writers) |
| Pre-coding plan review (consequential or critical epics regardless of severity; plus `sev:1`/`sev:2`) | Fresh `opus` (`ask-claude --plan -m opus`) | `high` — required fresh independent Opus 5.6 review of the actual chosen plan before coding on Astra- or Neon-led consequential/critical epics regardless of severity (author-independent: Astra checks Opus-authored plans; leave the plan gate open if the required reviewer is unavailable) |
| Integrated epic close check (consequential/critical epics regardless of severity; plus `sev:1`/`sev:2`) | Fresh `gemini-4-neon-high` and/or `opus` | `high` — required integrated cross-family check over the combined diff against acceptance before closing (blocking-only + Round-2 stop; author-independent) |
| Plain-language communication pass (epic plan & material progress/close) | `gemini-4-neon-high` (`ask-gemini --no-fallback`) | `high` — turns the epic plan and material progress/close updates into plain language covering **what people can do now**, **limitations**, **next decision**, and **evidence** |
| Architecture, complex greenfield builds and cross-language codebase migrations | `gpt-6.3-astra` | `high` — 89.6% Vals Code Migration, 67.3% Terminal-Bench 4.1, ~2× faster wall-clock completion; supply exact anchors for intricate surgical edits on existing codebases |
| UI/UX, visual design, 3D, modeling and rendering | `opus` (`ask-claude --plan -m opus` / `--write -m opus`) | `high` — leads even under Astra; one implementation owner, supply Neon-written copy (forbid invented UI copy) + Neon copy scrub before shipping, independent cross-family critique + Astra code review/checks for Opus rough edges, Fable 5.2 optional only. See [UI/UX, visual design, 3D, modeling and rendering](#uiux-visual-design-3d-modeling-and-rendering) |
| Bounded parallel builds, independent implementation, tests, refactors and infrastructure | `gemini-4-neon-high` | Parallel `ask-gemini --no-fallback --write --worktree` workers by default |
| Performance optimization, CI speedups, dead-code pruning, and deep perf chasing | `gemini-4-neon-high` first pass; escalate stuck bottlenecks to `opus` (`ask-claude --write -m opus`) | Neon (`high`) handles fast first-pass perf optimization, CI speedups, and dead-code pruning (35% vs 9.5% vs Astra); escalate hard/plateaued perf chasing and compiler/runtime bottlenecks to Opus 5.6 (`high`, optional `xhigh` only when stuck) paired with Astra (`high`) cross-family review |
| High-stakes writing, volume writing, and user-facing/routine copy | `gemini-4-neon-high` (`ask-gemini --no-fallback`) | `high` — primary author for external, internal, and UI copy (never Opus 5.6 for user-facing copy); optional cold read via Fable 5.2 (`ask-claude --plan -m fable`) |
| Filmmaking (story rooms, scripts, dialogue, Seedance blocks, film audits) | `gemini-4-neon-high` ONLY | `high` — standing rule (21 Nov 2026): 100% Gemini 4 Neon; never routed to GPT or Opus |
| Media inspection (video with sound, audio, screenshots) | `gemini-4-neon-high` (`ask-gemini --file`) | `high` — native video+audio+image inspection (keep all audio/video on Neon; Opus 5.6 still has no audio) |
| Long-horizon autonomous backend rewrites / migrations (opt-in only) | `gpt-6.3-astra` | `persistent` (already live in `ask-codex -m gpt-6.3-astra --effort persistent`; or `ultra` for subagent fan-out) — ONLY as an explicit opt-in for bounded multi-hour runs with a time budget; drains Pro weekly quota rapidly, never default |
| Runtime replay and verification | Fresh `gemini-4-neon-high` for web, CLI and logs | Use separate `gpt-6.3-astra` at `high` for Neon-built checks requiring independence, native devices and Codex-only tools |
| Independent investigation, log tracing, debugging, ops, runbooks, automation and routine sweeps | `gemini-4-neon-high` | Read-only by default. Grant `--write` only for an authorized change. Escalate hard diagnoses to Astra. For bounded CRUD, mechanical sweeps, and parallel test lanes, `gemini-helium-high` (or `gemini-pro-orchestrator-neon` on `agy` v1.6.2+) is available as a fast workhorse |
| Eligible cross-family diff review of GPT-6.3 Astra-authored work | `gemini-4-neon-high` (`ask-gemini --no-fallback`) and/or `opus` (`ask-claude --plan -m opus`) | `high` — genuine cross-family review (`cross-family (Gemini)` / `cross-family (Opus)`); only if both Gemini and Claude are unavailable, fall back to a separate `gpt-6.3-astra` (`same-model, fresh context`, strictly blocking-only + Round-2 stop) |
| Diff review of Claude- or Gemini-authored code | `gpt-6.3-astra` | `high` in fresh context, labelled `cross-family (Astra)` |
| Diff review of Luna-authored work | Gemini 4 Neon or Opus | `high`. If both are unavailable, a separate Astra review is `same-family` |
| Surgical existing-codebase slices (optional cross-family offload) | `opus` (`ask-claude --write -m opus`) | `high` — exclusive file ownership only, when Claude quota is available |
| Intake packets, classification or extraction over many items | `gpt-6-luna` | `high`. A stronger model reads the output before anything acts on it. Luna never reviews |

For **consequential or critical epics regardless of severity** (as well as `sev:1` and `sev:2` epics), require a **fresh independent Opus 5.6 (`high`) review of the actual chosen plan before coding** (author-independent: Astra checks Opus-authored plans) and an **integrated cross-family check before closing**, plus a **Gemini 4 Neon (`high`) plain-language communication pass** (what people can do now, limitations, next decision, evidence) on the epic plan and on material progress/close. Split implementation reviews by author even when a worker also checked the plan. Return ambiguous or stateful Luna tasks to the parent for reassignment.

**Critical** means any of: it deploys to production or changes production data; auth, payments, money or personal data; a schema or data migration; anything hard to reverse; a client-facing deliverable (proposal, deck, flagship UI surface); or the routing or agent configuration itself. Everything else is routine.

**Severity** (10 Nov 2026): every issue and epic carries one label, `sev:1` to `sev:4`, the worse of its impact and its risk, with the older labels as a floor (`priority:critical`, `priority:p0` and `urgent` mean at least `sev:1`; `priority:high`, `priority:p1`, `priority:blocking` and `revenue` at least `sev:2`); it sets the queue, and under Core a `sev:1` epic is orchestrated by GPT-6.3 Astra with cross-family review from Gemini 4 Neon and/or Opus (definitions in the "Severity" paragraph of `~/.claude/CLAUDE.md`). A `sev:1` item always gets the critical review; severity never lowers review depth.

**GPT-6.3 Astra and Luna default to `high`.** Retry Astra at `xhigh` only after an observed thin `high` pass; never `max` by default. `--effort persistent` (already live in `ask-codex`) or `ultra` is strictly opt-in for an explicit, bounded multi-hour backend rewrite or autonomous migration with a time budget, because both consume Pro weekly allowance much faster than `high`. **Opus 5.6** defaults to `high` (review lanes stay capped at `high`; optional `xhigh` only for stuck deep performance chasing or architecture retries; **never `max`**), always carries explicit time budgets and stop conditions (never unbounded "keep going until great" loops), and never handles audio/video (keep on Neon). Select another effort only for an explicit user request or a concrete task-specific reason recorded in the work order; role names and duration alone do not raise effort. This policy overrides conflicting effort defaults in supporting skills. A skill cannot change the effort of an already-running parent or worker.

**Always pass the Codex model and effort.** Account configurations can differ (and bench homes default to `gpt-6.3-astra`), so the default model is not a routing decision. Every launch passes both, for example `ask-codex -m gpt-6.3-astra --effort high …` or `codex exec -m gpt-6-luna -c model_reasoning_effort=high …`.

Escalate when a concrete unresolved problem warrants it, using supported effort levels and recording why. Core has no fixed retry count or escalation budget: persist through meaningful progress, change the approach when evidence disproves it, and checkpoint genuine external blockers. Repeating unchanged failed calls is not progress.

## Fan-out follows the work

Ivan's instruction, 14 September 2026: do not artificially restrict Core's capability to conserve Claude-style quota. There is **no Core worker-count cap, two-worker default, token ceiling, or fixed Opus-call allowance**. Honor explicit user budgets and real harness, provider and machine limits.

Follow the shared [parallel capacity rule](../conductor/SKILL.md#sizing-the-fan-out). Use live slots and queue overflow. A list of 12 or 15 independent assignments is valid.

Scout the task yourself with file reads, searches and commands. Fan out over a known work-list, not to discover the work-list. Each worker must return a concrete artifact and acceptance evidence. Small single-command work stays inline because an agent would add overhead, not because the run needs to stay small.

For substantial independent items, give each item an owned lane. Use the available concurrency and queue the rest without dropping coverage. Group items only when they share necessary context or are too small individually. Use independent review lenses or competing approaches when the uncertainty earns them; do not invent redundant lanes to meet a target. The number of roles is not a limit on the number of agents.

**Orchestration mode.** Core runs turn by turn: the parent holds the plan and dispatches workers as native collaboration agents or background `ask-gemini`, `ask-claude` and `ask-codex` processes, reading each result before the next decision. It does not use Claude Code's `Workflow` tool, even when the parent happens to be Claude — a Workflow can only start Claude agents, and wrapping each Codex worker in a Claude agent is the dependency this profile removes. What that gives up has to be done by hand: a Workflow resumes completed agents from cache and keeps intermediate results out of the parent's context, so for a work-list of 3+ items the parent writes the list to a file, records each item's state and has workers deliver to known paths, so an interrupted run resumes from the file rather than from memory. When a run is dominated by a large Claude-shaped fan-out, say so and suggest Claude Code’s `/conductor` profile, whose **Turn-by-turn or Workflow** section decides the mode.

Delegated fan-out is allowed when it serves a known sub-work-list; the parent names that scope, ownership and any real resource constraints so children do not duplicate assignments. A global work-list tracks queued, running, completed and blocked items. Continue all agreed coverage as capacity becomes available. Respect Bench heavy-work admission and device/server ownership; a machine admission deferral is not permission to bypass it with parallel retries.

## Work orders and checkpoints

Give each lane the relevant source anchors, task contract, file ownership, deliverable path and acceptance criteria. Include `profile`, `model`, `effort`, `reason`, `review_family`, and known provider availability in `routing.json` or the work order's structured routing section. State evidence choice and why; record video only when the shared evidence gate selects it. A lane receives enough context to reason, without automatically inheriting the entire parent transcript.

End every dispatched lane's order with the unattended-lane paragraph, copied verbatim:

> A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.

Persist completed artifacts, remaining work, actual launch settings, test results and outstanding state changes at useful boundaries. Before replacing an interrupted worker, stop its writes and inspect its diff and remote side effects. Resume only what remains. Timeout or lost output does not prove a mutation or provider job failed.

## The loop

The full run. Steps 1, 4 and 5 belong to the parent and are never delegated.

**1. Plan — parent.** Scout the code yourself with reads, searches and commands; delegated discovery costs a full context per worker and answers worse than the command you could have run. For consequential architecture, compare independent Astra (`high`) and Opus 5.6 (`high`) proposals on a common brief and log the outcome (one implementation owner, no two writers). Before coding on any consequential or critical epic (regardless of severity, plus `sev:1`/`sev:2`), require a **fresh independent Opus 5.6 (`high`) review of the actual chosen plan** (author-independent) and run a **Gemini 4 Neon (`high`) plain-language communication pass** on the epic plan (what people can do now, limitations, next decision, evidence). Decompose into work orders carrying exact anchors, the task contract, file ownership, the deliverable path, the acceptance criteria, and the structured routing block (`profile`, `model`, `effort`, `reason`, `review_family`). Maintain a global work-list: queued, running, completed, blocked.

**2. Dispatch — parallel.** Launch each independent item as its own lane. Use the Gemini and Claude launchers above for those families. For Codex workers use native collaboration agents where they can select the requested model and effort, otherwise the Codex CLI or `ask-codex` with `-m` and effort passed explicitly on every launch, using the routing table's model for the item. Orca supplies worktrees and terminals; the command passed to the terminal determines the worker model. Use a fresh or scoped context per worker rather than a full-history fork that forces inheritance.

Queue what exceeds available concurrency instead of dropping it, and continue the agreed coverage as capacity frees. One owner per writable file, mutable fixture, browser or device; serialize overlapping writes or isolate worktrees. Respect Bench heavy-work admission — a deferral is not permission to bypass it with parallel retries.

Wait using the harness's real completion mechanism: a Codex parent resumes a running tool session with its wait/poll API; a Claude parent is re-invoked on completion and should not poll. Do useful independent work meanwhile. A timeout or lost output does not prove a mutation or a provider job failed — inspect before replacing a worker.

**3. Verify.** Follow the shared [runtime verification](../conductor/SKILL.md#runtime-verification) procedure. Default to fresh Neon for web, CLI and logs. Use a separate Astra at `high` for Neon-built work requiring independence and for native or Codex-only checks. Luna never verifies.

**4. Review and integrate — parent.** Astra adjudicates each finding against the brief, diff and verification evidence. Send only confirmed, in-scope blockers to the worker in a revised order with the failing case and expected result. Never forward a raw review checklist for automatic implementation. Merge accepted changes, resolve conflicts and run combined checks. On consequential, critical, `sev:1` or `sev:2` epics, run an **integrated cross-family check** before closing. Checkpoint completed artifacts, outstanding changes and actual launch settings.

**5. Publish — parent.** Run a **Gemini 4 Neon (`high`) plain-language communication pass** on material progress and close (what people can do now, limitations, next decision, evidence). Write or update the run's review HTML per the shared [report design contract](../conductor/references/report-design.md) with per-lane coverage labels, deliver it through the configured report surface, and close through `run-report` where available and authorized.

## Running the team

- **State the lane's boundaries in the order.** Scope, ownership, deliverable, acceptance, and whether the lane may fan out. Delegated fan-out is allowed when it serves a known sub-work-list; the parent names that scope and ownership so children do not duplicate assignments.
- **Workers checkpoint.** A lane that dies on a provider limit leaves no report. Long write lanes commit or persist their artifact as they go.
- **Raise the window for a long lane.** GPT-6.3 Astra's and Luna's Codex default context is 272K under the ChatGPT login (both support up to 872K via `codex exec -c model_context_window=…`, whereas in `ask-codex`, `-c` means `--context`), or split the order at ~200K.
- **No self-verification scaffolding in orders.** Verification lives in step 3, which is the parent's.
- **When you bound coverage for a real limit, record what you dropped** so a partial sweep never reads as a complete one.


## Long-horizon runs

The shared **Long-horizon runs** section governs: persist the work-list as a file, phase an epic into waves rather than one flat fan-out, checkpoint at wave boundaries, and resume from what landed rather than from memory. Read it there. Its **Context: compact in place** rules apply to a Claude parent (the hook is a Claude Code tool): bring the work-list up to date when the hook says the session is near compaction, carry on in the same session, and re-read the work-list and the order after the compaction. A Codex parent gets no hook: at a wave boundary, compare its usage with the 272K window, and past ~70% bring the work-list up to date in the same way; after the session is compacted, re-read the work-list and the order before anything else. Write a continuation order and start a fresh Codex parent only when the session cannot be compacted, or the run must move to another machine or model.

Core-specific deltas: raise `model_context_window` for a long lane or split its order at ~200K, since GPT-6.3 Astra's default Codex window is 272K under the ChatGPT login (`max_context_window: 872K`). An `ultra` lane (automatic subagent delegation) or `persistent` lane (explicit multi-hour autonomous run on `gpt-6.3-astra`) is strictly opt-in for a self-contained long-horizon order with a stated time/scope budget, never for a wave the parent is already fanning out. A provider limit or an Orca terminal loss is an interruption to resume from, not a reason to restate the plan from scratch: the committed branches and the work-list file are the resume point.


## Cross-family lanes (Gemini & Claude), complete without Claude

From a Codex GPT-6.3 Astra parent, **Antigravity / Gemini 4 Neon (`ask-gemini -m gemini-4-neon-high --no-fallback`)** and **Claude Opus and optional Fable 5.2 (`ask-claude --plan`)** are first-class cross-family partners — each billing cleanly to its own subscription:

- **Gemini 4 Neon (`high`):** Owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family diff reviews (`cross-family (Gemini)` for Astra- or Opus-authored work, never self-reviewing Neon work), and the plain-language communication pass (what people can do now, limitations, next decision, evidence) on epic plan and material progress/close — plus ops, performance optimization, CI speedups, aggressive dead-code pruning, high-stakes executive writing, media/video/audio reads (`--file`), and 100% of filmmaking.
- **Claude Opus 5.6 (`high`, optional `xhigh` only when stuck on deep perf/architecture):** Leads **UI/UX, visual design, 3D, modeling, and rendering** (one implementation owner, Neon-written copy supplied + Neon copy scrub before shipping, independent critique, Astra code review/checks for rough edges), acts as **independent architecture partner** (architecture trial comparison on a common brief + required **fresh independent Opus review of the actual chosen plan before coding** on consequential/critical epics regardless of severity), escalates hard/plateaued performance chasing and compiler/runtime bottlenecks (paired with Astra review), and handles independent GPT code review (capped at `high`) and surgical edits with exclusive file ownership. Never use Opus `max`; always set explicit time budgets and stop conditions; keep audio/video on Neon.
- **Claude Fable 5.2 (`high`, optional):** Optional second design perspective, high-stakes prose cold read, or fresh diagnosis when a difficult task stalls — never a required default.

Use known availability where the harness exposes it. If unknown, the first Claude or Gemini request should do useful work rather than burn a separate probe. A Fable-specific limit does not establish Opus availability, and switching models cannot bypass an exhausted shared allowance.

On a shared Claude quota or authentication failure, record the reason and any reset information, mark Claude unavailable for this run and continue on **GPT-6.3 Astra + Gemini 4 Neon** (or Codex alone if Gemini is also down). Do not retry an unavailable provider repeatedly, switch accounts or silently enable paid extra usage/API billing. Reconsider availability when new evidence arrives, a known reset occurs, or the user asks. Handle ordinary transient failures according to their actual cause; they are not automatically quota failures.

If the required Opus plan review is unavailable, keep the affected implementation on hold and continue independent work. Other tasks can proceed without Claude. If Codex itself becomes unavailable, checkpoint the run and state the blocker; route any review that is due by the **author's model family** — for GPT-authored work, send it to Gemini 4 Neon (`ask-gemini -m gemini-4-neon-high --no-fallback`, `cross-family (Gemini)`) and then Opus; for Gemini-authored work (e.g., a Neon performance lane), send it to Opus (`cross-family (Opus)`), never back to Gemini labelled as cross-family.

## Review and acceptance

Use the shared [senior code review](../conductor/SKILL.md#senior-code-review) instructions. For Claude or Gemini code dispatch a separate Astra at `high` in fresh context (`cross-family (Astra)`). For GPT code use Gemini or Opus. Only if both are unavailable and the project permits it may a separate Astra review GPT work. Label the actual coverage. A required different-family check stays open until it runs.

Split mixed diffs by author, including integration changes. The parent checks architecture and business logic across the assembled result and reports useful **Design guidance** separately from blockers. Never count that read as independent review.

Keep review coverage precise: `cross-family (Gemini)` for a Gemini 4 Neon review of GPT work, `cross-family (Opus)` for an Opus review of GPT work, `cross-family (Gemini + Opus)` when both ran, `same-family` for a GPT-6.3 Astra review of Luna work, `same-model, fresh context` for a separate Astra review of Astra work, and `orchestrator-only` for inline work without a separate reviewer. Different effort levels do not create different model families. A design critique does not turn the entire implementation into cross-family-reviewed code; name what it covered.

Relevant project checks and independent runtime assertions establish behavior. The parent judges the rendered result against the brief and design system. Follow the [UI/UX, visual design, 3D, modeling and rendering workflow](#uiux-visual-design-3d-modeling-and-rendering) for visual and 3D surfaces. Avoid repetitive `1/2/3` layouts and corner pills unless the system calls for them.

For substantial external writing, user-facing copy, and routine prose, use Gemini 4 Neon (`high`) as primary author (with optional Fable 5.2 cold read; never Opus 5.6 for copy/writing); if GPT-6.3 Astra drafts user-facing or product copy directly against a brief and voice sample, run a Gemini 4 Neon copy scrub before shipping (or label internal drafts `orchestrator-only` if unscrubbed). Existing authorization to send, publish, merge or deploy remains required; Core does not broaden it.

Unresolved acceptance failures remain failures regardless of model availability. Report what was exercised, what was not verified, and remaining risks without claiming a pass by substitution. Use the shared HTML report and delivery contract with these coverage labels. Static skill/report work uses command evidence and screenshots, not video of opening the report.
