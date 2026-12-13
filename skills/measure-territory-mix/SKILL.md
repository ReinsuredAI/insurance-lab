---
name: measure-territory-mix
description: "Territorial mix cap. Also known as country concentration, domestic dilution. How much additional domestic premium would dilute the overseas share to the internal ceiling? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Territorial mix cap

Use only for this question. How much additional domestic premium would dilute the overseas share to the internal ceiling?

Keep overseas premium fixed and use positive domestic additions only. This is a mix sensitivity, never a recommendation to write business.

## Scope and selection

Use `territory-mix` for the original. Use `territory-mix-changed` when domestic changes to £900,000. Use `territory-mix-missing` when domestic is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-territory-mix --preset territory-mix --version 1.0.1
```

## Interpret

The original returns exit 0 and additional = £200,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much additional domestic premium would dilute the overseas share to the internal ceiling? Check the fictional example and report any limit on the answer.
