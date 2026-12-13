# Salvage recovery waterfall

Insurer · Fictional example · Dataset 1.0.1

**How much gross claim cost remains after net salvage and subrogation receipts?**

Use distinct cash receipts, with disposal cost charged once. Ignore timing and legal recoverability. Check for overlapping recoveries.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-salvage --preset salvage --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much gross claim cost remains after net salvage and subrogation receipts? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | claim paid | £85,000 |
| R2 | salvage sale | £15,000 |
| R3 | disposal cost | £3,000 |
| R4 | subrogation | £8,000 |

## Worked answer

**net cost = £65,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| net salvage | salvage_sale - disposal_cost | £12,000 | R2, R3 |
| recoveries | net_salvage + subrogation | £20,000 | R2, R3, R4 |
| net cost | claim_paid - recoveries | £65,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `salvage` | subrogation is £8,000 | net cost = £65,000 |
| `salvage-changed` | subrogation becomes £0 | net cost = £73,000 |
| `salvage-missing` | subrogation absent | Confirm subrogation in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching salvage and subrogation receipts to claim ledgers, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching salvage and subrogation receipts to claim ledgers](https://www.reinsured.ai/contact)
