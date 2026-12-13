---
name: check-split-periods
description: "Reporting cut-off allocation. Also known as next reporting period, earning cut-off, month end close. How much premium is earned after the monthly reporting cut-off? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Reporting cut-off allocation

Use only for this question. How much premium is earned after the monthly reporting cut-off?

Earn premium uniformly over inclusive day numbers on one clock. The cut-off day belongs to the current period. Do not confuse earning with a written-premium declaration.

## Scope and selection

Use `split-periods` for the original. Use `split-periods-changed` when cutoff day changes to 34. Use `split-periods-missing` when cutoff day is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-split-periods --preset split-periods --version 1.0.1
```

## Interpret

The original returns exit 0 and next period = £4,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much premium is earned after the monthly reporting cut-off? Check the fictional example and report any limit on the answer.
