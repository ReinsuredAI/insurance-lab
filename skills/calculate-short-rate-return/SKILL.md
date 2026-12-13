---
name: calculate-short-rate-return
description: "Short-rate cancellation. Also known as short-period return, retained cancellation charge, short rate charge, retained premium. What return premium remains after a short-rate deduction on unearned premium? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Short-rate cancellation

Use only for this question. What return premium remains after a short-rate deduction on unearned premium?

Deduct a flat charge on unearned premium only. No tax, fees or minimum retained premium. Check the signed cancellation table first.

## Scope and selection

Use `short-rate-return` for the original. Use `short-rate-return-changed` when charge pct changes to 0%. Use `short-rate-return-missing` when charge pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-short-rate-return --preset short-rate-return --version 1.0.1
```

## Interpret

The original returns exit 0 and return premium = £9,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What return premium remains after a short-rate deduction on unearned premium? Check the fictional example and report any limit on the answer.
