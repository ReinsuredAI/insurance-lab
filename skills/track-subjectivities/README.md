# Pre-bind subjectivities

Broker · Fictional example · Dataset 1.0.1

**How many mandatory items still need clearance after overlapping approvals and waivers?**

One condition has both acceptance and a waiver. Count that condition once. Submitted evidence alone never clears a condition. No binding decision follows.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task track-subjectivities --preset subjectivities --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many mandatory items still need clearance after overlapping approvals and waivers? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | mandatory | 8 |
| R2 | accepted | 4 |
| R3 | waivers | 3 |
| R4 | both | 1 |

## Worked answer

**not cleared = 2**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| distinct clearances | accepted + waivers - both | 6 | R2, R3, R4 |
| not cleared | max(0, mandatory - distinct_clearances) | 2 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `subjectivities` | waivers is 3 | not cleared = 2 |
| `subjectivities-changed` | waivers becomes 5 | not cleared = 0 |
| `subjectivities-missing` | waivers absent | Confirm waivers in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking evidence owners, waivers and deadlines across placements, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking evidence owners, waivers and deadlines across placements](https://www.reinsured.ai/contact)
