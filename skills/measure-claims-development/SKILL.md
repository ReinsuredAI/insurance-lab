---
name: measure-claims-development
description: "Loss development factor. Also known as age to age, LDF, loss projection. What increase over the current loss is implied by the selected age-to-age factor? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Loss development factor

Use only for this question. What increase over the current loss is implied by the selected age-to-age factor?

Use one positive historical cohort and apply the unrounded factor once. No tail or reserve recommendation. Keep valuation ages aligned.

## Scope and selection

Use `claims-development` for the original. Use `claims-development-changed` when current early changes to £0. Use `claims-development-missing` when current early is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-claims-development --preset claims-development --version 1.0.1
```

## Interpret

The original returns exit 0 and increment = £80,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What increase over the current loss is implied by the selected age-to-age factor? Check the fictional example and report any limit on the answer.
