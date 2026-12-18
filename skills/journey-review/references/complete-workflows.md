# Build and verify a complete workflow

Use this when implementing a journey or proving one works from arrival to the next person's view.
The role questions in `SKILL.md` choose the outcome. This file turns the answers into checks.

Contents: [Consumer or business](#consumer-or-business) · [Implement](#implement) ·
[Verify](#verify) · [Liftbook examples](#worked-examples-liftbook-consumer) ·
[Business example](#worked-example-a-cashier-records-a-payment-business)

## Consumer or business

Classify the role in this journey, not the product. One person can hold both roles.

| | Consumer: recording their own activity | Business: acting on a shared record |
|---|---|---|
| Good outcome | A true entry made quickly, then back to life | The right case resolved, and the next person can rely on it |
| Safe default | Open today's item. Accept a partial entry and leave unknowns blank | Keep the queue order predictable and preselect from a saved assignment. Show account, scope and owner before the action |
| Ownership | The person owns the entry. Others see what was shared | A named owner at each stage. A handoff says who acts next |
| Correction | In place while open. After closing, a linked correction | A reversal or adjustment with actor, time and reason |
| Speed measure | Time to the first correct entry | Time to the right case resolved |
| Error measure | Wrong-day or invented entries | Wrong-account or duplicate actions |

A sign-in with both roles needs a predictable landing place and an explicit switch. Test that the
switch changes whose records are shown and who may write.

## Implement

Write one row per state change before coding, then build to it:

`trigger | saved before | saved after | who may do it | what each person sees | if interrupted`

- **Defaults.** Say where each prefilled value came from. A plan, target or last result is a
  suggestion. It becomes a recorded fact only when the person confirms it.
- **State.** Derive pending, saved and failed from the actual write. Keep one saved record as the
  source for every view, so a list, summary and handoff cannot disagree.
- **Retry.** A timeout means the outcome is unknown. Reuse the same request ID, or read the saved
  record before writing again. A retry of work that already landed should show success.
- **Drafts.** Newer typing must survive an older request failing or finishing late.
- **Correction.** Name the record being changed and show old and new values. Once others may have
  relied on it, keep the original and link the correction, with who, when and why. Recalculate
  totals from the effective value and count it once.

## Verify

For each journey, record `start state | action | fault | expected saved record | expected view |
observed | evidence`. Inspect the saved record as well as the screen, then reopen the app and
check the next person's view. Cover:

1. The normal path through to the stopping point.
2. Failure before the write lands, and a lost response after it lands. These look the same to the
   person but need different saved-record checks.
3. Close and reopen midway, with an older unfinished item present.
4. A correction before closing and one after, including a stale or repeated correction.
5. The wrong person, account or date. Confirm the write is refused and nothing else changed.
6. Unrelated work. Resolving one item must leave the others open.

Time the same task from the same start state before and after the change. Report the number of runs,
the middle value and the slowest, and count errors per attempt. A faster path that raises the error
count is not an improvement. Mark anything not run as `not verified`. A source trace or model is a
dry run, not proof that the product works.

## Worked examples: Liftbook (consumer)

Liftbook is a workout log with an athlete and a coach. Numbers are sample data. These examples describe the flows on 18 December 2026. Recheck the code before using these as acceptance tests.

### 1. Quick tick

- **Start:** leg press is planned at 3 × 10. Nothing is recorded.
- **Do:** tick it done, reopen the workout, then untick it.
- **Expect:** the tick records "done, details pending" with zero measured sets. It does not copy
  3 × 10 into the log. Unticking restores the earlier note exactly.
- **Error test:** repeat with a typed weight, a skip and a spoken recap already present. The quick
  tick must leave each one unchanged.
- **Speed test:** time from opening today's workout to the saved tick.

### 2. Correct it in chat

- **Start:** the workout is open and row set 2 was just saved as 14 kg × 8.
- **Do:** say "Oops, 9 reps".
- **Expect:** only set 2 changes, to 14 kg × 9. The confirmation identifies the exercise, set and
  new result ("Set corrected." alone is not enough). The log agrees, and undo restores 8.
- **Error test:** send "no, change that", which should ask for the value. With no known last set,
  the app should ask which one. If the log changed on another device, refuse the stale change.
- **Speed test:** time from noticing the error to the corrected set being visible in the log.

### 3. Finish fails, recover, then see the week

- **Start:** three exercises are ticked and one is still open.
- **Do:** finish while the save fails, reopen the review, retry, then open the week.
- **Expect:** the failure says the workout is not confirmed as finished and keeps every entry. After
  the retry there is one finished workout. The open exercise stays incomplete, and the week counts
  the day once.
- **Error test:** run it again with the save landing but its response lost. Reading the saved record
  must lead to the finished view. An "already finished" refusal must not look like lost work.
- **Speed test:** time from reconnecting to seeing the finished day in the week.

### 4. Correct it after finishing

- Start with a finished workout on Monday. Row set 2 reads 14 kg × 8. The coach has replied.
- Open **Correct workout**, change the set to 9 reps, tick the set again and select **Review changes**.
  Check the before and after values, then choose **Send correction to Ivan**.
- Expect the original 8 and finish time to stay stored. The athlete and coach can see 9 and the
  previous value in correction history. Monday stays finished and the week uses 9 once.
  Earlier feedback stays visible. Both the review queue and the coach assistant should now list
  this workout until the coach replies again.
- Submit the same correction twice and expect one change. Try from a stale screen and expect
  a refusal that directs the athlete to the latest version. Wednesday must remain unchanged.
- Repeat in private training. **Save correction** must leave the coach queue and Inbox untouched.
- Time the journey from opening Monday to seeing the corrected week.

## Worked example: a cashier records a payment (business)

This is a generic example. Replace its rules with the product's own accounting and permission rules.

- **Start:** Hill Shop owes 500 on invoice A and 300 on invoice B. The cashier opens A from their
  assigned queue and has 200 in cash.
- **Do:** check the account and invoice, enter 200 and post. Lose the response, reconnect and retry
  with the same request ID.
- **Expect:** there is one payment of 200. A has 300 left and stays open, and B still has 300. The
  cashier sees the receipt. The accounts team sees who posted it and the remaining balance.
- **Correct:** the 200 belonged to B. An authorized person reverses the payment on A with a reason,
  then posts a linked payment to B. A returns to 500 and B falls to 100. All three entries remain,
  and cash received still totals 200.
- **Error test:** open a similarly named account, use a cashier without reversal rights, and repeat
  the reversal. Expect no wrong-account payment, a refusal naming who can help, and one reversal.
  If posting to B fails after the reversal, show 200 awaiting allocation with a named owner.
- **Speed test:** time from opening the queue to the right invoice showing the payment. Count
  wrong-account and duplicate payments per attempt alongside it.
