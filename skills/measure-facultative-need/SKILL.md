---
name: measure-facultative-need
description: "Facultative capacity requirement. Also known as special acceptance, additional facultative placement. How much facultative protection is still needed after automatic capacity and a confirmed special acceptance? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Facultative capacity requirement

Use only for this question. How much facultative protection is still needed after automatic capacity and a confirmed special acceptance?

Assume disjoint signed capacities on the same risk basis. Pending quotes have no value. No placement is made.

## Scope and selection

Use `facultative-need` for the original. Use `facultative-need-changed` when special changes to £2,000,000. Use `facultative-need-missing` when special is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-facultative-need --preset facultative-need --version 1.0.1
```

## Interpret

The original returns exit 0 and need = £1,500,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much facultative protection is still needed after automatic capacity and a confirmed special acceptance? Check the fictional example and report any limit on the answer.
