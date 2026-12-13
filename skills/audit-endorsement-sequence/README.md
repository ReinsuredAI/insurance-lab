# Endorsement sequence holes

MGA · Fictional example · Dataset 1.0.1

**How many sequence positions are missing between the first and last endorsement numbers?**

All observed numbers lie within the interval. Repeated versions occupy one position. Count gaps without inferring which revision is effective.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-endorsement-sequence --preset endorsement-sequence --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many sequence positions are missing between the first and last endorsement numbers? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | first | 3 |
| R2 | last | 11 |
| R3 | rows | 9 |
| R4 | duplicates | 2 |

## Worked answer

**missing = 2**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| positions | last - first + 1 | 9 | R1, R2 |
| distinct | rows - duplicates | 7 | R3, R4 |
| missing | positions - distinct | 2 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `endorsement-sequence` | duplicates is 2 | missing = 2 |
| `endorsement-sequence-changed` | duplicates becomes 0 | missing = 0 |
| `endorsement-sequence-missing` | duplicates absent | Confirm duplicates in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams following multi-version policy transactions back to source, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss following multi-version policy transactions back to source](https://www.reinsured.ai/contact)
