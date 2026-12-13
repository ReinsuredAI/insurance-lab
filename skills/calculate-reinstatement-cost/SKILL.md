---
name: calculate-reinstatement-cost
description: "Reinstatement premium. Also known as restoration charge, amount and time. What additional premium follows a restoration priced pro rata by amount and time? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Reinstatement premium

Use only for this question. What additional premium follows a restoration priced pro rata by amount and time?

One paid reinstatement at 100% cost. Round the amount stage before applying time. No automatic right to restore cover is assumed.

## Scope and selection

Use `reinstatement-cost` for the original. Use `reinstatement-cost-changed` when restored changes to £1,000,000. Use `reinstatement-cost-missing` when restored is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-reinstatement-cost --preset reinstatement-cost --version 1.0.1
```

## Interpret

The original returns exit 0 and time charge = £12,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What additional premium follows a restoration priced pro rata by amount and time? Check the fictional example and report any limit on the answer.
