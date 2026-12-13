---
name: reconcile-premium-finance
description: "Premium finance cost. Also known as instalment surcharge, payment plan. How much will the payment plan cost above the cash invoice? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Premium finance cost

Use only for this question. How much will the payment plan cost above the cash invoice?

Compare nominal totals only. Setup is outside the instalments. No APR, credit assessment or financing recommendation.

## Scope and selection

Use `premium-finance` for the original. Use `premium-finance-changed` when instalment changes to £900. Use `premium-finance-missing` when instalment is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-premium-finance --preset premium-finance --version 1.0.1
```

## Interpret

The original returns exit 0 and extra = £550. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much will the payment plan cost above the cash invoice? Check the fictional example and report any limit on the answer.
