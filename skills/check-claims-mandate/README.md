# Claims handling mandate

MGA · Fictional example · Dataset 1.0.1

**How many of the separate claim and single-payment mandates are exceeded?**

The last payment already forms part of paid indemnity. Check its cap separately. Reducing reserves cannot resolve the payment exception. No authority is granted.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-claims-mandate --preset claims-mandate --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many of the separate claim and single-payment mandates are exceeded? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | indemnity | £40,000 |
| R2 | expense | £8,500 |
| R3 | reserve | £6,000 |
| R4 | mandate | £50,000 |
| R5 | latest payment | £18,000 |
| R6 | single cap | £15,000 |

## Worked answer

**exceptions = 2**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| incurred | indemnity + expense + reserve | £54,500 | R1, R2, R3 |
| above mandate | max(0, incurred - mandate) | £4,500 | R1, R2, R3, R4 |
| above payment | max(0, latest_payment - single_cap) | £3,000 | R5, R6 |
| exceptions | int(above_mandate > 0) + int(above_payment > 0) | 2 | R1, R2, R3, R4, R5, R6 |

The rule uses pennies for GBP. `int` counts a true condition as 1 and a false one as 0.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `claims-mandate` | reserve is £6,000 | exceptions = 2 |
| `claims-mandate-changed` | reserve becomes £1,500 | exceptions = 1 |
| `claims-mandate-missing` | reserve absent | Confirm reserve in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams routing claims exceptions to the correct authority owner, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss routing claims exceptions to the correct authority owner](https://www.reinsured.ai/contact)
