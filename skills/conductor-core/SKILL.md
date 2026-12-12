---
name: conductor-core
description: Compatibility entry for $conductor-core and existing Codex work orders. New Codex runs use $conductor for this same Astra-led workflow with Gemini 4 Neon and Opus.
---

# Conductor in Codex

Use `$conductor` in Codex. `$conductor-core` is a compatibility alias. Both use this one policy and keep the existing profile ID so checkpoints and older work orders resume correctly.

Run the full Conductor workflow on Codex, with **GPT-6.3 Astra (`gpt-6.3-astra`, `high`)** as the owner and primary builder/designer (upgraded from GPT-6.2 Sol on 12 Dec 2026). **GPT-6.3 Astra**, **GPT-6.2 Sol** (fast routine sweeps, exploration, runtime/computer-use QA), and **GPT-6 Luna** (bounded high-volume classify/extract) take the Codex lanes, while the Codex parent dispatches **Antigravity / Gemini 4 Neon (`ask-gemini`)** and **Claude Opus 5.5 / optional Fable 5.2 (`ask-claude`)** as first-class subscription-clean cross-family lanes whenever their strengths beat Codex or cross-family review is due. A `sev:1` epic under Core is orchestrated by GPT-6.3 Astra. Core is a full-capability Codex-first orchestration profile that can both harness every model family on the bench AND still finish cleanly without Claude if Claude quota is unavailable.

**Core exists to finish ambitious work, not to economise on it.** Long-running migrations, ops and automation lanes, multi-module features, epics that span sessions. Review and verification are part of that machinery, not its point. Core has no artificial worker cap for exactly this reason: the run is sized by the work.

## Profile and shared authority

Set `profile: conductor-core` in the run and each work order. This file owns Core's model routing, fan-out and review policy. The mixed-model routing tables, historical model rankings, required Claude taste passes and mandatory other-family gates in the sibling Conductor skill do not apply to Core. This includes model defaults in bundled agents and supporting skills; carry the Core profile when invoking them and use their task procedures without importing conflicting routing defaults. User instructions and actual tool permissions still govern the task.

Read the current [shared Conductor source](../conductor/SKILL.md) for **What earns an agent**, **Sizing the fan-out**, **One source, installation paths**, **Closing step: run-report** and **Choose evidence before recording**, and the [report design reference](../conductor/references/report-design.md) for the **Report design contract** (including **Help Ivan understand**). The dispatch gate there is unchanged by Core: scouting is the parent's own work, every worker returns a named artifact, and an item that is a single tool call runs inline however many there are. These remain the single source for report structure, explanation, delivery and evidence selection. Apply the Core review policy below wherever those shared sections call for Claude visual judgment. Resolve relative references from the canonical source directory, not a personal discovery bootstrap. Reread the shared report and evidence sections before authoring or revising and publishing a report.

On other hosts, the default `conductor` profile remains mixed-model. [Conductor Gemini](../conductor-gemini/SKILL.md) runs Gemini-first in Antigravity with Gemini 4 Neon as orchestrator and primary builder plus subscription-clean Codex and Claude cross-family checks. [Conductor Claude](../conductor-claude/SKILL.md) is Core's mirror image: the same workflow with no Codex lane at all, carried entirely on Opus 5.5 and Fable 5.2. Do not silently change unrelated sessions, scheduled jobs or global model settings. A continued Core run retains its profile across compaction, checkpoints and worker handoffs unless the user changes it.

## Parent and transport

Launch the parent in Codex on `gpt-6.3-astra` at `high` (requires Codex CLI 0.177.x+; verified live on `0.177.3`, where `gpt-6.3-astra` is priority 1 with `272K` default / `872K` max context under ChatGPT login, `text/image/audio` inputs, `multi_agent_version: v2`, and `persistent` / `ultra` efforts). The parent owns grounding, the plan, work orders, integration and final acceptance. A skill cannot switch the already-running parent model. If invoked from Claude Code or Antigravity, explain that the current parent consumes that host's capacity; use its Codex bridge for workers, and preserve a resumable handoff for a GPT-6.3 Astra Codex parent rather than promising Codex-native continuity from that session.

From a Codex parent, dispatch every family subscription-cleanly:

- **Codex lanes (ChatGPT Pro subscription):** Use native collaboration agents (`multi_agent_v2`) where they can select the requested model and effort; otherwise pass both model (`gpt-6.3-astra`, `gpt-6.2-sol`, or `gpt-6-luna`) and effort explicitly on every launch via `ask-codex -m <model> --effort <level>` or `codex exec -m <model> -c model_reasoning_effort=<level>`. Account homes default to `gpt-6.3-astra`, so omitting `-m` silently burns Astra quota on Sol/Luna lanes. Use a fresh or scoped context when selecting worker effort instead of a full-history fork.
- **Antigravity / Gemini 4 Neon lanes (Google AI Ultra subscription):** Dispatch via **`ask-gemini -m gemini-4-neon-high --no-fallback`** (read-only by default for cross-family diff reviews, `--write` for performance/dead-code/refactor/writing write lanes, `--file <path>` for video/audio/image reads). Always pass `--no-fallback` so it never silently switches to the paid API (`\$3/\$15` per Mtok, no tools).
- **Claude Opus 5.5 / optional Fable 5.2 lanes (Claude subscriptions via Orca):** Dispatch via **`ask-claude --plan -m opus`** (cross-family diff review, UI taste critique, surgical analysis), **`ask-claude --accept-edits -m opus`** (authorized exclusive-ownership implementation slice), or **`ask-claude --plan -m fable`** (optional high-stakes cold read or stuck-architecture second opinion). Note: `ask-claude` has no `--effort` flag and inherits `CLAUDE_CODE_EFFORT_LEVEL` / the Claude home's `effortLevel` (`high` on the bench); unset any lower `CLAUDE_CODE_EFFORT_LEVEL` or pass `CLAUDE_CODE_EFFORT_LEVEL=high` explicitly when launching from an altered shell. `high` is the ceiling for Opus 5.5, review lanes included (Ivan, 12 Nov 2026); never `xhigh` or `max`. Do not use Claude wrapper agents merely to start Codex workers, and do not launch bundled mixed-profile lane names (`verify-lane`, `write-lane`, `design-lane`) directly under Core.

```bash
# Cross-family diff review of Astra-authored work via Antigravity / Gemini 4 Neon (Google AI Ultra)
ask-gemini -m gemini-4-neon-high --no-fallback --context <order.md> --output <scratchpad>/neon-review.md \
  "Review the diff against the acceptance criteria in the context file. Read-only: do not edit files. List only merge-blocking defects: file:line, why it is wrong, and how to show it fails."

# Writable performance / dead-code / refactor / high-stakes writing lane via Gemini 4 Neon
ask-gemini -m gemini-4-neon-high --no-fallback --write --context <order.md> --output <scratchpad>/neon-lane.md \
  "Execute the scoped work order in the context file. Touch only the owned paths and return measured before/after evidence."

# Cross-family diff review or taste pass via Claude Opus 5.5 (Claude subscription; pin effortLevel=high against altered shells)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus --context <order.md> \
  "Review the diff against the acceptance criteria in the context file. List only merge-blocking defects: file:line, why it is wrong, and how to show it fails." > <scratchpad>/opus-review.md

# Mechanical runtime / computer-use QA via GPT-6.2 Sol (ChatGPT Pro — lower burn, 500K window)
ask-codex -m gpt-6.2-sol --effort high --context <verify-order.md> --output <scratchpad>/sol-verify.md \
  "Run the runtime verification steps and assertions in the context file and write evidence to the specified paths."
```

Use the harness's real concurrency and completion mechanisms. Only the Claude harness has Claude Agent/Workflow APIs; Antigravity has `invoke_subagent` / `run_workflow`; Codex has native `multi_agent_v2` collaboration agents plus background shell processes (`ask-gemini`, `ask-claude`, `ask-codex`). Orca supplies terminals and worktrees, not model selection. One owner per writable file, mutable fixture, browser or device; serialize overlapping writes or isolate worktrees. Preserve existing dirty changes and stop only owned processes.

## Choosing the team

After scouting, choose the team automatically. The user can simply say `$conductor` and give the goal. Keep small or tightly coupled edits in the parent. For independent backend modules, infrastructure, tests, performance work or refactors, prefer **one or more standalone Neon workers** in parallel. “Use Neon” assigns suitable work to Neon. “Use a Neon team” or “Neon fleet” prefers Neon for all independent implementation. Respect explicit model limits, including “Astra and Neon only”. Report a blocked required assignment instead of silently substituting another model.

Keep planning, integration and acceptance with the Codex parent. Add Opus for a surgical edit or an independent critique where it helps. Give another Astra a separate architecture, migration or UI slice when warranted. No standing requirement to involve every provider. For Neon or Opus code, use a fresh Sol reviewer at `high` or another independent family. Split review by author on mixed diffs. Never count the parent integrating a worker’s patch as independent review.

For each parallel Neon writer, choose a unique branch and separate order, report and JSON paths. Run each command as a separate background job from the same repo at the agreed committed base. Example for one worker with shell variables set by the parent:

```bash
ask-gemini -m gemini-4-neon-high --no-fallback --write --worktree "$branch" --base "$base_sha" \
  --context "$order" --output "$report" --json "$record" "Implement the owned slice and commit only assigned files."
```

Check `ask-gemini --help` before first use on a host. If it lacks `--worktree`, create a separate checkout with `git worktree add -b "$branch" "$dir" "$base_sha"` and run the same writer inside it without `--worktree` or `--base`, using absolute artifact paths. Use a separate checkout for Opus writers too. For a second Astra use `ask-codex -m gpt-6.3-astra --effort high --worktree "$branch" --base "$base_sha"`. Keep reviews read-only. Worktrees isolate edits, not credentials or quotas. Account selection can reuse the same account. Never create vault worktrees.

Wait for each job and check its exit, report, branch, dirty files and diff against the base. Inspect partial results before resuming the same branch. Integrate accepted commits, run combined checks, preserve evidence and remove only clean, integrated worktrees you own.

## Routing

| Work | Model | Effort and reason |
|---|---|---|
| Grounding, plan, work orders, integration, final acceptance | `gpt-6.3-astra` | `high` — default; the Codex parent seat (intuitive planning, crisp summaries, 3× Pro usage limits) |
| Architecture, complex greenfield builds, cross-language codebase migrations, 3D / WebGL | `gpt-6.3-astra` | `high` — 89.6% Vals Code Migration, 67.3% Terminal-Bench 4.1, ~2× faster wall-clock completion; supply exact anchors for intricate surgical edits on existing codebases |
| Frontend UI, bespoke SVGs/icons, interactive heroes & visual design | `gpt-6.3-astra` (with optional Opus 5.5 taste critique) | `high` — generational leap in UI, SVG/vectors, and 3D; ban repetitive `1/2/3` layouts, corner pills, and em-dash/emphasis tics in the order; add `ask-claude --plan -m opus` on flagship surfaces when available |
| Performance optimization, CI speedups, dead-code pruning, benchmark chasing | `gemini-4-neon-high` (`ask-gemini --no-fallback --write`) | `high` — Neon leads Astra substantially on aggressive code deletion (35% vs 9.5%) and relentless perf chasing |
| High-stakes writing (counterparty mail, proposals, board/client docs) | `gemini-4-neon-high` (`ask-gemini --no-fallback`) | `high` — primary author; optional cold read via Opus 5.5 or Fable 5.2 (`ask-claude --plan`) |
| Filmmaking (story rooms, scripts, dialogue, Seedance blocks, film audits) | `gemini-4-neon-high` ONLY | `high` — standing rule (21 Nov 2026): 100% Gemini 4 Neon; never routed to GPT |
| Media inspection (video with sound, audio, screenshots) | `gemini-4-neon-high` (`ask-gemini --file`) | `high` — native video+audio+image inspection (Codex `gpt-6.3-astra` also supports text/image/audio natively) |
| Long-horizon autonomous build / hill-climbing / fleet babysitting (opt-in only) | `gpt-6.3-astra` | `persistent` (or `ultra` for subagent fan-out) — ONLY when explicitly authorized with a time budget; drains Pro weekly quota rapidly, never default |
| Runtime replay, screen-dependent QA, computer use, log tracing, routine exploration | `gpt-6.2-sol` | `high` — 500K context window, lower Pro quota burn than Astra, proven on OSWorld & runtime mechanics |
| Ops, runbooks, business-workflow automation, routine sweeps | `gpt-6.2-sol` | `high` — keeps Pro quota free for heavy Astra lanes |
| Cross-family diff review of GPT-6.3 Astra-authored work | `gemini-4-neon-high` (`ask-gemini --no-fallback`) and/or `opus` (`ask-claude --plan -m opus`) | `high` — genuine cross-family review (`cross-family (Gemini)` / `cross-family (Opus)`); only if both Gemini and Claude are unavailable, fall back to a separate fresh-context `gpt-6.2-sol` (`same-family, fresh context`) or `gpt-6.3-astra` (`same-model, fresh context`, strictly blocking-only + Round-2 stop) |
| Diff review of Luna- or Sol-authored work | `gemini-4-neon-high` (`cross-family (Gemini)`) or `gpt-6.2-sol` / `gpt-6.3-astra` separate reviewer (`same-family`) | `high` — if Astra reviews, enforce strict blocking-only prompt + Round-2 stop to prevent plausible-non-issue nit loops |
| Surgical existing-codebase slices (optional cross-family offload) | `opus` (`ask-claude --accept-edits -m opus`) | `high` — exclusive file ownership only, when Claude quota is available |
| Exact mechanical edits with anchors; intake packets, classification or extraction over many items | `gpt-6-luna` | `high` — cents per task; a stronger model reads the output before anything acts on it; Luna never reviews |

**GPT-6.3 Astra owns Core and is the primary Codex builder & designer** (12 Dec 2026; it replaced GPT-6.2 Sol as the Core orchestrator and builder while **GPT-6.2 Sol stays in routing** for fast runtime/computer-use QA, exploration, and low-burn sweeps, keeping Ivan's Pro quota healthy). Unlike GPT-6.2 Sol (whose weak spots were code writing and UI taste), GPT-6.3 Astra is a top-tier builder and visual/SVG/3D designer — **but** it still inherits two real limits that shape Core's cross-family routing: (1) on code reviews it can flag plausible-sounding non-issues and trigger death loops (so prefer **Gemini 4 Neon** or **Opus 5.5** to review Astra's diffs, and keep strict blocking-only + Round-2 stop whenever Astra reviews), and (2) **Gemini 4 Neon** still beats Astra on deep performance chasing and aggressive dead-code deletion. Luna is a worker tier only and never reviews. A Luna lane whose work turns out ambiguous or stateful goes back to the parent for re-routing to GPT-6.3 Astra (or GPT-6.2 Sol).

**Critical** means any of: it deploys to production or changes production data; auth, payments, money or personal data; a schema or data migration; anything hard to reverse; a client-facing deliverable (proposal, deck, flagship UI surface); or the routing or agent configuration itself. Everything else is routine.

**Severity** (10 Nov 2026): every issue and epic carries one label, `sev:1` to `sev:4`, the worse of its impact and its risk, with the older labels as a floor (`priority:critical`, `priority:p0` and `urgent` mean at least `sev:1`; `priority:high`, `priority:p1`, `priority:blocking` and `revenue` at least `sev:2`); it sets the queue, and under Core a `sev:1` epic is orchestrated by GPT-6.3 Astra with cross-family review from Gemini 4 Neon and/or Opus 5.5 (definitions in the "Severity" paragraph of `~/.claude/CLAUDE.md`). A `sev:1` item always gets the critical review; severity never lowers review depth.

**GPT-6.3 Astra, GPT-6.2 Sol, and Luna default to `high`.** Retry at `xhigh` only after an observed thin `high` pass; never `max` by default. Use `persistent` (Astra-only) or `ultra` strictly when explicitly requested for a bounded multi-hour autonomous run, because both consume Pro weekly allowance much faster than `high`. Select another effort only for an explicit user request or a concrete task-specific reason recorded in the work order; role names and duration alone do not raise effort. This policy overrides conflicting effort defaults in supporting skills. A skill cannot change the effort of an already-running parent or worker.

**Always pass the Codex model and effort.** Account configurations can differ (and bench homes default to `gpt-6.3-astra`), so the default model is not a routing decision. Every launch passes both, for example `ask-codex -m gpt-6.3-astra --effort high …`, `ask-codex -m gpt-6.2-sol --effort high …`, or `codex exec -m gpt-6-luna -c model_reasoning_effort=high …`.

Escalate when a concrete unresolved problem warrants it, using supported effort levels and recording why. Core has no fixed retry count or escalation budget: persist through meaningful progress, change the approach when evidence disproves it, and checkpoint genuine external blockers. Repeating unchanged failed calls is not progress.

## Fan-out follows the work

Ivan's instruction, 14 September 2026: do not artificially restrict Core's capability to conserve Claude-style quota. There is **no Core worker-count cap, two-worker default, token ceiling, or fixed Opus-call allowance**. Honor explicit user budgets and real harness, provider and machine limits.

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

**1. Plan — parent.** Scout the code yourself with reads, searches and commands; delegated discovery costs a full context per worker and answers worse than the command you could have run. Decompose into work orders carrying exact anchors, the task contract, file ownership, the deliverable path, the acceptance criteria, and the structured routing block (`profile`, `model`, `effort`, `reason`, `review_family`). Maintain a global work-list: queued, running, completed, blocked.

**2. Dispatch — parallel.** Launch each independent item as its own lane. Use the Gemini and Claude launchers above for those families. For Codex workers use native collaboration agents where they can select the requested model and effort, otherwise the Codex CLI or `ask-codex` with `-m` and effort passed explicitly on every launch, using the routing table's model for the item. Orca supplies worktrees and terminals; the command passed to the terminal determines the worker model. Use a fresh or scoped context per worker rather than a full-history fork that forces inheritance.

Queue what exceeds available concurrency instead of dropping it, and continue the agreed coverage as capacity frees. One owner per writable file, mutable fixture, browser or device; serialize overlapping writes or isolate worktrees. Respect Bench heavy-work admission — a deferral is not permission to bypass it with parallel retries.

Wait using the harness's real completion mechanism: a Codex parent resumes a running tool session with its wait/poll API; a Claude parent is re-invoked on completion and should not poll. Do useful independent work meanwhile. A timeout or lost output does not prove a mutation or a provider job failed — inspect before replacing a worker.

**3. Verify.** Relevant project checks and independent runtime assertions establish behavior; a worker's prose does not. Route the adversarial pass to a separate reviewer, with the requirements and the final diff in fresh context, never the author's verdict. GPT-6.3 Astra-authored work goes first to **Gemini 4 Neon** (`ask-gemini -m gemini-4-neon-high --no-fallback`, read-only, `cross-family (Gemini)`) and/or **Opus 5.5 (`high`)** (`ask-claude --plan -m opus`, `cross-family (Opus)`) for genuine cross-family review; only when neither Gemini nor Claude is available does it fall back to a separate fresh-context `gpt-6.2-sol` (`same-family, fresh context`) or `gpt-6.3-astra` (`same-model, fresh context`, strictly blocking-only + Round-2 stop). Luna- or Sol-authored work goes to Gemini 4 Neon (`cross-family (Gemini)`) or a separate `gpt-6.2-sol` reviewer (`same-family`). Runtime and computer-use checks run on **GPT-6.2 Sol at `high`** (lower burn, 500K window), and Luna never takes this step. Label coverage honestly per the policy below.

**4. Review and integrate — parent.** Read the diff, the artifacts and the actual verification output before accepting anything. Send rejected work back as a revised order stating what was wrong and what correct looks like. Merge the lanes yourself, resolve conflicts yourself, and run the gates the change actually calls for. Checkpoint completed artifacts, remaining work, actual launch settings and outstanding state changes at useful boundaries.

**5. Publish — parent.** Write or update the run's review HTML per the shared [report design contract](../conductor/references/report-design.md) with per-lane coverage labels, deliver it through the configured report surface, and close through `run-report` where available and authorized.

## Running the team

- **State the lane's boundaries in the order.** Scope, ownership, deliverable, acceptance, and whether the lane may fan out. Delegated fan-out is allowed when it serves a known sub-work-list; the parent names that scope and ownership so children do not duplicate assignments.
- **Workers checkpoint.** A lane that dies on a provider limit leaves no report. Long write lanes commit or persist their artifact as they go.
- **Raise the window for a long lane.** GPT-6.3 Astra's and Luna's Codex default context is 272K under the ChatGPT login (GPT-6.2 Sol's is 500K; all three support up to 872K via `codex exec -c model_context_window=…`, whereas in `ask-codex`, `-c` means `--context`), or split the order at ~200K.
- **No self-verification scaffolding in orders.** Verification lives in step 3, which is the parent's.
- **When you bound coverage for a real limit, record what you dropped** so a partial sweep never reads as a complete one.


## Long-horizon runs

The shared **Long-horizon runs** section governs: persist the work-list as a file, phase an epic into waves rather than one flat fan-out, checkpoint at wave boundaries, and resume from what landed rather than from memory. Read it there. Its **Context: compact in place** rules apply to a Claude parent (the hook is a Claude Code tool): bring the work-list up to date when the hook says the session is near compaction, carry on in the same session, and re-read the work-list and the order after the compaction. A Codex parent gets no hook: at a wave boundary, compare its usage with the 272K window, and past ~70% bring the work-list up to date in the same way; after the session is compacted, re-read the work-list and the order before anything else. Write a continuation order and start a fresh Codex parent only when the session cannot be compacted, or the run must move to another machine or model.

Core-specific deltas: raise `model_context_window` for a long lane or split its order at ~200K, since GPT-6.3 Astra's default Codex window is 272K under the ChatGPT login (`max_context_window: 872K`; `gpt-6.2-sol` defaults to 500K). An `ultra` lane (automatic subagent delegation) or `persistent` lane (explicit multi-hour autonomous run on `gpt-6.3-astra`) is strictly opt-in for a self-contained long-horizon order with a stated time/scope budget, never for a wave the parent is already fanning out. A provider limit or an Orca terminal loss is an interruption to resume from, not a reason to restate the plan from scratch: the committed branches and the work-list file are the resume point.


## Cross-family lanes (Gemini & Claude), complete without Claude

From a Codex GPT-6.3 Astra parent, **Antigravity / Gemini 4 Neon (`ask-gemini -m gemini-4-neon-high --no-fallback`)** and **Claude Opus 5.5 (`ask-claude --plan -m opus`)** are first-class cross-family partners — each billing cleanly to its own subscription:

- **Gemini 4 Neon (`high`):** Primary cross-family diff reviewer for Astra-authored work (`cross-family (Gemini)`), plus the preferred builder for performance optimization, CI speedups, aggressive dead-code pruning, high-stakes executive writing, media/video/audio reads (`--file`), and 100% of filmmaking.
- **Claude Opus 5.5 (`high`, optional Fable 5.2 cold read):** Cross-family diff reviewer on critical Astra-authored changes (`cross-family (Opus)`), UI taste second opinion on flagship surfaces, surgical edits on complex existing codebases (`--accept-edits` with exclusive file ownership), or high-stakes writing cold reads.

Use known availability where the harness exposes it. If unknown, the first Claude or Gemini request should do useful work rather than burn a separate probe. A Fable-specific limit does not establish Opus availability, and switching models cannot bypass an exhausted shared allowance.

On a Claude quota or authentication failure, record the reason and any reset information, mark Claude unavailable for this run and continue on **GPT-6.3 Astra + Gemini 4 Neon** (or Codex alone if Gemini is also down). Do not retry an unavailable provider repeatedly, switch accounts or silently enable paid extra usage/API billing. Reconsider availability when new evidence arrives, a known reset occurs, or the user asks. Handle ordinary transient failures according to their actual cause; they are not automatically quota failures.

Claude unavailability does not create an approval gate or block otherwise accepted work (Core still completes cleanly without Claude). If Codex itself becomes unavailable, checkpoint the run and state the blocker; route any review that is due by the **author's model family** — for GPT-authored work, send it to Gemini 4 Neon (`ask-gemini -m gemini-4-neon-high --no-fallback`, `cross-family (Gemini)`) and then Opus 5.5; for Gemini-authored work (e.g., a Neon performance lane), send it to Opus 5.5 (`cross-family (Opus)`), never back to Gemini labelled as cross-family.

## Review and acceptance

The implementing worker's self-report is a claim. The orchestrator reads the diff, relevant artifacts and actual verification output before acceptance. Use a separate reviewer for substantive work, with the requirements and final diff in fresh context: for GPT-6.3 Astra-authored work, prefer **Gemini 4 Neon** (`cross-family (Gemini)`) and/or **Opus 5.5 (`high`)** (`cross-family (Opus)`); fall back to a separate fresh-context `gpt-6.2-sol` (`same-family, fresh context`) or `gpt-6.3-astra` (`same-model, fresh context`, blocking-only + Round-2 stop) only when neither other family can run. Avoid feeding the reviewer the author's verdict as the answer. The reviewer should seek counterexamples, missing requirements and unsupported evidence. Recheck after fixes when the findings or changed scope warrant it.

Keep review coverage precise: `cross-family (Gemini)` for a Gemini 4 Neon review of GPT work, `cross-family (Opus)` for an Opus 5.5 review of GPT work, `cross-family (Gemini + Opus)` when both ran, `same-family` for a GPT-6.2 Sol review of Astra or Luna work, `same-model, fresh context` for a separate Astra review of Astra work (or Sol of Sol), and `orchestrator-only` for inline work without a separate reviewer. Different effort levels do not create different model families. An optional Opus design critique does not turn the entire implementation into cross-family-reviewed code; name what it covered.

Relevant project checks and independent runtime assertions establish behavior; review prose and screenshots alone do not prove correctness. For UI, GPT-6.3 Astra can design and build strong UI, SVGs, and interactive surfaces against the design system and visual references (banning its repetitive `1/2/3` and corner-pill patterns), while GPT-6.2 Sol runs mechanical runtime verification; add an Opus 5.5 or Gemini 4 Neon visual review on flagship surfaces when available and label what it covered honestly.

For substantial external writing, prefer Gemini 4 Neon (`high`) as primary author (with optional Opus 5.5 or Fable 5.2 cold read); if GPT-6.3 Astra drafts internal or product copy directly against a brief and voice sample, label it honestly (`orchestrator-only` without an edit pass). Existing authorization to send, publish, merge or deploy remains required; Core does not broaden it.

Unresolved acceptance failures remain failures regardless of model availability. Report what was exercised, what was not verified, and remaining risks without claiming a pass by substitution. Use the shared HTML report and delivery contract with these coverage labels. Static skill/report work uses command evidence and screenshots, not video of opening the report.
