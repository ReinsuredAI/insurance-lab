---
name: check-cancellation-reversal
description: "Cancellation reversal pair. Also known as cancelled premium reinstatement, returned premium residual. What residual premium remains after a cancellation and its reinstatement? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Cancellation reversal pair

Use only for this question. What residual premium remains after a cancellation and its reinstatement?

Both adjustments reference the same policy movement. Keep cancellation negative and do not treat the reinstatement as new business.

## Scope and selection

Use `cancellation-reversal` for the original. Use `cancellation-reversal-changed` when reinstatement changes to £4,200. Use `cancellation-reversal-missing` when reinstatement is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-cancellation-reversal --preset cancellation-reversal --version 1.0.1
```

## Interpret

The original returns exit 0 and unreversed = £300. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What residual premium remains after a cancellation and its reinstatement? Check the fictional example and report any limit on the answer.
