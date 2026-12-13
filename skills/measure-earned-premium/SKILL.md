---
name: measure-earned-premium
description: "Unearned premium reserve. Also known as unexpired policy premium, UPR, unearned portion, unexpired part, premium reserve. What portion of the written premium remains unearned at the valuation date? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Unearned premium reserve

Use only for this question. What portion of the written premium remains unearned at the valuation date?

Time is earned uniformly over a fixed 365-day term. Do not apply this illustration to seasonal earning patterns.

## Scope and selection

Use `earned-premium` for the original. Use `earned-premium-changed` when earned days changes to 365. Use `earned-premium-missing` when earned days is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-earned-premium --preset earned-premium --version 1.0.1
```

## Interpret

The original returns exit 0 and unearned = £26,500. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What portion of the written premium remains unearned at the valuation date? Check the fictional example and report any limit on the answer.
