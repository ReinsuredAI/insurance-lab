---
name: track-reinstatement-balance
description: "Remaining reinstatement rights. Also known as restoration entitlement, remaining reinstatements, reinstate, exhausted limit. How much of the exhausted event limit can be restored from the remaining entitlement? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Remaining reinstatement rights

Use only for this question. How much of the exhausted event limit can be restored from the remaining entitlement?

The original limit is excluded from restoration rights. Use actual prior restoration amounts and stop before charging premium.

## Scope and selection

Use `reinstatement-balance` for the original. Use `reinstatement-balance-changed` when used restoration changes to £2,000,000. Use `reinstatement-balance-missing` when used restoration is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task track-reinstatement-balance --preset reinstatement-balance --version 1.0.1
```

## Interpret

The original returns exit 0 and available = £250,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of the exhausted event limit can be restored from the remaining entitlement? Check the fictional example and report any limit on the answer.
