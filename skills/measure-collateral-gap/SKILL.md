---
name: measure-collateral-gap
description: "Collateral haircut coverage. Also known as pledged assets, security requirement. What secured shortfall remains after the assumed haircut on pledged assets? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Collateral haircut coverage

Use only for this question. What secured shortfall remains after the assumed haircut on pledged assets?

The specimen haircut applies only to the specified securities. No legal eligibility, regulatory capital or credit opinion is given.

## Scope and selection

Use `collateral-gap` for the original. Use `collateral-gap-changed` when haircut pct changes to 4%. Use `collateral-gap-missing` when haircut pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-collateral-gap --preset collateral-gap --version 1.0.1
```

## Interpret

The original returns exit 0 and gap = £100,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What secured shortfall remains after the assumed haircut on pledged assets? Check the fictional example and report any limit on the answer.
