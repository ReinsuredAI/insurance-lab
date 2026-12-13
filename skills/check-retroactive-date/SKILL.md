---
name: check-retroactive-date
description: "Retroactive date gap. Also known as prior acts, retrospective continuity. How many previously included historical days fall outside the revised retroactive period? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Retroactive date gap

Use only for this question. How many previously included historical days fall outside the revised retroactive period?

Use a common day origin and identical inception. An earlier date does not remove days. Do not determine whether an actual claim attaches.

## Scope and selection

Use `retroactive-date` for the original. Use `retroactive-date-changed` when new retro day changes to 20. Use `retroactive-date-missing` when new retro day is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-retroactive-date --preset retroactive-date --version 1.0.1
```

## Interpret

The original returns exit 0 and lost days = 60. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many previously included historical days fall outside the revised retroactive period? Check the fictional example and report any limit on the answer.
