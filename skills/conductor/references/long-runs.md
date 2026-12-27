# Long-horizon runs and busy-base landing

Cold reference for [Conductor](../SKILL.md#long-horizon-runs). Read this for multi-wave epics, cross-session runs, compaction recovery, or landing multiple PRs onto a fast-moving base branch.

## Work-list, waves, and checkpoints

- **Work-list on disk:** keep items, owners, status (`queued` / `running` / `done` / `blocked`), and deliverable paths in a file (`.conductor/work-list.md`), never only in context. Any resumed or compacted session starts by reading it.
- **Phase into waves:** wave 1 establishes the contract in one or two lanes; wave 2 fans wide over items with a stable contract; wave 3 integrates and verifies. In Claude `Workflow`, `phase()` names wave dependencies and `pipeline()` starts an item's next stage as soon as its earlier one lands.
- **Checkpoint at wave boundaries:** commit landed lanes, update the work-list, and record what remains. Long write lanes commit incrementally rather than holding everything for a final message. Many small lanes survive interruption better than a few long ones because cached resume results stop at the first unfinished lane.
- **Resume:** in a Claude `Workflow`, stop the prior run first, then pass `resumeFromRunId` (unchanged completed `agent()` calls return from cache; edited or new calls re-run). Across sessions, the work-list file and committed branches are the resume point — read them, re-scout what changed, and dispatch only what remains.
- **Scope honestly as work grows:** add discovered items to the work-list with a status rather than slipping them into a lane. If budget or time will not cover everything, say so early while choices remain, and `log()` what was dropped so a partial result never reads as complete.

## Compact in place vs handoff

By default a long run compacts in place (no continuation order, no `conductor-handoff`, no successor). The `context-watch` hook (installed with the plugin or via `scripts/install-context-hook.py`) tracks usage after every tool call; levels and overrides live in [context-handoff.md](context-handoff.md).

1. **Before compaction (checkpoint):** when the hook warns (70%, 85%, and every 5 points after by default; 40% and 45% on the bench), update the work-list with what is done, what is running (with task IDs and output paths), decisions taken and why, what comes next, and which gates/reviews still apply; commit what landed; carry on.
2. **After compaction (re-read):** on the hook's `SessionStart` (`compact`) message — or the first tool call after a 20-point usage drop — re-read the work-list and run order before any other action, check in-flight lanes by task ID before starting new ones, and do not redo items marked done. Gates, reviews, and authorizations stay unchanged.
3. **Handoff exception:** hand over to a fresh session only when `CONDUCTOR_CONTEXT_MODE=handoff` is set, or the run must move to another machine or model. Then follow [context-handoff.md](context-handoff.md).

## Epic-close checks

Every epic-close order includes two default checks:

- **Readers left behind:** when the epic moves a rule (how something is computed, aged, counted, or labelled), include: *"Readers left behind: search the whole tree for anything that still decides this by itself."* Reserve time in the plan for one or two follow-up fixes after it.
- **Completeness claims against the inventory:** when a document, reader table, or code comment claims completeness ("every reader", "all callers"), check that completeness table against the inventory before closing and attach the inventory where the claim points.

## Landing on a busy base

- Before waiting on CI, check that `mergeable` is not `CONFLICTING` (conflicted PRs get no CI and wait loops stall without failing) and run `gh pr ready` on draft lane PRs.
- After every merge, re-read `mergeable` on all other open PRs, and check it again right before merging.
- When the base moves every 20–30 minutes, land a wave through one integration PR: merge each reviewed lane head into one branch, carry every `Closes` and `map unchanged:` line in its body, cancel the lanes' queued CI, and land CHANGELOG/session-log entries in a small docs PR afterwards.
- Resolve code, test, and feature-map conflicts by hand — never by union merge. Run one landing chain per PR at a time.
- When the base changes a rule your open PRs touch, test-merge each open PR with the new base in a scratch worktree, confirm nothing added or moved bypasses the new rule, and run both sides' tests.
