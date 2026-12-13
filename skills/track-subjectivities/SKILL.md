---
name: track-subjectivities
description: "Pre-bind subjectivities. Also known as outstanding conditions, formal waiver. How many mandatory items still need clearance after overlapping approvals and waivers? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Pre-bind subjectivities

Use only for this question. How many mandatory items still need clearance after overlapping approvals and waivers?

One condition has both acceptance and a waiver. Count that condition once. Submitted evidence alone never clears a condition. No binding decision follows.

## Scope and selection

Use `subjectivities` for the original. Use `subjectivities-changed` when waivers changes to 5. Use `subjectivities-missing` when waivers is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task track-subjectivities --preset subjectivities --version 1.0.1
```

## Interpret

The original returns exit 0 and not cleared = 2. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many mandatory items still need clearance after overlapping approvals and waivers? Check the fictional example and report any limit on the answer.
