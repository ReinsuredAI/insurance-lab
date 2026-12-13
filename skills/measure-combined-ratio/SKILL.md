---
name: measure-combined-ratio
description: "Combined ratio bridge. Also known as loss and expense ratios, underwriting margin. What combined ratio results from losses and separately measured acquisition and operating costs? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Combined ratio bridge

Use only for this question. What combined ratio results from losses and separately measured acquisition and operating costs?

Every component uses the same earned premium denominator. Exclude investment income. Do not combine mismatched accounting bases.

## Scope and selection

Use `combined-ratio` for the original. Use `combined-ratio-changed` when acquisition changes to £140,000. Use `combined-ratio-missing` when acquisition is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-combined-ratio --preset combined-ratio --version 1.0.1
```

## Interpret

The original returns exit 0 and combined = 96%. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What combined ratio results from losses and separately measured acquisition and operating costs? Check the fictional example and report any limit on the answer.
