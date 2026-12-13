# Instalment arrears

Insurer · Fictional example · Dataset 1.0.1

**How much invoiced premium is past due after credits and unapplied future instalments?**

Apply receipts to the oldest due amounts. Future instalments are not arrears. Never initiate collection or lapse cover.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-premium-installments --preset premium-installments --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much invoiced premium is past due after credits and unapplied future instalments? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | invoiced | £12,000 |
| R2 | not due | £4,000 |
| R3 | receipts | £5,500 |
| R4 | credit | £500 |

## Worked answer

**arrears = £2,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| due today | invoiced - not_due | £8,000 | R1, R2 |
| settled | receipts + credit | £6,000 | R3, R4 |
| arrears | max(0, due_today - settled) | £2,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `premium-installments` | receipts is £5,500 | arrears = £2,000 |
| `premium-installments-changed` | receipts becomes £7,500 | arrears = £0 |
| `premium-installments-missing` | receipts absent | Confirm receipts in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching incoming receipts and chasing genuine exceptions, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching incoming receipts and chasing genuine exceptions](https://www.reinsured.ai/contact)
