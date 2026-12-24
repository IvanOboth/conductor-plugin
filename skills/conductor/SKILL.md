---
name: conductor
description: Coordinate mixed-model work across Claude Code and Codex. Keep the current main agent responsible for grounding, work orders, integration and final acceptance; delegate bounded execution and independent review when worthwhile. Produce readable explanatory HTML reports with evidence chosen for the task. Use for /conductor, $conductor, "conduct this", "orchestrate at high", "mixed-model build", "use opus + codex", "use Claude and Codex", "have codex verify", "have codex write the blocks", "writing lane", "mixed-model ultracode", or a multi-stream build requiring independent implementation and review.
---

# Conductor — mixed-model orchestration

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

## Profile scope

**Default new lead & hosts.** **GPT-6.3 Astra (`gpt-6.3-astra`, `high`)** via [Conductor Core](../conductor-core/SKILL.md) (`$conductor`) is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.) — scoping and owning engineering, plan, work orders, integration and final acceptance. Existing hosts and explicit overrides stay intact: On `$conductor`, use [Conductor Core](../conductor-core/SKILL.md) in Codex (GPT-6.3 Astra `high`; read it now and read only requested shared sections here without restarting profile selection); in Claude Code keep the mixed profile below (Opus 5.6 `high`), or [Conductor Claude](../conductor-claude/SKILL.md) for Claude-only work / Codex outages; explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via [Conductor Gemini](../conductor-gemini/SKILL.md). The active profile owns model routing, fan-out and review policy throughout the run, including supporting skills and bundled agents. Peer profiles share installation, report design, explanation, delivery and evidence-selection contracts.

**What this is for.** Conductor finishes work too large, long-running or multi-stranded for one pass — migrations, multi-surface features, cross-session epics or long research/document builds. The unit of ambition is the *run*, not the turn; work orders, lanes, review gates and the report hold large work together until it can be trusted. **Verification is part of that machinery, not its purpose**; restraint directs capacity where it produces work, never toward attempting less.

Run the main loop at `high` (Opus 5.6 in Claude Code). Use `Workflow` and `Agent` on demand at any effort; reserve judgment for decomposition, work orders, review and integration.

**The orchestrator never delegates three things: the plan, the work orders, the final review.** Everything else is dispatched, whichever model runs the main loop.

## Model routing and lanes

GPT-6.3 Astra reviews Claude and Gemini code at `high`. Gemini has no personal-data or vault restrictions. See [routing history](references/routing-history.md).

**Before launching**, record the lane's model, effort, task-specific reason, acceptance criteria, severity and critical class in the work order's `routing.json`, and pass model and effort explicitly — never rely on parent defaults (use agent frontmatter or a CLI when the Agent tool cannot set effort). Claude lanes go through `Agent` / Workflow `agent()` with `model: "opus"` or `"fable"` and an `effort`, or a bundled agent; Codex lanes through `ask-codex -m <model> --effort <level>`; Gemini lanes through `ask-gemini -m gemini-4-neon-high --no-fallback`. Workers get bounded orders and no recursive fan-out unless budgeted; existing lanes keep their launch settings.

| Lane | Model (effort) | Send it |
|---|---|---|
| Judgment (orchestrator) | GPT-6.3 Astra (`high`) via `$conductor` / `conductor-core` (default for new unassigned runs, automated epics and engineering leadership from every source); Claude Code keeps Opus 5.6 (`high`); explicit Antigravity keeps standalone Gemini 4 Neon (`high`) via `/conductor-gemini` | Engineering scope, plan, work orders, adjudicating findings, integration and final acceptance |
| Architecture trial (consequential plans) | GPT-6.3 Astra (`high`) + Opus 5.6 (`high`) | Independent proposals on a common brief; compare, log, pick one direction, one implementation owner (no two writers) |
| Plan gate, fresh context | Fresh independent Opus 5.6 (`high`) on actual chosen plan for Astra/Neon plans; GPT-6.3 Astra (`high`) for Opus-authored plans (author-independent) | Required before coding on consequential or critical epics regardless of severity (plus `sev:1`/`sev:2`) |
| Epic close | Integrated cross-family check: Neon/Opus (`high`) for Astra-led epics; GPT-6.3 Astra (`high`) for Claude/Neon-led epics (author-independent) | Required before closing consequential/critical/`sev:1`/`sev:2` epics; blocking-only + Round-2 stop + close checks below |
| Plain-language communication pass | Gemini 4 Neon (`high`) | On epic plan and material progress/close: what people can do now, limitations, next decision, evidence |
| Design (UI/UX, visual design, 3D, modeling, rendering) | Opus 5.6 (`high`, `design-lane` or `ask-claude -m opus`) leads even under Astra or Neon; Fable 5.2 optional only | One implementation owner; Neon-written copy + Neon copy scrub; independent cross-family visual critique + Astra (`high`) code review |
| Execution | Gemini 4 Neon (`high`, `ask-gemini -m gemini-4-neon-high --no-fallback --write`) by default for bounded parallel builds. Opus 5.6 (`high`, `exec-lane`) for surgical edits and stuck deep perf escalation | Implementation, refactors, tests, CI and fast first-pass perf/dead-code pruning on Neon; escalate hard/plateaued perf chasing and compiler/runtime bottlenecks to Opus 5.6 (`high`, optional `xhigh` only when stuck) + Astra review. Astra leads complex greenfield builds/migrations (`--effort persistent` live in `ask-codex`, opt-in with time budget) |
| Mechanical sweep | Gemini 4 Neon (`high`) or Gemini Helium (`high`), Opus (`low`, `bulk-lane`) as fallback | Renames and contract sweeps with exact anchors |
| Bounded high-volume | GPT-6 Luna (`high`) | Intake packets, classifying, extracting, first-pass checks; a stronger model reads the output first |
| Investigation and exploration | Gemini 4 Neon (`high`) | Independent investigation: trace logs, map a subsystem, reproduce bugs. Escalate hard diagnoses to Astra |
| Ops, runbooks and automation | Gemini 4 Neon (`high`) | Scope each action and verify the resulting state |
| Long reasoning | GPT-6.3 Astra (`high`, `ask-codex -m gpt-6.3-astra --effort high`); Fable 5.2 (`high`) if Astra already attempted or Codex is unavailable | Ambiguous architecture; high-level design insight; a second attempt when Neon or Opus missed |
| Research and synthesis | Fable 5.2 (`medium`) | Deep research, agentic search, many sources into one finding |
| Adviser | GPT-6.3 Astra (`high`, `ask-codex -m gpt-6.3-astra --effort high`) by default; Fable 5.2 (`medium` `Agent` or native `--advisor fable`) when Codex is unavailable or in Claude-only runs | One question from a stuck lane or orchestrator with its evidence before escalating; answers, never takes over |
| Writing (high stakes) | Gemini 4 Neon (`high`, `ask-gemini -m gemini-4-neon-high --no-fallback`); Fable 5.2 (`write-lane`) optional cold read | Counterparty mail, proposals, board documents, client deliverables (never Opus 5.6 for user-facing copy) |
| Writing (volume) | Gemini 4 Neon (`high`); never Opus 5.6 for user-facing copy | Internal docs, drafts, routine mail, UI copy (film blocks are Neon-only) |
| Diff review (cross-family) | GPT-6.3 Astra (`high`), critical work included, via `codex-review`; `xhigh` only as retry after thin `high` pass | Claude- or Gemini-authored code, including unattended merges |
| Review when Astra cannot run | Route by author family: Claude-authored → Gemini 4 Neon (`gemini-4-neon-high`, `cross-family (Gemini)`), then Opus (`high`, fresh context, `same-model, fresh context`); Gemini-authored → Opus (`high`, fresh context, `cross-family (Opus)`), never Gemini; never Fable 5.2 | Astra's review, routine or critical, while Codex is out of quota or down |
| Judgment review | Gemini 4 Neon (`high`) or Opus (`high`, `verify-lane`), fresh context | Eligible cross-family review of GPT-authored work |
| Runtime verification (mechanics / replay) | Fresh Gemini 4 Neon (`high`) for web, CLI and logs. Separate Astra (`high`) for Neon-built work requiring independence and for native or Codex-only tools | [Runtime verification](#runtime-verification) |
| Runtime verification (judgment while driving) | Opus (`high`) driving `agent-browser` (own `--session`) | The next click depends on what is on screen |
| Media second read | Gemini 4 Neon, `ask-gemini --file <path>` (repeatable) | Screenshots, recordings, images, video or audio (keep all audio/video on Neon; Opus 5.6 has no audio). You and the taste lane judge pixels |

**Effort & guardrails.** `low`: Opus fallback for mechanical sweeps with exact anchors. `medium`: Fable 5.2 research, synthesis and adviser `Agent` calls. `high`: default for everything else, every review lane and every Astra, Luna and Gemini lane. **Opus 5.6** defaults to `high` (review lanes stay capped at `high`; optional `xhigh` ONLY for stuck deep performance chasing or architecture retries; **never `max`** — slow/costly). Always put explicit time budgets and stop conditions on Opus 5.6 lanes (never unbounded "keep going until great" loops), and keep audio/video on Neon (Opus 5.6 has no audio). **GPT-6.3 Astra** retries at `xhigh` only after a thin `high` pass; `--effort persistent` is already live in `ask-codex` as an explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget (never default). Fable 5.2 never runs `xhigh` or `max` by default, nor `low` when it must look something up. Read `~/.codex/config.toml` rather than assuming the Codex default.

**Review classes.** **Critical** means any of: it deploys to production or changes production data; it touches auth, payments, money or personal data; it is a schema or data migration or otherwise hard to reverse; it is a client-facing deliverable; or it changes the routing and agent configuration. Decide it per work order. **Severity** (10 Nov 2026): every issue and epic carries one label, `sev:1` to `sev:4`, the worse of its impact and its risk, with older labels as a floor (`priority:critical`, `priority:p0`, `urgent` mean at least `sev:1`; `priority:high`, `priority:p1`, `priority:blocking`, `revenue` at least `sev:2`). It sets the queue; consequential and critical epics always require the pre-coding plan gate and integrated epic close regardless of severity (alongside `sev:1`/`sev:2`). Definitions live in `~/.claude/CLAUDE.md`. Severity never lowers review depth.

**Who reviews whom.**
- Select a different family from the author. Label any permitted exception explicitly.
- Opus-authored work gets Astra at `high` and your own read of the diff. No second Opus review, including on critical work.
- If Astra is unavailable follow the author-specific fallback in the table. An empty or failed review cannot clear a gate.
- Luna never reviews. Its packet runner cannot dispatch workers, change labels, advance intake state or hold merge authority. Escalate ambiguity to the parent.
- Include the [senior code review](#senior-code-review) instructions in each first-round order. Use a fresh `gpt-6.3-astra` at `high` for Gemini or Claude code. Split mixed diffs by author. Gemini or Opus reviews GPT code. The parent checks how the pieces work together. Higher GPT effort needs an observed failure and a recorded reason.

**Fable 5.2.** Strictly optional for visual design (Opus `high` leads UI/UX, visual design, 3D, modeling and rendering with one implementation owner and independent cross-family critique; see [the visual/3D design section](../conductor-core/SKILL.md#uiux-visual-design-3d-modeling-and-rendering)). Also use Fable for stalled diagnoses, deep research (`medium`), prose cold reads, council deliberation and Claude-only escalation.

**Codex dispatch.** Use `ask-codex -m gpt-6.3-astra --effort high` for Claude/Gemini code review and Codex verification. Pass both flags explicitly. See [references/codex-cli.md](references/codex-cli.md).

**Where Gemini 4 Neon & Gemini Helium fit.** `ask-gemini -m gemini-4-neon-high --no-fallback` runs on Google AI Ultra (`--write` enables edits; `--no-fallback` forbids paid API fallback at \$3/\$15 per Mtok). Standalone Neon High owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews, plain-language communication passes (epic plan and material progress/close), fast first-pass perf/dead-code pruning, high-stakes/volume writing, 100% filmmaking, media reads (`--file`), and explicit Antigravity `/conductor-gemini` runs across all repos with no personal-data or vault restrictions. On `agy` v1.6.2+, **Gemini Helium** (`gemini-helium-{low,medium,high,xhigh}`) and `gemini-pro-orchestrator-neon` (defaults to `Neon High` + `Helium High`, Hydrogen fallback, Neon also eligible as executor) serve as fast workhorses for bounded CRUD, mechanical sweeps, and test lanes. See [Conductor Gemini](../conductor-gemini/SKILL.md).

**How to apply.**
- Defaults, not limits: if a lane falls short, ask the adviser, re-run at higher effort up to the ceiling, then change model without asking. Judge output, not price. When axes conflict: the lane's own axis (reasoning for plans/reviews, autonomy for execution) > steerability > taste > cost per task.
- In Claude Code's mixed profile, the orchestrator stays Claude (cross-family review needs another family); use `conductor-core` for Codex/default Astra runs and `conductor-gemini` for explicit Antigravity Neon runs.
- Design orders ban stock generated-page defaults unless the design system uses them (cream backgrounds, italic heading accents, `01/02/03` labels, monospace labels, pill buttons), supply Neon-written UI copy (forbidding invented filler/explanatory copy), and run a Neon copy scrub plus Astra review before shipping. Writing orders state audience, register, length ceiling, reader action, banned phrases and a voice sample.
- **The signature move:** check each lane with another family (`codex-review`, `mobile-app-testing`, `codex-computer-use`). "Verified" from Codex means *it functioned*, never *it looks right*: judge the pixels yourself.
- **Never dispatch `general-purpose`** (inherits session model/effort). Use bundled agents (`design-lane`, `exec-lane` opus/high, `bulk-lane` opus/low, `verify-lane` opus/high, `write-lane` fable/high) or pass `model` and `effort` explicitly. Keep long waits and CI suites out of 5m-cached lanes (`subagentPromptCacheTtl: "5m"`, `experimental.cacheTtl: 5m`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL=5m`).
- Cross-family routing is availability insurance. Never Haiku/Sonnet for judgment; never Fast mode on a dispatched lane.

## One source, installation paths

This is the shared Conductor skill for Claude Code and Codex; the maintained source is `skills/conductor/SKILL.md` in the Conductor plugin repository, and its cold reference files are in `skills/conductor/references/`. Personal entry points use a directory link or a minimal discovery file that reads that source (`scripts/link-personal-skills.py` sets them up); edit the resolved source, not harness variants. On every new report or substantial report revision, reread [references/report-design.md](references/report-design.md) (the Report design contract) and the **Browser video evidence** block at the end of this file (the evidence gate) from disk before authoring and before publication: an injected skill, older report or saved template may be stale, and a running session keeps the text it loaded until it rereads.

**Installation paths.** In a plugin installation use `${CLAUDE_PLUGIN_ROOT}` for bundled scripts; for a linked checkout, resolve this SKILL.md symlink and set `CLAUDE_PLUGIN_ROOT` to its plugin root (the directory holding `skills/`, `scripts/` and `agents/`), never the working repository. Bench-specific report commands apply only on Ivan's configured Bench; elsewhere use the configured report surface and verify the served file.

## Harness-specific tools, shared contract

The current main agent remains the orchestrator, whether it is Claude or Codex; the plan, work orders, report requirements, evidence policy and acceptance gates are shared. A skill does not change the parent's model, and no table here grants capabilities or authorization: use only the tools the harness has, within its concurrency and permission limits.

- **Claude Code parent:** Agent/Workflow tools for Claude lanes, `ask-codex` for Codex and `ask-gemini` for Gemini. Named bundled agents only when installed.
- **Codex parent:** collaboration agents for bounded Codex execution, and `ask-claude --plan --model <model> --context <order>` for independent Claude review (`--write` only for an authorized writable lane with exclusive file ownership). A Codex child is the same family, not a cross-family reviewer.
- **Claude project commands.** Run Opus implementation work with `ask-claude --write -m opus` in a trusted, isolated checkout. This grants full shell and file access for that run. Keep using the required test and build wrappers. Use `--plan` for reviews. For deliberately limited edits, use `--accept-edits` with optional `--allow-command` grants.
- **Waiting:** use the harness's real completion mechanism (Claude background jobs notify; Codex resumes a running tool session with its wait/poll API). Do independent work meanwhile and keep Ivan informed.
- **Safety and ownership:** preserve dirty user changes and serialize overlapping writes. Commits, pushes, PRs, issue comments, messages and deployments need the user's authorized scope; a checklist grants none. Never deploy to production without explicit authorization.
- **Independent review:** check the implementing family with the other family; another Codex review of a Codex change is mechanics-only. Claude judges screenshots for visual quality; the main loop inspects the artifacts and runs objective checks.

## Orca lanes or one session?

Decided 17 Sep 2026 on bench measurements ([references/routing-history.md](references/routing-history.md#orca-lanes-the-17-sep-2026-measurement)): tokens are the same either way, so the cost is lifecycle and integration — an Orca lane leaves a 330–530 MB Claude session and its MCP children running until closed, and ends at a draft PR nobody integrates once the orchestrator is gone.

- **Default: one session.** Epics run as a conductor run here — `Agent`/`Workflow` lanes, `isolation: "worktree"` for writers, cross-family review, merge behind the gates, one review page — and the run ends its lanes and integrates them itself.
- **Orca lanes only** when Ivan wants to watch or steer a lane live, or the lane must outlive the orchestrator (a multi-hour build): Orca's value is visibility and steering, not parallelism.
- **Lifecycle rule for every Orca lane:** the terminal closes when its lane-report is written (`orca terminal close --terminal "$ORCA_TERMINAL_HANDLE" --json` as its last command; the poller does this itself, `POLLER_KEEP_TERMINAL=1` keeps one open); the worktree is removed after its PR merges (`orca worktree rm --worktree path:<path> --run-hooks --json`, never `--force` on a dirty tree; on the bench `~/bin/bench-worktree-rm <path>`, which refuses unpushed or uncommitted work with exit 2, while its `--force` saves that work first); an evidence page is produced (`tools/evidence-page.py`).
- The idle reaper closes what slips through (terminals idle > 24 h) and the dashboard shows the terminal budget.

## Execution slices on a CI box or boat (Bench only)

On Ivan's Bench an independent execution slice whose order stands alone can run on a CI box or boat sandbox through `conductor-box-lane run`. Before using it, and before any in-process fallback for a slice that went out, read [references/box-lanes.md](references/box-lanes.md) (conditions, exit codes, the one-writer-per-branch rule). Other hosts ignore this.

## An epic is one run

When the work is an epic whose sub-items depend on each other, give the whole epic to **one** Conductor run. Do not split it into separately queued issues for an automatic builder. A per-issue builder builds each item in isolation, with no view of the dependency order. Parallel builds then land on code that does not exist yet, and nobody owns the integration. The run owns the plan: it reads the epic, writes the work-list file, dispatches lanes wave by wave in dependency order, reviews and merges each slice behind the gates, and comments progress on the epic at each wave boundary. Items that wait on a person or a third party are recorded on the epic as waiting, with what unblocks them, and are not built. File separate issues only for items that are independent and each fit a single build.

Practicalities:
- When the run must outlive the session that started it, launch it as an Orca lane, as in the next section. Give it a worktree from the base, the order at `.conductor/work-orders/`, and `/conductor` as the prompt.
- A session can stop on a usage limit without saying so. Check the lane at least daily. The work-list file and the epic's comments are what let a new session resume.
- Two runs that share a backend (for example one dev database) must not wipe each other's deployed code. Each pushes only from a checkout that contains the latest base.

Ivan set this pattern on 2 October 2026, after a 27-slice API epic was split into labelled issues and the builder started a slice whose dependencies did not yet exist. The split was undone within the hour, and one run took the epic.

## When to invoke (on-demand, not always)

Fan out when the work has **separable lanes** (design, mechanical, writing, verification), a **work-list to pipeline**, or a **finding needing independent verification**. For a single-file edit, lookup, or tightly-coupled work on shared files, work inline (or plain `Workflow`). Don't force splits.

## Turn-by-turn or Workflow — pick the orchestration mode

Once lanes are earned, choose who holds the plan. Both modes are legitimate:

- **Turn-by-turn** — you orchestrate. Lanes go out as `Agent` calls or background `Bash` → `ask-codex` / `ask-gemini`; you decide the next step after each result, and each result lands in your context.
- **`Workflow`** — a script orchestrates. `agent()`/`parallel()`/`pipeline()` run in the background, intermediate results stay in script variables, and only the final return reaches you (a phased line in the task panel and `/workflows`).

| Signal | Mode |
|---|---|
| 1–2 lanes, or 3 lanes of different kinds with no shared shape | Turn-by-turn |
| The next order depends on a judgment you make after reading the previous result | Turn-by-turn — a Workflow takes no mid-run input |
| A single Codex lane, or Codex lanes you want to adjust between | Turn-by-turn |
| An enumerated work-list of 3+ independent items | **Workflow** — `pipeline()` one agent per item |
| Findings that must be adversarially verified before they are reported | **Workflow** — review → verify pipeline |
| Competing drafts or approaches judged against each other | **Workflow** — `parallel()` attempts + judges |
| A fix-until-green or find-until-dry loop, or a run long enough that an interruption would hurt | **Workflow** — the loop lives in the script; completed agents resume from cache |

Mixed runs are normal: scout and hold the judgment calls turn by turn, hand the enumerated wave to a Workflow, then review its result turn by turn. Never dispatch a pinned taste or judgment lane (`design-lane`, `verify-lane`) to scout.

### When the user asks to rethink a UI

For a UI rethink, overhaul, reimagination, world-class redesign or repeated usability failure, start with journey-review and ui-directions before coding. Follow [the redesign workflow](../journey-review/references/rethink.md) for independent concepts, paired phone and desktop views, and separate acceptance checks. Reuse an approved concept. A narrow repair or critique stays scoped.

## What earns an agent (gate this before sizing anything)

Sizing answers *how many*; this answers *whether*, and runs first. A wasted agent costs its full run and returns nothing.

**Scouting is your job, not a lane.** Scout with `Grep`, `Glob`, `Read` and `Bash`: delegated discovery burns a context per agent and answers worse than a two-second grep. **If a shell command or file read answers it, run it yourself.** Grounding anchors yourself is what makes cheap lanes succeed.

**Every agent needs a deliverable contract:** a file written, a diff applied, a report at a known path, or a verdict with citations. No concrete completion condition means no work order yet.

**An agent must beat its overhead.** **If an item is one tool call — one mutation, CLI call, or two-second edit — run it inline however many items there are.** Async provider jobs (renders, builds, CI) already parallelize on the provider; submit and read results. Name the real reason when going inline ("coupled chain" vs "one tool call each").

**Fan out over an already-enumerated work-list, never to produce one.** Discovery is one command you run (`grep -rl`, `git diff --name-only`); fan-out runs over what it returns.

Four questions before any dispatch:

1. **Could a shell command answer this?** → Run the command.
2. **What artifact does this agent return?** → No answer means no dispatch.
3. **Is this discovery or execution?** → Discovery is yours. Execution and verification fan out.
4. **Is the item bigger than the agent's overhead?** → One tool call per item means inline.

## Sizing the fan-out

**Parallel capacity.** Check live worker slots at dispatch. Three is no worker ceiling. For 15 independent assignments and 12 free slots, start 12 and refill as each finishes. With 15 free, all 15 may run. Count the parent separately when the host includes it. Track queued work, respect provider and machine limits, and serialize shared writes or isolate them. Never start redundant workers to fill slots. In Codex, `[agents].max_concurrent_threads_per_session` controls the configured ceiling. Live capacity governs the current session.

**Lane count follows context cost, not a habit.** The four lane kinds and the bundled lane agents are a menu, not a quota: derive the count from the work-list you scouted and the size of each slice, then check it against the ceiling (`large` means *up to* 50). Batch small related files into one worker or handle them inline; fan out to parallel subagents only when pieces are genuinely large, slow, or context-heavy enough to repay cold-start reading. Under-fanning on large tasks stalls progress; over-fanning (spawning one subagent per small file or stacking verifiers on an undisputed finding) burns tokens for nothing.

Match the count to the shape of the work:

| Shape | Sizing |
|---|---|
| Large independent items (whole modules, deep audits, heavy migrations) — **already enumerated** | **Parallel subagents**, sized so each slice repays cold-start context loading (batch small related files into one worker instead of 1 agent per trivial file). |
| Finding out *what* the items are | **Zero agents.** That's a grep, and it's yours. |
| Adversarial verification of a finding | 1–3 refuters or distinct lenses when the finding can fail in more than one way |
| Competing approaches worth weighing | 3-5 independent attempts + judges, not one attempt iterated |
| Open-ended hunting where the *answer set* is unknown (bugs, edge cases, security holes) | Loop until 2 consecutive rounds find nothing new — a fixed count misses the tail. Distinct from scouting: no grep answers "what bugs exist", but a grep does answer "which files exist". |
| One coupled change | 1 agent. Splitting coupled work costs more than it saves. |
| Many items, but each is a single tool call (mutations, CLI invocations, one-line edits) | **0 agents — inline.** Independent ≠ worth an agent. Agent overhead exceeds the work. |
| Jobs that run async on a provider (renders, builds, CI) | **0 agents.** Submit them, then read results. The provider is the parallelism. |

**Spend the width where the agents are cheap and slices are heavy.** For a large mechanical sweep (Neon, `bulk-lane` fallback, Luna for classify/extract), group small files into compact batches (e.g. 5–10 files per lane) or use one agent per heavy file so coverage stays complete without multiplying cold-start prompt cost. Keep expensive lanes (Fable 5.2, `high` judgment) narrow.

**Wide also survives interruption better:** on resume, cached results stop at the first unfinished agent, so many small agents keep more progress than a few long ones.

**Claude Workflow limits** (none of which is 3): the session size guideline (`small` <5 · `medium` <10, the default · `large` <50 · `unrestricted`; `workflowSizeGuideline` or `/config workflowSizeGuideline=large`) is advice, not a cap — read the value in force from the Workflow tool's description or the `Running in background` line, not a config file. Up to 16 agents run concurrently and the excess **queues** (100 items still all complete); a run allows 1,000 agents; a `parallel()`/`pipeline()` call takes 4,096 items (a hard error above, never silent truncation); a "+500k"-style directive is a hard token ceiling. Runs above 25 agents or ~1.5M projected tokens show an advisory `Large workflow` warning: proceed when the work-list justifies it, and when you bound coverage for cost, **`log()` what you dropped** so a partial sweep never reads as a complete one.

The restraint elsewhere in this skill is about *unnecessary* splits, not a reason to under-serve genuinely parallel work — but it applies with full force to discovery: width is for executing and verifying a known work-list, never for assembling one.

## Long-horizon runs

A run that spans hours or sessions fails for different reasons than a run that fits in one turn. It does not usually fail on reasoning; it fails because state was held only in a context that ended. Three things make a large run survive.

**The work-list is an artifact, not a memory.** Write it to a file — the items, their owners, their status (queued / running / done / blocked), and the deliverable path for each. A run that keeps its plan only in the orchestrator's context loses the plan at compaction, at a usage limit, or when a session ends. When the work-list is on disk, any later session — or you after compaction — resumes by reading it.

**Phase the ambition, don't flatten it.** An epic is waves, not one enormous fan-out: wave 1 establishes the contract in one or two lanes; wave 2 fans wide over items with a stable contract; wave 3 integrates and verifies. **Plan gate** (**consequential or critical epics regardless of severity**, plus `sev:1`/`sev:2`): before coding / wave 1, require a fresh independent **Opus 5.6 (`high`)** review of the **actual chosen plan**, shared contract and slice list (author-independent: Astra checks Opus-authored plans); you still own the plan and work orders. **Epic close** (same epics): require an **integrated cross-family check** over the combined diff against acceptance before closing. **Plain-language communication pass:** Gemini 4 Neon (`high`) summarizes the epic plan and material progress/close (what people can do now, limitations, next decision, evidence). Slice-level review is unchanged; other epics close on your own read. `Workflow`'s `phase()` names wave dependencies, and `pipeline()` starts an item's later stage as soon as its earlier one lands.

**Every epic-close order asks two questions by default** (11–15 Nov 2026 epic runs):
- **Readers left behind.** When the epic moves a rule (how something is computed, aged, counted or labelled), the close order asks: "Readers left behind: search the whole tree for anything that still decides this by itself." Keep time in the plan for one or two more children after it.
- **Completeness claims against the inventory.** When a document, reader table or code comment in the epic claims completeness ("every reader", "all callers"), check that completeness table against the inventory before the close, and attach the inventory where the claim points.

**Checkpoint at boundaries.** At the end of each wave, persist what exists: commit the lanes that landed, update the work-list, and write what remains. Interrupted work that was committed is recoverable; interrupted work held in a lane's context is gone. This is why long write lanes commit incrementally rather than saving everything for a final message, and why many small lanes beat a few long ones — on resume, cached results stop at the first unfinished lane and everything after it re-runs.

**Resuming.** A `Workflow` resumes with `resumeFromRunId`: completed `agent()` calls with unchanged prompts return cached results instantly and only edited or new calls re-run. Stop the prior run before resuming it. For a run that outlived its session entirely, the work-list file plus the committed branches are the resume point — read them, re-scout what changed, and dispatch only what remains.

**Context: compact in place (issue #17; Ivan, 18 Nov 2026).** A long run does not hand over to a fresh session when its context fills: Claude Code compacts the session, re-attaches the skills it had loaded, and the run carries on. The plan lives in the work-list file, so the compaction summary is enough as long as the work-list is current. (A hand-over cost about USD 9 to 10, a compaction USD 1.0 to 3.3; figures in [references/routing-history.md](references/routing-history.md#compact-in-place-why-18-nov-2026).)

The `context-watch` hook (installed with the plugin, or by `scripts/install-context-hook.py`) reads this session's usage after every tool call; its levels and settings are in [references/context-handoff.md](references/context-handoff.md).

1. **Before the compaction: checkpoint.** When the hook says a compaction is near (70%, 85% and every 5 points after by default; 40% and 45% on the bench), bring the work-list file up to date — what is done; what is running, with task ids and output paths; the decisions taken and why; what comes next; which gates and reviews still apply — commit what has landed, and carry on. No continuation order, no `conductor-handoff`, no successor.
2. **After the compaction: re-read.** When the hook's SessionStart entry (source `compact`) — or, without it, the first tool call after a 20-point drop — says the session was compacted, re-read the work-list file and the run's order before any other action, check the lanes in flight by their task ids before starting new ones, and do not redo a step the work-list marks done. The run's gates, reviews and authorisations are unchanged.

**Context handoff: when a hand-over is still right.** Hand over to a fresh session only when the run sets `CONDUCTOR_CONTEXT_MODE=handoff`, or when the run must move to another machine or another model. Then follow [references/context-handoff.md](references/context-handoff.md) (checkpoint, continuation order, `conductor-handoff --order <path>`, stand down); the successor is a new conductor run on the same work-list.

**Scope honestly as it grows.** A long run discovers work. New items go on the work-list with a status, not silently into a lane. If the run will not finish within the budget or the window, say so while there is still time to choose what gets dropped, and `log()` what was dropped so a partial result never reads as a complete one.

## Runtime verification

Use fresh `ask-gemini -m gemini-4-neon-high --no-fallback --write` for web, CLI and logs in an isolated workspace at the exact candidate revision. Grant only the assigned commands, test fixtures and evidence paths. No source edits or commits. Verify the revision, exit, expected and actual results, files and clean source tree. Use an owned browser session. For Neon-built changes requiring independence, native devices or Codex-only tools, use a separate `ask-codex -m gpt-6.3-astra --effort high` verifier. Match checks to authors on mixed changes. Native mechanics on GPT work are same-family and do not clear a required cross-family review. Missing evidence is a gap.

## Native mobile verification

For Android/iOS, read [mobile-app-testing](../mobile-app-testing/SKILL.md) and the project profile. Assign a single Astra (`high`) verifier per device and fixture. The parent retains visual judgment and final acceptance. A build or mobile browser cannot prove native behavior.

## Orchestrator calibration (read before sizing lanes)

Opus behaviours to counter in the orders you write:

- **Unattended lanes can end a turn after a progress update.** Put the unattended-lane paragraph (see **The loop**, step 2) at the end of every dispatched order. Treat a lane's text-only ending as a report, not proof the work is done: check its work-list, and name the open items when you send it back.
- **Set effort explicitly.** Default Opus 5.6 to `high` (review lanes stay capped at `high`; optional `xhigh` only for stuck deep perf/architecture retries; never `max`); drop "think carefully" lines — effort is the control.
- **It gets to work quickly.** On tasks spread across mail, documents, sheets or records, tell it to look through the relevant sources before it changes anything.
- **Explicit time budgets and stop conditions.** Put a time budget ("aim to finish within 20 minutes") and clear stop conditions in every Opus 5.6 order — never unbounded "keep going until great" loops. Keep your own timeout.
- **No self-verification scaffolding.** "Double-check your output" or "spawn a verifier" adds noise; step 3's cross-family gate is the verification.
- **Give it the whole task and the finish line.** One order carries the complete task and a "Done means: …" line naming the observable end state (every endpoint uses the new client, the old client is deleted, the suite passes). Never ask a lane to write its reasoning out in the reply; on Opus that can trip the `reasoning_extraction` refusal.
- **Ask for the report you want.** Lanes mark unconfirmed items and where they looked. Audits/migrations use one lane per item and finish with one table (item, result, evidence). Close to the user with **Needs you**, **Changed**, **Found**.
- **Cap the fan-out you hand a lane.** If a lane could recurse, say so in the order: *"do this yourself; do not spawn subagents"*, or give an explicit ceiling. The **What earns an agent** gate applies to you as orchestrator too.
- **Scope discipline.** State what NOT to touch; lanes flag concerns in a sentence instead of re-scoping.

Fable 5.2 orders:

- **Outcome orders.** A Fable 5.2 order states the outcome, the audience, the sources to read and the finish line, not a step list. Slice the work only where the slices are independent.
- **Habits observed on Fable 5.1; not yet checked on 5.2.** It may issue one tool call per turn ("request every independent item in one response"), it rewrites whole files for small edits ("targeted edits only"), and at `low` it answers from memory. Keep both order lines.

## The loop

**1. Plan (orchestrator).** Decompose into work orders. A work order that produces good results from a non-orchestrator model is *precise*: exact file paths and line anchors, the data contracts involved, the acceptance check ("the roster renders 4 rows at 390px with no horizontal scroll"), and what NOT to touch. Vague orders waste the cheap model's run and your review time. Scout the code yourself first — the 10 minutes grounding anchors is what makes the cheap lanes cheap.

- **Look for the same fault first.** Before building a fix for a reported fault, search open and recently merged issues and PRs by the error text and the symptom (`gh pr list --search "<error text>" --state all`, `gh issue list --search ...`), and repeat the search at each merge; the same fault often arrives through two channels.
- **Structural rules up front.** For money, stock, access, limits, shared-state or concurrency work, write the structural rules into the order before the first review (one read budget per query, one resolver per decision, one writer per key), and size each limit finding against production row counts: reviewers otherwise find one narrower case per round until the rule is stated as a decision.
- **Architecture trial & plan gate:** On consequential architecture, compare independent read-only Astra (`high`) and Opus 5.6 (`high`) proposals on a common brief, log results, and assign one implementation owner (no two writers). Before coding on consequential/critical epics regardless of severity, require a fresh independent Opus 5.6 (`high`) review of the actual chosen plan (author-independent: Astra checks Opus plans).

**2. Dispatch (parallel).** Note the run's start time so the closing telemetry window is tight. If the run has a tracking issue, flip its label to in-flight (`gh issue edit <n> -R <owner>/<repo> --add-label status:running`). Optionally register the run so it shows as active on a dashboard — skip silently if you don't run one:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/conductor-report.py" --start \
    --run-id <YYYY-MM-DD-slug> --repo <repo> --issue "<repo>#<n>" --title "<short title>"
```

Every dispatched order ends with a time budget ("aim to finish within 20 minutes", set somewhat above what you want spent; keep your own timeout) and then this unattended-lane paragraph, verbatim. It is Anthropic's unattended-lane wording. It goes in every dispatched lane's order, Claude or Codex, and never in the main loop, where the user may be there to answer:

> A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.

Then launch independent lanes in the same turn:

- Claude lanes via `Agent` (`model` and `effort`, or a bundled agent) or `Workflow` (`agent(prompt, {model: 'opus', effort: 'high'})`), in the mode chosen under **Turn-by-turn or Workflow**.
- Codex lanes via `Bash` with `run_in_background: true`:
  ```bash
  ask-codex -m gpt-6.3-astra --effort high --context work-order.md --output <scratchpad>/codex-N-report.md "Execute this work order. Your final message is the report: files changed, evidence, what you did not do."
  ```
  Launch each `ask-codex` or `ask-gemini` lane as its own Bash call with `run_in_background: true` (no `nohup`, no `&`), so its exit wakes the session. Detach only a lane that must outlive the session or the background-shell limit; then find its real PID (`ps -eo pid,args | grep <output path>`, never `$!` after `setsid`) and arm a background `until [ -s <output> ]` waiter.
  Write the work order to a file first (`--context` carries it), pass `-m` and `--effort` every time — config defaults are not the lane's — and read the report from `--output`. Reviews run `-m gpt-6.3-astra --effort high` (`--effort xhigh` only after a thin `high` pass); bounded high-volume lanes run `-m gpt-6-luna --effort high`. Verification lanes need a write-capable mode to save evidence; do not pass `--readonly` (on the bench it can review only the prompt).
- Inside a `Workflow` (whose `model:` accepts only Claude models), run a GPT or Gemini lane through a thin wrapper agent (`model: 'opus'`, `effort: 'low'`) that writes a self-contained prompt, runs `ask-codex -m <model> --effort <level>` or `ask-gemini -m gemini-4-neon-high --no-fallback` via Bash, and returns the report.
- **File collision rule.** Automatically isolate parallel writers on distinct branches at one committed base. Use `ask-gemini -m gemini-4-neon-high --no-fallback --write --worktree <branch> --base <sha>` or `ask-codex -m gpt-6.3-astra --effort high --worktree <branch> --base <sha>`. The parent integrates accepted commits and removes owned clean worktrees. Serialize overlapping edits.
- **Isolation:** writers get `isolation: "worktree"`; an Orca worktree is chosen only when the lane must be watched or steered live or must outlive the run, and then its terminal closes at lane-report.

**Background lanes: use completion notifications.** Background agents and background Bash are harness-tracked: you are **re-invoked automatically** when one finishes, so wait loops, sleeps and file checks buy nothing — dispatch, then do independent work or end the turn (Codex tool sessions follow the harness waiting contract above). Poll only state the harness cannot see: CI, a deploy or a remote queue (`Monitor` with an until-condition, sized to how fast it changes). A lane whose process exited and whose report file exists is read, not waited for. A hung lane is stopped and re-dispatched, not polled harder.

**3. Cross-verify (cheap, different eyes).** Each lane's work is checked by the *other* model family.

- **Verify orders.** A verify order against a deployed environment starts with step 0, "confirm the target deployment serves <sha>" (the tested commit or preview SHA, or the merge SHA after a merge: that deployment is ready and is the one the URL serves); local-checkout, static, docs and skill checks have no deployment and skip it. Every verify order tests the issue's acceptance text only; conditions you add produce "not met" verdicts that are not defects. Write expected results from the feature file and the component, not the issue's wording.
- **Walk new paths on a real record.** Before closing work that adds a path, walk it on the test track or a device on a real record, on the build that contains the merge, and again after a base merge restyles the same screen; read the screenshots yourself, including alerts, table cells holding new text and states the change hid. Unit tests and review rounds do not cover these.
- **A FAIL is an observation.** Before filing or accepting a walk or verify lane's FAIL, check it against the code and the issue's Acceptance text (Acceptance wins over Change) and read its screenshot; a wrong expectation in the order is not a defect.
- Claude built UI → `mobile-app-testing` (native) or `codex-computer-use` (other surfaces) runs the type checks and drives `agent-browser` (its own `--session`, never the shared one) or `node_repl` + `@oai/sky`, captures screenshots at the viewports that matter into `<scratchpad>/verify/` and writes a findings report.
- Claude executed a change → GPT-6.3 Astra at `high` via `codex-review` reviews the diff as the cross-family pass, critical changes included; no Opus `verify-lane` review runs beside it. When Astra cannot run, Gemini 4 Neon reviews in its place, then a fresh-context Opus lane (see **Who reviews whom**).
- Codex executed a refactor → an Opus lane at `high` (or you, if small) reviews it for taste and idiom drift. Codex wrote a draft → Gemini 4 Neon edits/scrubs any external copy before it ships.
- You **Read the screenshots yourself.** The verifier confirms mechanics. Only you and the taste lane judge whether it *looks* right. Never accept "verified" on a visual change without seeing the pixels.

**4. Review + integrate (orchestrator).** Read every lane's report and the actual diffs (`git diff --stat` then the files that matter). Rejected work goes back as a *revised work order* — say what was wrong and what correct looks like, don't re-explain the whole task. You run the final checks applicable to the requested change and authorized by the task. Skill/report edits do not imply application builds, device rental or release publication; source changes use their project gates. Verify actual output rather than accepting a lane summary.

**Landing on a busy base.** Before a land waits on CI, check that `mergeable` is not `CONFLICTING` (a conflicted PR gets no CI, and its watch stalls without failing) and run `gh pr ready` on draft lane PRs; after each merge, re-read every other open PR's `mergeable`, and check it again right before merging. When the base moves every 20–30 minutes, land a wave through one integration PR (merge each reviewed lane head into one branch, carry every `Closes` and `map unchanged:` line in its body, cancel the lanes' queued CI) and put CHANGELOG and session-log entries in a small docs PR afterwards. Resolve code, test and feature-map conflicts by hand, never by union merge, and run one landing chain per PR at a time. When the base changes a rule your open PRs touch, test-merge each with the new base in a scratch worktree, check nothing the PR added or moved bypasses the new rule, and run both sides' tests.

**5. Publish the review HTML (orchestrator).** Create or update the run's HTML review file (see *Run review HTML* below) with what happened / what's proposed, decision diagrams, and the verification screenshots + recordings, then hand it to the user: on a desktop host `open` it; on a headless host (the bench — `~/reports` exists, no display) publish and verify with `~/bin/report-link.py <report-path>` and give the checked **hub URL** `https://bench.tailb5d047.ts.net/reports/<repo>/<file>` — never a disk path, never `xdg-open`.

## Codex and Gemini transport

The transport facts — CLI version and context window, `ask-codex` flags and sandbox modes, headless computer use, `ask-gemini` paths and exit codes, and running under a proxied orchestrator — are in [references/codex-cli.md](references/codex-cli.md). Beyond step 2 of the loop, two rules hold on every run:

- Each parallel Codex write lane gets `ask-codex --worktree <branch>`, never Codex's native `codex exec --worktree`; remove the worktree after you integrate the branch. A Codex lane that dies continues with the `ask-codex --resume <id> ...` command it printed at start; it does not restart.
- If `echo "$ANTHROPIC_BASE_URL"` shows a `127.0.0.1` URL, the main loop is proxied to a non-Claude model: read the reference's proxied-orchestrator section first, because cross-family routing inverts.

## Run review HTML (mandatory deliverable)

Every conductor run produces a refined HTML review file on top of the in-session summary, written for *review*, not as a log: executive, skimmable, easy to understand at a glance. Its explanation, diagrams, screenshots, video, Bench metadata and styling follow [references/report-design.md](references/report-design.md); reread it from disk before authoring.

- **Location + reuse:** `<repo>/.conductor/reports/` (create it; ensure `.conductor/` is gitignored), keyed `issue-<n>.html` when the run has an issue, else `<YYYY-MM-DD-slug>.html`. **Update in place:** if a report already exists for this session or issue, revise it (update proposals, append the new run as a dated section) instead of minting a new one.
- **Content:** what was asked; what happened *or what is proposed*; decisions made and why (options rejected included); per-lane outcomes; evidence; residual risk and next steps. A proposal run's HTML is the proposal document.
- **Video only when the evidence gate selects it** (see **Browser video evidence** below; Ivan, 13 Sep 2026): testing of changed application behaviour. Static reports, research and skill work use screenshots or command evidence; never present stills as if a recording existed.
- **Delivery:** on Ivan's configured Bench, run `~/bin/report-link.py <report-path>`, browser-check the exact served URL and deliver the HTTPS link labelled **private — Tailscale access required** (`domains/career-craft/bench/REPORTS.md`; `open` and local paths do not deliver a report on headless Linux). Elsewhere, verify delivery through the configured artifact surface.

## Senior code review

For each required code review, give a fresh reviewer the acceptance criteria, business rules, base and head, and relevant callers. Keep the author's verdict out. Use one read-only pass for both questions.

1. **Does the implementation work?** Trace a realistic input through the changed path to its visible result. Compare with the base. Check edge cases and test coverage against the intended behavior.
2. **Does the design preserve the business rules?** Identify who owns the decision and the source of truth. Trace any affected boundaries, including other writers, retries and partial failure. For example, can a positive stored balance display as zero while the same record appears in the unpaid list? Scale depth to the change.

For changes to money, stock, access or shared state, have the independent runtime verifier (normally Neon at `high`) try a concrete counterexample against the business rule. Compare expected and actual results. Reuse an existing verification lane. If execution is unavailable, state what remains unverified. A clean code review cannot replace that evidence.

Return a verdict. Each blocker needs `file:line`, the broken rule, a reachable failing case or failing check, and the smallest correction. State material gaps. Keep preferences and hypothetical risks out of the verdict.

On substantive changes, include a separate **Design guidance** paragraph in round 1. Name the key invariant, where it holds or breaks, and one practical recommendation or trade-off if useful. Omit filler on small diffs. Guidance never blocks merge, creates an issue, expands scope or starts another round. If the review channel requires blockers only, the parent supplies this paragraph from its own integration check. Verify findings before changing code. Later rounds cover only fixes and their effects under the existing stop rules.

## Review gates (non-negotiable)

- No lane's work is "done" until you've read its diff or its screenshots — reports are claims, not evidence.
- Anything user-facing (copy, layout, empty states) gets an independent visual critique (Opus 5.6 `high` leads UI/UX, visual design, 3D, modeling and rendering; Fable 5.2 optional) plus a Neon copy scrub and the orchestrator's eye — no self-approval. Judge changes to existing visual surfaces on matching before/after screenshots (new/copy-only: after only), captured by `design-lane` or the verify lane. Benchmark products never override the project's design rules. External prose stays on Gemini 4 Neon (optional Fable 5.2 cold read).
- Verification lives in *your* gates, not in the work orders. A lane that was told to self-verify has told you nothing you can audit — read the diff or the pixels yourself.
- If a codex lane's diff smells like it fought the codebase (new helpers duplicating existing ones, style drift), stop dispatching that class of work to it and either tighten the work order or move the work to a taste lane. Note what happened for the session summary.
- Completion gates match the task: use relevant project checks and runtime evidence for application changes; source/installer checks and static report verification for skill edits. Push, merge and deployment still require task authorization.
- **Review rounds: decide by round 2 (Ivan, 11 Nov 2026; updated 23 Nov 2026).** A review loop on a pull request is decided at its second round. Round 1 lists what blocks (realistic data and concrete failure proof only — never theoretical edge cases), and the author fixes that. Round 2 goes to the same reviewers; its order names the round, lists the round-1 findings and covers only the fixes and what they changed. From round 2 on, a finding blocks the merge only when it is significant. Significant is at least: a round-1 blocking finding still not fixed; the change not doing what it is for; a wrong amount or figure; data lost or recorded wrongly; an external or unauthenticated security or access fault; personal data exposed; behaviour the base branch has and the change breaks; a step that is hard to reverse; a red check, or any other merge gate the change fails. **The orchestrator owns all judgment:** reviewers (including GPT-6.3 Astra) raise findings to the orchestrator and NEVER file follow-up issues; if the orchestrator judges a finding worth fixing, it fixes it, otherwise drop it and move on. Non-significant or out-of-scope observations are dropped, not listed in a "Left as is" section or filed as issues; only an active production live fire outside the change (wrong money, live data loss, unauthenticated access, exposed personal data) gets at most two `LIVE-FIRE:` lines for human review. A review whose remaining findings are dropped this way counts as clean, for the merge and for the production rule. A third round runs only for a significant finding and covers only its fix. When the same part draws a significant finding in round 3 and again in round 4, stop patching it: take that part out of the pull request, or switch it off behind a default-off option under which none of it runs (a schema change, a migration, or a new public function or endpoint cannot be switched off and is taken out), and report the removal to the orchestrator/Ivan instead of auto-filing a new build loop. One more round reviews only the removal or the option; when it is clean, the rest merges. The exception is a change with nothing left to merge without that part (the part is the whole change, or the rest only serves it): the rounds continue on that part alone. A change that also carries standalone work is not an exception. When round 2 returns the same kind of finding as round 1, order one structural rule in place of another patch. This sets when a loop ends, not how deep the review is: the review class and every other merge gate stay, and a significant finding is never deferred. Mail, decks and documents keep their own rules. (Why: on 10–11 Nov 2026 two PRs of one `sev:1` epic went six rounds and stayed open 5.6 and 8.6 hours against a 0.6-hour median.)

## Closing step: run-report

When available and authorized, close through the **`run-report`** skill: post the run report (what/tests/evidence/decisions/cost) as a comment on the run's issue/PR — include the review HTML's path in that comment — flip `status:*` labels, and append the telemetry ledger. A run without a report is invisible work.

Before closing, file what the run learned about the business (a decision, a meeting outcome, a client fact, a price or a date, including each Codex lane's "For the vault" section) with the `vault-note` skill, and name the vault commit in the run report. Repo how-to lessons go to Claude auto-memory instead.

If `run-report` is unavailable, use `${CLAUDE_PLUGIN_ROOT}/scripts/conductor-report.py` (resolve the installation path as described above) for configured telemetry and the same evidence/report contract. Do not send comments or change labels without authorization. If the run has no GitHub issue and no ledger configured, `run-report` degrades to the in-session summary plus the review HTML — that is a valid close, not a failure.

## Worked example (shape, not script)

> Task: "Add CSV export to the admin actions view, and make sure nothing regressed."

1. You scout: the view is `admin/actions/+page.svelte`, data comes from `getOrgActions`, export needs a new query arg or client-side serialization — decide client-side, cap honesty note required.
2. Dispatch: **`exec-lane` (Opus, `high`)** implements the CSV serialization and download button per a work order with exact anchors; no taste lane (the order names the button grammar to reuse).
3. On completion: **codex-review (`-m gpt-6.3-astra --effort high`)** reviews the diff as the cross-family pass, and a **fresh Neon verifier (`ask-gemini -m gemini-4-neon-high --no-fallback --write`, isolated workspace)** typechecks, loads the page via agent-browser, exports a CSV, asserts the row count matches the screen and screenshots the button to `verify/`. Evidence: screenshots plus the row-count assertion; video only if a changed interaction needs it.
4. You: Read the screenshot (button grammar right?), read the diff, run the final gates, summarize.
5. You: write/update `.conductor/reports/issue-<n>.html` — decision diagram (client-side vs query-arg export, and why), the diff summary, the button screenshot, and, if the evidence gate selected it, the export-flow video (MP4; retain any WebM source) from the verify lane — then hand it over — `open` on a desktop, the hub URL on the bench: "here's the HTML review: https://bench.tailb5d047.ts.net/reports/mikono/issue-<n>.html"

<!-- browser-evidence:start -->
## Browser video evidence

## Choose evidence before recording

Ivan’s 13 September 2026 instruction: video is for meaningful application evidence, not a mandatory artifact for every Conductor run. Record video only when an application has been changed and the recording demonstrates testing of that change. Name the application change, test steps, expected result and independent assertion evidence in the work order. A report being opened in a browser is not an application change.

Do not record report opening, scrolling, resizing, publication checks, static document/design reviews, research, proposals, skill edits, or CLI-only work. For a static HTML report refresh, use desktop/phone screenshots and DOM/layout assertions; a browser being involved does not make video necessary. Use command output, tests or source evidence for nonvisual work. Static application changes may use screenshots when motion or interaction adds no evidence.

Each verification order states the evidence choice and reason. Only orders requiring video need a recording path. Keep required application-flow recordings and their assertions; do not reduce regression coverage. The recording procedure below applies only after this gate selects video. This scope supersedes blanket recording language in older Conductor examples and browser/verification instructions for Conductor work.

This contract supersedes older WebM conversion mandates elsewhere in this skill; WebM examples remain valid optional formats.

For a flow selected for video by the evidence gate, use agent-browser and specify a named session, initial state, steps, expected observable result, recording path and assertion evidence. Record representative application flows, not every unit test or edit iteration.

Read `agent-browser --version`, `agent-browser record --help`, and `agent-browser skills get agent-browser` for the installed command contract. Verified with 0.37.1: recording preserves the current page, DOM and login state, writes MP4 directly (H.264), and requires system ffmpeg. Older versions differ; do not assume they preserve context or support MP4. Use `agent-browser doctor` after upgrades. Upgrade through the installed package manager; avoid changing the default Node runtime for unrelated tools.

1. Use an owned `--session <lane>` on every command. Establish safe demo data/auth and the intended viewport before recording. Keep auth files outside report roots.
2. Start `agent-browser --session <lane> record start <assets>/<flow>.mp4` before the actions that matter. Omit the optional URL to preserve the current page. To capture navigation itself, start on an initialized page then issue `open <url>` separately. Wait for a visible rendered frame before very short flows; an empty capture is not evidence.
3. Drive real actions with fresh snapshot refs. Assert the result independently: visible state, persisted data, row count, download contents or a test assertion. Video alone is not a pass.
4. Stop with `agent-browser --session <lane> record stop`, including failure paths, and close only the owned session. Check exit status, nonempty output, ffprobe duration/codec, and actual playback. Preserve failed-flow evidence.
5. Embed `<video controls playsinline preload="metadata" src="assets/<run>/<flow>.mp4"></video>` in the run report with steps, environment/build, expected/actual result and assertions. Verify the served report and media. On Bench use `~/bin/report-link.py <report>` and deliver its verified private Tailscale URL. On Mac use the established report push and verify the Bench URL. Keep originals when creating derivatives; run Bench media conversion through `~/bin/bench-media-run -- ffmpeg ...` with bounded threads.

For bugs, capture before/after with matching steps, data and viewport when reproducible; say when the before state is unavailable. Never recreate a harmful production failure just for footage. Separate edited demonstrations from unedited verification evidence. For how-tos/journeys/features, include actor, prerequisites, step labels and successful end state; record only material approved for the intended audience.

Keep existing Playwright regression tests, assertions, traces, console/network evidence and flow-contract scorecards: they provide repeatability and diagnosis beyond video. Reuse an existing Playwright video capture if it covers the same flow; do not duplicate drivers solely for recording. Use native/device capture for native apps. When recording fails, report the actual failure and use captioned screenshots plus assertions as a declared fallback. Screenshots support visual review; the mechanics lane does not self-certify design quality.
<!-- browser-evidence:end -->
