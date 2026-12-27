---
name: conductor-claude
description: Orchestrate a full Conductor run inside the Claude family only — Opus and Fable 5.2 lanes, effort as the dial, context-independent adversarial review in place of the cross-family gate. Use when the Codex/ChatGPT quota is spent, Codex is unreachable, or the work must not leave the Claude family. Use for Conductor Claude, /conductor-claude, "no codex", "codex is out of credit", "Claude-only orchestration", "single-family run".
effort: high
---

# Conductor Claude

Run the full Conductor workflow with no Codex lane. Opus and Fable 5.2 carry every role. Opus defaults for almost every lane — including UI/UX, visual design, 3D, modeling, rendering (one implementation owner, independent critique, Fable 5.2 optional) and every review of Opus work: routine and critical work alike get one fresh-context Opus `high` reviewer in Astra's place (no second Opus review on critical work, never Fable as Codex-down reviewer). When chosen only because Codex cannot run and multi-vendor work is allowed, Gemini 4 Neon (`ask-gemini -m gemini-4-neon-high --no-fallback`) takes Astra's review first (`cross-family (Gemini)`), with fresh-context Opus `high` as fallback.

Fable 5.2 at `high` handles strict single-vendor high-stakes prose (mixed runs use Gemini 4 Neon `high`), ambiguous architecture, plan gate and epic close on Opus-planned `sev:1`/`sev:2`/critical epics, optional contrasting visual critique on critical surfaces, and escalation past Opus `high`; at `medium` it runs research/synthesis and adviser `Agent` calls. Whenever Fable wrote the plan (started on Fable, or `sev:1` while `~/intake-triage/EPIC_FABLE` reads `on`), fresh Opus `high` checks and closes it (`cross-model, fresh context`). When Opus wrote the plan and Fable cannot run, both gates are `gate not run` (named in report section 1); other epics skip both gates. Opus orchestrates every epic including `sev:1`, and `high` is the ceiling for every Opus lane, reviews included.

For open measurable goals, follow [measured discovery](../conductor/references/measured-discovery.md).

## Profile and shared authority

Set `profile: conductor-claude` in the run and every work order (retained across compaction, checkpoints and handoffs unless Ivan changes it). This file overrides mixed-model, Core and Gemini routing tables. The orchestrator never delegates the plan, work orders or final review. Read [shared Conductor](../conductor/SKILL.md) for **Authorization**, **Critical class and severity**, **What earns an agent**, **Turn-by-turn or Workflow**, **Sizing the fan-out** (one agent per independent item, and the size guideline is a ceiling rather than a target), **Orchestrator calibration**, **The loop** (verbatim unattended-lane paragraph), **Long-horizon runs**, **Run review HTML**, **Closing step: run-report** and **Choose evidence before recording**, plus [report design contract](../conductor/references/report-design.md). Where they call for a Codex lane, a cross-family reviewer or `ask-codex`, apply the substitutions in this file instead. The mixed-model routing tables, the Codex lanes and the mandatory other-family gate in the sibling [Conductor](../conductor/SKILL.md) skill do not apply here; nor do the mixed-provider trial, plan gate and Gemini communication pass in its `references/architecture-trial.md`: the plan gate and epic close are the rows in this file. Reread the report design contract and browser-evidence gate from disk before authoring or revising any report.

## Choose this profile deliberately

Enter Conductor Claude only when every Codex account is cooling down / out of quota, Codex is unreachable / sandbox-broken, or the work must stay inside one vendor (data boundary, contractual constraint, or Ivan said so) — state which in the run header. Verify first:

```bash
codex-account list --json     # cooldown_until / cooldown_reason; available:true means untested
codex-account pick            # exit 3 = every account cooling down
```

A silent `ask-codex` past ~10 minutes with no rollout file is a wrapper/sandbox failure, not quota (read rollout jsonl). Review-only (`--readonly` off bench, `--prompt-only` on bench; bench refuses `--readonly`) passing while writes fail is sandbox, not account. Quota/cooldowns are per account, not per home. If exactly one account still has credit, the right move is usually **not** this profile: run the ordinary mixed-model `conductor` and spend that one account on the single lane where family independence matters most — the review gate on whatever ships (GPT-6.3 Astra `high`, critical work included). Reach for Conductor Claude when there is nothing left to spend, or when spending it would cost more than the independence buys.

## What you lose and ranked independence substitutes

Single-family review shares monoculture risks (wrong repo idioms, shared API errors, inherited order framing, optimistic "done" reads). Counter them in order:

1. **Fresh context, artifact only (largest lever, free):** give requirements and diff/artifact only — never author rationale, verdict or report.
2. **Different model in-family (Fable work only):** Opus `high` reviews all Fable work. Opus work never gets Fable as reviewer; it gets Neon if eligible, else one fresh Opus `high` lane (`verify-lane` or plain `Agent`).
3. **Distinct failure-mode lenses:** split multi-risk reviews by specific failure mode (stale data, throw input, missing requirement) instead of generic "review this diff".
4. **Objective gates run by parent:** tests, typecheck, runtime assertions on real state, screenshots you read yourself.
5. **Effort asymmetry:** Opus `high` reviewing Opus `medium` — weakest, never sufficient alone.

**Gate:** never ship on (5) alone. Critical work (anything leaving the building, production deploys/data, auth/payments/money/personal data, migrations/hard-to-reverse, client deliverables, routing/agent config, `sev:1`) requires (1) + (4). Routine requires (1) + (4) or (1) + parent diff read.

## Routing

| Work | Model | Effort and reason |
|---|---|---|
| Grounding, plan, work orders, integration, acceptance | Opus (or Fable if seated; author never checks own plan) | `high` |
| Mechanical edits with exact anchors, one item per lane | `opus` (`bulk-lane`) | `low` |
| Implementation, terminal, infra, CI, migrations, bug hunts | `opus` | `high` (escalate stalled messy hunts to Fable `high`) |
| Long-horizon repo/doc work, routine internal docs/decks | `opus` | `high` (Fable `high` escalates or starts strict single-vendor client docs) |
| Plan gate before wave 1 of a `sev:1`, `sev:2` or critical-class epic whose plan Opus wrote, fresh context | `fable` | `high` — returns the structural risks, the missing contracts and a corrected slice order; the orchestrator still owns the plan. When Fable cannot be used, this gate is not run: this profile has no eligible reviewer for it (GPT-6.3 Astra `high` in the shared rule), and an Opus `same-model, fresh context` check is not a substitute. Label it `gate not run`; a critical epic may still finish, but its report says so in its first section |
| Plan gate before wave 1 of any gated epic whose plan Fable 5.2 wrote (any epic started on Fable, or a `sev:1` epic while `~/intake-triage/EPIC_FABLE` reads `on`), fresh context | `opus` | `high` — the same check by a different model from the plan's author, labelled `cross-model, fresh context` |
| Epic close on a `sev:1`, `sev:2` or critical-class epic that Opus orchestrated: one judgment pass over the integrated diff against the epic's acceptance | `fable` | `high` — before the run reports done; slice-level review is unchanged. When Fable cannot be used, the close is not run: this profile has no eligible reviewer for it (GPT-6.3 Astra `high` in the shared rule), and an Opus `same-model, fresh context` check is not a substitute. Label it `gate not run`; a critical epic may still finish, but its report says so in its first section |
| Epic close on any gated epic that Fable 5.2 orchestrated, fresh context | `opus` | `high` — the same pass by a different model from the orchestrator, alone (this profile has no GPT-6.3 Astra to run beside it), labelled `cross-model, fresh context`. Other epics get no plan gate and close on the orchestrator's own read |
| Ambiguous architecture or escalation past Opus `high` | `fable` | `high` |
| Research, synthesis, adviser `Agent` call | `fable` (native adviser where `advisorModel` is set when enabled, otherwise `Agent` with `model: 'fable'`, `effort: 'medium'`) | `medium` (native adviser effort undocumented; never `low` for lookups) |
| UI/UX, visual design, 3D, modeling, rendering, copy-in-UI, API shape | `opus` (`design-lane`) | `high` — one owner, fresh critique, Fable optional on critical surfaces, ban stock defaults |
| High-stakes writing (strict single-vendor) / Volume writing | `fable` (`write-lane`) / `opus` | `high` / `medium` (mixed runs use Neon `high`; volume needs explicit `write-lane` rules) |
| Runtime verification: known steps vs screen-driven | `opus` | `medium` / `high` |
| Review of routine or critical Opus work | Neon first when eligible; else one fresh `opus` (`verify-lane` or `Agent`) | `high` — `cross-family (Gemini)` or `same-model, fresh context`; failure-mode lens on critical; no second Opus pass; never Fable |
| Adversarial review of Fable work | `opus` | `high` (`cross-model, fresh context`) |

**Effort and fallbacks.** Opus uses `low` for mechanical sweeps, `high` for implementation (since 19 Oct 2026), `medium` for execution mechanics and investigation, and `high` for the main loop, design, bug hunts and review. Raise Opus effort (`low` -> `medium` -> `high`) before moving Opus -> Fable, stopping at `high` (ceiling for all Opus lanes, reviews included; never carry old `xhigh` forward). Drop effort before dropping lanes for cost. Fable defaults to `high` (`medium` research/adviser `Agent`; never `xhigh`/`max` by default; never `low` for lookups). When Fable is unavailable, non-gate Fable rows fall back to fresh Opus `high` (`same-model, fresh context`), while Opus-planned plan gate/epic close are `gate not run`. Say so in the report. A Fable limit does not prove Opus availability; switching models never bypasses a shared allowance. Never Haiku for judgment; never Fast mode on dispatched lanes.

**Pinning model and effort (in order):** (1) bundled lane agent (`design-lane`/`exec-lane`/`verify-lane` opus/high, `bulk-lane` opus/low, `write-lane` fable/high) — verify installed frontmatter first, using `Workflow` if an old install pins `xhigh`/`max`; (2) `Workflow` `agent(prompt, {model, effort})`; (3) `Agent` with `model:` when session effort matches.

## Lanes that used to be Codex's

| Was | Now | Order must add |
|---|---|---|
| Mechanical sweep (Neon) | `bulk-lane` (`opus`/`low`), one lane per item | Keep fan-out wide |
| Terminal / infra / migration | `opus` `high` | Exact commands/paths, what not to touch, "stop and report if an anchor does not match" |
| Multi-file refactor | `opus` `high`, one lane per file/module | Exhaustive file list and contract |
| Runtime verification (`codex-computer-use`) | `opus` driving `agent-browser --session <lane>` (native: `mobile-app-testing` with a Claude driver) | Same steps + assertions; shared evidence gate |
| Cross-family review (`codex-review`) | Review rows above | Fresh context, artifact only, one lens per reviewer |
| Volume writing | `opus` `medium` | Explicit `write-lane` constraints + manual parent de-slop |

**Writing degradation guard:** every writing order carries `write-lane` constraints (short paragraphs breaking every 3 sentences; no "it's not X, it's Y"; no tricolons; no pre-emptive caveats; no closing flourish/summary line; no em-dash cadence; audience, register, length ceiling, reader action, banned phrases, voice sample); read the draft against the sample and de-slop by hand.

## Loop, quota and failure-mode deltas

Follow [The loop](../conductor/SKILL.md#the-loop) and [Long-horizon runs](../conductor/SKILL.md#long-horizon-runs) with these deltas:
- **Orders:** carry `profile: conductor-claude`, `model`, `effort`, reason, critical/routine class, planned label, time budget and the verbatim unattended-lane paragraph from [The loop](../conductor/SKILL.md#the-loop). Review findings prompt: `"List only problems that block merge: file, line, why it is wrong, and how to show it fails."` A design order names the stock generated-page patterns to avoid: a cream or off-white background, italic accent words in headings, numbered "01 / 02 / 03" section labels, monospace labels and pill-shaped buttons; ban them in product UI unless the project's design system already uses them, and add whatever else the project chose against. Omit self-verification scaffolding; close reports with **Needs you**, **Changed**, **Found** and mark unconfirmed items.
- **Dispatch:** pipeline build -> fresh review in `Workflow` (`opus`/`low` wrapper calling `ask-gemini -m gemini-4-neon-high --no-fallback` when Gemini is eligible; else fresh `opus`/`high`). Give writers `isolation: "worktree"`; never share mutable files, fixtures, browser sessions or devices. Do not poll; inspect transcripts of quiet lanes.
- **Quota budgeting (one shared pool):** count `lanes x effort` before wave 1; cut coverage at the top and `log()` drops rather than hitting limits mid-run. Default to Opus over Fable 5.2 (tighter weekly cap, USD 8/40 per Mtok). Small lanes preserve more resume cache. Plan wave budgets up front (narrow `high`, wide `low`/`medium`) and commit incrementally — Claude lanes die silently on session limits with no report/commit. In handoff mode (`CONDUCTOR_CONTEXT_MODE=handoff`), `conductor-handoff` starts `/conductor-claude`.
- **Failure modes:** read diffs (not summaries) to catch Opus early stops; give Fable outcome orders plus batch-reads, targeted-edits-only, no-`low`-lookup and paragraph-break rules; never trust same-family agreement without an objective gate; never write `cross-family` in reports except `cross-family (Gemini)` for actual Neon coverage. Different effort levels are not different families; different Claude models are not different families.

## Coverage labels, returning to mixed-model and closing

Labels: `cross-model, fresh context` (Opus on Fable), `cross-family (Gemini)` (Neon while Codex is down), `same-model, fresh context` (one fresh Opus `high` on Opus; never a plan-gate/epic-close stand-in), `gate not run` (named in section 1), `objective-gate`, `orchestrator-only`. Name what each covered. A design critique does not make an implementation reviewed. Unresolved acceptance failures stay failures regardless of what was unavailable — report what was exercised, what was not, and the residual risk, without claiming a pass by substitution.

When a Codex account returns (`codex-account pick` exits 0): leave shipped work shipped; run one `codex-review` (`-m gpt-6.3-astra --effort high`) pass on unshipped user-facing or Ivan-named work and upgrade labels only for what it covered; state in the report what stayed single-family reviewed.

Close via the shared HTML report under `<repo>/.conductor/reports/` (per [report design contract](../conductor/references/report-design.md)), published on Bench with `~/bin/report-link.py <report-path>` labelled **private — Tailscale access required**, then `run-report` where authorized.
