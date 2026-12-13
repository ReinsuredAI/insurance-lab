---
name: measure-hours-window
description: "Hours clause sensitivity. Also known as 72 hour event, rolling window. How much loss lies in the larger of two candidate time windows? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Hours clause sensitivity

Use only for this question. How much loss lies in the larger of two candidate time windows?

Losses occur at hours 0, 48 and 84. Compare two half-open 72-hour windows starting at 0 and 48. The middle loss appears in both alternatives. Never add windows or infer common cause.

## Scope and selection

Use `hours-window` for the original. Use `hours-window-changed` when last changes to £200,000. Use `hours-window-missing` when last is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-hours-window --preset hours-window --version 1.0.1
```

## Interpret

The original returns exit 0 and largest = £1,350,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much loss lies in the larger of two candidate time windows? Check the fictional example and report any limit on the answer.
