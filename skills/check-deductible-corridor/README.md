# Percentage deductible corridor

Insurer · Fictional example · Dataset 1.0.1

**What deductible applies when the percentage has a floor and ceiling?**

The percentage uses the insured value, not the loss. Confirm the exposure base before applying the corridor.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-deductible-corridor --preset deductible-corridor --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What deductible applies when the percentage has a floor and ceiling? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | insured value | £400,000 |
| R2 | rate pct | 2% |
| R3 | minimum | £10,000 |
| R4 | maximum | £25,000 |

## Worked answer

**deductible = £10,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| raw | part(insured_value, rate_pct) | £8,000 | R1, R2 |
| after floor | max(raw, minimum) | £10,000 | R1, R2, R3 |
| deductible | min(maximum, after_floor) | £10,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `deductible-corridor` | insured value is £400,000 | deductible = £10,000 |
| `deductible-corridor-changed` | insured value becomes £2,000,000 | deductible = £25,000 |
| `deductible-corridor-missing` | insured value absent | Confirm insured value in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams validating deductible schedules for a portfolio, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss validating deductible schedules for a portfolio](https://www.reinsured.ai/contact)
