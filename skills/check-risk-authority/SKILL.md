---
name: check-risk-authority
description: "Underwriter referral threshold. Also known as net underwriting line, facultative credit. How much of the proposed line exceeds the underwriter's net authority? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Underwriter referral threshold

Use only for this question. How much of the proposed line exceeds the underwriter's net authority?

Only the specified eligible credit reduces the signed line. A zero excess does not grant authority or permit binding.

## Scope and selection

Use `risk-authority` for the original. Use `risk-authority-changed` when line pct changes to 25%. Use `risk-authority-missing` when line pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-risk-authority --preset risk-authority --version 1.0.1
```

## Interpret

The original returns exit 0 and referral excess = £200,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of the proposed line exceeds the underwriter's net authority? Check the fictional example and report any limit on the answer.
