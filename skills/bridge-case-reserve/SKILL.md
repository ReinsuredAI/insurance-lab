---
name: bridge-case-reserve
description: "Case reserve movement. Also known as reserve release, revised ultimate. How much did the outstanding reserve change after payments and a revised ultimate estimate? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Case reserve movement

Use only for this question. How much did the outstanding reserve change after payments and a revised ultimate estimate?

Closing outstanding excludes all cumulative payments. A release is negative. Do not confuse the reserve movement with the cash paid in the period.

## Scope and selection

Use `case-reserve` for the original. Use `case-reserve-changed` when revised ultimate changes to £210,000. Use `case-reserve-missing` when revised ultimate is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task bridge-case-reserve --preset case-reserve --version 1.0.1
```

## Interpret

The original returns exit 0 and reserve movement = −£30,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much did the outstanding reserve change after payments and a revised ultimate estimate? Check the fictional example and report any limit on the answer.
