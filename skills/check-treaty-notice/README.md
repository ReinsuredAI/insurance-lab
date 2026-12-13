# Treaty notice trigger

Reinsurer · Fictional example · Dataset 1.0.1

**How far above the reporting point is the revised expected ultimate loss?**

The internal trigger is strictly above a fraction of attachment. Equality produces no excess. Never determine notice compliance or send a notification.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-treaty-notice --preset treaty-notice --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How far above the reporting point is the revised expected ultimate loss? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | attachment | £1,000,000 |
| R2 | notice pct | 75% |
| R3 | paid | £300,000 |
| R4 | outstanding | £520,000 |

## Worked answer

**excess = £70,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| threshold | part(attachment, notice_pct) | £750,000 | R1, R2 |
| ultimate | paid + outstanding | £820,000 | R3, R4 |
| excess | max(0, ultimate - threshold) | £70,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `treaty-notice` | outstanding is £520,000 | excess = £70,000 |
| `treaty-notice-changed` | outstanding becomes £450,000 | excess = £0 |
| `treaty-notice-missing` | outstanding absent | Confirm outstanding in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring loss movements against multiple notice requirements, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring loss movements against multiple notice requirements](https://www.reinsured.ai/contact)
