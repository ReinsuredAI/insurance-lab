---
name: reconcile-client-invoice
description: "Client invoice build-up. Also known as invoice variance, credit note. What is the unexplained difference between the broker invoice and its agreed components? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Client invoice build-up

Use only for this question. What is the unexplained difference between the broker invoice and its agreed components?

Apply the fictional percentage charge to premium alone. The fee is outside the charge base. Apply the credit once. Do not infer tax rules or collect funds.

## Scope and selection

Use `client-invoice` for the original. Use `client-invoice-changed` when billed changes to £74,000. Use `client-invoice-missing` when billed is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-client-invoice --preset client-invoice --version 1.0.1
```

## Interpret

The original returns exit 0 and variance = £500. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What is the unexplained difference between the broker invoice and its agreed components? Check the fictional example and report any limit on the answer.
