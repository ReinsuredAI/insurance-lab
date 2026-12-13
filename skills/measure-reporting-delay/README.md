# Claim notification lag

Insurer · Fictional example · Dataset 1.0.1

**By how many days does first notification exceed the internal reporting target?**

Use day numbers in the same year and elapsed calendar days. This is an internal service target, never a coverage decision.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-reporting-delay --preset reporting-delay --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> By how many days does first notification exceed the internal reporting target? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | loss day | 32 |
| R2 | received day | 51 |
| R3 | target days | 7 |

## Worked answer

**overdue days = 12**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| lag days | received_day - loss_day | 19 | R1, R2 |
| overdue days | max(0, lag_days - target_days) | 12 | R1, R2, R3 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `reporting-delay` | received day is 51 | overdue days = 12 |
| `reporting-delay-changed` | received day becomes 39 | overdue days = 0 |
| `reporting-delay-missing` | received day absent | Confirm received day in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring notice queues against service commitments, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring notice queues against service commitments](https://www.reinsured.ai/contact)
