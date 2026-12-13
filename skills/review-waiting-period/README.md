# Waiting period erosion

Insurer · Fictional example · Dataset 1.0.1

**How much daily interruption loss falls after the time deductible?**

Use whole uninterrupted days at a constant daily loss. A second outage needs a separate cause and timing review.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task review-waiting-period --preset waiting-period --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much daily interruption loss falls after the time deductible? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | outage days | 11 |
| R2 | waiting days | 3 |
| R3 | daily loss | £2,400 |

## Worked answer

**remaining loss = £19,200**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| unpaid days | min(outage_days, waiting_days) | 3 | R1, R2 |
| remaining days | outage_days - unpaid_days | 8 | R1, R2 |
| remaining loss | remaining_days * daily_loss | £19,200 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `waiting-period` | outage days is 11 | remaining loss = £19,200 |
| `waiting-period-changed` | outage days becomes 3 | remaining loss = £0 |
| `waiting-period-missing` | outage days absent | Confirm outage days in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking outage evidence across multiple claims, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking outage evidence across multiple claims](https://www.reinsured.ai/contact)
