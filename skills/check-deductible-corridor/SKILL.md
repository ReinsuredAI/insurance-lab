---
name: check-deductible-corridor
description: "Percentage deductible corridor. Also known as minimum and maximum excess, variable deductible. What deductible applies when the percentage has a floor and ceiling? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Percentage deductible corridor

Use only for this question. What deductible applies when the percentage has a floor and ceiling?

The percentage uses the insured value, not the loss. Confirm the exposure base before applying the corridor.

## Scope and selection

Use `deductible-corridor` for the original. Use `deductible-corridor-changed` when insured value changes to £2,000,000. Use `deductible-corridor-missing` when insured value is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-deductible-corridor --preset deductible-corridor --version 1.0.1
```

## Interpret

The original returns exit 0 and deductible = £10,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What deductible applies when the percentage has a floor and ceiling? Check the fictional example and report any limit on the answer.
