---
name: measure-reporting-delay
description: "Claim notification lag. Also known as notification target, reporting latency. By how many days does first notification exceed the internal reporting target? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Claim notification lag

Use only for this question. By how many days does first notification exceed the internal reporting target?

Use day numbers in the same year and elapsed calendar days. This is an internal service target, never a coverage decision.

## Scope and selection

Use `reporting-delay` for the original. Use `reporting-delay-changed` when received day changes to 39. Use `reporting-delay-missing` when received day is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-reporting-delay --preset reporting-delay --version 1.0.1
```

## Interpret

The original returns exit 0 and overdue days = 12. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> By how many days does first notification exceed the internal reporting target? Check the fictional example and report any limit on the answer.
