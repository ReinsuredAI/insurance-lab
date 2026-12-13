# Business interruption shortfall

Insurer · Fictional example · Dataset 1.0.1

**What gross profit loss remains after saved costs and extra expense?**

One affected trading period. Extra expense is assumed eligible and incremental. Do not extrapolate trends or interpret cover.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-bi-indemnity --preset bi-indemnity --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What gross profit loss remains after saved costs and extra expense? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | standard sales | £500,000 |
| R2 | actual sales | £320,000 |
| R3 | margin | 40% |
| R4 | savings | £5,000 |
| R5 | expense | £8,000 |

## Worked answer

**adjusted loss = £75,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| turnover gap | max(0, standard_sales - actual_sales) | £180,000 | R1, R2 |
| lost profit | part(turnover_gap, margin) | £72,000 | R1, R2, R3 |
| adjusted loss | max(0, lost_profit + expense - savings) | £75,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `bi-indemnity` | expense is £8,000 | adjusted loss = £75,000 |
| `bi-indemnity-changed` | expense becomes £0 | adjusted loss = £67,000 |
| `bi-indemnity-missing` | expense absent | Confirm expense in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams linking interruption schedules to dated trading records, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss linking interruption schedules to dated trading records](https://www.reinsured.ai/contact)
