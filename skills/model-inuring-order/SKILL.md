---
name: model-inuring-order
description: "Inuring order sensitivity. Also known as proportional cover first, net of quota share. How much does the excess layer recovery change when a proportional cession responds first? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Inuring order sensitivity

Use only for this question. How much does the excess layer recovery change when a proportional cession responds first?

Compare only the excess layer in two alternative orders. Never add them. Signed inuring provisions determine the real sequence.

## Scope and selection

Use `inuring-order` for the original. Use `inuring-order-changed` when quota pct changes to 0%. Use `inuring-order-missing` when quota pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task model-inuring-order --preset inuring-order --version 1.0.1
```

## Interpret

The original returns exit 0 and difference = £380,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much does the excess layer recovery change when a proportional cession responds first? Check the fictional example and report any limit on the answer.
