# Binder profit commission

MGA · Fictional example · Dataset 1.0.1

**What illustrative profit share remains after expenses, claims and prior deficit?**

Deduct the carried deficit before applying the profit percentage. Ignore release timing. Do not authorise a distribution.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-profit-share --preset profit-share --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What illustrative profit share remains after expenses, claims and prior deficit? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | earned | £400,000 |
| R2 | claims | £220,000 |
| R3 | expenses | £80,000 |
| R4 | deficit | £20,000 |
| R5 | participation | 25% |

## Worked answer

**profit share = £20,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| technical balance | earned - claims - expenses | £100,000 | R1, R2, R3 |
| distributable | max(0, technical_balance - deficit) | £80,000 | R1, R2, R3, R4 |
| profit share | part(distributable, participation) | £20,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `profit-share` | claims is £220,000 | profit share = £20,000 |
| `profit-share-changed` | claims becomes £310,000 | profit share = £0 |
| `profit-share-missing` | claims absent | Confirm claims in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking deficit carry-forward and provisional settlements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking deficit carry-forward and provisional settlements](https://www.reinsured.ai/contact)
