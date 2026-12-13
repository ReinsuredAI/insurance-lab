---
name: reconcile-binder-fees
description: "Minimum service fee adjustment. Also known as service minimum, accrued charges. What shortfall to the annual delegated service fee remains after quarterly accruals? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Minimum service fee adjustment

Use only for this question. What shortfall to the annual delegated service fee remains after quarterly accruals?

The fixed annual floor replaces a lower variable fee. Deduct all prior accruals once and verify the fee period.

## Scope and selection

Use `binder-fees` for the original. Use `binder-fees-changed` when premium changes to £1,000,000. Use `binder-fees-missing` when premium is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-binder-fees --preset binder-fees --version 1.0.1
```

## Interpret

The original returns exit 0 and adjustment = £3,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What shortfall to the annual delegated service fee remains after quarterly accruals? Check the fictional example and report any limit on the answer.
