# Minimum service fee adjustment

MGA · Fictional example · Dataset 1.0.1

**What shortfall to the annual delegated service fee remains after quarterly accruals?**

The fixed annual floor replaces a lower variable fee. Deduct all prior accruals once and verify the fee period.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-binder-fees --preset binder-fees --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What shortfall to the annual delegated service fee remains after quarterly accruals? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | minimum | £18,000 |
| R2 | rate pct | 2% |
| R3 | premium | £750,000 |
| R4 | accrued | £15,000 |

## Worked answer

**adjustment = £3,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| variable | part(premium, rate_pct) | £15,000 | R2, R3 |
| contract fee | max(minimum, variable) | £18,000 | R1, R2, R3 |
| adjustment | contract_fee - accrued | £3,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `binder-fees` | premium is £750,000 | adjustment = £3,000 |
| `binder-fees-changed` | premium becomes £1,000,000 | adjustment = £5,000 |
| `binder-fees-missing` | premium absent | Confirm premium in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reviewing binder fee floors against quarterly accruals, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reviewing binder fee floors against quarterly accruals](https://www.reinsured.ai/contact)
