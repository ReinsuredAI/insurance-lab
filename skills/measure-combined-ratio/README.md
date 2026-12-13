# Combined ratio bridge

Insurer · Fictional example · Dataset 1.0.1

**What combined ratio results from losses and separately measured acquisition and operating costs?**

Every component uses the same earned premium denominator. Exclude investment income. Do not combine mismatched accounting bases.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-combined-ratio --preset combined-ratio --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What combined ratio results from losses and separately measured acquisition and operating costs? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | earned | £1,000,000 |
| R2 | incurred | £640,000 |
| R3 | expenses | £220,000 |
| R4 | acquisition | £100,000 |

## Worked answer

**combined = 96%**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| loss ratio | rate(incurred, earned) | 64% | R1, R2 |
| expense ratio | rate(expenses + acquisition, earned) | 32% | R1, R3, R4 |
| combined | rate(incurred + expenses + acquisition, earned) | 96% | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `combined-ratio` | acquisition is £100,000 | combined = 96% |
| `combined-ratio-changed` | acquisition becomes £140,000 | combined = 100% |
| `combined-ratio-missing` | acquisition absent | Confirm acquisition in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling underwriting performance across reporting periods, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling underwriting performance across reporting periods](https://www.reinsured.ai/contact)
