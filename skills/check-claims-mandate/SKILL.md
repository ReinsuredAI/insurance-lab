---
name: check-claims-mandate
description: "Claims handling mandate. Also known as handling authority, expense inclusive threshold. How many of the separate claim and single-payment mandates are exceeded? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Claims handling mandate

Use only for this question. How many of the separate claim and single-payment mandates are exceeded?

The last payment already forms part of paid indemnity. Check its cap separately. Reducing reserves cannot resolve the payment exception. No authority is granted.

## Scope and selection

Use `claims-mandate` for the original. Use `claims-mandate-changed` when reserve changes to £1,500. Use `claims-mandate-missing` when reserve is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-claims-mandate --preset claims-mandate --version 1.0.1
```

## Interpret

The original returns exit 0 and exceptions = 2. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many of the separate claim and single-payment mandates are exceeded? Check the fictional example and report any limit on the answer.
