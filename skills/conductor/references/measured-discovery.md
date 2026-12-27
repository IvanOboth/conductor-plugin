# Measured discovery

Use this workflow when the user gives a measurable improvement goal and leaves the solution open. A specific fix, a known migration or a coupled incident follows the ordinary loop. The active profile still controls routing, budgets, review and release. A request to investigate ends with evidence and recommendations.

## 1. Set the goal before dispatch

The parent scouts inline. Choose a representative workload, a user-visible metric with units, a target, a threshold for a worthwhile change, protected behaviour and a time or resource budget within existing authority. Record any assumptions. A stretch target is a hypothesis. A negative result is valid.

Record the end-to-end baseline and how to repeat it. For example, time a release from PR opening to the live revision. Before optimising any job, ask how much sooner the release would finish if that job took zero time. If two parallel checks finish three seconds apart, speeding up the slower check alone can save at most three seconds with other timings fixed.

## 2. Assign questions before assigning fixes

The parent names independent questions that need real measurement. Keep cheap lookups inline. Give each substantial question one owner and a distinct evidence path. For example, one worker can replay validation times while another measures how often an identical tree was tested twice. Keep one owner for coupled work.

Include the **base SHA, workload, comparator command, environment and configuration** in the work list and each prompt. Follow the profile’s runtime verification procedure in an isolated checkout. Permit only the assigned experiment and evidence writes. No source edits, issue creation, PRs or further dispatch. Use real admission limits. Serialize competing timings on shared resources. Alternate comparable runs after warmup and report repetitions and spread, or flag a single observation.

Each worker returns the command, input, observed result with units, expected user impact, confidence, counterexample and evidence path. Distinguish measured results from estimates. If a necessary environment or fixture is missing, return **unverified** and say why. Workers report discoveries to the parent and cannot start fixes.

## 3. Decide what deserves a change

Maintain one parent-owned [work list](../SKILL.md#long-horizon-runs) for the run. Append a row per question and update it as results arrive. Keep existing execution statuses. Record the decision separately.

| Question and owner | Baseline and evidence | User benefit and frequency | Risk and complexity | Decision and reason |
|---|---|---|---|---|
| Last test job · lead | 500 s vs 497 s parallel finish, replay log | At most 3 s per affected release, frequency unknown | Extra scheduling logic | Set aside, below 30 s target |

- Check existing work and combine duplicates. Group overlapping savings and dependent edits. Never sum gains on the same wait. Compare reach, absolute gain, frequency, effect on slow cases and confidence. Mark unknown frequency explicitly.
- Judge shipping risk separately from benefit and incident severity. Ask what could regress, how to reverse it and whether the complexity pays for itself.
- Mark each candidate **select**, **revise** or **set aside**, with a reason. Only select a reproducible opportunity that clears the stated threshold and has a feasible independent check. Keep an unverified claim out of the build queue. A decision grants no authority to implement, merge, close or release.
- The parent may add new in-scope questions as results arrive. Stop exploring when the goal is met, the budget expires, no useful question remains, or two consecutive completed rounds yield no new material opportunity. Incomplete measurements do not count as empty rounds. Name any unmeasured coverage and stop on a genuine blocker.

## 4. Build and verify within scope

For authorized implementation, convert selected items into ordinary work orders with one writer per owned change. Limit parallel builds to available test and review capacity. Keep existing critical plan checks, independent verification, review and rollout controls. For analysis alone, return the ranked findings here.

Verify the combined candidate on the original workload and a realistic adverse case. Compare outputs and protected behaviour as well as elapsed time or cost. Record the candidate SHA and observed end-to-end change. A local speedup alone cannot establish the goal. Report regressions and missed targets honestly. Revert only your own unaccepted experiment within existing authority.

On resume, reconcile the work list with artifacts and active owners before redispatch. A changed baseline, candidate, workload or configuration invalidates affected evidence. Update the prompt with the new identifiers before remeasurement so cached results cannot certify a different revision. Never reuse an earlier approval for a new head.
