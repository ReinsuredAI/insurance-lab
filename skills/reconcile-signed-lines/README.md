# Signed placement share

Broker · Fictional example · Dataset 1.0.1

**How much of the order remains unplaced after final signed lines?**

Use signed shares of the whole risk. A negative gap indicates oversigning. Never normalise lines or confirm placement automatically.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-signed-lines --preset signed-lines --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of the order remains unplaced after final signed lines? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | order | 100% |
| R2 | lead | 45% |
| R3 | follow a | 30% |
| R4 | follow b | 20% |

## Worked answer

**gap = 5%**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| signed | lead + follow_a + follow_b | 95% | R2, R3, R4 |
| gap | order - signed | 5% | R1, R2, R3, R4 |

One percentage point is 100 basis points.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `signed-lines` | follow b is 20% | gap = 5% |
| `signed-lines-changed` | follow b becomes 25% | gap = 0% |
| `signed-lines-missing` | follow b absent | Confirm follow b in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling signed lines across multiple market slips, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling signed lines across multiple market slips](https://www.reinsured.ai/contact)
