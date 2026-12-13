---
name: audit-premium-tax-base
description: "Taxable base exception. Also known as exempt premium, specimen tax charge. What charge difference follows from wrongly including exempt premium in the fictional base? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Taxable base exception

Use only for this question. What charge difference follows from wrongly including exempt premium in the fictional base?

The rate and exemption are invented for reconciliation. They convey no jurisdictional tax rule. Seek an approved tax basis for real records.

## Scope and selection

Use `premium-tax-base` for the original. Use `premium-tax-base-changed` when exempt changes to £0. Use `premium-tax-base-missing` when exempt is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-premium-tax-base --preset premium-tax-base --version 1.0.1
```

## Interpret

The original returns exit 0 and difference = £1,440. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What charge difference follows from wrongly including exempt premium in the fictional base? Check the fictional example and report any limit on the answer.
