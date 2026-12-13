---
name: measure-data-defects
description: "Unique defective rows. Also known as intersection of errors, affected records. What percentage of risk rows fail at least one of two validation checks? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Unique defective rows

Use only for this question. What percentage of risk rows fail at least one of two validation checks?

Count a row failing both checks once. Use all received rows as the denominator. The result is a defect rate, not a pricing adjustment.

## Scope and selection

Use `data-defects` for the original. Use `data-defects-changed` when both changes to 9. Use `data-defects-missing` when both is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-data-defects --preset data-defects --version 1.0.1
```

## Interpret

The original returns exit 0 and defect rate = 8.50%. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What percentage of risk rows fail at least one of two validation checks? Check the fictional example and report any limit on the answer.
