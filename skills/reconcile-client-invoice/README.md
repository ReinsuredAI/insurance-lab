# Client invoice build-up

Broker · Fictional example · Dataset 1.0.1

**What is the unexplained difference between the broker invoice and its agreed components?**

Apply the fictional percentage charge to premium alone. The fee is outside the charge base. Apply the credit once. Do not infer tax rules or collect funds.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-client-invoice --preset client-invoice --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What is the unexplained difference between the broker invoice and its agreed components? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | premium | £70,000 |
| R2 | charge pct | 5% |
| R3 | fee | £1,500 |
| R4 | credit | £1,000 |
| R5 | billed | £74,500 |

## Worked answer

**variance = £500**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| charge | part(premium, charge_pct) | £3,500 | R1, R2 |
| before credit | premium + charge + fee | £75,000 | R1, R2, R3 |
| expected | before_credit - credit | £74,000 | R1, R2, R3, R4 |
| variance | billed - expected | £500 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `client-invoice` | billed is £74,500 | variance = £500 |
| `client-invoice-changed` | billed becomes £74,000 | variance = £0 |
| `client-invoice-missing` | billed absent | Confirm billed in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching broker statements, credit notes and carrier invoices, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching broker statements, credit notes and carrier invoices](https://www.reinsured.ai/contact)
