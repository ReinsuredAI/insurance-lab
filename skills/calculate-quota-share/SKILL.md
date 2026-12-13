---
name: calculate-quota-share
description: "Quota share premium cession. Also known as cedent share, subject premium. What premium stays with the cedent after the cession and non-cedable charge? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Quota share premium cession

Use only for this question. What premium stays with the cedent after the cession and non-cedable charge?

The fixed charge stays with the cedent. Apply the treaty share only to subject premium and reconcile gross to retained plus ceded.

## Scope and selection

Use `quota-share` for the original. Use `quota-share-changed` when share pct changes to 0%. Use `quota-share-missing` when share pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-quota-share --preset quota-share --version 1.0.1
```

## Interpret

The original returns exit 0 and retained premium = £65,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What premium stays with the cedent after the cession and non-cedable charge? Check the fictional example and report any limit on the answer.
