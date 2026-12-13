---
name: age-delegated-debt
description: "Aged premium bucket. Also known as debt ageing, aged receivables. What outstanding premium lies strictly beyond the thirty-day collection bucket? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Aged premium bucket

Use only for this question. What outstanding premium lies strictly beyond the thirty-day collection bucket?

Age is measured from the contractual due date. Exactly thirty days is outside the older bucket. No collection action is taken.

## Scope and selection

Use `delegated-debt` for the original. Use `delegated-debt-changed` when age b changes to 30. Use `delegated-debt-missing` when age b is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task age-delegated-debt --preset delegated-debt --version 1.0.1
```

## Interpret

The original returns exit 0 and overdue = £13,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What outstanding premium lies strictly beyond the thirty-day collection bucket? Check the fictional example and report any limit on the answer.
