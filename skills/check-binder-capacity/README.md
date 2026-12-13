# Binder capacity utilisation

MGA · Fictional example · Dataset 1.0.1

**How much annual written premium capacity would remain after this batch?**

The fictional binder restores capacity on cancellations. Negative headroom signals an exception only. Confirm the actual capacity definition.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-binder-capacity --preset binder-capacity --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much annual written premium capacity would remain after this batch? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | cap | £5,000,000 |
| R2 | prior written | £4,600,000 |
| R3 | new business | £550,000 |
| R4 | cancellations | £70,000 |

## Worked answer

**headroom = −£80,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| net batch | new_business - cancellations | £480,000 | R3, R4 |
| after batch | prior_written + net_batch | £5,080,000 | R2, R3, R4 |
| headroom | cap - after_batch | −£80,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `binder-capacity` | new business is £550,000 | headroom = −£80,000 |
| `binder-capacity-changed` | new business becomes £420,000 | headroom = £50,000 |
| `binder-capacity-missing` | new business absent | Confirm new business in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring binder limits during monthly submissions, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring binder limits during monthly submissions](https://www.reinsured.ai/contact)
