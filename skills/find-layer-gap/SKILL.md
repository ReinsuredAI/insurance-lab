---
name: find-layer-gap
description: "Tower continuity. Also known as vertical hole, layer discontinuity, uninsured band. How much uninsured vertical space lies between two adjacent layers? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Tower continuity

Use only for this question. How much uninsured vertical space lies between two adjacent layers?

Assume the same peril, period and currency. Positive distance is a gap. A zero result does not rule out overlap or wording exclusions.

## Scope and selection

Use `layer-gap` for the original. Use `layer-gap-changed` when upper attach changes to £5,000,000. Use `layer-gap-missing` when upper attach is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task find-layer-gap --preset layer-gap --version 1.0.1
```

## Interpret

The original returns exit 0 and gap = £1,500,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much uninsured vertical space lies between two adjacent layers? Check the fictional example and report any limit on the answer.
