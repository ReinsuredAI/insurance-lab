# Recoverable collections bridge

Reinsurer · Fictional example · Dataset 1.0.1

**What recovery balance remains after receipts, write-offs and revised estimates?**

Use distinct movements on one settlement currency and one reporting basis. No receivable is declared collectible. Check receipts against market references.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task bridge-recovery-ledger --preset recovery-ledger --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What recovery balance remains after receipts, write-offs and revised estimates? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | opening | £500,000 |
| R2 | new recoverable | £180,000 |
| R3 | estimate change | −£30,000 |
| R4 | receipts | £450,000 |
| R5 | write off | £50,000 |

## Worked answer

**closing = £150,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| before cash | opening + new_recoverable + estimate_change | £650,000 | R1, R2, R3 |
| after cash | before_cash - receipts | £200,000 | R1, R2, R3, R4 |
| closing | after_cash - write_off | £150,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `recovery-ledger` | receipts is £450,000 | closing = £150,000 |
| `recovery-ledger-changed` | receipts becomes £600,000 | closing = £0 |
| `recovery-ledger-missing` | receipts absent | Confirm receipts in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching recovery statements, receipts and disputed balances, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching recovery statements, receipts and disputed balances](https://www.reinsured.ai/contact)
