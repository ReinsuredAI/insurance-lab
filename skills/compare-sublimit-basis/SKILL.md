---
name: compare-sublimit-basis
description: "Per-location versus blanket sublimits. Also known as pooled limits, location caps. How much more of a two-site loss fits under the quoted blanket wording? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Per-location versus blanket sublimits

Use only for this question. How much more of a two-site loss fits under the quoted blanket wording?

Both locations are assumed eligible under one event. Apply the stated caps only. Signed wording and other constraints require separate review.

## Scope and selection

Use `sublimit-basis` for the original. Use `sublimit-basis-changed` when site b changes to £100,000. Use `sublimit-basis-missing` when site b is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task compare-sublimit-basis --preset sublimit-basis --version 1.0.1
```

## Interpret

The original returns exit 0 and difference = £60,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much more of a two-site loss fits under the quoted blanket wording? Check the fictional example and report any limit on the answer.
