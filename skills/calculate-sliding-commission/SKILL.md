---
name: calculate-sliding-commission
description: "Sliding scale adjustment. Also known as commission points, loss sensitive commission. How many percentage points does the adjusted sliding commission move from its provisional rate? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Sliding scale adjustment

Use only for this question. How many percentage points does the adjusted sliding commission move from its provisional rate?

Move commission by half a percentage point per loss ratio point in the opposite direction. Cap and floor the resulting rate. Report changes in percentage points.

## Scope and selection

Use `sliding-commission` for the original. Use `sliding-commission-changed` when loss ratio changes to 90%. Use `sliding-commission-missing` when loss ratio is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-sliding-commission --preset sliding-commission --version 1.0.1
```

## Interpret

The original returns exit 0 and movement = 4 percentage points. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many percentage points does the adjusted sliding commission move from its provisional rate? Check the fictional example and report any limit on the answer.
