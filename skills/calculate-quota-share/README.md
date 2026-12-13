# Quota share premium cession

Reinsurer · Fictional example · Dataset 1.0.1

**What premium stays with the cedent after the cession and non-cedable charge?**

The fixed charge stays with the cedent. Apply the treaty share only to subject premium and reconcile gross to retained plus ceded.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-quota-share --preset quota-share --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What premium stays with the cedent after the cession and non-cedable charge? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | gross | £105,000 |
| R2 | charge | £5,000 |
| R3 | share pct | 40% |

## Worked answer

**retained premium = £65,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| subject | gross - charge | £100,000 | R1, R2 |
| ceded | part(subject, share_pct) | £40,000 | R1, R2, R3 |
| retained premium | gross - ceded | £65,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `quota-share` | share pct is 40% | retained premium = £65,000 |
| `quota-share-changed` | share pct becomes 0% | retained premium = £105,000 |
| `quota-share-missing` | share pct absent | Confirm share pct in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams mapping eligible premium and retention across treaty accounts, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss mapping eligible premium and retention across treaty accounts](https://www.reinsured.ai/contact)
