---
name: allocate-subscription-recovery
description: "Reinsurer subscription shares. Also known as signed recovery allocation, subscription shortfall. How much of the layer recovery is unallocated after two signed market shares? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Reinsurer subscription shares

Use only for this question. How much of the layer recovery is unallocated after two signed market shares?

Shares apply to the whole layer recovery. Do not redistribute an unsigned share. Neither collection nor creditworthiness is implied.

## Scope and selection

Use `subscription-recovery` for the original. Use `subscription-recovery-changed` when market b changes to 55%. Use `subscription-recovery-missing` when market b is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task allocate-subscription-recovery --preset subscription-recovery --version 1.0.1
```

## Interpret

The original returns exit 0 and unallocated = £50,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of the layer recovery is unallocated after two signed market shares? Check the fictional example and report any limit on the answer.
