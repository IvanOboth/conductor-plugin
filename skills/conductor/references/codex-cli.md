# Codex CLI facts and the proxied orchestrator

Cold reference for [Conductor](../SKILL.md). The routing (which model, which effort) lives in the skill's **Model routing and lanes** section; this file is the transport detail.

## Codex CLI facts

- Check the active config before relying on model defaults. Pass `ask-codex -m gpt-6.3-astra --effort high` for review and Codex-only checks. For bounded extraction use `ask-codex -m gpt-6-luna --effort high`. Web, CLI and log verification follows [Conductor](../SKILL.md#runtime-verification).
- **Codex CLI version, windows, and modes.** GPT-6.3 Astra was verified on Codex CLI `0.177.3` (12 Dec 2026). Live `models_cache.json` under ChatGPT Pro login:
  - **`gpt-6.3-astra`:** `272K` default context (`872K` max via `-c model_context_window=…`; API is `1.05M` = `922K` in / `128K` out, standard pricing up to `272K`), `input_modalities: ["text", "image", "audio"]`, `multi_agent_version: "v2"`, and supported efforts `low|medium|high|xhigh|max|ultra|persistent`. API pricing is `\$8/\$40` per Mtok with 50% cheaper cached input (`\$0.40/Mtok`), 25% faster serving, and **3× higher ChatGPT Plus/Pro/Business usage limits** vs GPT-6.2 Astra (Pro tiers have weekly allowances and no 5-hour cap). `--effort persistent` is already live in `ask-codex` as an explicit opt-in for bounded multi-hour backend rewrites / autonomous migrations with a time budget (never default).
  - **`gpt-6-luna`:** `272K` default context (`872K` max), bounded high-volume classify/extract only.
  Raise a lane's window with `codex exec -c model_context_window=…` (in `ask-codex`, `-c` means `--context`), or split the order at about 200K. Every lane's report format must be evidence, not claims.
- Two transports, same engine: `ask-codex` (on PATH (resolve with `command -v ask-codex`)) shells out to `codex exec`. The direct equivalents are `codex exec -m <model> -s <sandbox> "<prompt>"` (execution/verification) and `codex exec review` / `codex review` (diff review — `--uncommitted`, `--base <branch>`, `--commit <sha>` scope it).
- `ask-codex` flags: `--effort LEVEL` (per-lane reasoning effort — pass it every time; the config default is not the lane's), `--context FILE` (attach work order; a missing file is an error), `--readonly` (read-only sandbox; not for verification lanes, which write screenshots. The bench's `ask-codex` refuses it, because a read-only lane there can succeed while reviewing only the prompt: tell the lane not to edit instead, or pass `--prompt-only` for a lane that needs only its prompt and context), `--clean` (strip session logs), `--output FILE` (codex writes its answer to a file — prefer this over parsing stdout), `-m MODEL` (pass it every time: `gpt-6.3-astra` or `gpt-6-luna`). Sandbox modes on `codex exec`: `read-only`, `workspace-write`, `danger-full-access` (on the bench, the only mode Codex works in, with the scope stated in the order; on other hosts only when permitted and the task must act outside the working tree). Inspect the active wrapper/configuration rather than assuming a default (the plugin's `ask-codex` defaults to `workspace-write`; the bench's passes no sandbox, so the account's config decides); native device orders follow the mobile skill’s permissions preflight.
- Wrapper quirk: with `--clean`, the answer can print *after* the `--- End Codex Response ---` marker — read the tail of output, or better, use `--output`/report-files and skip stdout parsing entirely.
- Codex CAN run shell commands (tests, `agent-browser` incl. `record start/stop`, `open`, `screencapture`, simulators) inside its sandbox in write mode — the cheap path for **computer-use verification headlessly** (see the `codex-computer-use` skill). It also carries the Playwright MCP headlessly (through `ask-codex`, only with `--browser`). **On the bench** the same lane runs via `ssh bench codex exec …` with agent-browser + Playwright MCP (Chrome sandboxed under the `agent-chrome` AppArmor profile); `sky`/native GUI and the iOS Simulator stay Mac-only; **For native Android/iOS, use `mobile-app-testing`.** Discover available acceleration and devices; Mobile Next can drive physical phones or ADB-visible virtual devices such as Genymotion. Do not retry software emulation indefinitely on a host without usable acceleration.
- **GUI computer use is reachable headlessly too.** `codex exec` loads the `node_repl` MCP server from the bundled `computer-use` plugin, giving it `@oai/sky` — accessibility tree, clicks, typing, per-app screenshots on any macOS app. `codex exec -m gpt-6.3-astra -c model_reasoning_effort=high -s danger-full-access` is the working invocation (full access because the artifacts dir is usually outside the repo, and the CU service hands back `file://` screenshot paths the lane must copy). The Codex **desktop app** (`@Computer` / `@AppName`) is now only the *interactive* front door to the same engine — reserve it for flows a human should watch. Caution: `sky` drives the user's real desktop, so prefer `agent-browser`/Playwright for ordinary web QA and name the off-limits windows in the work order.
- Long runs: launch with `run_in_background: true` and a generous timeout; you get notified on completion. Multiple codex lanes run fine in parallel.
- Parallel *write* lanes need isolation. `ask-codex --worktree <branch>` (optionally `--base <ref>`, default `HEAD`) creates or reuses a named git worktree under `${ASK_CODEX_WORKTREE_ROOT:-~/runs/codex-worktrees}/<repo>/` (folder: the branch with `/` as `-`, plus the first 8 hex characters of its sha1, e.g. `lane-x-3027c651` for `lane/x`), runs the lane there with `-C`, tells the lane to commit on that branch, and prints the path, the commits and the cleanup command. Take the path from that output rather than deriving it. It never removes the worktree itself: remove it after you integrate the branch. Do not use Codex's native `codex exec --worktree`: it creates a detached-HEAD worktree under `$CODEX_HOME/worktrees/`, and account rotation scatters those across account homes with no branch name (probed 2 Oct 2026, CLI 0.160). An `Agent`/`Workflow` wrapper with `isolation: 'worktree'` remains the other option.
- **A lane that dies continues; it does not restart.** Every `ask-codex` run prints its session id and a complete `ask-codex --resume <id> …` command (worktree, sandbox, model, effort, output, clean), as soon as the session starts. Run it to continue a lane that died, so the work done so far is kept. On a host with several Codex accounts (the bench's `ask-codex` with `codex-account`), this happens by itself: when an account runs dry mid-lane, the conversation moves to the next account with credit and continues with `codex exec resume`.

## Gemini lanes (`ask-gemini`)

- `ask-gemini` runs Gemini models headless through the Antigravity CLI (`agy` v1.6.2+, verified against `https://antigravity.google/docs/models.md` on 22 Dec 2026) on Ivan's Google AI Ultra subscription. Pass the model every time:
  - **`gemini-4-neon-{low,medium,high,xhigh}`** — default `ask-gemini -m gemini-4-neon-high --no-fallback --context <order> --output <report> "<prompt>"` for independent investigation, bounded parallel builds, runtime replay, eligible cross-family reviews, plain-language communication passes, high-stakes code/writing, media reads, 100% of filmmaking, and explicit Antigravity `/conductor-gemini` leads.
  - **`gemini-helium-{low,medium,high,xhigh}`** — default `ask-gemini -m gemini-helium-high --no-fallback --write ...` for fast workhorse bounded CRUD, mechanical sweeps, and parallel test lanes.
  - **`gemini-pro-orchestrator-neon`** — Antigravity `Orchestrator (Neon)`, which defaults to **`Neon High` planner + `Helium High` executor** when available (with **Gemini Hydrogen** as fallback, and **Gemini Neon** also eligible as an executor at lower effort, e.g. `Neon High` planner + `Neon Low` executor) on `agy` v1.6.2+.
  `--no-fallback` forbids the silent switch to the paid API path (USD 3/15 per Mtok, no tools, no repository): when agy cannot serve the run, the lane fails and the reviewer chain moves on. stderr always names the path that ran (`path=subscription` or `path=api`).
- Repository runs are read-only by default (git read commands only); `--write` allows every command and edit, so state the scope in the order. A review lane never needs `--write`.
- Media runs (`--file <path>`, repeatable) copy images, video, audio or documents into a scratch workspace under `~/runs/ask-gemini/`; agy views them there.
- It works across all repositories — product repos, client personal-data runs, and the vault (personal records included; Ivan, 21 Nov 2026). It refuses to start in a folder above the vault (`~/dev`, `~` or `/`).
- Exit status: 0 only with an answer; 3 agy error or timeout (`--print-timeout`, default 20m), 2 refused to start, 4 `--output` given and no answer. Judge the report file, not stdout. Launch with `run_in_background: true` like a Codex lane.

## CLI dispatch examples

```bash
# Codex implementation / migration lane (isolated worktree)
ask-codex -m gpt-6.3-astra --effort high --worktree lane/<slug> --base <sha> \
  --context <order.md> --output <scratchpad>/astra-build.md \
  "Execute this work order on the worktree branch. Commit changes and return files changed, verification evidence, and anything unconfirmed."

# Codex diff review of Claude/Gemini work (include senior code review in order; read-only via prompt, never --readonly on bench)
ask-codex -m gpt-6.3-astra --effort high --context <order.md> --output <scratchpad>/astra-review.md \
  "Review code, architecture and business logic against the order. Do not edit files. Give a verdict and proven blockers with file:line and a failing case. Separate non-blocking Design guidance in round 1. State material gaps."

# Gemini 4 Neon cross-family diff review of Astra/Opus work (read-only by default)
ask-gemini -m gemini-4-neon-high --no-fallback --context <order.md> --output <scratchpad>/neon-review.md \
  "Review the diff against the acceptance criteria. Read-only. Check architecture and business logic. Give file:line and a realistic failing case for each blocker. Separate first-round Design guidance from the verdict."

# Gemini 4 Neon parallel write lane (isolated worktree)
ask-gemini -m gemini-4-neon-high --no-fallback --write --worktree <branch> --base <sha> \
  --context <order.md> --output <scratchpad>/neon-lane.md --json <scratchpad>/neon-lane.json \
  "Implement the owned slice and commit only assigned files."

# Claude Opus review, architecture proposal or design critique (pin effortLevel=high against altered shells)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus --context <order.md> \
  "Review the diff against the acceptance criteria. Check architecture and business logic. Give file:line and a realistic failing case for each blocker. Separate first-round Design guidance from the verdict." > <scratchpad>/opus-review.md

# Claude Opus UI/UX, visual or 3D build (trusted isolated checkout, exclusive file ownership)
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --write -m opus --context <order.md> \
  "Execute this design/3D work order on your owned files. Return files changed, rendered evidence paths, and anything unconfirmed." > <scratchpad>/opus-design.md

# Optional Fable 5.2 cold read
CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m fable --context <brief-and-draft.md> \
  "Cold-read this draft against the brief. List only concrete defects in clarity, tone, accuracy, or reader action." > <scratchpad>/fable-cold-read.md
```

**Detaching a CLI lane that must outlive the session:** launch normal lanes with `run_in_background: true` (no `nohup`, no `&`) so exit wakes the session. Only when a lane must outlive the session or background-shell limit, detach it, locate its real PID with `ps -eo pid,args | grep <output path>` (never `$!` after `setsid`), and arm a background `until [ -s <output> ]` waiter.

## Running under a proxied orchestrator (optional)

Skip this section unless you route Claude Code's main loop through a local proxy to a non-Claude model (e.g. CLIProxyAPI serving GPT-6.3 Astra). **Detect it:** run `echo "$ANTHROPIC_BASE_URL"` — a `127.0.0.1` URL means proxied mode. This inverts the usual arrangement: the proxied model holds the judgment lanes and does most execution itself; Claude becomes the dispatched taste / second-family lane.

- **The `Agent`/`Workflow` `model:` param cannot reach Claude models** through such a proxy — it has only the proxy's auth, so `model: "opus"` silently remaps and `model: "fable"` errors. Never dispatch a taste lane via `Agent`/`Workflow` in this mode; it would be the same model reviewing itself.
- **Taste/design/judgment lanes go via an env-stripped shell-out to real Claude**, which uses your own Claude login directly (never add Claude auth to the proxy):
  ```bash
  env -u ANTHROPIC_BASE_URL -u ANTHROPIC_AUTH_TOKEN -u ANTHROPIC_MODEL \
      -u ANTHROPIC_DEFAULT_OPUS_MODEL -u ANTHROPIC_DEFAULT_SONNET_MODEL \
      -u ANTHROPIC_DEFAULT_HAIKU_MODEL -u ANTHROPIC_SMALL_FAST_MODEL \
      -u CLAUDE_CODE_SUBAGENT_MODEL \
    claude --model opus --dangerously-skip-permissions \
      -p "$(cat work-order.md)

Write your report to <scratchpad>/claude-N-report.md when done." \
      --output-format text < /dev/null
  ```
  `--model opus` for taste/design lanes; `--model claude-fable-5-2` when the lane needs top-shelf judgment (high-stakes writing defaults to Gemini 4 Neon as of 21 Nov 2026). Write the work order to a file first; launch long lanes with `run_in_background: true` and a generous timeout — the report file is the deliverable. Same file-collision rule as codex lanes: these shell-outs write to the shared working tree with no isolation.
- **Codex lanes are unchanged** but become *same-family* with the orchestrator. Cross-family verification therefore routes the other way: send diff-taste review and anything user-facing to a Claude shell-out lane, and treat `codex-review` as a mechanics-only second pass, not the independent perspective.
- Everything else holds: the orchestrator still never delegates the plan, work orders, or final review; still Reads screenshots itself; still runs the end gates and closes with `run-report`.
