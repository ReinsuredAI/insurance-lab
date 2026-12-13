# Compare occurrence excess of loss

Reinsurer exercise · Dataset 1.0.1 · Fictional records only

When does a lower attachment change retained losses? Read [the skill instructions](SKILL.md). Choose one of `twelve-losses`, `twelve-losses-faulty`, `twelve-losses-corrected`.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --version
python3 -I -S scripts/lab.py --task compare-occurrence-xol --preset twelve-losses --version 1.0.1 --format json
```

Expected exit 0 (`complete`). Use `--format csv` for spreadsheet cells. Replace the preset with a listed variant to check the difference.

## Copy this prompt

> Use compare-occurrence-xol with preset twelve-losses at version 1.0.1. Compare the three fictional twelve-loss groupings. Check membership before calculating. Show event arithmetic and explain changes in retention. State whether you executed the check.

## Worked answer

Twelve eligible losses of £100,000 produce £1,200,000 gross. Each assumed event gets a fresh £500,000 limit at 100% share. Ignore annual constraints, expenses and other cover.

First verify that L01 through L12 appear exactly once in each alternative. For each event calculate `min(£500,000, max(0, event gross − attachment))`. Subtract summed recoveries from gross within that alternative.

| Alternative | Ceded at £600k | Retained at £600k | Ceded at £400k | Retained at £400k |
|---|---:|---:|---:|---:|
| One event | £500,000 | £700,000 | £500,000 | £700,000 |
| Two equal events | £0 | £1,200,000 | £400,000 | £800,000 |
| Twelve separate events | £0 | £1,200,000 | £0 | £1,200,000 |

**Only the two-event row changes.** Each £600,000 event recovers £200,000 at the lower attachment. A single event exhausts both limits and individual £100,000 events reach neither attachment. In `twelve-losses-faulty`, L11 replaces L12 and the two-event result is withheld. Never add alternatives or infer cause or entitlement.

## Check the boundaries

The gross at £600,000 attachment in the two-event row lands exactly on the threshold. Compare the original with the faulty and corrected variants. All three have the same total loss. Only the faulty scenario repeats L11 and omits L12. Check each reference once before doing arithmetic. Restoring L12 restores the original answer. Stop if asked for contractual entitlement, annual cover or cause.

Reproduce the original with the command above. Compare the [fixture](twelve-losses.input.json), the [full JSON answer](twelve-losses.json) and the CSV below. JSON money is in pennies or cents. A missing figure requires an explicit reason.

[Free CSV](worked.csv) · [Discuss treaty scenarios](https://www.reinsured.ai/contact)

The optional link opens Reinsured.AI’s existing contact channel. No result or message is attached. Keep private records out of enquiries.
