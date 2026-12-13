---
name: check-tail-period
description: "Extended reporting deadline. Also known as extended reporting period, run-off notice. How late is notice under the specimen discovery and extended reporting deadlines? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Extended reporting deadline

Use only for this question. How late is notice under the specimen discovery and extended reporting deadlines?

Both deadlines apply with the last day included. Discovery occurs during the extension. No conclusion about the underlying incident or reporting rights.

## Scope and selection

Use `tail-period` for the original. Use `tail-period-changed` when notice day changes to 174. Use `tail-period-missing` when notice day is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-tail-period --preset tail-period --version 1.0.1
```

## Interpret

The original returns exit 0 and late days = 16. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How late is notice under the specimen discovery and extended reporting deadlines? Check the fictional example and report any limit on the answer.
