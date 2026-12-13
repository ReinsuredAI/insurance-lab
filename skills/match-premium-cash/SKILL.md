---
name: match-premium-cash
description: "Cash allocation exceptions. Also known as unapplied receipt, unmatched premium reference. How much cash remains unidentified after matching exact premium references and refunds? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Cash allocation exceptions

Use only for this question. How much cash remains unidentified after matching exact premium references and refunds?

Use one account and one currency. Do not distribute unmatched cash pro rata. Require a payment reference to clear the balance.

## Scope and selection

Use `premium-cash` for the original. Use `premium-cash-changed` when allocated changes to £53,000. Use `premium-cash-missing` when allocated is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task match-premium-cash --preset premium-cash --version 1.0.1
```

## Interpret

The original returns exit 0 and unidentified = £4,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much cash remains unidentified after matching exact premium references and refunds? Check the fictional example and report any limit on the answer.
