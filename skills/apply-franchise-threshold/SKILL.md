---
name: apply-franchise-threshold
description: "Franchise deductible. Also known as tipping deductible, full loss trigger. Does a franchise pay the full illustrative loss or nothing at the boundary? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Franchise deductible

Use only for this question. Does a franchise pay the full illustrative loss or nothing at the boundary?

The specimen pays the full loss strictly above the franchise. Equality fails. Never substitute an ordinary excess for this rule.

## Scope and selection

Use `franchise-threshold` for the original. Use `franchise-threshold-changed` when loss changes to £10,000. Use `franchise-threshold-missing` when loss is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task apply-franchise-threshold --preset franchise-threshold --version 1.0.1
```

## Interpret

The original returns exit 0 and eligible = £10,001. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> Does a franchise pay the full illustrative loss or nothing at the boundary? Check the fictional example and report any limit on the answer.
