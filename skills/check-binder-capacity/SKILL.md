---
name: check-binder-capacity
description: "Binder capacity utilisation. Also known as annual writings, facility utilisation. How much annual written premium capacity would remain after this batch? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Binder capacity utilisation

Use only for this question. How much annual written premium capacity would remain after this batch?

The fictional binder restores capacity on cancellations. Negative headroom signals an exception only. Confirm the actual capacity definition.

## Scope and selection

Use `binder-capacity` for the original. Use `binder-capacity-changed` when new business changes to £420,000. Use `binder-capacity-missing` when new business is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-binder-capacity --preset binder-capacity --version 1.0.1
```

## Interpret

The original returns exit 0 and headroom = −£80,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much annual written premium capacity would remain after this batch? Check the fictional example and report any limit on the answer.
