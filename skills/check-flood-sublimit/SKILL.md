---
name: check-flood-sublimit
description: "Flood sublimit erosion. Also known as depleted peril limit, flood aggregate, prior flood claims. What part of the new flood loss fits inside the unused annual sublimit? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Flood sublimit erosion

Use only for this question. What part of the new flood loss fits inside the unused annual sublimit?

Prior payments erode only the flood sublimit. Apply the event excess first. Stop if other sections also consume the cap.

## Scope and selection

Use `flood-sublimit` for the original. Use `flood-sublimit-changed` when prior flood changes to £300,000. Use `flood-sublimit-missing` when prior flood is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-flood-sublimit --preset flood-sublimit --version 1.0.1
```

## Interpret

The original returns exit 0 and within sublimit = £90,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What part of the new flood loss fits inside the unused annual sublimit? Check the fictional example and report any limit on the answer.
