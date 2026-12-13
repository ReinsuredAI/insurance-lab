# Open claim inventory

Insurer · Fictional example · Dataset 1.0.1

**How many claim files are unexplained by new notices, closures and reopenings?**

Count a reopened file once after closure. The bridge checks totals only. Request file-level histories before attributing a discrepancy.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-claims-count --preset claims-count --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many claim files are unexplained by new notices, closures and reopenings? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | opening | 70 |
| R2 | new | 18 |
| R3 | reopened | 4 |
| R4 | closed | 20 |
| R5 | reported | 75 |

## Worked answer

**unexplained = 3**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| active | opening + new + reopened | 92 | R1, R2, R3 |
| expected | active - closed | 72 | R1, R2, R3, R4 |
| unexplained | reported - expected | 3 | R1, R2, R3, R4, R5 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `claims-count` | reported is 75 | unexplained = 3 |
| `claims-count-changed` | reported becomes 72 | unexplained = 0 |
| `claims-count-missing` | reported absent | Confirm reported in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams linking claim status transitions across monthly extracts, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss linking claim status transitions across monthly extracts](https://www.reinsured.ai/contact)
