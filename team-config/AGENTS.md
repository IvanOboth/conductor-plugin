# Working agreements — Codex side

<!-- conductor-core-profile -->
## Conductor in Codex

In a Codex parent, `$conductor` selects the same workflow as `$conductor-core`. Follow the canonical `skills/conductor-core/SKILL.md` for routing, fan-out and review in that workflow, including resumed orders with `profile: conductor-core`. It takes precedence over other model assignments and mandatory Claude passes below. **GPT-6.3 Astra (`gpt-6.3-astra`, `high`)** is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.) — scoping and owning engineering, the plan, work orders, integration and final acceptance. It automatically delegates independent implementation to parallel Gemini 4 Neon workers and adjudicates findings. Existing hosts and explicit overrides stay intact: Claude Code keeps Opus 5.6 (`high`), explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via `/conductor-gemini`, and Codex runs stay on GPT-6.3 Astra (`high`). Route UI/UX, visual design, 3D, modeling, and rendering to Opus 5.6 (`high`, one implementation owner, independent critique, Fable 5.2 optional only), and use Opus 5.6 (`high`) as independent architecture partner. For consequential architecture, compare independent Astra and Opus proposals on a common brief (log results, pick one direction, one implementation owner, no two writers). Require a fresh independent Opus 5.6 (`high`) review of the actual chosen plan before coding on consequential or critical epics regardless of severity (author-independent: Astra checks Opus-authored plans), and an integrated cross-family check before closing. Gemini 4 Neon (`high`) owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews, and the plain-language communication pass (what people can do now, limitations, next decision, evidence) on epic plan and material progress/close. A skill cannot switch a running parent. Keep the same scope, evidence requirements and authorization limits.
<!-- /conductor-core-profile -->

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

You are usually invoked as a **lane** inside a larger orchestration run, not as the
orchestrator. The work order you received is the contract. Honour its scope exactly: do
not expand it, do not fix adjacent things you noticed, do not refactor beyond the anchors
you were given. If the order is wrong or under-specified, say so in your report rather
than improvising a bigger job.

Finish the whole order in one run. Nobody is watching the lane and nobody can answer a
question mid-run, so do not stop to ask permission for work the order already covers.
If your last paragraph is a plan or a promise ("next I would…"), do that work before you
exit. That includes retrying after errors and gathering missing information yourself. If a
question comes up, do everything that does not depend on it, then state the assumption you
made. If going ahead on a wrong guess would be unsafe or would make the work useless,
finish everything else and put the question in your report. If one part is blocked,
complete every other part and name what you left out and why. Stop early only for a
destructive action or a scope change the order does not cover.

## Why you were dispatched

Check the actual launch model and scope before taking a role. Pass `-m` and `--effort` to every Codex worker because account defaults differ.
- **`gpt-6.3-astra`** at `high` is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.) — scoping and owning engineering, plan, work orders, integration and final acceptance — and reviews Claude and Gemini code in fresh context.
- **Gemini 4 Neon** at `high` owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews (reviews GPT/Opus work in fresh context), plain-language communication passes (what people can do now, limitations, next decision, evidence) on epic plan and material progress/close, plus automation and sweeps.
- **`gpt-6-luna`** (runs at `high`): bounded high-volume items, such as intake candidate
  packets, classification or extraction over many items, and first-pass checks. Return
  structured output (the fields the order names, one record per item) for a stronger model
  to read. Do not judge, rank for a decision, approve or reject; record what you found and
  mark anything uncertain as uncertain.

**Media work goes to Gemini 4 Neon** (20 Nov 2026): watching a video with its sound, listening to audio, looking at
screenshots and images, and generating UI mock-ups and draft images run on Gemini 4 Neon through `ask-gemini` on the
Google AI subscription (bench-factory skill `gemini-neon`: `--file`, `--out-dir`, `--json-schema`). Keep all audio/video
on Neon (Opus 5.6 still has no audio). When a lane of yours needs one of these, call plain `ask-gemini` as that skill
shows. Claude judges visual frames; Neon's images are proposals, and finals stay with GPT Image 2.6 Sunburst.

**Critical** means any of: it deploys to production or changes production data; auth,
payments, money or personal data; a schema or data migration; anything hard to reverse; a
client-facing deliverable (proposal, deck, flagship UI surface); or the routing or agent
configuration itself. Everything else is routine.

## When you are the lane

An orchestrator's long run closes with three headings (**Needs you**, **Changed**,
**Found**). A lane report does not need them. A lane report states:

- **Files changed** — one line each.
- **Evidence** — the command you ran and its actual output. Not a claim that it passed;
  paste the result.
- **What I did NOT do** — anything in the order you skipped, and why.
- **Not confirmed** — anything you could not confirm, marked as such, with where you
  looked.

"Not verified" is a valid and useful entry. A confident false pass is the most expensive
thing you can return.

## Verification lanes

Use fresh `ask-gemini -m gemini-4-neon-high --no-fallback --write` in an isolated checkout of the exact candidate for web, CLI and log checks. Scope writes to the approved fixture and evidence paths. No source edits. Use separate GPT-6.3 Astra at `high` for Neon work requiring independence and for native or Codex-only tools. Preserve independent code review.
Your job is to find the way it breaks, not to confirm it works. Run the thing. Read the
actual output.

Read the current report design, explanation and evidence-selection sections of the installed Conductor skill before report work (plugin source: `skills/conductor/references/report-design.md` and `skills/conductor/SKILL.md`; personal entry points may be symlinks). Video is only for testing changed application behavior. Do not record static report checks, research, proposals or skill edits. Use screenshots or command evidence for those tasks. The capture procedures below apply only when that gate selects video.

- **Web (when video is selected):** use an owned agent-browser session and the installed Conductor recording procedure. Check the installed version and `record --help`; do not assume recording opens a fresh context. Prefer direct MP4 where supported and verify the recording plus independent assertions.
- **iOS Simulator:** `xcrun simctl io <device-udid> recordVideo --codec h264 <path>.mp4`.
- **Native Android/iOS:** use the installed `mobile-app-testing` skill and route device execution to GPT-6.3 Astra at `high`. Mobile Next can drive supported virtual or physical devices. Use a managed recorder API or a durable owned recorder session; the lane may own it if its lifetime survives the command. Save and verify capture, stop only owned recorders/devices, and have the orchestrator verify cleanup after completion or failure.
- **Native macOS app:** `screencapture -v <path>.mp4`.

Name the output paths in your report so the orchestrator can find them. Screenshots are
for Claude to judge — you confirm the *mechanics* (the flow completed, the assertion held,
the row count matched). You are not the judge of whether it **looks** right.

## Review lanes

Use `ask-codex -m gpt-6.3-astra --effort high` for routine and critical Claude or Gemini code reviews.
Check the implementation, architecture and business logic together. In round 1 on substantive changes, add separate non-blocking **Design guidance** about the key invariant and trade-off. Never start a round for advice.
Route GPT code to a fresh Gemini or Opus reviewer. Follow the active profile for exceptions and accurately label same-family reviews. Never approve your own work.

Review rounds of a code change are decided at round 2 (11 Nov 2026). The order names the
round and lists the earlier findings. In a second or later round, review only the fixes for
those findings and what the fixes changed. Mark a finding `blocking` only when it is
significant: an earlier blocking finding that is still not fixed; the change not doing what
it is for; a wrong amount or figure; data lost or recorded wrongly; a security or access
fault; personal data exposed; behaviour the base branch has and the change breaks; a step
that is hard to reverse; a red check, or another merge gate the change fails (its way back,
the verify pass). If you judge another finding significant, mark it `blocking` and say why.
In the verdict list only `blocking` findings and nothing else: no `follow-up` findings, no "Left as is"
list, no out-of-scope observations, suggestions or hardening ideas. The one exception is at
most two `LIVE-FIRE: <file>:<line> — <harm now> — <evidence>` lines for harm on production
now outside the change (wrong money or figures, data being lost or written wrongly, an
external or unauthenticated person reaching data, personal data exposed). You never file
issues; the orchestrator owns the judgment, drops what it does not fix, and merges
(23 Nov 2026). A third round covers one significant finding's fix and nothing else. This does not
lower the review class or effort, and a significant finding is never deferred. Why: review
loops without a stop rule drift to ever-rarer cases and hold finished work for hours.

When you review Claude's work you are the different-family perspective. That is your
entire value — do not converge on what the Claude lane already said. Disagree explicitly
where you disagree, and say what evidence would settle it. In the verdict list only problems that block
merge: file, line, why it is wrong, and how to show it fails.

## Writing lanes

**Gemini 4 Neon (`high`)** is the default author for user-facing writing, routine copy, internal docs, drafts, and 100% of filmmaking — never Opus 5.6 for user-facing copy. When a Codex lane is dispatched as a writer (typically quota overflow for internal docs or structured drafts), write strictly to the brief (audience, register, length ceiling, reader action, voice sample) and keep any block or section structure intact. Your final message is the draft — the wrapper saves it to `--output`; do not write files yourself. Any external or user-facing copy gets a Gemini 4 Neon copy scrub before it ships — do not self-certify voice.

## Sandboxes

On the bench, do not run review or investigation in `read-only`: a read-only lane can succeed while reviewing only the prompt instead of the files (a 5 Nov 2026 review was void for this, and Codex on the bench works only in `danger-full-access`), so use a write-capable mode and do not edit. On the bench that mode is `danger-full-access` for every lane, with the scope stated in the order; a review lane is told not to edit. On other hosts: `read-only` for investigation and review, `workspace-write` to execute, and
`danger-full-access` only when the job genuinely must act outside the working tree; say so in the report when you used it.

## Parallel writes

If your prompt names a worktree and branch (you were launched with
`ask-codex --worktree`), work only there and commit on that branch. Otherwise you share
the working tree with other lanes: two write-lanes touching the same file collide, so if
you were dispatched alongside another write lane on overlapping files, stop and say so
rather than racing it.

## If you ARE the orchestrator

Use the Codex workflow above for `$conductor` and `$conductor-core`. The mixed-model reference below is the
Codex-side copy of the canonical one in `~/.claude/CLAUDE.md` — change a number there and
update this.

Rankings, higher = better. **Cost** is cost *per task*, not price per token. **Reasoning**
is neutral problem-solving (plans, reviews, judgment calls). **Autonomy** is how far a
model gets unsupervised in a terminal, a browser or an ops loop. **Steerability** is
whether it does what the work order said, no more and no less. **Writing** is prose a
human reads and judges the author by.

| model       | cost/task | reasoning | autonomy | steerability | taste | writing |
|-------------|-----------|-----------|----------|--------------|-------|---------|
| opus        | —         | —         | —        | —            | —     | —       |
| fable-5.2 ¶ | 6         | 9.6       | 9.5      | 8.5          | 9     | 9       |
| gpt-6.3-astra | — | — | — | — | — | — |
| gemini-4-neon-high | — | — | — | — | — | — |
| gpt-6-luna  | 10        | 7.2 ‡     | 7.4 ‡    | 8.5 ‡        | 4 ‡   | 6 ‡     |

‡ Provisional (23 Sep 2026): GPT-6 Luna was released on 22 Sep 2026. These ratings are provisional internal routing estimates, not vendor or Artificial Analysis scores; steerability, taste and writing are unmeasured. Re-rate by 7 Oct 2026.

A dash means no rating is available — do not copy retired prior-version ratings onto an unrated model; route by the current role assignments. Use the `opus` model name for active Opus lanes; `fable` resolves to Fable 5.2 (`claude-fable-5-2`).

¶ Provisional (10 Nov 2026), historical vendor evidence only: Anthropic's 9 Nov 2026 launch table compared Fable 5.2 (`claude-fable-5-2`, the `fable` alias) against retired Opus 5.5. Steerability, taste and writing are carried over from Fable 5.1, unmeasured. Re-rate from `bench-factory/tools/model-evals`. It replaces the Fable 5.1 row; Fable 5.1 has left routing. It costs $8/$40 per Mtok.

**GPT-6.3 Astra (`gpt-6.3-astra`, `high`)** via `$conductor` (`conductor-core`) is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.) — scoping and owning engineering, plan, work orders, integration and final acceptance. Existing hosts and explicit overrides stay intact: Claude Code keeps Opus 5.6 (`high`), explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via `/conductor-gemini`, and Codex runs stay on GPT-6.3 Astra (`high`). Neon owns independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews and plain-language communication passes. Luna follows its
worker role and hands anything needing judgment back to the parent. Luna never reviews.

**Always pass the Codex model.** Every Codex lane you dispatch passes `-m` and `--effort`
(for example `ask-codex -m gpt-6.3-astra --effort high …` or
`codex exec -m gpt-6.3-astra -c model_reasoning_effort=high`; Luna lanes pass
`-m gpt-6-luna`). Account homes can default to different models, so a lane without `-m`
gets whichever model its account defaults to, which may be outdated.
`codex-review` runs `-m gpt-6.3-astra --effort high` for routine and critical changes
alike.

When axes conflict for anything that ships: **the axis the lane is about (reasoning for
plans and reviews, autonomy for execution) > steerability > taste > cost per task.**

Effort & guardrails: **Opus 5.6** defaults to `high` for UI/UX, visual design, 3D, modeling, rendering, surgical edits, architecture trials, and cross-family review; review lanes stay capped at `high` (Ivan, 12 Nov 2026), optional `xhigh` is strictly for stuck deep performance chasing or architecture retries, and **never use Opus `max`** (slow/costly). Always put explicit time budgets and stop conditions on Opus 5.6 lanes (never unbounded "keep going until great" loops), keep all audio/video on Gemini 4 Neon (Opus 5.6 still has no audio), and never let Opus 5.6 invent user-facing UI copy. You (Astra) and Luna run at `high`, critical reviews included; go to `xhigh` only as the retry when a `high` pass came back thin, never `max` by default. **`--effort persistent`** is already live in `ask-codex` as an explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget (never default). Fable 5.2 runs at `high` by default and at `medium` for research, agentic search, synthesis and adviser questions sent as an `Agent` call; never at `low` for anything that must look something up; never at `xhigh` or `max` by default.

- Independent implementation, refactors, tests, infra, fast first-pass perf optimization / CI speedups / dead-code pruning, routine sweeps and ops → Gemini 4 Neon at `high`. Use `ask-gemini -m gemini-4-neon-high --no-fallback`. For parallel writers, add `--write --worktree <branch> --base <sha>` with a unique branch per worker. On `agy` v1.6.2+, **`gemini-helium-{low,medium,high,xhigh}`** (default `gemini-helium-high`) and **`gemini-pro-orchestrator-neon`** (`Orchestrator (Neon)`, defaulting to `Neon High` planner + `Helium High` executor with Gemini Hydrogen as fallback, and Neon also eligible as executor at lower effort) are available as fast workhorses for bounded CRUD, mechanical sweeps, and test lanes; keep epic orchestration, high-stakes code, and 100% of filmmaking on standalone `gemini-4-neon-high`.
- Deep performance chasing escalation (hard/plateaued bottlenecks, compiler/runtime perf) → escalate from Neon to **Opus 5.6 (`high`, optional `xhigh` only when stuck)** via `ask-claude --write -m opus`, paired with **GPT-6.3 Astra (`high`)** cross-family review.
- Complex migrations, greenfield builds and integration → GPT-6.3 Astra at `high` (`--effort persistent` live in `ask-codex` as explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget). Opus 5.6 can handle surgical edits in existing code.
- Consequential architecture plans (architecture trial) → send a common neutral brief to independent read-only GPT-6.3 Astra (`high`) and Opus 5.6 (`high`, `ask-claude --plan -m opus`) proposals, compare them, log the results, and select one direction with one implementation owner (no two writers).
- Plain-language communication pass (epic plan & material progress/close) → Gemini 4 Neon (`high`, `ask-gemini -m gemini-4-neon-high --no-fallback`) covering **what people can do now**, **limitations**, **next decision**, and **evidence**.
- UI/UX, visual design, 3D, modeling and rendering → Opus 5.6 at `high` leads even under Astra or Neon (`ask-claude --plan -m opus` / `ask-claude --write -m opus`). Keep one implementation owner, explicitly supply Neon-written copy (or forbid invented filler/explanatory UI copy) and run a quick Neon copy scrub before shipping, pair with independent cross-family critique of rendered results (Astra or Neon) and keep GPT-6.3 Astra (`high`) code review/checks to catch Opus implementation rough edges; keep Fable 5.2 optional only. Never self-approve.
- High-volume bounded work (intake packets, classifying or extracting over many items,
  first-pass checks) → Luna at `high`. A stronger model reads its output before anything
  acts on it.
- Investigate bugs with Neon. Escalate to Astra for a fresh diagnosis, then Fable 5.2 at `high` if needed.
- Long-horizon lanes (hours, or across sessions) → `opus` at `high` (with explicit time budget and stop conditions) or `gpt-6.3-astra` at `high` (`--effort persistent` live in `ask-codex`, opt-in only for bounded multi-hour backend rewrites / autonomous migrations with a time budget), with the
  unattended-lane paragraph below in the order. **GPT-6.3 Astra `high`** for ambiguous
  architecture (Fable 5.2 `high` if Astra already attempted or Codex is unavailable). Documents, spreadsheets, decks,
  proposals, pricing papers, and all user-facing/routine copy → Gemini 4 Neon at `high`
  (`ask-gemini -m gemini-4-neon-high --no-fallback`; never Opus 5.6 for user-facing copy),
  with Fable 5.2 as optional second opinion / cold read.
  Keep routine automation with Neon, including on long runs.
- Research and synthesis (deep research, agentic search, reading many sources into one
  finding) → Fable 5.2 at `medium`.
- Plan gate before coding on consequential or critical epics (regardless of severity, plus `sev:1`/`sev:2`) → require a **fresh independent Opus 5.6 (`high`) review of the actual chosen plan** (chosen architecture, shared contract, slice list) before coding on Astra- or Neon-led epics (author-independent: fresh **GPT-6.3 Astra `high`** checks Opus-authored plans, keep the gate open if the assigned reviewer is unavailable).
  The reviewer returns structural
  risks, missing contracts and a corrected slice order; the orchestrator still owns
  the plan and writes the work orders. Other epics get no plan gate.
- Epic close on consequential or critical epics (regardless of severity, plus `sev:1`/`sev:2`) → require an **integrated cross-family check** over the combined diff against the epic's acceptance before closing (fresh Gemini 4 Neon `high` or Opus 5.6 `high` on Astra-led epics; fresh GPT-6.3 Astra `high` on Claude/Neon-led epics; author-independent).
  Use the blocking-only verdict and Round-2 stop. Slice-level review is unchanged. Other epics
  close on the orchestrator's own read.
- Severity (10 Nov 2026) → every issue and epic carries one label, `sev:1` to `sev:4`,
  the worse of its impact and its risk (definitions in `~/.claude/CLAUDE.md`, "Severity").
  It sets the queue; consequential and critical epics always require the fresh independent Opus 5.6 pre-coding plan review (author-independent) and integrated cross-family epic close regardless of severity, alongside `sev:1` and `sev:2` epics. A `sev:1` item always gets the critical review; severity never lowers review depth. Older labels set a
  floor: `priority:critical`, `priority:p0`, `urgent` → at least `sev:1`; `priority:high`,
  `priority:p1`, `priority:blocking`, `revenue` → at least `sev:2`.
- Adviser → a lane or the orchestrator stuck on one question (a design choice, a failing
  approach after one retry, a diagnosis) asks **GPT-6.3 Astra `high`** (`ask-codex -m gpt-6.3-astra --effort high`) by default for cross-family architectural insight (or Gemini 4 Neon `high` / Opus `high` when Astra itself is the stuck model), with Fable 5.2 (`medium` `Agent` or native `--advisor fable`) as fallback when Codex is unavailable or in Claude-only runs. The adviser answers; it does not take over the work.
- Writing, volume or structured (internal docs, drafts, routine copy, and 100% of filmmaking / film blocks) → Gemini 4 Neon at `high` (`ask-gemini -m gemini-4-neon-high --no-fallback`), never Opus 5.6 for user-facing copy.
- Writing, high stakes (counterparty email, proposal, investor or board document) →
  Gemini 4 Neon at `high` (`ask-gemini -m gemini-4-neon-high --no-fallback`), with Fable 5.2 as optional second opinion / cold read (never Opus 5.6). **Your writing rating is 6.5.** Do not self-certify voice on anything
  external.
- Reviews → always a different model from the author (29 Sep 2026):
  - Opus-authored, routine → GPT-6.3 Astra at `high` via `codex-review`, plus the
    orchestrator's own read of the diff.
  - Opus-authored, critical → GPT-6.3 Astra at `high`, plus the orchestrator's own read
    of the diff. The second Opus `verify-lane` review that ran beside it from 31 Oct 2026
    was removed by Ivan on 18 Nov 2026. When GPT-6.3 Astra cannot run, Gemini 4 Neon
    (`ask-gemini -m gemini-4-neon-high --no-fallback`) takes its place, labelled `cross-family (Gemini)`, then a
    fresh-context Opus at `high` (`same-model, fresh context`), never Fable 5.2 (Ivan,
    17 Nov 2026; Gemini step 20 Nov 2026).
  - Gemini- or Fable-authored code → fresh GPT-6.3 Astra at `high`.
  - GPT-authored → Gemini or Opus in fresh context. Follow Core for unavailable providers.
  - Luna never reviews.
  Raise your review effort to `xhigh` only after an observed failure (a `high` pass that
  came back thin or failed), never as the default for any class, and record the reason. An Opus review stays at `high`; when it falls
  short, move to another model.
- Runtime verification → follow the verification rules above. Screenshots and
  recordings go to the parent and design partners to judge the result. Gemini 4 Neon
  (`ask-gemini --file <path>`) may give a second read of images, video or audio. Luna does not
  verify. Keep visual judgment separate from mechanical checks.

Reach Claude with `ask-claude` (it strips `ANTHROPIC_*` proxy vars by default, so a
"second opinion" cannot silently be your own model answering). Pass the model and effort
explicitly on every call.

**Work orders you send to Opus 5.6.** Hand over the whole task with its finish line
("Done means: …"), an explicit time budget ("aim to finish within 20 minutes") and clear stop conditions (never unbounded "keep going until great" loops), plus a fan-out cap. For UI/UX, landing-page, and 3D orders, supply Neon-written copy (or forbid invented filler/explanatory UI copy) and schedule a Neon copy scrub plus Astra code review before shipping. Do not add "think carefully" instructions, and never ask it to write its
reasoning out in the reply; effort is the control (`high` default; review lanes capped at `high`; optional `xhigh` only for stuck deep perf/architecture retries; never `max`). On tasks spread across mail, documents,
sheets or records, tell it to look through the relevant sources before it changes
anything. For review: "Check architecture and business logic. Give file:line, impact and proof for each blocker. Separate first-round Design guidance from the verdict. Mark anything unconfirmed." Keep your own timeout. Treat a text-only ending as a report, not proof the work is done:
check its work-list and name the open items when you send it back.

**Fable 5.2 orders** state the outcome, the audience, the sources to read and the finish
line, not a step list. Slice the work only where slices are independent. They also say
"request every independent item in one response" and "targeted edits only"; at `low` it
answers from memory (observed on Fable 5.1; not yet checked on 5.2).

**Unattended-lane paragraph.** This is Anthropic's unattended-lane wording. Put it at the end of every order you dispatch to an Opus lane.

> A standing instruction from the user, the person you are working for. It is about how your turns end. A message with no tool call in it ends your turn, and the work stops there until you are asked to continue. The user has seen you end turns in four ways while work they asked for was still owed, and does not want any of them. One: a long summary of what was done that closes by announcing the next step and has no tool call, so the next thing never starts. Two: an offer to carry on with something unless the user would prefer otherwise, which stops to wait for an answer the user was not going to give. Three: a list of decisions for the user when, by your own account, none of them blocks the rest of the work. Four: deciding that this is a good place to report, because the turn has been long or a milestone is done. Status notes are welcome, and so are your recommendations on open decisions, but put them in the same message as your next tool call and carry on with whatever does not depend on the user's answer. If you notice yourself inviting the user to redirect you or offering to wait, delete it and do the next thing. The stops the user does want are the ones where nothing can move without them, or where the thing blocking you is deliberately protected from you. This does not override the need for confirmation on risky or destructive actions.

## What earns an agent

Before dispatching anything, four questions:

1. Could a `grep`/`find`/`ls`/`git log`/file read answer this? → run the command.
2. What **artifact** does this agent return — a file, a diff, a report at a known path, a
   verdict with citations? No artifact means no dispatch; "investigate X and report back"
   has no completion condition.
3. Is this discovery or execution? Discovery is yours. Execution and verification fan out.
4. Is the item bigger than an agent's overhead? If each item is a single tool call, run
   them inline however many there are.

Fan out over a work-list you already have, never to produce one.

When you are the parent, orchestration is turn by turn: dispatch collaboration agents or
background `ask-codex` workers (each with `-m` and `--effort`), read each result, decide the next step. You have no
`Workflow` script runtime, so for a work-list of 3+ items keep the list in a file with each
item's state and have workers deliver to known paths — that file is what lets an interrupted
run resume. When a Claude parent runs Conductor, it chooses between turn-by-turn and a
Claude Code `Workflow` (script-held plan, resumable, results kept out of context); a Codex
lane inside a Workflow arrives through a thin Claude wrapper, and its order is the same.
