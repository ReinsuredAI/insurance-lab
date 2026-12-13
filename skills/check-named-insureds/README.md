# Named entity schedule

Broker · Fictional example · Dataset 1.0.1

**How many requested subsidiaries are missing from the revised schedule after removing duplicate rows?**

Assume identity matching is independently established and the out-of-scope count is already deduplicated. Never invent names.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-named-insureds --preset named-insureds --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many requested subsidiaries are missing from the revised schedule after removing duplicate rows? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | requested | 9 |
| R2 | listed rows | 10 |
| R3 | duplicate rows | 2 |
| R4 | out of scope | 1 |

## Worked answer

**missing = 2**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| unique | listed_rows - duplicate_rows | 8 | R2, R3 |
| in scope | unique - out_of_scope | 7 | R2, R3, R4 |
| missing | requested - in_scope | 2 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `named-insureds` | duplicate rows is 2 | missing = 2 |
| `named-insureds-changed` | duplicate rows becomes 1 | missing = 1 |
| `named-insureds-missing` | duplicate rows absent | Confirm duplicate rows in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams resolving entity changes across schedules and certificates, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss resolving entity changes across schedules and certificates](https://www.reinsured.ai/contact)
