---
name: check-property-indexation
description: "Index-linked reinstatement value. Also known as building cost index, uplift factor. How much does the building limit move between the base and current index? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Index-linked reinstatement value

Use only for this question. How much does the building limit move between the base and current index?

Allow both upward and downward movements on the same published basis. The index points are fictional. Stop for a change of series.

## Scope and selection

Use `property-indexation` for the original. Use `property-indexation-changed` when end index changes to 120. Use `property-indexation-missing` when end index is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-property-indexation --preset property-indexation --version 1.0.1
```

## Interpret

The original returns exit 0 and movement = £96,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much does the building limit move between the base and current index? Check the fictional example and report any limit on the answer.
