---
name: measure-tower-overlap
description: "Overlapping layer limits. Also known as double counting, shared vertical capacity, tower intersection, overlapping layers, two layers, layer duplication. How much vertical capacity has been counted twice between two quoted layers? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Overlapping layer limits

Use only for this question. How much vertical capacity has been counted twice between two quoted layers?

Intersect the vertical intervals only. Touching layers have zero overlap. No priority of response or double recovery is inferred.

## Scope and selection

Use `tower-overlap` for the original. Use `tower-overlap-changed` when b attach changes to £6,000,000. Use `tower-overlap-missing` when b attach is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-tower-overlap --preset tower-overlap --version 1.0.1
```

## Interpret

The original returns exit 0 and overlap = £1,500,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much vertical capacity has been counted twice between two quoted layers? Check the fictional example and report any limit on the answer.
