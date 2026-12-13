---
name: review-waiting-period
description: "Waiting period erosion. Also known as time excess, downtime days, interruption delay. How much daily interruption loss falls after the time deductible? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Waiting period erosion

Use only for this question. How much daily interruption loss falls after the time deductible?

Use whole uninterrupted days at a constant daily loss. A second outage needs a separate cause and timing review.

## Scope and selection

Use `waiting-period` for the original. Use `waiting-period-changed` when outage days changes to 3. Use `waiting-period-missing` when outage days is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task review-waiting-period --preset waiting-period --version 1.0.1
```

## Interpret

The original returns exit 0 and remaining loss = £19,200. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much daily interruption loss falls after the time deductible? Check the fictional example and report any limit on the answer.
