---
name: reconcile-signed-lines
description: "Signed placement share. Also known as signed order, line shortfall. How much of the order remains unplaced after final signed lines? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Signed placement share

Use only for this question. How much of the order remains unplaced after final signed lines?

Use signed shares of the whole risk. A negative gap indicates oversigning. Never normalise lines or confirm placement automatically.

## Scope and selection

Use `signed-lines` for the original. Use `signed-lines-changed` when follow b changes to 25%. Use `signed-lines-missing` when follow b is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-signed-lines --preset signed-lines --version 1.0.1
```

## Interpret

The original returns exit 0 and gap = 5%. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of the order remains unplaced after final signed lines? Check the fictional example and report any limit on the answer.
