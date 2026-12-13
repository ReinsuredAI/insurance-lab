---
name: apply-aggregate-deductible
description: "Annual aggregate deductible. Also known as cumulative annual deductible, incremental eligible excess. What incremental excess emerges when this batch crosses the accumulated deductible? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Annual aggregate deductible

Use only for this question. What incremental excess emerges when this batch crosses the accumulated deductible?

All losses are eligible on one annual basis. No upper limit is applied. Prior excess must not be counted twice.

## Scope and selection

Use `aggregate-deductible` for the original. Use `aggregate-deductible-changed` when batch changes to £150,000. Use `aggregate-deductible-missing` when batch is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task apply-aggregate-deductible --preset aggregate-deductible --version 1.0.1
```

## Interpret

The original returns exit 0 and increment = £110,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What incremental excess emerges when this batch crosses the accumulated deductible? Check the fictional example and report any limit on the answer.
