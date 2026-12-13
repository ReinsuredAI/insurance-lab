---
name: reconcile-funds-withheld
description: "Funds withheld roll-forward. Also known as withheld balance, fund interest. What withheld funds balance remains after new withholding, releases and credited interest? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Funds withheld roll-forward

Use only for this question. What withheld funds balance remains after new withholding, releases and credited interest?

Apply one full period of simple interest to opening funds only. Exclude intraperiod interest and investment returns.

## Scope and selection

Use `funds-withheld` for the original. Use `funds-withheld-changed` when interest pct changes to 0%. Use `funds-withheld-missing` when interest pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-funds-withheld --preset funds-withheld --version 1.0.1
```

## Interpret

The original returns exit 0 and closing = £560,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What withheld funds balance remains after new withholding, releases and credited interest? Check the fictional example and report any limit on the answer.
