---
name: measure-coinsurance-penalty
description: "Underinsurance penalty. Also known as average clause, insurance to value, required insurance. How much of a partial loss is removed by the example coinsurance condition? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Underinsurance penalty

Use only for this question. How much of a partial loss is removed by the example coinsurance condition?

Use the insured to required ratio capped at one, before deductibles. Stop if valuation dates or the contractual formula differ.

## Scope and selection

Use `coinsurance-penalty` for the original. Use `coinsurance-penalty-changed` when insured changes to £800,000. Use `coinsurance-penalty-missing` when insured is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-coinsurance-penalty --preset coinsurance-penalty --version 1.0.1
```

## Interpret

The original returns exit 0 and penalty = £30,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of a partial loss is removed by the example coinsurance condition? Check the fictional example and report any limit on the answer.
