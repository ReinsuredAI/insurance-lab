---
name: compare-deductible-options
description: "Deductible break-even. Also known as retention trade-off, premium savings. How many identical losses exhaust the annual premium saving from a higher deductible? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Deductible break-even

Use only for this question. How many identical losses exhaust the annual premium saving from a higher deductible?

Each hypothetical loss exceeds both deductibles. Round the count upward. Ignore loss probabilities and stop before recommending an option.

## Scope and selection

Use `deductible-options` for the original. Use `deductible-options-changed` when new premium changes to £42,000. Use `deductible-options-missing` when new premium is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task compare-deductible-options --preset deductible-options --version 1.0.1
```

## Interpret

The original returns exit 0 and losses = 3. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many identical losses exhaust the annual premium saving from a higher deductible? Check the fictional example and report any limit on the answer.
