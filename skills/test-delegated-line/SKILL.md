---
name: test-delegated-line
description: "Delegated line compliance. Also known as delegated authority exception, class restriction. How much of a gross written risk exceeds the lesser of the binder line and risk-class restriction? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Delegated line compliance

Use only for this question. How much of a gross written risk exceeds the lesser of the binder line and risk-class restriction?

Apply both gross caps before reinsurance. Never assume that a referral grants binding authority.

## Scope and selection

Use `delegated-line` for the original. Use `delegated-line-changed` when line pct changes to 30%. Use `delegated-line-missing` when line pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task test-delegated-line --preset delegated-line --version 1.0.1
```

## Interpret

The original returns exit 0 and overrun = £300,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of a gross written risk exceeds the lesser of the binder line and risk-class restriction? Check the fictional example and report any limit on the answer.
