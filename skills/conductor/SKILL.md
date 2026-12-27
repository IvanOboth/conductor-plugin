---
name: conductor
description: Coordinate mixed-model work across Claude Code and Codex. Keep the current main agent responsible for grounding, work orders, integration and final acceptance; delegate bounded execution and independent review when worthwhile. Produce readable explanatory HTML reports with evidence chosen for the task. Use for /conductor, $conductor, "conduct this", "orchestrate at high", "mixed-model build", "use opus + codex", "use Claude and Codex", "have codex verify", "have codex write the blocks", "writing lane", "mixed-model ultracode", or a multi-stream build requiring independent implementation and review.
---

# Conductor — mixed-model orchestration

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

## Profile scope

**GPT-6.3 Astra (`gpt-6.3-astra`, `high`)** via [Conductor Core](../conductor-core/SKILL.md) (`$conductor`) is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.). Existing hosts and explicit overrides stay intact: On `$conductor`, use [Conductor Core](../conductor-core/SKILL.md) in Codex (read it now and read only requested shared sections here without restarting profile selection); in Claude Code keep this mixed profile (Opus 5.6 `high`), or [Conductor Claude](../conductor-claude/SKILL.md) for Claude-only work or Codex outages; explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via [Conductor Gemini](../conductor-gemini/SKILL.md). The active profile owns routing, fan-out and review policy throughout the run; peer profiles share installation, report design, explanation, delivery and evidence-selection contracts.

**The orchestrator never delegates three things: the plan, the work orders, the final review.** Verification serves the work, not restraint for its own sake.

**One source and installation.** `skills/conductor/SKILL.md` is the canonical source (`skills/conductor/references/` holds cold references; `scripts/link-personal-skills.py` links entries). Edit the resolved source. Reread [references/report-design.md](references/report-design.md) and **Browser video evidence** from disk before authoring or publishing any report. Use `${CLAUDE_PLUGIN_ROOT}` for bundled scripts (linked checkout: resolve symlink to plugin root, never target repo). Bench-specific report commands apply only on Ivan's configured Bench; elsewhere use the configured report surface and verify the served file.

**Harness tools and safety.** Skills cannot switch the running parent's model or grant permissions. Use host tools (Claude Code: `Agent`/`Workflow`, `ask-codex`, `ask-gemini`, installed bundled agents; Codex: collaboration agents — a Codex child is the same family, not a cross-family reviewer — `ask-claude --plan`, `ask-claude --write -m opus` only for an authorized writable lane with exclusive file ownership in a trusted isolated checkout keeping required wrappers, or `--accept-edits` + optional `--allow-command`). Preserve dirty changes and serialize overlapping writes.

## Authorization

Commits, pushes, PRs, issue comments, messages and deployments need the user's authorized scope; a checklist grants none. Never deploy to production without explicit authorization. Existing authorization to send, publish, merge or deploy remains required; Core does not broaden it. Existing authorization to commit, push, merge, send or deploy is unchanged; this profile does not broaden it.

## Model routing and lanes

GPT-6.3 Astra reviews Claude and Gemini code at `high`. Gemini has no personal-data or vault restrictions. See [routing history](references/routing-history.md).

Before launching, record model, effort, task-specific reason, acceptance criteria, severity and critical class in `routing.json`, and pass model and effort explicitly — never rely on parent defaults (use agent frontmatter or a CLI when the Agent tool cannot set effort). Workers get bounded orders and no recursive fan-out unless budgeted; existing lanes keep launch settings.

| Lane | Model (effort) | Send it |
|---|---|---|
| Judgment (orchestrator) | GPT-6.3 Astra (`high`) via `$conductor`/`conductor-core` (default); Claude Code keeps Opus 5.6 (`high`); explicit Antigravity keeps standalone Neon (`high`) via `/conductor-gemini` | Scope, plan, work orders, adjudication, integration, acceptance |
| Architecture trial | GPT-6.3 Astra (`high`) + Opus 5.6 (`high`) | Independent read-only proposals on a common neutral brief; compare, log, one implementation owner (no two writers) |
| Plan gate, fresh context | Fresh independent Opus 5.6 (`high`) on actual chosen plan for Astra/Neon plans; GPT-6.3 Astra (`high`) for Opus plans (author-independent) | Before coding on consequential or critical epics regardless of severity (`sev:1`/`sev:2`) |
| Epic close | Integrated cross-family check: Neon/Opus (`high`) for Astra epics; GPT-6.3 Astra (`high`) for Claude/Neon epics (author-independent) | Before closing consequential/critical/`sev:1`/`sev:2` epics (blocking-only + Round-2 stop + close checks) |
| Plain-language communication pass | Gemini 4 Neon (`high`) | Epic plan and progress/close: what people can do now, limitations, next decision, evidence |
| Design (UI/UX, visual design, 3D, modeling, rendering) | Opus 5.6 (`high`, `design-lane` or `ask-claude -m opus`); Fable 5.2 optional | One implementation owner; Neon-written copy + Neon copy scrub; independent cross-family visual critique + Astra (`high`) code review |
| Execution | Gemini 4 Neon (`high`, `ask-gemini -m gemini-4-neon-high --no-fallback --write`) for bounded parallel builds; Opus 5.6 (`high`, `exec-lane`) for surgical edits / stuck deep perf | Builds, refactors, tests, CI, fast first-pass perf/dead-code pruning on Neon; escalate hard/plateaued perf chasing and compiler/runtime bottlenecks to Opus 5.6 (`high`, optional `xhigh` only when stuck) + Astra review. Astra leads complex greenfield builds/migrations (`--effort persistent` live in `ask-codex`, budgeted opt-in) |
| Mechanical sweep | Gemini 4 Neon (`high`) or Gemini Helium (`high`), Opus (`low`, `bulk-lane`) as fallback | Renames and contract sweeps with exact anchors |
| Bounded high-volume | GPT-6 Luna (`high`) | Intake packets, classify, extract; stronger model reads output first |
| Investigation and exploration | Gemini 4 Neon (`high`) | Independent investigation: logs, mapping, repros; escalate hard diagnoses to Astra |
| Ops, runbooks and automation | Gemini 4 Neon (`high`) | Scoped actions with verified state |
| Long reasoning | GPT-6.3 Astra (`high`); Fable 5.2 (`high`) if Astra tried or Codex down | Ambiguous architecture; second attempt after Neon/Opus missed |
| Research and synthesis | Fable 5.2 (`medium`) | Deep research, agentic search, multi-source synthesis |
| Adviser | GPT-6.3 Astra (`high`); Fable 5.2 (`medium` `Agent` or `--advisor fable`) if Codex down/Claude-only | One question with evidence; answers, never takes over |
| Writing (high stakes) | Gemini 4 Neon (`high`); Fable 5.2 (`write-lane`) optional cold read | External/board/client docs (never Opus 5.6 for user-facing copy) |
| Writing (volume) | Gemini 4 Neon (`high`); never Opus 5.6 for user-facing copy | Internal docs, drafts, mail, UI copy (100% filmmaking on Neon) |
| Diff review (cross-family) | GPT-6.3 Astra (`high`), critical included, via `codex-review`; `xhigh` only after thin `high` | Claude- or Gemini-authored code, including unattended merges |
| Review when Astra cannot run | Claude -> Neon (`cross-family (Gemini)`), then fresh Opus `high` (`same-model, fresh context`); Gemini -> fresh Opus `high` (`cross-family (Opus)`), never Gemini; never Fable 5.2 | Astra's review while Codex is out of quota or down |
| Judgment review | Gemini 4 Neon (`high`) or Opus (`high`, `verify-lane`), fresh context | Eligible cross-family review of GPT work |
| Runtime verification (runtime replay) | Fresh Neon (`high`) for web, CLI, logs; separate Astra (`high`) for Neon-built work requiring independence and native/Codex tools; Opus (`high`) `agent-browser` when screen-driven | [Runtime verification](#runtime-verification) |
| Media second read | Gemini 4 Neon (`ask-gemini --file <path>`) | Screenshots, recordings, images, video, audio (Opus 5.6 has no audio) |

**Effort and guardrails.** `low`: Opus sweep fallback. `medium`: Fable 5.2 research/synthesis/adviser `Agent`. `high`: default for everything else, all reviews and all Astra/Luna/Gemini lanes. Opus 5.6 defaults to `high` (review lanes stay capped at `high`; optional `xhigh` only for stuck deep perf/architecture retries; never `max`; explicit time budgets and clear stop conditions — never unbounded "keep going until great" loops; keep audio/video on Neon, Opus 5.6 has no audio). Astra retries at `xhigh` only after thin `high`; `--effort persistent` is already live in `ask-codex` as an explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget (never default). Fable 5.2 never runs `xhigh`/`max` by default, nor `low` for lookups. Read `~/.codex/config.toml` instead of assuming Codex defaults.

**Who reviews whom.** See **Critical class and severity** below. Each lane's work is checked by the *other* model family. Pick a different family from the author; label exceptions. Opus-authored work gets Astra at `high` and your own read of the diff. No second Opus review, including on critical work. Empty/failed reviews never clear gates. Luna never reviews, dispatches, edits labels, advances intake or merges; escalate ambiguity to the parent. Include [senior code review](#senior-code-review) in round-1 orders; split mixed diffs by author; higher GPT effort needs an observed failure and recorded reason.

**Dispatch rules.** Defaults are not limits: ask adviser, raise effort to ceiling, then switch model without asking (lane's axis > steerability > taste > cost/task). Pass `--no-fallback` on `ask-gemini` (forbids USD 3/15 paid API; `agy` v1.6.2+ adds `gemini-helium-{low,medium,high,xhigh}` and `gemini-pro-orchestrator-neon` for fast CRUD/sweeps/tests) and `-m gpt-6.3-astra --effort high` on `ask-codex`. Design orders ban stock defaults unless in the design system (cream grounds, italic heading accents, `01/02/03`, monospace labels, pill buttons), supply Neon-written copy (forbidding invented filler/explanatory copy) + Neon copy scrub + Astra review ([UI/UX, visual design, 3D, modeling and rendering](../conductor-core/SKILL.md#uiux-visual-design-3d-modeling-and-rendering)). Writing orders state audience, register, length cap, reader action, banned phrases and voice sample. Codex "verified" means functioned, not looks right — judge pixels yourself. Never dispatch `general-purpose`; use bundled agents (`design-lane`/`exec-lane`/`verify-lane` opus/high, `bulk-lane` opus/low, `write-lane` fable/high) or explicit model+effort. Keep long waits/CI out of 5m-cached lanes (`subagentPromptCacheTtl: "5m"`, `experimental.cacheTtl: 5m`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL=5m`). Never Haiku/Sonnet for judgment; never Fast mode on lanes.

Cold references (read when needed): [architecture-trial.md](references/architecture-trial.md) (trial, plan gate, epic close, plain-language pass); [codex-cli.md](references/codex-cli.md) (CLI flags, examples, worktrees, `--resume`, proxied `$ANTHROPIC_BASE_URL`); [orca-lanes.md](references/orca-lanes.md) (Orca vs one-session lifecycle); [box-lanes.md](references/box-lanes.md) (bench CI box/boat slices via `conductor-box-lane run`). Before using it, and before any in-process fallback for a slice that went out, read [references/box-lanes.md](references/box-lanes.md) (conditions, exit codes, the one-writer-per-branch rule).

## Critical class and severity

**Critical** means any of: it deploys to production or changes production data; auth, payments, money or personal data; a schema or data migration; anything hard to reverse; a client-facing deliverable (proposal, deck, flagship UI surface); or the routing or agent configuration itself. Everything else is routine. Decide it per order when you write the order, and write it into the order.

**Severity** (10 Nov 2026): every issue and epic carries one label, `sev:1` to `sev:4`, the worse of its impact and its risk, with older labels as a floor (`priority:critical`, `priority:p0`, `urgent` mean at least `sev:1`; `priority:high`, `priority:p1`, `priority:blocking`, `revenue` at least `sev:2`). It sets the queue; consequential and critical epics always require the pre-coding plan gate and integrated epic close regardless of severity (alongside `sev:1`/`sev:2`). Definitions live in `~/.claude/CLAUDE.md`. A `sev:1` item always gets the critical review; severity never lowers review depth.

## Turn-by-turn or Workflow

Fan out only for separable lanes, pipelined work-lists or independent verification; run single-file or coupled edits inline. Never send `design-lane` or `verify-lane` to scout. Use **turn-by-turn** (`Agent` or background `Bash`) for 1–2 lanes, 3 heterogeneous lanes, adjustable Codex lanes or when the next order depends on reading the prior result; use **`Workflow`** (`agent()`/`parallel()`/`pipeline()`, cached resume) for 3+ enumerated items, review -> verify pipelines, competing drafts + judges or resumable fix-until-green loops. For a UI rethink, overhaul or repeated usability failure, start with `journey-review` and `ui-directions` before coding per [the redesign workflow](../journey-review/references/rethink.md). Reuse an approved concept. A narrow repair or critique stays scoped.

## What earns an agent

Scout inline (`Grep`, `Glob`, `Read`, `Bash` — if a command answers it, run it yourself). Every agent needs a named artifact (file, diff, report path or verdict with citations). Single-tool items run inline however many there are; async provider jobs (builds, renders, CI) already parallelize on the provider. For open measurable goals, follow [measured discovery](references/measured-discovery.md) (parent picks questions and fixes; workers measure only).

## Sizing the fan-out

Check live slots at dispatch (three is not a ceiling). For 15 independent assignments and 12 free slots, start 12 and refill as each finishes; with 15 free, run all 15. Count parent separately when included, queue overflow, respect provider/machine limits, serialize/isolate shared writes and never spawn redundant workers. Codex ceiling: `[agents].max_concurrent_threads_per_session`. Batch small files (5–10 per cheap Neon/`bulk-lane`/Luna lane) or 1 agent per heavy module; keep judgment/Fable lanes narrow.

Sizing by shape: enumerated heavy items -> parallel subagents; finding items -> 0 agents (grep inline); adversarial verify -> 1–3 failure-mode lenses; competing approaches -> 3–5 attempts + judges; unknown bug/security hunt -> loop until 2 empty rounds; coupled edit -> 1 agent; single-tool items or async provider jobs -> 0 agents inline.

**Claude Workflow limits:** `workflowSizeGuideline` (`small` <5, `medium` <10, `large` <50, `unrestricted`) is advisory (read the value in force from the Workflow tool's description or the `Running in background` line, not a config file); 16 concurrent (excess queues), 1,000/run, 4,096 items per `parallel()`/`pipeline()` (hard error above), `+500k` hard token cap. Above 25 agents or ~1.5M tokens warns `Large workflow`; `log()` any dropped items.

## Long-horizon runs

Persist `.conductor/work-list.md`, phase epics into waves, checkpoint/commit at boundaries, and resume via `resumeFromRunId` (stop prior run first) or committed branches + work-list ([references/long-runs.md](references/long-runs.md)).

**Context: compact in place (default).** Claude Code compacts in place keeping skills loaded. When `context-watch` (plugin or `scripts/install-context-hook.py`) warns (70%/85%/+5% default; 40%/45% bench), update the work-list (done, running with task IDs/outputs, decisions, next steps, gates), commit landed work and carry on. After compaction (`SessionStart` `compact` or 20-point drop), re-read work-list and order first, check in-flight task IDs and skip completed items. Hand over only with `CONDUCTOR_CONTEXT_MODE=handoff` or host/model move ([references/context-handoff.md](references/context-handoff.md)).

**Epic-close checks:** (1) `Readers left behind: search the whole tree for anything that still decides this by itself` (when moving a rule); (2) when a doc, table or comment claims completeness, check that completeness table against the inventory before closing and attach it where claimed.

## Runtime verification

Use fresh `ask-gemini -m gemini-4-neon-high --no-fallback --write` for web, CLI and logs in an isolated workspace at the exact candidate revision. Grant only assigned commands, fixtures and evidence paths. No source edits or commits. Verify revision, exit, expected vs actual results, files and clean tree; use an owned browser session. For Neon-built work requiring independence, native devices or Codex-only tools, use a separate `ask-codex -m gpt-6.3-astra --effort high` verifier. Match checks to authors; native mechanics on GPT work are same-family and never clear cross-family review. Missing evidence is a gap.

**Native mobile:** read [mobile-app-testing](../mobile-app-testing/SKILL.md) + project profile; one Astra (`high`) verifier per device/fixture; parent keeps visual judgment and acceptance; builds/mobile browsers never prove native behavior.

## Orchestrator calibration

- **Opus:** end dispatched orders with the unattended-lane paragraph (step 2); treat text-only endings as reports and return open work-list items. Set effort explicitly (omit "think carefully"). Require reading multi-source inputs before editing. Include explicit time budgets and clear stop conditions; omit self-verification scaffolding. Put the whole task and `Done means: ...` in one order; never ask for written reasoning (`reasoning_extraction`). Mark unconfirmed items; audits/migrations use one lane per item and finish with one table (item, result, evidence); close with **Needs you**, **Changed**, **Found**. Cap recursive fan-out and state what NOT to touch; lanes flag concerns in a sentence instead of re-scoping.
- **Fable 5.2:** outcome orders (outcome, audience, sources, finish line); slice independent parts only; keep "request every independent item in one response", "targeted edits only", no `low` lookups.

## The loop

**1. Plan.** Scout inline and write precise orders (paths, line anchors, contracts, observable acceptance, what NOT to touch, deliverable path, routing). Before building a fix for a reported fault, search open and recently merged issues and PRs by the error text and the symptom (`gh pr list --search "<error text>" --state all`, `gh issue list --search ...`), and repeat the search at each merge; the same fault often arrives through two channels. For money, stock, access, limits, shared state or concurrency, state structural rules up front (one read budget, one resolver, one writer per key) and size limits against production row counts. For consequential architecture or gated epics, see [references/architecture-trial.md](references/architecture-trial.md).

**2. Dispatch.** Note start time; add `status:running` (`gh issue edit <n> -R <owner>/<repo> --add-label status:running`); optionally register (`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/conductor-report.py" --start --run-id <YYYY-MM-DD-slug> --repo <repo> --issue "<repo>#<n>" --title "<short title>"`).

Every dispatched order ends with an advisory time budget ("aim to finish within 20 minutes"; keep your own timeout) and this verbatim unattended-lane paragraph (never in the main loop):

> A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.

Launch independent lanes together: Claude via `Agent`/`Workflow`; Codex/Gemini CLI via one `run_in_background: true` Bash call per lane (`--context <order>`, `--output <report>`, explicit `-m` and `--effort`, never `--readonly` on verify lanes; inside `Workflow`, wrap in `opus`/`low`; see [references/codex-cli.md](references/codex-cli.md) for templates, detach, `--resume <id>`, and proxied `$ANTHROPIC_BASE_URL` `127.0.0.1`). Isolate parallel writers on distinct branches at one committed base (`isolation: "worktree"`, `ask-gemini --write --worktree <branch> --base <sha>`, `ask-codex --worktree <branch> --base <sha>` — never native `codex exec --worktree`); parent integrates commits and removes clean owned worktrees; serialize overlapping edits. Never poll background jobs (they notify on exit); use `Monitor` only for external CI/deploy/queue; stop and re-dispatch hung lanes.

**3. Cross-verify.** Deployed verify orders start with step 0 confirming target URL serves `<sha>` (skip for local/static/docs/skill). Test Acceptance text only (expected results from feature file/component). Walk new paths on a real record on merged build and after base restyles. Treat FAIL as an observation (check code, Acceptance wins over Change, screenshot). Route Claude UI -> `mobile-app-testing`/`codex-computer-use`/`agent-browser` (own `--session`, `<scratchpad>/verify/`); Claude code -> Astra `high` via `codex-review`; Codex refactor -> Opus `high`; Codex draft -> Neon copy scrub. Read screenshots yourself before accepting visual work.

**4. Review and integrate.** Read reports and diffs (`git diff --stat` and changed files). Reject via revised work order stating what was wrong and what correct looks like. Run task-matched final checks. Skill/report edits do not imply application builds, device rental or release publication; source changes use their project gates. Busy-base landing: [references/long-runs.md](references/long-runs.md#landing-on-a-busy-base).

**5. Publish review HTML.** Update review HTML (below): `open` on desktop; on Bench run `~/bin/report-link.py <report-path>` and return the verified `https://bench.tailb5d047.ts.net/reports/<repo>/<file>` URL (never a disk path or `xdg-open`).

## Senior code review

Give a fresh reviewer acceptance criteria, business rules, base/head and callers (no author verdict). One read-only pass checks: (1) implementation works (trace realistic input to visible result, compare base, edge cases, tests); (2) design preserves business rules (decision owner, source of truth, other writers, retries, partial failure — e.g. positive balance shown as zero while listed unpaid). For money, stock, access or shared state, have the independent runtime verifier (normally Neon at `high`) test a concrete counterexample (reuse existing verify lane; state what stays unverified if unavailable); clean review never replaces runtime evidence.

Blockers need `file:line`, broken rule, reachable failing case and smallest correction; state material gaps; omit preferences/hypotheticals. On substantive changes, add a separate round-1 **Design guidance** paragraph (key invariant, where it holds/breaks, one recommendation; omit on small diffs). Guidance never blocks merge, files issues, expands scope or starts a round (parent supplies it if channel is blockers-only). Verify findings before changing code. Later rounds cover only fixes and their effects under the existing stop rules.

## Review gates (non-negotiable)

- Read diffs/screenshots — reports are claims. Anything user-facing (copy, layout, empty states) gets an independent cross-family visual critique (Opus 5.6 `high` leads UI/UX, visual design, 3D, modeling and rendering; Fable 5.2 optional) plus a Neon copy scrub and the orchestrator's eye — no self-approval. Judge changes to existing visual surfaces on matching before/after screenshots (new/copy-only: after only), captured by `design-lane` or the verify lane. Benchmark products never override the project's design rules. External prose stays on Neon (optional Fable cold read).
- Keep verification in orchestrator gates, not lane self-verification. Stop dispatching a work class to Codex if it fights the codebase (duplicate helpers, style drift); tighten the order or switch lanes. Completion gates match the task: use relevant project checks and runtime evidence for application changes; source/installer checks and static report verification for skill edits. Push, merge and deployment still require task authorization.
- **Review rounds: decide by round 2.** Round 1 lists proven blockers (realistic data only); author fixes them. Round 2 returns to the same reviewers naming round and round-1 findings, covering only fixes and their effects. From round 2 on, only significant findings block merge: unfixed round-1 blocker; fails purpose; wrong amount/figure; data lost/recorded wrongly; external/unauthenticated security or access fault; exposed personal data; base regression; hard-to-reverse step; red check or failed merge gate. Orchestrator owns all judgment: reviewers (including Astra) never file follow-up issues; fix what matters and drop non-significant/out-of-scope items completely (no "Left as is", no filed issues). Only active production live fires outside the change (wrong money, live data loss, unauthenticated access, exposed personal data) get at most two `LIVE-FIRE:` lines. Remaining-findings-dropped counts as clean. Round 3 runs only for a significant finding and its fix. If the same part draws significant findings in rounds 3 and 4, stop patching: remove it or gate it behind a default-off option where none runs (schema changes, migrations, new public functions/endpoints must be removed), and report the removal to the orchestrator/Ivan instead of auto-filing a new build loop. One more round reviews only the removal or the option; when it is clean, the rest merges. The exception is a change with nothing left to merge without that part (the part is the whole change, or the rest only serves it): the rounds continue on that part alone. A change that also carries standalone work is not an exception. When round 2 returns the same kind of finding as round 1, order one structural rule in place of another patch. This sets when a loop ends, not how deep the review is: the review class and every other merge gate stay, and a significant finding is never deferred. Mail, decks and documents keep their own rules.

## Run review HTML

Write or update an HTML review under `<repo>/.conductor/reports/` (`.conductor/` gitignored), keyed `issue-<n>.html` or `<YYYY-MM-DD-slug>.html`, updated in place per [references/report-design.md](references/report-design.md) (reread from disk). Cover request, results/proposal, decisions and rejected options, lane outcomes, evidence, residual risk and next steps. Video requires the gate below; never present stills as if a recording existed. On Bench publish via `~/bin/report-link.py <report-path>`, verify the URL and label it **private — Tailscale access required** (`domains/career-craft/bench/REPORTS.md`).

## Closing step: run-report

When available and authorized, close with `run-report` (issue/PR comment with HTML path, `status:*` labels, telemetry ledger). File business facts (including Codex "For the vault") via `vault-note` citing the vault commit; put repo how-tos in Claude auto-memory. Fallback: `${CLAUDE_PLUGIN_ROOT}/scripts/conductor-report.py`. Never comment or edit labels without authorization; without issue/ledger, summary + HTML is a valid close.

## Worked example

Task: "Add CSV export to admin actions view with no regressions."
1. **Scout:** inspect `admin/actions/+page.svelte` and `getOrgActions`; pick client-side export + cap note.
2. **Dispatch:** `exec-lane` (Opus `high`) adds export reusing button grammar.
3. **Cross-verify:** `codex-review` (`-m gpt-6.3-astra --effort high`) reviews diff; fresh Neon verifier (`ask-gemini -m gemini-4-neon-high --no-fallback --write`) typechecks, exports via `agent-browser`, asserts row count, screenshots button.
4. **Integrate & publish:** inspect screenshot/diff, run gates, update `.conductor/reports/issue-<n>.html` via `~/bin/report-link.py` (Bench) or `open` (desktop).

<!-- browser-evidence:start -->
## Browser video evidence

## Choose evidence before recording

Record video only when an app changed and the take proves that change; name the change, steps, expected result, and independent assertions in the work order. Never record report opening, scrolling, resizing, publication checks, static doc/design reviews, research, proposals, skill edits, or CLI-only work (use screenshots + DOM assertions for HTML reports, command/test/source for nonvisual work, screenshots for static app changes).

Video alone is not a pass: pair with independent assertions, keep/reuse Playwright tests and captures, use native capture for native apps, never recreate harmful production failures, separate edited demos from verification evidence, record only approved material, and never self-certify design quality. See `references/video-evidence.md` for recording, verification, embedding, delivery, and fallback steps.
<!-- browser-evidence:end -->

Full browser recording steps: [references/video-evidence.md](references/video-evidence.md).
