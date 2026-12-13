# Audit sample escalation

MGA · Fictional example · Dataset 1.0.1

**How many more files must be reviewed after the sample breach trigger is reached?**

This invented control uses a strict trigger and rounds sample size up. Sampling does not estimate customer outcomes or grant audit clearance.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-sample-expansion --preset sample-expansion --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many more files must be reviewed after the sample breach trigger is reached? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | population | 180 |
| R2 | reviewed | 25 |
| R3 | defects | 4 |
| R4 | trigger pct | 10% |
| R5 | expanded pct | 40% |

## Worked answer

**additional = 47**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| observed | rate(defects, reviewed) | 16% | R2, R3 |
| expanded | ceildiv(population * expanded_pct, 10000) | 72 | R1, R5 |
| additional | max(0, expanded - reviewed) * int(observed > trigger_pct) | 47 | R1, R2, R3, R4, R5 |

One percentage point is 100 basis points. `rate(x, d)` returns the ratio in basis points. `ceildiv` rounds up. `int` counts a true condition as 1 and a false one as 0. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `sample-expansion` | defects is 4 | additional = 47 |
| `sample-expansion-changed` | defects becomes 2 | additional = 0 |
| `sample-expansion-missing` | defects absent | Confirm defects in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams managing review queues and documenting sampling decisions, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss managing review queues and documenting sampling decisions](https://www.reinsured.ai/contact)
