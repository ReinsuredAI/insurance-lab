---
name: calculate-ceding-commission
description: "Ceding commission net account. Also known as net treaty account, proportional commission. How much ceded premium remains after a fixed commission on signed premium movements? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Ceding commission net account

Use only for this question. How much ceded premium remains after a fixed commission on signed premium movements?

Use a negative return and a fixed rate on net ceded written premium. Do not combine profit commission or taxes.

## Scope and selection

Use `ceding-commission` for the original. Use `ceding-commission-changed` when commission pct changes to 0%. Use `ceding-commission-missing` when commission pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-ceding-commission --preset ceding-commission --version 1.0.1
```

## Interpret

The original returns exit 0 and net ceded = £30,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much ceded premium remains after a fixed commission on signed premium movements? Check the fictional example and report any limit on the answer.
