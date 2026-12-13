---
name: calculate-sample-expansion
description: "Audit sample escalation. Also known as sample size, review trigger. How many more files must be reviewed after the sample breach trigger is reached? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Audit sample escalation

Use only for this question. How many more files must be reviewed after the sample breach trigger is reached?

This invented control uses a strict trigger and rounds sample size up. Sampling does not estimate customer outcomes or grant audit clearance.

## Scope and selection

Use `sample-expansion` for the original. Use `sample-expansion-changed` when defects changes to 2. Use `sample-expansion-missing` when defects is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-sample-expansion --preset sample-expansion --version 1.0.1
```

## Interpret

The original returns exit 0 and additional = 47. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many more files must be reviewed after the sample breach trigger is reached? Check the fictional example and report any limit on the answer.
