# Conductor

Orchestration for Claude Code, Codex and Antigravity, with mixed-model, Gemini-first, Codex-first and Claude-only profiles.

The parent owns engineering scope, the plan, work orders, integration and final acceptance. **GPT-6.3 Astra (`gpt-6.3-astra`, `high`) via `$conductor` (`conductor-core`) is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.).** Existing hosts and explicit overrides stay intact: Codex runs on GPT-6.3 Astra (`high`) via **`$conductor`**, Claude Code keeps Opus 5.6 (`high`) via `/conductor` for the [mixed-model workflow](skills/conductor/SKILL.md), and explicit Antigravity runs keep standalone Gemini 4 Neon (`high`) via `/conductor-gemini`.

On the bench, run `conductor "task"` from the project directory to start GPT-6.3 Astra. To change the Opus version, use the bench-factory release command in `tools/claude-config/README.md`. It updates the plugin and factory together.

On the bench, explicit choices and resumed hosts take priority. The separate single-issue poller defaults to Opus 5.6 high with fresh Astra high review. For automated epics follow the assigned plan reviewer in the bench order. Astra checks Gemini and Claude plans. Opus checks Astra plans.

## Finding improvements

Give Conductor a measurable outcome when the best fix is unknown. For example, “Find ways to get releases under ten minutes without skipping checks. Spend up to 20 minutes measuring and report only.” [Measured discovery](skills/conductor/references/measured-discovery.md) compares likely user benefit with shipping risk before any authorized implementation. A known fix still follows the ordinary workflow.

## Conductor in Codex (default lead)

Start Codex on **GPT-6.3 Astra (`gpt-6.3-astra`, `high`)**, type `$conductor` and describe the outcome. **GPT-6.3 Astra (`high`)** is the default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.) — scoping and owning engineering, the plan, work orders, integration and final acceptance. Small or tightly coupled edits stay with the parent; the skill keeps your current parent model.

- **Opus 5.6 (`high`)** leads **UI/UX, visual design, 3D, modeling, and rendering** even under Astra (one implementation owner, independent cross-family critique, Fable 5.2 optional only) and serves as Astra's **independent architecture partner**.
- **Consequential architecture & pre-coding plan review:** Compare independent Astra (`high`) and Opus 5.6 (`high`) proposals on a common brief for consequential architecture (log results, pick one direction, one implementation owner, no two writers). Require a **fresh independent Opus 5.6 (`high`) review of the actual chosen plan before coding on consequential or critical epics regardless of severity** (author-independent: Astra checks Opus-authored plans), and an **integrated cross-family check before closing**.
- **Gemini 4 Neon (`high`)** owns **independent investigation**, **bounded parallel builds** (in separate worktrees by default), **runtime replay** (web, CLI and logs), **eligible cross-family reviews** (never self-reviewing Neon code), and the **plain-language communication pass** (**what people can do now**, **limitations**, **next decision**, **evidence**) on the epic plan and on material progress/close — alongside high-stakes/volume writing, Neon copy scrubs, fast first-pass perf/dead-code pruning, media inspection and 100% of filmmaking. A separate Astra verifies Neon changes requiring independence and runs native or Codex-only tools.

- `$conductor build the reporting backend and its integration tests`
- `$conductor use Neon for implementation and Opus for review`
- `$conductor use only Astra and Neon`

The [Codex workflow](skills/conductor-core/SKILL.md) keeps `$conductor-core` as an alias and retains the profile ID for existing runs. It shares the [report and evidence contract](skills/conductor/references/report-design.md). External workers require the corresponding signed-in launchers. Claude is optional when unavailable, except where required gates remain open until satisfied.

## Conductor Gemini (explicit Antigravity override)

Use `/conductor-gemini` in Antigravity (or `$conductor-gemini` / `skills/conductor-gemini/SKILL.md`) when explicitly running an Antigravity / Neon-led session or resuming `profile: conductor-gemini`, with **standalone Gemini 4 Neon (`high`)** as orchestrator and primary builder. (New unassigned runs, automated epics and engineering leadership from every source default to GPT-6.3 Astra `high` via `conductor-core`.)

[Gemini's policy](skills/conductor-gemini/SKILL.md) keeps the shared plan / work-order / final-review contract, dispatch gate, round-2 stop rule, plain-language communication pass (what people can do now, limitations, next decision, evidence) on epic plan and material progress/close, and HTML report deliverable, and frames a clear 3-layer stack verified on `agy` v1.6.2+: Antigravity Orchestrator (`Orchestrator (Neon)` defaults to **Gemini Helium (`High`)** as its executor when available, with **Gemini Hydrogen** as fallback, and also supports **Gemini Neon** as an executor at lower effort, e.g. `Neon High` planner + `Helium High` executor or `Neon High` planner + `Neon Low` executor, with auto-remand for bounded CRUD/mechanical/test lanes; epic orchestration, high-stakes money/RBAC/migrations/prod data, and 100% of filmmaking stay on standalone `Gemini 4 Neon High`), `/conductor-gemini` (multi-lane subagents/workflows + cross-family handoffs on standalone `Neon High`, using **Gemini Helium** as the fast workhorse for bounded CRUD, mechanical sweeps, and parallel test lanes; `ask-gemini` supports `gemini-helium-{low,medium,high,xhigh}` alongside `gemini-4-neon-{low,medium,high,xhigh}` and `gemini-pro-orchestrator-neon`), and [`/council`](skills/council/SKILL.md) (multi-provider `/10` PR review rounds or 3-round blind peer-review deliberation). Native Gemini 4 Neon and Gemini Helium lanes run on Ivan's Google AI Ultra subscription (standalone **Gemini 4 Neon High** as parent) — inline for coupled work, `invoke_subagent` (with `workspace: "share"` or `"branch"` for parallel writers) for 1–2 parallel slices, and `run_workflow` (Python `parallel()` / `pipeline()`) for 3+ items or staged pipelines. Cross-family checks stay strictly subscription-clean: **Opus 5.6 (`high`)** runs exclusively via `ask-claude` (Claude subscriptions) and leads **UI/UX, visual design, 3D, modeling, and rendering** (one implementation owner, independent critique, Fable 5.2 optional only), joins Astra in the **architecture trial** on consequential plans (independent proposals on a common brief, compare and log results, no two writers), supplies the required fresh independent **plan review before coding** on consequential/critical epics regardless of severity, and handles surgical edits and critical review; **GPT-6.3 Astra (`high`)** runs via `ask-codex -m gpt-6.3-astra --effort high` (ChatGPT/Codex subscriptions) for heavy builds/migrations, architecture trials, code review, integrated close checks, and independent checks of Neon work — never Antigravity `/swarm` Opus (keep `/swarm` strictly for interactive multi-agent Gemini boards if Ivan explicitly invokes `/swarm`). It works across all repositories, including client personal-data runs and the vault (`~/dev/ivan-oboth`), and publishes desktop-and-phone HTML reports through `~/bin/report-link.py`.

## Council

Use `/council` (or `$council` / [`skills/council/SKILL.md`](skills/council/SKILL.md)) when one orchestrator + single reviewer is not enough — either for a high-risk PR needing calibrated multi-provider review (**Mode A**: parallel read-only audit across Gemini 4 Neon `high`, Claude Opus `high` / optional Fable 5.2 `high`, and GPT-6.3 Astra `high`, with `/10` scorecard rounds in the PR description and strict anti-scope-creep) or for hard architecture forks and ambiguous root causes (**Mode B**: blind Round 1 investigation -> anonymized Round 2 cross-model peer review as `Proposal A/B/C/D` -> Round 3 consensus verdict & dissent ledger). Strictly subscription-clean (`ask-gemini --no-fallback`, `ask-claude --plan`, `ask-codex`), zero file edits during active review, honest failure with no silent substitution, and never used for filmmaking (Gemini 4 Neon only) or trivial 1-file fixes.

## Conductor Claude

Use `/conductor-claude` in Claude Code when there is no Codex lane to dispatch to: every ChatGPT account is in cooldown, Codex is unreachable on the host, or the work must stay inside one vendor. Check first — `codex-account pick` exiting 3 means every account is cooling down, while a silent `ask-codex` is usually a wrapper or sandbox failure, not a quota failure.

[Claude's policy](skills/conductor-claude/SKILL.md) keeps the shared plan / work-order / final-review contract and routes mechanical work to Opus Low, implementation and terminal and infra work to High (since 19 Oct 2026), UI/UX, visual design, 3D, modeling and rendering to Opus High (Fable optional), and ambiguity and high-stakes writing to Fable 5.2 High, review of Opus-authored work to fresh-context Opus High (never Fable, since 17 Nov 2026), with research, agentic search and synthesis at Medium (adviser calls through `Agent` at Medium; the native adviser's effort is not documented). It replaces the cross-family gate with ranked substitutes — fresh-context artifact-only review first, cross-model Fable/Opus second, one lens per reviewer third, objective gates fourth, effort asymmetry last — and forbids the `cross-family` label, reporting `cross-model, fresh context`, `same-model, fresh context`, `objective-gate`, `orchestrator-only` or `gate not run` instead. It adds a quota budget for the single shared pool and the failure modes a single family creates.

## Verification skills and feature maps

Agents verify, record and reproduce faster when the project tells them how: how to start or target
the app, how to sign in as each persona, where every feature lives and what proves it works. Six
skills build and keep that knowledge in each product repository, adapted from poteto's pstack
(MIT):

| Skill | Does |
|---|---|
| [`verify-skill-create`](skills/verify-skill-create/SKILL.md) | Generates `.claude/skills/verify-<app>/`: a helper CLI (target/launch, doctor, sign-in, shot, record, stop) and a feature map with one file per user-facing feature. Ships `feature_map_check.py`. |
| [`feature-map-update`](skills/feature-map-update/SKILL.md) | In every PR that changes a user path: the checker lists the feature files the diff touched and fails on a new unmapped route; the author updates and re-drives them. |
| [`verify-skill-maintain`](skills/verify-skill-maintain/SKILL.md) | Scheduled pass: one source reader per feature, one live pass over every feature, one PR of proven corrections; regressions are reported, not written into the map. |
| [`verify-skill-eval`](skills/verify-skill-eval/SKILL.md) | Paired headless trials with and without a guidance change, metrics from transcripts, blind judging. |
| [`journey-review`](skills/journey-review/SKILL.md) | Walks a persona's job across the map (a rep's outlet visit: order, adjust, payment, receipt), finds where the flow fights how they work, finds why in the code, designs the better flow, then fixes it or files the proposal. Journeys live in `features/journeys/`. |
| [`how`](skills/how/SKILL.md) | Explains how a subsystem works (explorers, explainer, optional three-model critique) and moves durable findings into the map or `AGENTS.md`. |

`verify-mikono` (IvanOboth/mikono) is the first map built with these skills. animatix-lab's
`verify-animatix`, written by the Animatix team on poteto's pattern, has the helper and a
four-feature map but not yet `map.json`, the checker or a maintenance pass.

## Install

```
/plugin marketplace add IvanOboth/conductor-plugin
/plugin install conductor@agent-ops
```

Then `/conductor:conductor` (or just say "conduct this" / "orchestrate at high").

**Setting up a new machine?** [`AGENT-SETUP.md`](AGENT-SETUP.md) is a runbook written for an agent rather than a human — hand it to your coding agent and it will drive the whole setup: laptop CLIs, a remote Linux VM, Tailscale, Orca, this plugin, and an acceptance run. It has hard gates around the steps that can lock you out of your own box.

> If the marketplace clone fails (it goes over SSH, which needs a key on your GitHub account): `gh repo clone IvanOboth/conductor-plugin`, then `/plugin marketplace add ./conductor-plugin`.

### One source for personal Claude, Codex and Antigravity skills

For a maintained local checkout, use the link-only installer:

```bash
./install.sh --link-skill
```

It installs shared Conductor, Conductor Gemini, Conductor Core, Conductor Claude, Council and mobile-app-testing entry points: Claude and Antigravity (`~/.gemini/config/skills/`) link to the canonical skill directories in this checkout. To install only one, run `python3 scripts/link-personal-skills.py --skill council` (or `--skill conductor-gemini`, `--skill conductor-core`, `--skill conductor-claude`, `--skill mobile-app-testing`). Conductor Claude installs to the Claude root only — a Claude-family-only profile has no meaning from a Codex or Antigravity parent. For Codex it writes a small discoverable `SKILL.md` that instructs the agent to read that same canonical file; the entry contains no separate policy. On the tested Codex 0.154.0 build, `skills/list` omitted symlinked skills, so a symlink alone was not a working installation. The installer honors `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, and `GEMINI_CONFIG_DIR` when configured, otherwise their normal home locations.

Prior skill directories or links are backed up privately, and failures roll back changed entries. The plugin includes the Codex UI metadata. Unknown supporting files remain preserved in the backup rather than silently merged into plugin source. CLI binaries are untouched. The checkout must remain available. Run the installer separately on each host; synchronization transports content, not this installation topology. This mode installs only the shared skill entry points, not the full plugin or its dependencies. The legacy copy installer below is a separate mode; do not use its uninstall operation to remove link-only installations.

The plugin skill is the canonical source for light editorial reports, plain-language explanations, useful diagrams/flowcharts and selective video evidence. It contains small harness-specific tool sections rather than separate Claude and Codex variants. Before revising a report, reread the source: updating a file cannot replace old skill text already injected into a running conversation. Released plugin versions remain snapshots until an updated release is installed.

### Without the plugin system

If you'd rather have the files in your own `~/.claude` tree:

```bash
gh repo clone IvanOboth/conductor-plugin
cd conductor-plugin && ./install.sh          # --dry-run to preview, --uninstall to remove
```

It copies the skills and agents into place, puts `ask-codex` and `ask-claude` on your PATH, and rewrites `${CLAUDE_PLUGIN_ROOT}` (which only resolves inside a real plugin) to absolute paths. You lose automatic updates — re-run it after a `git pull`.

For a whole team, commit this to the project's `.claude/settings.json` instead:

```json
{
  "extraKnownMarketplaces": {
    "agent-ops": { "source": { "source": "github", "repo": "<owner>/conductor-plugin" } }
  },
  "enabledPlugins": { "conductor@agent-ops": true }
}
```

### Long runs: compact in place

A conductor run that fills its context window is compacted by Claude Code and carries on in the same session (issue #17; the default since 18 Nov 2026). The plan lives in the run's work-list file, so the run keeps it through the compaction. The `context-watch` hook does two things:

- **Before the compaction.** When the context passes 70%, again at 85% and every 5 points after, it tells the orchestrator once per level to bring the work-list up to date (done, running with task ids and output paths, decisions and reasons, next steps, gates that still apply) and to carry on. It does not ask for a hand-over and never blocks a stop.
- **After the compaction.** A SessionStart hook (source `compact`) tells the session to re-read the work-list and the run's order before anything else, to check lanes in flight by their task ids, and not to redo finished steps. Without that hook, the first tool call after the context drops by 20 points carries the same message.

Set the levels below the point where Claude Code compacts the session. With `autoCompactWindow: 500000` on a 1M window it compacts at about 47%, so the bench uses 40 and 45.

**Hand-over mode.** `CONDUCTOR_CONTEXT_MODE=handoff` brings back the old behaviour: at each level the orchestrator writes a continuation order and runs `conductor-handoff --order <path>`, which starts a fresh session in a new Orca terminal in the same worktree and stands the old one down. Use it when the run must move to another machine or model. The successor's tab must land in a worktree Orca lists, so Ivan can see it: for an unlisted worktree (made with `git worktree add`) the tab opens in `--terminal-worktree <dir>`, else this session's listed worktree, and the script refuses with exit 6 when none is listed (`--allow-unlisted` overrides). Runs should create worktrees with `orca worktree create`.

A plugin install gets the hook from `hooks/hooks.json`. A linked checkout installs it with (a re-run replaces its own entries):

```bash
python3 scripts/install-context-hook.py        # PostToolUse, Stop and SessionStart (compact) hooks; links conductor-handoff into ~/.local/bin
python3 scripts/install-context-hook.py --uninstall
```

The hook only acts in conductor sessions: one that loaded a conductor skill, or one whose working directory has `.conductor/work-list.md`. Hooks are not told the window size. The hook reads it from a file the statusline writes (pipe your statusline's stdin to `scripts/context-statusline-tap.sh`); without that file it assumes 1M for Opus and Fable 5.x and 200K for other models. Settings: `CONDUCTOR_CONTEXT_MODE` (`compact`, the default, or `handoff`), `CONDUCTOR_CHECKPOINT_PCT` (70; the older name `CONDUCTOR_HANDOFF_PCT` still works), `CONDUCTOR_CHECKPOINT_NOW_PCT` (85; or `CONDUCTOR_HANDOFF_NOW_PCT`), `CONDUCTOR_CONTEXT_WINDOW`, and `CONDUCTOR_CONTEXT_WATCH=off|all`.

## What's in the box

| Component | What it is |
|---|---|
| `skills/conductor` | The orchestration loop: model routing, lane table, dispatch, cross-verify, review HTML |
| `skills/conductor-core` | Default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source (Slack, meeting, issue, etc.): GPT-6.3 Astra (`high`) scopes and owns engineering, plan, work orders, integration and final acceptance, with Opus 5.6 (`high`) for UI/UX/3D design, architecture partner and pre-coding plan review, and Gemini 4 Neon (`high`) for independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews and plain-language communication passes |
| `skills/conductor-gemini` | Explicit Antigravity / Neon override profile: standalone Gemini 4 Neon (`high`) parent and builder, native subagents/workflows, Gemini Helium workhorse, subscription-clean `ask-codex`/`ask-claude` cross-family checks, Opus UI/UX/3D design, architecture trials, pre-coding Opus plan review, and HTML reports |
| `skills/conductor-claude` | Claude-only profile: Opus + Fable 5.2 lanes, substitutes for the cross-family gate, quota budget, honest coverage labels |
| `skills/council` | Subscription-clean 3-family council (Gemini 4 Neon, Claude Opus / optional Fable 5.2, GPT-6.3 Astra): Mode A `/10` PR audit rounds and Mode B blind investigation + anonymized peer-review consensus |
| `skills/codex-review` | Cross-family review of a diff, via the Codex CLI (GPT-6.3 Astra at `high`, critical changes included) |
| `skills/mobile-app-testing` | Native Android/iOS QA: GPT-6.3 Astra device execution, sign-in diagnosis, scoped fixes, evidence and cleanup; project profiles keep it reusable |
| `skills/codex-computer-use` | Codex (GPT-6.3 Astra at `high`) drives the running app and captures screenshots and video you then read |
| `skills/agent-browser` | Local browser automation CLI |
| `skills/run-report` | The closing convention — GitHub run report, labels, cost ledger |
| `agents/design-lane` | Opus at `high` leads UI/UX, visual design, 3D, modeling, and rendering (one implementation owner, independent critique, Fable 5.2 optional only) |
| `agents/bulk-lane` | Opus at `low` for mechanical sweeps when Neon is unavailable or the run is Claude-only |
| `agents/exec-lane` | Opus at `high` for targeted edits, Claude-only implementation or fallback |
| `agents/verify-lane` | Opus at `high` reviews critical GPT work and covers Claude work in fresh context when Astra and Gemini are unavailable |
| `agents/write-lane` | Fable 5.2 @ `high` — optional second-opinion, cold-read, or final-edit lane for high-stakes prose (Gemini 4 Neon is the primary author since 21 Nov 2026) |
| `bin/ask-codex` | Codex wrapper; lands on the Bash tool's PATH automatically. `--effort LEVEL` sets the lane's reasoning effort (`low`…`max`, or `ultra` to let the lane fan out to its own subagents); `--worktree BRANCH` runs a write lane in its own named git worktree; `--resume ID` continues an interrupted session |
| `bin/ask-claude` | The reverse direction — reach real Claude from a Codex session or a proxied main loop. Strips `ANTHROPIC_*` proxy vars by default so a "second opinion" can't silently be your own model answering |
| `bin/conductor-handoff` | Hand-over mode only (`CONDUCTOR_CONTEXT_MODE=handoff`): starts the successor orchestrator in a new Orca terminal from a continuation order, records the hand-over and stands the old session down |
| `scripts/context-watch.py` | PostToolUse, Stop and SessionStart hook: tells a conductor session to update its work-list before it is compacted, and to re-read it after |
| `scripts/conductor-report.py` | Telemetry — parses the session + codex rollouts, emits a cost table |

## Choosing Claude permissions

Use `ask-claude --write -m opus` for implementation in a trusted environment. This selects Claude Code's `bypassPermissions` mode for one invocation. The worker can run shell commands and edit files with the host user's access, including outside the checkout. A Git worktree separates edits but does not sandbox commands. Existing hooks and managed policies still apply. The launcher leaves the saved profile alone.

```bash
ask-claude --write -m opus --context order.md 'Implement the change and run the checks.'
ask-claude --plan -m opus 'Review the diff without making changes.'
```

Choose one of `--write`, `--plan` or `--accept-edits`. Omitting all three keeps the existing default mode. Use `--` before a literal prompt that could be mistaken for an option.

### Limited edits and individual checks

`ask-claude --accept-edits` can edit files but still needs approval to run project scripts. A headless worker cannot answer a prompt. Inspect the scripts in a trusted, isolated checkout and authorize the commands needed for that invocation.

```bash
ask-claude --accept-edits -m opus \
  --allow-command 'pnpm tokens:generate' \
  --allow-command 'node scripts/design-tokens.mjs --check' \
  'Run pnpm tokens:generate and then node scripts/design-tokens.mjs --check as separate commands.'
```

Each flag adds one Claude Code Bash rule for this session. Use simple space-separated arguments and include any required wrapper, for example `--allow-command '~/bin/bench-test-run -- pnpm exec vitest run app.test.ts'`. Wildcards, shell operators and quoted arguments inside the rule are unsupported. Existing hooks and deny rules still apply. The rule matches command text, so a change to the script or working directory can change what runs. Keep untrusted code out of these sessions. Review and plan runs cannot use this flag.

## Prerequisites

Core needs an authenticated Codex runtime for its required lanes; Claude is optional. The following Claude requirements apply to the default mixed-model profile and to optional Claude lanes, not to Core completion:

**Required for the Claude lanes**
- Claude Code with access to Opus-class models. `model: "opus"` and `model: "fable"` (Fable 5.2 as of 2026-11-10) must be available on your plan, or the design/judgment/writing lanes silently fall back to your session model — which defeats the routing.

**Required for the Codex lanes** (execution, `codex-review`, `codex-computer-use`)
- Use a Codex CLI that lists `gpt-6.3-astra` (tested on 0.177.3). Install via `npm install -g @openai/codex`, then `codex login`. Pass `-m` and `--effort` explicitly.
- Without it, cross-family verification degrades to Claude reviewing Claude — precisely the failure mode this plugin exists to avoid. Conductor will still run; the independence guarantee will not.
- Check your own effort setting: `~/.codex/config.toml` → `model` and `model_reasoning_effort`. These are independent of the Claude session's effort.

**Required for browser verification**
- `npm install -g agent-browser` (used by both the Claude and Codex verification lanes).

**Optional**
- `gh` CLI, authenticated — only for `run-report`'s GitHub steps. Without it, run-report closes with the in-session summary and the review HTML, which is a valid close.
- Python 3 — for the telemetry ledger, and for `ask-claude --stream` (which pipes Claude's stream-JSON through a small Python filter). Everything else works without it.

## Mixed-model routing in Claude Code

The routing table lives in `skills/conductor/SKILL.md` and is the plugin's own source of truth — it isn't read from your `CLAUDE.md`. The short version: **effort is the first knob, not the model tier.** Re-run a lane at higher effort before escalating to a more expensive model, and drop effort before dropping to a cheaper family. Cost is per task, not per token, and a tie-breaker only; when the axes conflict for anything that ships, the axis the lane is about (reasoning for plans and reviews, autonomy for execution) > steerability > taste > cost per task.

GPT-6.3 Astra at `high` reviews Claude and Gemini code in fresh context. Each [senior code review](skills/conductor/SKILL.md#senior-code-review) checks business logic and architecture alongside the patch. Guidance is separate from proven blockers. Gemini or Opus reviews GPT work. Use the [runtime verification policy](skills/conductor/SKILL.md#runtime-verification). Follow the selected profile for fallback and critical gates. Size the team to independent work and live capacity, queuing overflow.

Media work goes to Gemini 4 Neon through `ask-gemini` on the Google AI subscription: watching a video with its sound, listening to audio, looking at screenshots and images, and generating UI mock-ups and draft images (bench-factory skill `gemini-neon`). Claude judges what comes back; finals stay with GPT Image 2.6 Sunburst.

Adjust the table to your own pricing and plan — it's directional, not universal.

## Cost note

Conductor spends less than Ultracode by spending deliberately, not by spending little. Dispatched lanes bill to *your* account: Opus lanes against your Claude plan, codex lanes against your OpenAI account. A large fan-out is still a large bill.

## License

MIT
