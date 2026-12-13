# Short-rate cancellation

Insurer · Fictional example · Dataset 1.0.1

**What return premium remains after a short-rate deduction on unearned premium?**

Deduct a flat charge on unearned premium only. No tax, fees or minimum retained premium. Check the signed cancellation table first.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-short-rate-return --preset short-rate-return --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What return premium remains after a short-rate deduction on unearned premium? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | written | £24,000 |
| R2 | months left | 5 |
| R3 | term months | 12 |
| R4 | charge pct | 10% |

## Worked answer

**return premium = £9,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| unearned | pro(written, months_left, term_months) | £10,000 | R1, R2, R3 |
| charge | part(unearned, charge_pct) | £1,000 | R1, R2, R3, R4 |
| return premium | unearned - charge | £9,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `short-rate-return` | charge pct is 10% | return premium = £9,000 |
| `short-rate-return-changed` | charge pct becomes 0% | return premium = £10,000 |
| `short-rate-return-missing` | charge pct absent | Confirm charge pct in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking cancellation calculations against policy schedules, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking cancellation calculations against policy schedules](https://www.reinsured.ai/contact)
