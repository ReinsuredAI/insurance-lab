# Bordereau reporting cadence

MGA · Fictional example · Dataset 1.0.1

**How many reporting periods still lack an accepted file or valid nil return?**

Current files refer to distinct periods. A nil return covers a separate period. Only current files can be rejected. Verify the month identifiers before escalation.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-reporting-cadence --preset reporting-cadence --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many reporting periods still lack an accepted file or valid nil return? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | expected periods | 12 |
| R2 | files | 14 |
| R3 | superseded | 3 |
| R4 | rejected | 1 |
| R5 | nil returns | 1 |

## Worked answer

**missing periods = 1**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| current | files - superseded | 11 | R2, R3 |
| accepted | current - rejected | 10 | R2, R3, R4 |
| covered | accepted + nil_returns | 11 | R2, R3, R4, R5 |
| missing periods | expected_periods - covered | 1 | R1, R2, R3, R4, R5 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `reporting-cadence` | rejected is 1 | missing periods = 1 |
| `reporting-cadence-changed` | rejected becomes 0 | missing periods = 0 |
| `reporting-cadence-missing` | rejected absent | Confirm rejected in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking late and replaced returns across binders, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking late and replaced returns across binders](https://www.reinsured.ai/contact)
