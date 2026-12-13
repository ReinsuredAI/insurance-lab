---
name: calculate-stop-loss
description: "Loss ratio stop loss. Also known as annual ratio protection, attachment and exit. What annual recovery lies between the specified attachment and exhaustion loss ratios? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Loss ratio stop loss

Use only for this question. What annual recovery lies between the specified attachment and exhaustion loss ratios?

Both points use the same subject earned premium. No other cover inures. Stop if the premium definition changes.

## Scope and selection

Use `stop-loss` for the original. Use `stop-loss-changed` when annual losses changes to £6,000,000. Use `stop-loss-missing` when annual losses is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-stop-loss --preset stop-loss --version 1.0.1
```

## Interpret

The original returns exit 0 and recovery = £600,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What annual recovery lies between the specified attachment and exhaustion loss ratios? Check the fictional example and report any limit on the answer.
