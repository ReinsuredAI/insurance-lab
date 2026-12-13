---
name: calculate-profit-share
description: "Binder profit commission. Also known as deficit carry forward, profit participation. What illustrative profit share remains after expenses, claims and prior deficit? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Binder profit commission

Use only for this question. What illustrative profit share remains after expenses, claims and prior deficit?

Deduct the carried deficit before applying the profit percentage. Ignore release timing. Do not authorise a distribution.

## Scope and selection

Use `profit-share` for the original. Use `profit-share-changed` when claims changes to £310,000. Use `profit-share-missing` when claims is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-profit-share --preset profit-share --version 1.0.1
```

## Interpret

The original returns exit 0 and profit share = £20,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What illustrative profit share remains after expenses, claims and prior deficit? Check the fictional example and report any limit on the answer.
