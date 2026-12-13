# Index-linked reinstatement value

Insurer · Fictional example · Dataset 1.0.1

**How much does the building limit move between the base and current index?**

Allow both upward and downward movements on the same published basis. The index points are fictional. Stop for a change of series.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-property-indexation --preset property-indexation --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much does the building limit move between the base and current index? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | original limit | £800,000 |
| R2 | start index | 125 |
| R3 | end index | 140 |

## Worked answer

**movement = £96,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| indexed limit | pro(original_limit, end_index, start_index) | £896,000 | R1, R2, R3 |
| movement | indexed_limit - original_limit | £96,000 | R1, R2, R3 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `property-indexation` | end index is 140 | movement = £96,000 |
| `property-indexation-changed` | end index becomes 120 | movement = −£32,000 |
| `property-indexation-missing` | end index absent | Confirm end index in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams updating indexed schedules with approved source versions, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss updating indexed schedules with approved source versions](https://www.reinsured.ai/contact)
