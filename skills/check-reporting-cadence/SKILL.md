---
name: check-reporting-cadence
description: "Bordereau reporting cadence. Also known as return count, replaced bordereaux. How many reporting periods still lack an accepted file or valid nil return? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Bordereau reporting cadence

Use only for this question. How many reporting periods still lack an accepted file or valid nil return?

Current files refer to distinct periods. A nil return covers a separate period. Only current files can be rejected. Verify the month identifiers before escalation.

## Scope and selection

Use `reporting-cadence` for the original. Use `reporting-cadence-changed` when rejected changes to 0. Use `reporting-cadence-missing` when rejected is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-reporting-cadence --preset reporting-cadence --version 1.0.1
```

## Interpret

The original returns exit 0 and missing periods = 1. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many reporting periods still lack an accepted file or valid nil return? Check the fictional example and report any limit on the answer.
