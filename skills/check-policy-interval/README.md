# Inception continuity

Broker · Fictional example · Dataset 1.0.1

**How many hours separate expiry from inception after applying the stated time offsets?**

Hours use the same reference epoch and fixed offsets east of UTC. Verify daylight saving and signed times separately.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-policy-interval --preset policy-interval --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many hours separate expiry from inception after applying the stated time offsets? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | expiry hour | 36 |
| R2 | old offset | 1 |
| R3 | inception hour | 40 |
| R4 | new offset | 2 |

## Worked answer

**gap hours = 3**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| expiry utc | expiry_hour - old_offset | 35 | R1, R2 |
| start utc | inception_hour - new_offset | 38 | R3, R4 |
| gap hours | max(0, start_utc - expiry_utc) | 3 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `policy-interval` | inception hour is 40 | gap hours = 3 |
| `policy-interval-changed` | inception hour becomes 37 | gap hours = 0 |
| `policy-interval-missing` | inception hour absent | Confirm inception hour in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking local time clauses across multinational programmes, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking local time clauses across multinational programmes](https://www.reinsured.ai/contact)
