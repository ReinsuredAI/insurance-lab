---
name: check-risk-attaching
description: "Risks attaching versus losses occurring. Also known as underwriting year, loss occurring, inception basis. How much loss changes allocation when switching treaty year basis? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Risks attaching versus losses occurring

Use only for this question. How much loss changes allocation when switching treaty year basis?

Start is inclusive and end exclusive on one day scale. Compare alternative bases only. Signed cut-off or run-off terms may change the result.

## Scope and selection

Use `risk-attaching` for the original. Use `risk-attaching-changed` when risk start changes to 100. Use `risk-attaching-missing` when risk start is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-risk-attaching --preset risk-attaching --version 1.0.1
```

## Interpret

The original returns exit 0 and difference = £650,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much loss changes allocation when switching treaty year basis? Check the fictional example and report any limit on the answer.
