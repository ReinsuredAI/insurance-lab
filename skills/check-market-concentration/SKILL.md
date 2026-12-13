---
name: check-market-concentration
description: "Market group concentration. Also known as related carriers, common parent, market security mix. What share of the placement sits with two markets in one parent group? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Market group concentration

Use only for this question. What share of the placement sits with two markets in one parent group?

Assume documented common ownership and distinct signed amounts. Calculate on placed capacity. This is not a credit assessment.

## Scope and selection

Use `market-concentration` for the original. Use `market-concentration-changed` when affiliate b changes to £0. Use `market-concentration-missing` when affiliate b is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-market-concentration --preset market-concentration --version 1.0.1
```

## Interpret

The original returns exit 0 and group share = 45%. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What share of the placement sits with two markets in one parent group? Check the fictional example and report any limit on the answer.
