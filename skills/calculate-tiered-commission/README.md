# Marginal commission tiers

MGA · Fictional example · Dataset 1.0.1

**How much commission accrues when only premium above the breakpoint earns the higher rate?**

Use marginal bands rather than applying the highest rate to all business. No retrospective true-up is assumed.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-tiered-commission --preset tiered-commission --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much commission accrues when only premium above the breakpoint earns the higher rate? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | premium | £140,000 |
| R2 | breakpoint | £100,000 |
| R3 | lower pct | 12% |
| R4 | upper pct | 18% |

## Worked answer

**commission = £19,200**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| base | part(min(premium, breakpoint), lower_pct) | £12,000 | R1, R2, R3 |
| marginal | part(max(0, premium - breakpoint), upper_pct) | £7,200 | R1, R2, R4 |
| commission | base + marginal | £19,200 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `tiered-commission` | premium is £140,000 | commission = £19,200 |
| `tiered-commission-changed` | premium becomes £100,000 | commission = £12,000 |
| `tiered-commission-missing` | premium absent | Confirm premium in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking tier histories and producer agreements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking tier histories and producer agreements](https://www.reinsured.ai/contact)
