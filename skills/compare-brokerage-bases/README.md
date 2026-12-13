# Fee versus brokerage

Broker · Fictional example · Dataset 1.0.1

**How much does the illustrative fee arrangement change the total client outlay?**

Assume the net premium is available unchanged. Ignore taxes and other charges. No representation of commission entitlement is made.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task compare-brokerage-bases --preset brokerage-bases --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much does the illustrative fee arrangement change the total client outlay? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | gross | £80,000 |
| R2 | embedded pct | 15% |
| R3 | fee | £10,000 |

## Worked answer

**difference = −£2,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| embedded | part(gross, embedded_pct) | £12,000 | R1, R2 |
| net premium | gross - embedded | £68,000 | R1, R2 |
| fee option | net_premium + fee | £78,000 | R1, R2, R3 |
| difference | fee_option - gross | −£2,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `brokerage-bases` | fee is £10,000 | difference = −£2,000 |
| `brokerage-bases-changed` | fee becomes £12,000 | difference = £0 |
| `brokerage-bases-missing` | fee absent | Confirm fee in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling compensation terms with disclosure records, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling compensation terms with disclosure records](https://www.reinsured.ai/contact)
