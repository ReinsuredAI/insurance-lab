---
name: calculate-tiered-commission
description: "Marginal commission tiers. Also known as commission bands, incremental brokerage. How much commission accrues when only premium above the breakpoint earns the higher rate? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Marginal commission tiers

Use only for this question. How much commission accrues when only premium above the breakpoint earns the higher rate?

Use marginal bands rather than applying the highest rate to all business. No retrospective true-up is assumed.

## Scope and selection

Use `tiered-commission` for the original. Use `tiered-commission-changed` when premium changes to £100,000. Use `tiered-commission-missing` when premium is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-tiered-commission --preset tiered-commission --version 1.0.1
```

## Interpret

The original returns exit 0 and commission = £19,200. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much commission accrues when only premium above the breakpoint earns the higher rate? Check the fictional example and report any limit on the answer.
