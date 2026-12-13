# Reporting cut-off allocation

MGA · Fictional example · Dataset 1.0.1

**How much premium is earned after the monthly reporting cut-off?**

Earn premium uniformly over inclusive day numbers on one clock. The cut-off day belongs to the current period. Do not confuse earning with a written-premium declaration.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-split-periods --preset split-periods --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much premium is earned after the monthly reporting cut-off? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | premium | £8,000 |
| R2 | first day | 27 |
| R3 | last day | 34 |
| R4 | cutoff day | 30 |

## Worked answer

**next period = £4,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| term days | last_day - first_day + 1 | 8 | R2, R3 |
| after days | max(0, last_day - max(cutoff_day, first_day - 1)) | 4 | R2, R3, R4 |
| next period | pro(premium, after_days, term_days) | £4,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `split-periods` | cutoff day is 30 | next period = £4,000 |
| `split-periods-changed` | cutoff day becomes 34 | next period = £0 |
| `split-periods-missing` | cutoff day absent | Confirm cutoff day in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams finding cut-off errors before monthly close, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss finding cut-off errors before monthly close](https://www.reinsured.ai/contact)
