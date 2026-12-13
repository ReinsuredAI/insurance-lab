---
name: calculate-bi-indemnity
description: "Business interruption shortfall. Also known as BI margin, saved expenses, trading interruption. What gross profit loss remains after saved costs and extra expense? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Business interruption shortfall

Use only for this question. What gross profit loss remains after saved costs and extra expense?

One affected trading period. Extra expense is assumed eligible and incremental. Do not extrapolate trends or interpret cover.

## Scope and selection

Use `bi-indemnity` for the original. Use `bi-indemnity-changed` when expense changes to £0. Use `bi-indemnity-missing` when expense is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-bi-indemnity --preset bi-indemnity --version 1.0.1
```

## Interpret

The original returns exit 0 and adjusted loss = £75,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What gross profit loss remains after saved costs and extra expense? Check the fictional example and report any limit on the answer.
