# Unique defective rows

MGA · Fictional example · Dataset 1.0.1

**What percentage of risk rows fail at least one of two validation checks?**

Count a row failing both checks once. Use all received rows as the denominator. The result is a defect rate, not a pricing adjustment.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-data-defects --preset data-defects --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What percentage of risk rows fail at least one of two validation checks? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | rows | 200 |
| R2 | invalid postcode | 12 |
| R3 | missing class | 9 |
| R4 | both | 4 |

## Worked answer

**defect rate = 8.50%**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| flag count | invalid_postcode + missing_class | 21 | R2, R3 |
| affected | flag_count - both | 17 | R2, R3, R4 |
| defect rate | rate(affected, rows) | 8.50% | R1, R2, R3, R4 |

One percentage point is 100 basis points. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `data-defects` | both is 4 | defect rate = 8.50% |
| `data-defects-changed` | both becomes 9 | defect rate = 6% |
| `data-defects-missing` | both absent | Confirm both in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams triaging validation defects without double-counting exceptions, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss triaging validation defects without double-counting exceptions](https://www.reinsured.ai/contact)
