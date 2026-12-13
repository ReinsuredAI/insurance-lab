# Cash allocation exceptions

MGA · Fictional example · Dataset 1.0.1

**How much cash remains unidentified after matching exact premium references and refunds?**

Use one account and one currency. Do not distribute unmatched cash pro rata. Require a payment reference to clear the balance.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task match-premium-cash --preset premium-cash --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much cash remains unidentified after matching exact premium references and refunds? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | opening cash | £1,000 |
| R2 | received | £54,000 |
| R3 | allocated | £49,000 |
| R4 | returned | £2,000 |

## Worked answer

**unidentified = £4,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| available | opening_cash + received | £55,000 | R1, R2 |
| unidentified | available - allocated - returned | £4,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `premium-cash` | allocated is £49,000 | unidentified = £4,000 |
| `premium-cash-changed` | allocated becomes £53,000 | unidentified = £0 |
| `premium-cash-missing` | allocated absent | Confirm allocated in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching settlement receipts across remittance files, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching settlement receipts across remittance files](https://www.reinsured.ai/contact)
