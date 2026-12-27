# Architecture trial, plan gate, and communication pass

Cold reference for [Conductor](../SKILL.md). Read this before starting a consequential architecture choice or a consequential, critical, `sev:1`, or `sev:2` epic.

## Architecture trial (consequential plans)

For major architectural choices, cross-module contracts, or consequential epics:

1. Send the same common neutral brief to independent read-only **GPT-6.3 Astra (`high`)** and **Opus 5.6 (`high`)** proposals (`ask-codex -m gpt-6.3-astra --effort high` and `CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus`, or the host's equivalent read-only lane).
2. Compare both proposals on concrete technical merits, pick one direction (or an explicit synthesis), and log the comparison and outcome in the run's work-list and report.
3. Assign **one implementation owner** — never two competing writers implementing competing architectures in parallel.

## Pre-coding plan gate and integrated epic close

Applies to **consequential or critical epics regardless of severity** (even `sev:3`, `sev:4`, or unlabeled) plus `sev:1` and `sev:2` epics. Other epics close on the orchestrator's own read; slice-level review is unchanged.

- **Pre-coding plan gate (before wave 1 / coding):** Before coding on any consequential or critical epic (regardless of severity, plus `sev:1`/`sev:2`), require a **fresh independent Opus 5.6 (`high`) review of the actual chosen plan** (author-independent) and run a **Gemini 4 Neon (`high`) plain-language communication pass** on the epic plan (what people can do now, limitations, next decision, evidence). Send requirements and the **actual chosen plan** (chosen architecture, shared contracts, slice list, acceptance checks, and risks) to a fresh independent reviewer:
  - **Fresh independent Opus 5.6 (`high`)** for Astra- or Neon-authored plans (runs in a fresh context even if Opus submitted a Round-1 architecture proposal).
  - **Fresh GPT-6.3 Astra (`high`)** for Opus-authored plans (author-independent).
  - For automated bench epics, follow the assigned plan reviewer in the bench order: Astra checks Gemini and Claude plans; Opus checks Astra plans.
  - The orchestrator still owns the plan and work orders. If the required reviewer is unavailable, leave the plan gate open and hold the affected implementation (except in `conductor-claude`, which follows its own `gate not run` rule).
- **Integrated epic close (before closing):** run an integrated cross-family check over the combined diff against acceptance (fresh Neon and/or Opus `high` for Astra-led epics; fresh GPT-6.3 Astra `high` for Claude- or Neon-led epics — author-independent, blocking-only + Round-2 stop). Include the epic-close checks in [long-runs.md](long-runs.md#epic-close-checks).

## Plain-language communication pass (Gemini 4 Neon)

Run a **Gemini 4 Neon (`high`)** (`ask-gemini -m gemini-4-neon-high --no-fallback`) plain-language communication pass on the **epic plan** and on **material progress or close**, before publishing or sending the update; on the epic plan also before coding (alongside the pre-coding plan gate above). Every pass covers four items without jargon:

1. **What people can do now** (concrete capabilities live or unlocked)
2. **Limitations** (what is not built yet, known constraints, caveats)
3. **Next decision** (what Ivan or stakeholders need to decide next, or "None")
4. **Evidence** (diffs, tests, runtime replay results, screenshots/recordings, review verdicts)
