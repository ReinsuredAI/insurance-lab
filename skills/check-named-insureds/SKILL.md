---
name: check-named-insureds
description: "Named entity schedule. Also known as subsidiary list, unmatched entities. How many requested subsidiaries are missing from the revised schedule after removing duplicate rows? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Named entity schedule

Use only for this question. How many requested subsidiaries are missing from the revised schedule after removing duplicate rows?

Assume identity matching is independently established and the out-of-scope count is already deduplicated. Never invent names.

## Scope and selection

Use `named-insureds` for the original. Use `named-insureds-changed` when duplicate rows changes to 1. Use `named-insureds-missing` when duplicate rows is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-named-insureds --preset named-insureds --version 1.0.1
```

## Interpret

The original returns exit 0 and missing = 2. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many requested subsidiaries are missing from the revised schedule after removing duplicate rows? Check the fictional example and report any limit on the answer.
