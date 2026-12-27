---
name: conductor-core
description: Default lead for new unassigned Conductor runs, automated epics, and engineering leadership from every source (Slack, meeting, issue, etc.), plus compatibility alias for $conductor in Codex. GPT-6.3 Astra (high) scopes and owns engineering, plan, work orders, integration and final acceptance; Opus 5.6 (high) leads UI/UX, visual design, 3D, modeling and rendering, partners on consequential architecture comparison, and reviews the chosen plan before coding on consequential/critical epics; Gemini 4 Neon (high) owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews, and plain-language communication passes.
---

# Conductor in Codex

Use `$conductor` in Codex (`$conductor-core` is a compatibility alias); both share `profile: conductor-core` so checkpoints and older orders resume intact.

**GPT-6.3 Astra (`gpt-6.3-astra`, `high`)** via `$conductor` (`conductor-core`) is the default lead for new unassigned Conductor runs, automated epics, and engineering leadership from every source (Slack, meeting, issue, etc.). Astra scopes and owns engineering, the plan, work orders, integration and final acceptance. Existing hosts and explicit overrides stay intact: Codex keeps Astra (`high`), Claude Code keeps Opus 5.6 (`high`) via `/conductor` (or `/conductor-claude`), and explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via [Conductor Gemini](../conductor-gemini/SKILL.md). A continued Core run retains its profile across compaction, checkpoints and handoffs unless changed by the user.

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

For open measurable goals, follow [measured discovery](../conductor/references/measured-discovery.md) (parent chooses questions and fixes; workers measure only).

## Profile and shared authority

Set `profile: conductor-core` in the run and every work order. This file owns Core's routing, fan-out, transport and review policy — overriding mixed-model tables, mandatory Claude taste passes and bundled mixed-profile lane names (`verify-lane`, `write-lane`, `design-lane`) in sibling skills. User instructions and actual tool permissions still govern the task.

Read [shared Conductor](../conductor/SKILL.md) for **Authorization**, **Critical class and severity**, **What earns an agent**, **Sizing the fan-out**, **The loop** (work orders and verbatim unattended-lane paragraph), **Long-horizon runs**, **Runtime verification**, **Senior code review**, **Review gates**, **Run review HTML**, **Closing step: run-report** and **Choose evidence before recording**, plus [report design contract](../conductor/references/report-design.md), [architecture trial](../conductor/references/architecture-trial.md) and [CLI transport](../conductor/references/codex-cli.md). Resolve relative references from the canonical source directory, not a personal discovery bootstrap. Do not silently change unrelated sessions, scheduled jobs or global model settings. Reread the report design contract and browser-evidence gate from disk before authoring or publishing any report.

## Parent and transport

Astra finishes the requested outcome: take ordinary delivery steps (implement, test, open PR, fix checks, verify merge) without asking unless consent is required, essential info is missing, or a consequential choice lacks a safe default; continue independent work meanwhile.

Launch the parent in Codex on `gpt-6.3-astra` at `high` (Codex CLI 0.177.x+: `272K` default / `872K` max context, `text/image/audio`, `multi_agent_version: v2`, `persistent`/`ultra`). A skill cannot switch the running parent model: if invoked from Claude Code or Antigravity, state which host's capacity is used, dispatch workers via the Codex bridge, and keep a resumable handoff for Codex.

Dispatch subscription-cleanly ([CLI transport](../conductor/references/codex-cli.md) has full templates):
- **Codex (ChatGPT Pro):** native `multi_agent_v2` agents when they set model and effort; else `ask-codex -m <model> --effort <level>` or `codex exec -m <model> -c model_reasoning_effort=<level>` (homes default to `gpt-6.3-astra`, so omitting `-m` burns Astra on Luna). Use fresh/scoped context, not full-history forks.
- **Gemini 4 Neon / Helium (Google AI Ultra):** `ask-gemini -m gemini-4-neon-high --no-fallback` (read-only default; `--write` for edits/runtime checks; `--file` for media; `agy` v1.6.2+ adds `gemini-helium-{low,medium,high,xhigh}` and `gemini-pro-orchestrator-neon`). Always pass `--no-fallback` (forbids USD 3/15 paid API).
- **Claude Opus / Fable 5.2 (Claude subscriptions via Orca):** `ask-claude --write -m opus` in a trusted isolated checkout (keeps required test/build wrappers); `CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus` for reviews, proposals and critique (pin `CLAUDE_CODE_EFFORT_LEVEL=high`); `--accept-edits` + optional `--allow-command` for limited edits; `ask-claude --plan -m fable` optionally for a second perspective/cold read. Never wrap Codex in Claude agents or launch mixed-profile lane names directly under Core.

```bash
# Fresh web, CLI or log verifier. Use a new isolated checkout of the exact candidate (outside the vault).
git worktree add --detach "$verify_dir" "$candidate_sha" && (
  cd "$verify_dir" && ask-gemini -m gemini-4-neon-high --no-fallback --write \
    --context "$verify_order" --output "$verify_report" \
    "Run only the assigned checks. Try a realistic counterexample. Write evidence only to the assigned paths. No source edits or commits."
)
```

Use absolute verification order/evidence paths, skip `--worktree` for verification (it expects a commit), and remove only clean owned verification checkouts afterwards. Wait via Codex's wait/poll API; one owner per writable file, fixture, browser or device; preserve dirty changes and stop only owned processes.

## Choosing the team

Scout inline, then pick the team automatically. Keep small or coupled edits in the parent. For substantial independent implementation, dispatch **one or more standalone Neon workers** in parallel by default, split by contract and file ownership ("Use a Neon team" prefers Neon for all independent builds; honor explicit limits like "Astra and Neon only"; report blocked required assignments instead of substituting). Keep planning, integration and acceptance in the Codex parent. Route UI/UX, visual design, 3D, modeling and rendering to Opus (`high`), add Opus for surgical edits/critiques where helpful, and give a second Astra a separate architecture or migration slice when warranted. No standing requirement to involve every provider. For Neon or Opus code, use fresh Astra `high` with [senior code review](../conductor/SKILL.md#senior-code-review); split mixed diffs by author; parent integration is never independent review.

Parallel Neon writer template (unique branch and distinct artifact paths at one committed base):

```bash
ask-gemini -m gemini-4-neon-high --no-fallback --write --worktree "$branch" --base "$base_sha" \
  --context "$order" --output "$report" --json "$record" "Implement the owned slice and commit only assigned files."
```

Check `ask-gemini --help` before first use on a host. If it lacks `--worktree`, create a separate checkout with `git worktree add -b "$branch" "$dir" "$base_sha"` and run the same writer inside it without `--worktree` or `--base`, using absolute artifact paths. Use separate checkouts for Opus writers and `ask-codex -m gpt-6.3-astra --effort high --worktree "$branch" --base "$base_sha"` for a second Astra. Keep reviews read-only. Never create vault worktrees. Inspect exit, report, branch, dirty state and diff before resuming or integrating; remove only clean integrated owned worktrees. For a UI rethink, overhaul, reimagination, world-class redesign or repeated usability failure, start with journey-review and ui-directions before coding. Follow [the redesign workflow](../journey-review/references/rethink.md) for independent concepts, paired phone and desktop views, and separate acceptance checks. Reuse an approved concept. A narrow repair or critique stays scoped.

## UI/UX, visual design, 3D, modeling and rendering

Opus 5.6 (`high`) leads UI/UX, visual design, 3D, modeling and rendering even under Astra (`CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus` for direction; `ask-claude --write -m opus` in an isolated checkout for one implementation owner — no two writers). Supply Neon-written copy in the order (or forbid invented filler/explanatory UI copy; never Opus 5.6 for user-facing copy) and run a Neon copy scrub before shipping. Pair with independent cross-family critique of rendered desktop, phone or 3D output (Astra or Neon; never self-approval) plus fresh Astra (`high`) code review. Fable 5.2 (`high`) is optional only. Avoid repetitive `1/2/3` layouts and corner pills unless in the design system. If Claude is unavailable, record the limitation, use Astra or Neon with fresh cross-family critique, and state the gap honestly without relabelling. A design critique never replaces independent code review (fresh Astra `high` on Opus-authored code) or runtime assertions. Filmmaking stays 100% Neon.

## Routing

| Work | Model | Effort and reason |
|---|---|---|
| Grounding, engineering scope, plan, work orders, integration, final acceptance | `gpt-6.3-astra` | `high` — default lead for new unassigned runs, automated epics and engineering leadership (Slack, meeting, issue, etc.) |
| Architecture trial (consequential plans) | `gpt-6.3-astra` + `opus` | `high` — independent read-only proposals on a common neutral brief; compare, log, one implementation owner (no two writers) |
| Pre-coding plan review (consequential/critical epics regardless of severity; `sev:1`/`sev:2`) | Fresh `opus` (`ask-claude --plan -m opus`) | `high` — fresh independent Opus 5.6 review of actual chosen plan before coding (author-independent); hold affected coding if unavailable |
| Integrated epic close (consequential/critical/`sev:1`/`sev:2`) | Fresh `gemini-4-neon-high` and/or `opus` | `high` — integrated cross-family check before closing (blocking-only + Round-2 stop) |
| Plain-language communication pass | `gemini-4-neon-high` | `high` — epic plan & progress/close: what people can do now, limitations, next decision, evidence |
| Complex greenfield builds & migrations | `gpt-6.3-astra` | `high` — exact anchors for surgical existing-codebase edits |
| UI/UX, visual design, 3D, modeling and rendering | `opus` (`ask-claude --plan`/`--write -m opus`) | `high` — leads under Astra; one owner, Neon-written copy + Neon copy scrub, independent critique + Astra review; Fable 5.2 optional |
| Bounded parallel builds, implementation, tests, refactors, infra | `gemini-4-neon-high` | Parallel `ask-gemini --no-fallback --write --worktree` workers by default |
| Perf optimization, CI speedups, dead-code pruning, deep perf | `gemini-4-neon-high` first; escalate to `opus` | Fast first-pass perf & dead-code pruning on Neon; escalate hard/plateaued perf chasing & compiler/runtime bottlenecks to Opus 5.6 (`high`, optional `xhigh` only when stuck) + Astra review |
| High-stakes, volume & user-facing writing | `gemini-4-neon-high` | `high` — primary author (never Opus 5.6 for user-facing copy); optional Fable cold read |
| Filmmaking (story, scripts, dialogue, Seedance, audits) | `gemini-4-neon-high` ONLY | `high` — 100% Neon; never GPT or Opus |
| Media inspection (video, audio, screenshots) | `gemini-4-neon-high` (`ask-gemini --file`) | `high` — Opus 5.6 has no audio |
| Long-horizon autonomous backend rewrites / migrations (opt-in only) | `gpt-6.3-astra` | `persistent` (already live in `ask-codex -m gpt-6.3-astra --effort persistent`; or `ultra` for subagent fan-out) — ONLY as an explicit opt-in for bounded multi-hour runs with a time budget; drains Pro weekly quota rapidly, never default |
| Runtime replay and verification | Fresh `gemini-4-neon-high` (web, CLI, logs) | Separate Astra (`high`) for Neon-built work requiring independence, native devices, Codex tools; Luna never verifies |
| Independent investigation, log tracing, debugging, ops, runbooks, automation and routine sweeps | `gemini-4-neon-high` | Read-only default (`--write` when authorized); escalate hard diagnoses to Astra; `gemini-helium-high`/`gemini-pro-orchestrator-neon` for fast CRUD/sweeps/tests |
| Eligible cross-family diff review of Astra work | `gemini-4-neon-high` and/or `opus` | `high` — separate Astra (`same-model, fresh context`, blocking-only + Round-2 stop) only if both unavailable and project permits |
| Diff review of Claude- or Gemini-authored code | `gpt-6.3-astra` | `high` fresh context (`cross-family (Astra)`) |
| Diff review of Luna work | `gemini-4-neon-high` or `opus` | `high` (only if both are unavailable and the project permits it may a separate Astra review GPT work, labelled `same-family`) |
| Surgical existing-codebase slices (optional) | `opus` (`ask-claude --write -m opus`) | `high` — exclusive file ownership when Claude quota available |
| Intake packets, classify, extract | `gpt-6-luna` | `high` — stronger model reads output first; Luna never reviews; return ambiguous/stateful tasks to parent |

**Effort and escalation.** Astra and Luna default to `high` (retry Astra at `xhigh` only after a thin `high` pass; never `max` by default). `--effort persistent` (already live in `ask-codex`) or `ultra` is strictly opt-in for an explicit, bounded multi-hour backend rewrite or autonomous migration with a time budget, because both consume Pro weekly allowance much faster than `high`. Opus 5.6 defaults to `high` (review lanes stay capped at `high`; optional `xhigh` only for stuck deep perf/architecture retries; never `max`; explicit time budgets and clear stop conditions; Opus 5.6 has no audio). Select another effort only for an explicit user request or a concrete task-specific reason recorded in the work order; role names and duration alone do not raise effort. This policy overrides conflicting effort defaults in supporting skills. A skill cannot change the effort of an already-running parent or worker. Core has no fixed retry count or escalation budget: persist through real progress, change approach when evidence disproves it, and checkpoint external blockers. Repeating unchanged failed calls is not progress. Split implementation reviews by author even when a worker also checked the plan. Every `sev:1` item gets critical review (see **Critical class and severity** in [shared Conductor](../conductor/SKILL.md#critical-class-and-severity)).

## Fan-out, loop and long-horizon deltas

- **No artificial caps:** no Core worker-count cap, two-worker default, token ceiling or fixed Opus allowance. Follow [parallel capacity rule](../conductor/SKILL.md#sizing-the-fan-out) (use live slots, queue overflow, honor user budgets and Bench admission; a machine admission deferral is not permission to bypass it with parallel retries). Delegated fan-out is allowed for a named sub-work-list with explicit ownership; record dropped coverage when bounded.
- **Turn-by-turn mode:** Core never uses Claude Code's `Workflow` tool. For 3+ items, persist the work-list on disk (`.conductor/work-list.md`) and deliver to known paths for resume. Suggest `/conductor` if a run is dominated by Claude Workflow fan-out.
- **Work orders and loop:** carry `profile: conductor-core`, `model`, `effort`, `reason`, `review_family`, provider availability, evidence choice, and end with the verbatim unattended-lane paragraph from [The loop](../conductor/SKILL.md#the-loop). Follow [runtime verification](../conductor/SKILL.md#runtime-verification). **Astra adjudicates each finding** against brief, diff and evidence, sending **only confirmed, in-scope blockers** in a revised order (never raw checklists). Before replacing an interrupted worker, stop writes and inspect diff and remote side effects (timeout does not prove failure).
- **Long-horizon deltas:** follow [Long-horizon runs](../conductor/SKILL.md#long-horizon-runs). Codex has no compaction hook: check usage vs `272K` at wave boundaries, update work-list past ~70%, re-read after compaction, and write a continuation order only when compaction is impossible or moving host/model. Raise `codex exec -c model_context_window=…` (in `ask-codex`, `-c` means `--context`) or split long lanes at ~200K. `ultra`/`persistent` are strictly opt-in for self-contained budgeted orders, never for parent-fanned waves.

## Cross-family availability, review and acceptance

Do not burn separate availability probes — let the first Claude/Gemini call do useful work. A Fable limit does not imply Opus is down; switching models cannot bypass a shared allowance. On a shared Claude quota or authentication failure, record the reason and any reset information, mark Claude unavailable for this run and continue on **GPT-6.3 Astra + Gemini 4 Neon** (or Codex alone if Gemini is also down). Do not retry an unavailable provider repeatedly, switch accounts or silently enable paid extra usage/API billing. Reconsider availability when new evidence arrives, a known reset occurs, or the user asks. Handle ordinary transient failures according to their actual cause; they are not automatically quota failures. If the required Opus plan review is unavailable, keep the affected implementation on hold and continue independent work. Other tasks can proceed without Claude. If Codex becomes unavailable, checkpoint and route due reviews by author family: GPT -> Neon (`cross-family (Gemini)`) then Opus; Gemini -> Opus (`cross-family (Opus)`), never back to Gemini labelled as cross-family.

Follow [senior code review](../conductor/SKILL.md#senior-code-review). For Claude or Gemini code use fresh Astra `high` (`cross-family (Astra)`). For GPT code use Gemini or Opus. Only if both are unavailable and the project permits it may a separate Astra review GPT work. Label the actual coverage. Split mixed diffs by author, including integration changes; parent checks integration and reports **Design guidance** separately without counting it as independent review. A required different-family check stays open until it runs.

Coverage labels: `cross-family (Gemini)`, `cross-family (Opus)`, `cross-family (Gemini + Opus)`, `same-family` (Astra on Luna), `same-model, fresh context` (separate Astra on Astra), `orchestrator-only`. Different efforts are not different families; design critique does not make code cross-family reviewed. If Astra drafts user-facing copy directly, run a Gemini 4 Neon copy scrub before shipping (or mark unscrubbed internal drafts `orchestrator-only`). Unresolved acceptance failures remain failures regardless of model availability. Report what was exercised, what was not verified, and remaining risks without claiming a pass by substitution. Close via shared HTML report contract and `run-report`.
