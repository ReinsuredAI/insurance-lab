---
name: erode-annual-aggregate
description: "Annual aggregate exhaustion. Also known as exhausted annual limit, aggregate cap. How much of the latest otherwise eligible recovery fails against remaining annual capacity? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Annual aggregate exhaustion

Use only for this question. How much of the latest otherwise eligible recovery fails against remaining annual capacity?

Release part of an earlier reservation before checking the new claim. Payments and remaining reservations are disjoint. No reinstatement or assumed right to collect.

## Scope and selection

Use `annual-aggregate` for the original. Use `annual-aggregate-changed` when current changes to £200,000. Use `annual-aggregate-missing` when current is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task erode-annual-aggregate --preset annual-aggregate --version 1.0.1
```

## Interpret

The original returns exit 0 and exhausted = £200,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of the latest otherwise eligible recovery fails against remaining annual capacity? Check the fictional example and report any limit on the answer.
