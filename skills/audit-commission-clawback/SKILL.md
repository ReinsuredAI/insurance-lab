---
name: audit-commission-clawback
description: "Commission clawback. Also known as refundable brokerage, protected charge. What part of the original commission would reverse on a partial cancellation? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Commission clawback

Use only for this question. What part of the original commission would reverse on a partial cancellation?

Reverse only the refundable portion at the original premium fraction. The fixed protected fee remains untouched.

## Scope and selection

Use `commission-clawback` for the original. Use `commission-clawback-changed` when return premium changes to £30,000. Use `commission-clawback-missing` when return premium is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-commission-clawback --preset commission-clawback --version 1.0.1
```

## Interpret

The original returns exit 0 and clawback = £1,680. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What part of the original commission would reverse on a partial cancellation? Check the fictional example and report any limit on the answer.
