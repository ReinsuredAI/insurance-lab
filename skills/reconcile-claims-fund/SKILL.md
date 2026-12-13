---
name: reconcile-claims-fund
description: "Claims fund replenishment. Also known as claims float, imprest top-up. What top-up would restore the fictional claims float to its target? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Claims fund replenishment

Use only for this question. What top-up would restore the fictional claims float to its target?

Use cleared cash only. Outstanding reserves do not draw on this cash float. Never instruct a transfer.

## Scope and selection

Use `claims-fund` for the original. Use `claims-fund-changed` when cash added changes to £45,000. Use `claims-fund-missing` when cash added is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-claims-fund --preset claims-fund --version 1.0.1
```

## Interpret

The original returns exit 0 and top up = £30,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What top-up would restore the fictional claims float to its target? Check the fictional example and report any limit on the answer.
