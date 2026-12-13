# Extended reporting deadline

Broker · Fictional example · Dataset 1.0.1

**How late is notice under the specimen discovery and extended reporting deadlines?**

Both deadlines apply with the last day included. Discovery occurs during the extension. No conclusion about the underlying incident or reporting rights.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-tail-period --preset tail-period --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How late is notice under the specimen discovery and extended reporting deadlines? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | expiry day | 120 |
| R2 | extension days | 60 |
| R3 | discovery day | 154 |
| R4 | report within | 20 |
| R5 | notice day | 190 |

## Worked answer

**late days = 16**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| extension cutoff | expiry_day + extension_days | 180 | R1, R2 |
| discovery cutoff | discovery_day + report_within | 174 | R3, R4 |
| late days | max(0, notice_day - min(extension_cutoff, discovery_cutoff)) | 16 | R1, R2, R3, R4, R5 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `tail-period` | notice day is 190 | late days = 16 |
| `tail-period-changed` | notice day becomes 174 | late days = 0 |
| `tail-period-missing` | notice day absent | Confirm notice day in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring run-off deadlines and historical policy versions, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring run-off deadlines and historical policy versions](https://www.reinsured.ai/contact)
