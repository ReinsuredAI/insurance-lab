# Binder expiry run-off

MGA · Fictional example · Dataset 1.0.1

**How many policy days extend past the permitted run-off horizon?**

Day numbers share a common origin. A policy incepting before expiry can still overrun the agreed run-off. Do not cancel a policy.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-binder-dates --preset binder-dates --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many policy days extend past the permitted run-off horizon? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | binder end | 180 |
| R2 | runoff days | 90 |
| R3 | policy start | 165 |
| R4 | duration days | 120 |

## Worked answer

**outside days = 15**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| last permitted | binder_end + runoff_days | 270 | R1, R2 |
| policy end | policy_start + duration_days | 285 | R3, R4 |
| outside days | max(0, policy_end - last_permitted) | 15 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `binder-dates` | duration days is 120 | outside days = 15 |
| `binder-dates-changed` | duration days becomes 105 | outside days = 0 |
| `binder-dates-missing` | duration days absent | Confirm duration days in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking delegated inception and run-off terms in bulk, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking delegated inception and run-off terms in bulk](https://www.reinsured.ai/contact)
