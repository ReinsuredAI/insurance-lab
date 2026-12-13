---
name: audit-premium-installments
description: "Instalment arrears. Also known as premiums overdue, overdue invoices. How much invoiced premium is past due after credits and unapplied future instalments? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Instalment arrears

Use only for this question. How much invoiced premium is past due after credits and unapplied future instalments?

Apply receipts to the oldest due amounts. Future instalments are not arrears. Never initiate collection or lapse cover.

## Scope and selection

Use `premium-installments` for the original. Use `premium-installments-changed` when receipts changes to £7,500. Use `premium-installments-missing` when receipts is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-premium-installments --preset premium-installments --version 1.0.1
```

## Interpret

The original returns exit 0 and arrears = £2,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much invoiced premium is past due after credits and unapplied future instalments? Check the fictional example and report any limit on the answer.
