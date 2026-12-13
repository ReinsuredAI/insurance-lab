---
name: audit-endorsement-sequence
description: "Endorsement sequence holes. Also known as revision gaps, missing sequence numbers. How many sequence positions are missing between the first and last endorsement numbers? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Endorsement sequence holes

Use only for this question. How many sequence positions are missing between the first and last endorsement numbers?

All observed numbers lie within the interval. Repeated versions occupy one position. Count gaps without inferring which revision is effective.

## Scope and selection

Use `endorsement-sequence` for the original. Use `endorsement-sequence-changed` when duplicates changes to 0. Use `endorsement-sequence-missing` when duplicates is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-endorsement-sequence --preset endorsement-sequence --version 1.0.1
```

## Interpret

The original returns exit 0 and missing = 2. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many sequence positions are missing between the first and last endorsement numbers? Check the fictional example and report any limit on the answer.
