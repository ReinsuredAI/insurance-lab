---
name: audit-binder-dates
description: "Binder expiry run-off. Also known as policy end date, binder tail. How many policy days extend past the permitted run-off horizon? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Binder expiry run-off

Use only for this question. How many policy days extend past the permitted run-off horizon?

Day numbers share a common origin. A policy incepting before expiry can still overrun the agreed run-off. Do not cancel a policy.

## Scope and selection

Use `binder-dates` for the original. Use `binder-dates-changed` when duration days changes to 105. Use `binder-dates-missing` when duration days is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-binder-dates --preset binder-dates --version 1.0.1
```

## Interpret

The original returns exit 0 and outside days = 15. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many policy days extend past the permitted run-off horizon? Check the fictional example and report any limit on the answer.
