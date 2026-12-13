---
name: size-surplus-treaty
description: "Surplus lines capacity. Also known as line capacity, surplus sum insured. What amount of a large risk exceeds the cedent retention plus four surplus lines? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Surplus lines capacity

Use only for this question. What amount of a large risk exceeds the cedent retention plus four surplus lines?

Each surplus line equals the retention. Calculate on one insured amount. Do not assume facultative capacity for the excess.

## Scope and selection

Use `surplus-treaty` for the original. Use `surplus-treaty-changed` when risk changes to £5,000,000. Use `surplus-treaty-missing` when risk is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task size-surplus-treaty --preset surplus-treaty --version 1.0.1
```

## Interpret

The original returns exit 0 and unplaced = £1,200,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What amount of a large risk exceeds the cedent retention plus four surplus lines? Check the fictional example and report any limit on the answer.
