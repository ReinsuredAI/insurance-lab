---
name: reconcile-carrier-remittance
description: "Carrier net remittance. Also known as net to carrier, remitted amount. What amount should be explained between gross premium and the carrier statement? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Carrier net remittance

Use only for this question. What amount should be explained between gross premium and the carrier statement?

Commission applies to net written premium and the separate fee is deductible. Do not send a payment or allocate unmatched cash.

## Scope and selection

Use `carrier-remittance` for the original. Use `carrier-remittance-changed` when reported net changes to £62,500. Use `carrier-remittance-missing` when reported net is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-carrier-remittance --preset carrier-remittance --version 1.0.1
```

## Interpret

The original returns exit 0 and shortfall = £500. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What amount should be explained between gross premium and the carrier statement? Check the fictional example and report any limit on the answer.
