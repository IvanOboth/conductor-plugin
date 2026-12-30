---
id: rep-outlet-visit
persona: Salesperson (rep), Mikono Go on Android, in an outlet
surface: native
features: [go-field-sales, go-van-and-money, delivery-trips]
sources:
  - apps/go-native/src/app/(app)/my-day.tsx
  - apps/go-native/src/app/(app)/trips/**
  - apps/go-native/src/app/(app)/sale.tsx
  - apps/go-native/src/app/(app)/printer.tsx
---

# Rep visits an outlet and sells

A rep on a van route arrives at the next outlet on today's trip, sells from the van, takes payment and
leaves a receipt, then moves on. Twenty to forty times a day; the customer is waiting at the counter.

## Goal and context

- Job: "I'm at Blue Gate Pub. Sell them what they need from my van, take the money, give a receipt."
- Where: standing at the counter, one hand on the phone, often weak network.
- Stakes: cash and stock on the van must reconcile at settlement; a wrong receipt costs trust.

### Ordinary work and exceptions

- Routine visit. Confirm the right outlet, sell and issue the receipt. Test this path first.
- Occasional work. Correct an earlier sale only when needed. Keep the receipt and its correction path reachable.
- Evidence. Record whether the frequency comes from observation, a user, usage data or an assumption.

### Character of the design

- The rep can see which outlet is paying and how this payment changes the amount still owed. Keep these amounts together like a receipt that can be read across the counter.
- Hide the screen title. Point to the detail that makes the visit recognisable and explain why it matters here. Could the same screen stand in for an unrelated task?
- For each width and theme, link the ordinary and quiet captures, record the independent reviewer's reason and mark character as pass, rework or untested. Record correctness separately.

### Consistent, not identical

- One record followed across the apps. Order 1042 keeps the same outlet and number on the rep's phone, the cashier's screen and the owner's report, and each state has one word everywhere. The phone leads with what to collect, the cashier with what was counted, the owner with what is still out.
- One role and one app: write "not applicable" and stop here.
- Same on purpose: list what must match (words, status colours, money format, how a payment is confirmed). Different on purpose: list what this role gets that the others do not, with the reason.
- Side by side with logos and titles hidden: could a fresh reviewer say they are one company, and say which job each is for?

### Outcome for this role

- Arrival and safe defaults. A checked-in visit identifies the outlet. The rep confirms quantities and tender.
- Proof and correction. Show the posted payment and remaining balance. Identify who can see the receipt and who can reverse an error.
- Stopping point and handoff. After checkout, the receipt is retrievable and the next outlet is available. Walk settlement separately as the cashier.
- Recovery. Interrupt the save, retry after reconnecting and check that only one payment was recorded. Try a different signed-in rep and an unfinished earlier visit.
- Measures. Compare elapsed time to a correct receipt and duplicate payments per 100 retried visits before and after the change. Label unmeasured outcomes.

### Information needed throughout the visit

| Fact or comparison | Scope, source and access | At rest or path to detail | Quiet, busy and partial states |
| --- | --- | --- | --- |
| Current outlet, amount due and last payment | Selected outlet, permitted ledger | Together before collecting | Distinguish zero due from unavailable |

Record who needs each fact and where any moved control went. For a redesign, keep the selected
reference, rationale and per-surface evidence with the build handoff.

## Steps the user expects

1. See the next outlet on today's route and arrive (check in).
2. See what they usually buy and what is on the van.
3. Add products, change quantities, remove a line.
4. See the total, apply an agreed price if allowed.
5. Take payment: cash, mobile money, part now and the rest on credit.
6. Give a receipt (print or share).
7. Leave (check out) and see the next stop.

## Path in the app

1. My Day → trip → stop row "Visit <outlet>" …
2. …

## Driving it with verify-<app>

Preconditions: …

- **Open My Day.** …

## Gotchas

- …
