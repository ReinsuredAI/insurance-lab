---
name: bridge-foreign-quote
description: "Agreed exchange rate bridge. Also known as currency conversion, FX impact. What part of the converted quote movement comes from the exchange rate alone? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Agreed exchange rate bridge

Use only for this question. What part of the converted quote movement comes from the exchange rate alone?

Use exactly the same foreign amount and two supplied fictional pence-per-unit rates. No live conversion or currency prediction.

## Scope and selection

Use `foreign-quote` for the original. Use `foreign-quote-changed` when new pence changes to 78. Use `foreign-quote-missing` when new pence is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task bridge-foreign-quote --preset foreign-quote --version 1.0.1
```

## Interpret

The original returns exit 0 and fx movement = £3,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What part of the converted quote movement comes from the exchange rate alone? Check the fictional example and report any limit on the answer.
