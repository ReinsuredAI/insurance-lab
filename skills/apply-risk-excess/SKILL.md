---
name: apply-risk-excess
description: "Per-risk excess recoveries. Also known as separate risk retention, risk XL. How do two insured risks respond to a separate retention on each risk? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Per-risk excess recoveries

Use only for this question. How do two insured risks respond to a separate retention on each risk?

Each loss belongs to a different verified risk with its own limit. Do not group by event or infer risk identity.

## Scope and selection

Use `risk-excess` for the original. Use `risk-excess-changed` when risk b changes to £400,000. Use `risk-excess-missing` when risk b is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task apply-risk-excess --preset risk-excess --version 1.0.1
```

## Interpret

The original returns exit 0 and combined = £400,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How do two insured risks respond to a separate retention on each risk? Check the fictional example and report any limit on the answer.
