---
name: allocate-panel-rounding
description: "Capacity panel rounding residual. Also known as penny imbalance, allocation rounding. What rounding residual remains for the designated balancing market? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Capacity panel rounding residual

Use only for this question. What rounding residual remains for the designated balancing market?

Round each of three shares independently to pennies. Their shares total 100%. Show any residual separately and obtain balancing instructions.

## Scope and selection

Use `panel-rounding` for the original. Use `panel-rounding-changed` when premium changes to £100. Use `panel-rounding-missing` when premium is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task allocate-panel-rounding --preset panel-rounding --version 1.0.1
```

## Interpret

The original returns exit 0 and residual = £0.01. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What rounding residual remains for the designated balancing market? Check the fictional example and report any limit on the answer.
