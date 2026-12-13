# Inuring order sensitivity

Reinsurer · Fictional example · Dataset 1.0.1

**How much does the excess layer recovery change when a proportional cession responds first?**

Compare only the excess layer in two alternative orders. Never add them. Signed inuring provisions determine the real sequence.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task model-inuring-order --preset inuring-order --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much does the excess layer recovery change when a proportional cession responds first? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | gross loss | £1,200,000 |
| R2 | quota pct | 40% |
| R3 | attachment | £500,000 |
| R4 | limit | £600,000 |

## Worked answer

**difference = £380,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| before | min(limit, max(0, gross_loss - attachment)) | £600,000 | R1, R3, R4 |
| net | gross_loss - part(gross_loss, quota_pct) | £720,000 | R1, R2 |
| after | min(limit, max(0, net - attachment)) | £220,000 | R1, R2, R3, R4 |
| difference | before - after | £380,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `inuring-order` | quota pct is 40% | difference = £380,000 |
| `inuring-order-changed` | quota pct becomes 0% | difference = £0 |
| `inuring-order-missing` | quota pct absent | Confirm quota pct in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams modelling interacting treaty layers with reviewed inuring rules, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss modelling interacting treaty layers with reviewed inuring rules](https://www.reinsured.ai/contact)
