# Premium finance cost

Broker · Fictional example · Dataset 1.0.1

**How much will the payment plan cost above the cash invoice?**

Compare nominal totals only. Setup is outside the instalments. No APR, credit assessment or financing recommendation.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-premium-finance --preset premium-finance --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much will the payment plan cost above the cash invoice? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | cash price | £12,000 |
| R2 | deposit | £3,000 |
| R3 | payments | 10 |
| R4 | instalment | £950 |
| R5 | setup fee | £50 |

## Worked answer

**extra = £550**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| repayments | payments * instalment | £9,500 | R3, R4 |
| plan total | deposit + repayments + setup_fee | £12,550 | R2, R3, R4, R5 |
| extra | plan_total - cash_price | £550 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `premium-finance` | instalment is £950 | extra = £550 |
| `premium-finance-changed` | instalment becomes £900 | extra = £50 |
| `premium-finance-missing` | instalment absent | Confirm instalment in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking payment schedules against revised client invoices, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking payment schedules against revised client invoices](https://www.reinsured.ai/contact)
