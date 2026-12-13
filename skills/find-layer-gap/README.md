# Tower continuity

Broker · Fictional example · Dataset 1.0.1

**How much uninsured vertical space lies between two adjacent layers?**

Assume the same peril, period and currency. Positive distance is a gap. A zero result does not rule out overlap or wording exclusions.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task find-layer-gap --preset layer-gap --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much uninsured vertical space lies between two adjacent layers? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | lower attach | £1,000,000 |
| R2 | lower limit | £4,000,000 |
| R3 | upper attach | £6,500,000 |

## Worked answer

**gap = £1,500,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| lower top | lower_attach + lower_limit | £5,000,000 | R1, R2 |
| gap | max(0, upper_attach - lower_top) | £1,500,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `layer-gap` | upper attach is £6,500,000 | gap = £1,500,000 |
| `layer-gap-changed` | upper attach becomes £5,000,000 | gap = £0 |
| `layer-gap-missing` | upper attach absent | Confirm upper attach in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking full placement towers against revised attachments, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking full placement towers against revised attachments](https://www.reinsured.ai/contact)
