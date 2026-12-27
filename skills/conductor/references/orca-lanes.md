# Orca lanes vs one session

Cold reference for [Conductor](../SKILL.md). Read this before opening an Orca lane or cleaning one up.

## Default: one session

Tokens are the same either way; the cost of an Orca lane is lifecycle and integration (a 330–530 MB Claude session plus MCP children stays running until closed, and ends at a draft PR nobody integrates once the orchestrator is gone; see [routing-history.md](routing-history.md#orca-lanes-the-17-sep-2026-measurement)).

Run epics in one session by default — `Agent`/`Workflow` lanes (or host subagents), `isolation: "worktree"` for writers, cross-family review, merge behind the gates, and one review page — so the run closes its own lanes and integrates them.

Use Orca lanes only when Ivan wants to watch or steer a lane live, or the lane must outlive the orchestrator (such as a multi-hour build). Orca's value is visibility and steering, not parallelism.

## Lifecycle rule for every Orca lane

1. **Close the terminal at lane-report:** run `orca terminal close --terminal "$ORCA_TERMINAL_HANDLE" --json` as the lane's last command. The poller closes its own terminal; set `POLLER_KEEP_TERMINAL=1` to keep one open.
2. **Remove the worktree after its PR merges:** run `orca worktree rm --worktree path:<path> --run-hooks --json` (never `--force` on a dirty tree). On the bench, use `~/bin/bench-worktree-rm <path>`, which refuses unpushed or uncommitted work with exit 2 (`--force` saves that work first).
3. **Produce an evidence page:** generate it with `tools/evidence-page.py`.
4. **Reaper and budget:** the idle reaper closes terminals idle over 24 hours; the dashboard shows the terminal budget.
