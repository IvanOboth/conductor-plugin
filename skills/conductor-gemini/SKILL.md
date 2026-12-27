---
name: conductor-gemini
description: Explicit Antigravity / Gemini-first Conductor profile using standalone Gemini 4 Neon (high) as orchestrator and primary builder (GPT-6.3 Astra high via conductor-core is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source). Uses native Antigravity subagents and Python workflows, Gemini Helium for bounded CRUD/sweeps/tests, subscription-clean ask-codex (GPT-6.3 Astra) and ask-claude (Opus 5.6 high for UI/UX/3D, architecture partner and pre-coding plan review on consequential/critical epics; optional Fable 5.2), plain-language communication passes, and desktop-and-phone HTML reports. Use for /conductor-gemini, $conductor-gemini, "conductor gemini", "Gemini-first orchestration", or explicit Antigravity-led multi-lane builds.
---

# Conductor Gemini

Run Conductor in Antigravity with standalone **Gemini 4 Neon High** (`gemini-4-neon-high`) when explicitly selected or running in Antigravity. **GPT-6.3 Astra (`gpt-6.3-astra`, `high`) via [Conductor Core](../conductor-core/SKILL.md) (`$conductor`) is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.)** — while existing hosts and explicit overrides stay intact (Codex stays Astra, Claude Code keeps Opus 5.6 `high`, explicit `/conductor-gemini` or resumed `profile: conductor-gemini` stays standalone Neon `high`). Keep the parent session on standalone `Neon High` for multi-lane runs, epics, high-stakes code and 100% of filmmaking (`invoke_subagent`/`run_workflow` with `model="inherit"` inherit the parent's model).

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

For open measurable goals, follow [measured discovery](../conductor/references/measured-discovery.md).

## The 3-layer stack

| Layer | Role | Model setup (`agy` v1.6.2+) |
|---|---|---|
| **1. Antigravity Orchestrator** | Within-lane `plan -> execute -> remand` | Opt-in for bounded CRUD, sweeps, tests: `Orchestrator (Neon)` defaults to **Gemini Helium** (`High`) executor with **Gemini Hydrogen** as fallback, and supports Neon at lower effort (`Neon High` planner + `Helium High` executor, or `Neon High` planner + `Neon Low` executor; headless `gemini-pro-orchestrator-neon`). Never for epics, high-stakes code (money, payments, auth/RBAC, migrations, prod data) or 100% of filmmaking — keep those on standalone `Neon High`. |
| **2. `/conductor-gemini`** | Multi-lane fan-out + cross-family verification | Standalone `Neon High` parent driving `invoke_subagent` / `run_workflow` (`Neon High` core; **Gemini Helium** workhorse) + `ask-claude` (Opus 5.6 `high`; Fable 5.2 optional) + `ask-codex` (Astra `high`). |
| **3. [`/council`](../council/SKILL.md)** | High-stakes multi-model audit / consensus | Hard architecture forks, ambiguous root causes, high-risk PRs: Mode A (3-family `/10`) or Mode B (4-seat blind -> anonymized peer review -> consensus/dissent). Never for filmmaking or 1-file fixes. |

## Profile and shared authority

Set `profile: conductor-gemini` in the run and every work order; this file owns routing, transport and review policy here. The orchestrator never delegates the plan, work orders or final review. Read [shared Conductor](../conductor/SKILL.md) for **Authorization**, **Critical class and severity**, **What earns an agent**, **Sizing the fan-out**, **The loop** (work orders and verbatim unattended-lane paragraph), **Long-horizon runs**, **Runtime verification**, **Senior code review**, **Review gates** (Round-2 stop), **Closing step: run-report** and **Choose evidence before recording**, plus [report design contract](../conductor/references/report-design.md) and [architecture trial](../conductor/references/architecture-trial.md). Reread the report design contract and browser-evidence gate from disk before authoring or revising any report.

## Subscription-clean transport and vault scope

Never cross-bill providers:
- **Gemini 4 Neon / Helium (Google AI Ultra):** inline, `invoke_subagent` (1–2 lanes; `workspace: "share"`/`"branch"` for writers, `"inherit"` for readers/verifiers), or `run_workflow` (3+ items/pipelines). Headless `ask-gemini` supports `gemini-4-neon-{low,medium,high,xhigh}`, `gemini-helium-{low,medium,high,xhigh}`, `gemini-pro-orchestrator-neon`; pass `--write` for edits and always `--no-fallback` (forbids USD 3/15 paid API).
- **Claude Opus / Fable 5.2 (Claude subscriptions via Orca):** **exclusively via `ask-claude`** (`--plan`, `--write` in trusted isolated checkout keeping required build/test wrappers, `--accept-edits` + optional `--allow-command`). **NEVER** use Antigravity `/swarm` Opus (burns Google AI Ultra quota), even if Claude accounts are exhausted. Keep `/swarm` strictly for interactive multi-agent Gemini boards if Ivan explicitly invokes `/swarm`.
- **GPT-6.3 Astra (ChatGPT Pro):** `ask-codex -m gpt-6.3-astra --effort high` (`--effort persistent` live in `ask-codex` strictly as opt-in with time budget).

**All repos and vault (`~/dev/ivan-oboth`):** no personal-data or vault bans. In the vault, interactive sessions run `git pull --ff-only` before edits/pushes, explicit `git add`, and push at checkpoints; headless `ask-gemini --write` lanes edit assigned files only and leave git commands to the orchestrator. Never run `git add -A`, `stash`, `reset` or `checkout`.

## Routing

| Work | Model (effort) | Transport and reason |
|---|---|---|
| Grounding, plan, work orders, integration, acceptance | Gemini 4 Neon (`high`) | Native Antigravity parent |
| Architecture trial (consequential plans) | Astra (`high`) + Opus 5.6 (`high`) | Independent read-only proposals on a common neutral brief; compare, log, one implementation owner (no two writers) |
| Pre-coding plan review (consequential or critical epics regardless of severity; `sev:1`/`sev:2`) | Fresh Opus 5.6 (`high`) | Fresh independent Opus review of actual chosen plan before coding (`ask-claude --plan -m opus`); automated bench epics use fresh Astra `high` for Neon plans; keep gate open until completed |
| Plain-language communication pass | Gemini 4 Neon (`high`) | Epic plan & progress/close: what people can do now, limitations, next decision, evidence |
| Perf optimization, CI speedups, dead-code pruning, deep perf | Neon (`high`) first; escalate to Opus 5.6 (`high`, optional `xhigh` only when stuck) | Fast first-pass perf & dead-code pruning on Neon; escalate hard/plateaued perf chasing & compiler/runtime bottlenecks to Opus 5.6 (`ask-claude --write -m opus`) + Astra review |
| Independent investigation, bounded parallel builds, refactors, CI, infra, tests | Gemini 4 Neon (`high`) | Inline, `invoke_subagent` or `run_workflow` |
| Bounded CRUD, mechanical sweeps, test lanes | Gemini Helium (`high`) or Orchestrator | `invoke_subagent`, `run_workflow`, `gemini-helium-high` or `gemini-pro-orchestrator-neon`; escalate stalls or high-stakes code to standalone Neon |
| Architectural adviser & integrated epic close (consequential/critical/`sev:1`/`sev:2`) | GPT-6.3 Astra (`high`) | Integrated cross-family check before closing Neon epics (blocking-only + Round-2 stop; Opus / Fable fallback if Codex down) |
| Heavy greenfield builds & migrations | Astra (`high`) or Neon (`high`) | `ask-codex -m gpt-6.3-astra --effort high --worktree <branch>` (exact anchors for existing codebases) |
| UI/UX, visual design, 3D, modeling and rendering | Opus 5.6 (`high`) | Leads under Neon (`ask-claude --plan`/`--write -m opus`); one implementation owner, explicitly supply Neon-written copy (or forbid invented filler/explanatory UI copy) + Neon copy scrub, pair with independent cross-family visual critique and Astra (`high`) code review/checks to catch Opus implementation rough edges; Fable 5.2 (`high`) optional only |
| Long-horizon autonomous backend rewrites / migrations (opt-in only) | GPT-6.3 Astra (`persistent`) | `ask-codex -m gpt-6.3-astra --effort persistent --worktree <branch>` (already live in `ask-codex`) ONLY as an explicit opt-in for bounded multi-hour backend rewrites or autonomous migrations with a time budget; burns Pro weekly quota fast — never default |
| High-stakes & volume writing, UI copy | Gemini 4 Neon (`high`) | Primary author (never Opus 5.6 for user-facing copy); optional Fable cold read |
| Filmmaking (story, scripts, dialogue, Seedance, audits) | Gemini 4 Neon (`high`) ONLY | 100% of filmmaking; never Astra, Opus or Fable |
| Media inspection (video, audio, images, screenshots) | Gemini 4 Neon (`high`) | Native `read_file` or `ask-gemini --file` (Opus 5.6 has no audio) |
| Routine cross-family diff review (Gemini code) | GPT-6.3 Astra (`high`) required | `ask-codex -m gpt-6.3-astra --effort high` (Opus `high` if Astra unavailable) |
| Critical / architectural cross-family diff review (Gemini code) | GPT-6.3 Astra (`high`) + Opus (`high`) when available | Parallel; see fallbacks below |
| Eligible cross-family diff review (Astra/Opus code) | Gemini 4 Neon (`high`) | Fresh context (`cross-family (Gemini)`); add Opus `high` on critical GPT changes when available |
| Runtime replay and verification | Fresh Neon (`high`) for web, CLI, logs | Separate Astra (`high`) for Neon-built work requiring independence, native devices ([mobile-app-testing](../mobile-app-testing/SKILL.md)) and `codex-computer-use` |
| High-volume classify / extract | Neon (`high`) or GPT-6 Luna (`high`) | `run_workflow` or `ask-codex -m gpt-6-luna --effort high`; parent reads output first |

**Effort and guardrails.** Neon and Helium default to `high` (`xhigh` on Neon only after thin `high`). Astra defaults to `high` (`xhigh` only after thin `high`; `--effort persistent` is already live in `ask-codex` as an explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget — never default). Opus 5.6 defaults to `high` (review lanes stay capped at `high`; optional `xhigh` only for stuck deep perf/architecture retries; never use Opus `max`; explicit time budgets and clear stop conditions — never unbounded "keep going until great" loops; Opus 5.6 has no audio; never Opus 5.6 for user-facing copy). Fable 5.2 runs at `high` when optionally invoked, never `xhigh`/`max` by default. Every `sev:1` item is critical (see **Critical class and severity** in [shared Conductor](../conductor/SKILL.md#critical-class-and-severity)).

## Mode selection and CLI dispatch

Follow [parallel capacity rule](../conductor/SKILL.md#sizing-the-fan-out) (use live slots, queue overflow; three selects `run_workflow`). Never poll background jobs — harness notifications wake you. No two write lanes may share a file. Use inline for single-file edits, scouting or coupled chains (opt-in Orchestrator for bounded CRUD/sweeps/tests); `invoke_subagent` (`workspace: "share"`/`"branch"` writers, `"inherit"` readers) for 1–2 parallel lanes or judgment between steps; `run_workflow` (`parallel()`/`pipeline()`) for 3+ items, pipelines, competing drafts or fix-until-green; background `run_command` (`ask-codex`/`ask-claude`) for cross-family review, runtime checks and Opus design; and [`/council`](../council/SKILL.md) (Mode A or B) for high-risk PR `/10` audits or ambiguous forks.

Every dispatched order carries `profile: conductor-gemini`, `model`, `effort`, `reason`, `critical`, `review_family`, an advisory time budget, and the verbatim unattended-lane paragraph from [The loop](../conductor/SKILL.md#the-loop). Full CLI templates live in [references/codex-cli.md](../conductor/references/codex-cli.md); primary review invocation:

```bash
ask-codex -m gpt-6.3-astra --effort high --context <order.md> --output <scratchpad>/astra-review.md \
  "Review code, architecture and business logic against the order. Do not edit files. Give a verdict and proven blockers with file:line and a failing case. Separate non-blocking Design guidance in round 1. State material gaps."
```

Use `CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus` for Opus review/proposal/critique, `ask-claude --write -m opus` (isolated checkout) for Opus UI/3D builds, and `ask-claude --plan -m fable` for optional cold reads.

## Cross-verification, labels and closing

Follow [senior code review](../conductor/SKILL.md#senior-code-review) (**Design guidance** separate), [runtime verification](../conductor/SKILL.md#runtime-verification) (`ask-gemini -m gemini-4-neon-high --no-fallback --write` in isolated workspace; fresh Astra `high` for independent Neon checks/native tools), [Review gates](../conductor/SKILL.md#review-gates-non-negotiable) (Round-2 stop mandatory on Astra reviews), and [Long-horizon runs](../conductor/SKILL.md#long-horizon-runs). Every change that ships gets cross-family review in fresh context (requirements and diff only, never the author's verdict, never self-approval):

- **Routine Gemini-authored changes:** Use **GPT-6.3 Astra (`high`)** in fresh context. If Astra is unavailable use Opus at `high`. For Claude/Opus-authored code (including Opus-led UI/UX, visual design, 3D, modeling and rendering builds) use **GPT-6.3 Astra (`high`)**, or fresh Gemini if Astra is unavailable. Split mixed diffs by author and check the integrated result.
- **Critical / architectural Gemini-authored changes (or when requested):** **GPT-6.3 Astra (`high`)** is the required Codex cross-family gate, and **Opus (`high`, `ask-claude --plan -m opus`)** is added in parallel whenever Claude accounts are available. If Claude accounts are exhausted, a passing Astra (`high`) review still clears critical work (labelled `cross-family (Astra); Opus skipped — Claude quota exhausted`). If Astra is unavailable, a passing Opus (`high`) review clears it (`cross-family (Opus)`). If **both** Astra and Opus are unavailable on a critical change, **shipping is blocked** — never ship a critical change on Gemini self-review alone.
- **GPT-authored lanes:** Reviewed in fresh context by **Gemini 4 Neon (`high`)** (`cross-family (Gemini)`) and, on critical changes when Claude quota is available, **Opus (`high`)** (`cross-family (Gemini + Opus)`).
- Pair Opus-led UI/UX, visual design, 3D, modeling and rendering work with independent cross-family visual critique (Astra or Neon; Fable 5.2 optional only) — never self-approval, and a design critique never replaces independent code review or runtime assertions.

Labels: `cross-family (Astra + Opus)`, `cross-family (Astra); Opus skipped — Claude quota exhausted`, `cross-family (Astra)` / `(Gemini)` / `(Opus)`, `same-model, fresh context` (routine only when Codex and Claude are both down), `objective-gate`, `orchestrator-only`.

Integrate workspaces yourself, run full checks, publish the desktop+390px HTML report under `<repo>/.conductor/reports/` via `~/bin/report-link.py <report-path>` (verify HTTP 200 and rendering; label **private — Tailscale access required**), close via `run-report` where authorized, and end with **Needs you**, **Changed**, **Found**.
