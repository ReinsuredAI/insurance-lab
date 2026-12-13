---
name: adjust-deposit-premium
description: "Minimum deposit adjustment. Also known as provisional deposit, treaty adjustment. How much additional treaty premium arises from the final subject premium declaration? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Minimum deposit adjustment

Use only for this question. How much additional treaty premium arises from the final subject premium declaration?

Remove excluded classes before calculating the adjustable premium. Apply the floor before deducting the deposit. A negative balance is an illustrative credit only.

## Scope and selection

Use `deposit-premium` for the original. Use `deposit-premium-changed` when declared changes to £7,000,000. Use `deposit-premium-missing` when declared is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task adjust-deposit-premium --preset deposit-premium --version 1.0.1
```

## Interpret

The original returns exit 0 and balance = £100,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much additional treaty premium arises from the final subject premium declaration? Check the fictional example and report any limit on the answer.
