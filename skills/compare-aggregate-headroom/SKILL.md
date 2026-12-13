---
name: compare-aggregate-headroom
description: "Shared aggregate headroom. Also known as allocated projects, blanket commitments. How much of the requested project allocation exceeds unused shared capacity? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Shared aggregate headroom

Use only for this question. How much of the requested project allocation exceeds unused shared capacity?

Assume two distinct project allocations under a hard internal aggregate. These are commitments, not incurred losses. Do not reserve capacity.

## Scope and selection

Use `aggregate-headroom` for the original. Use `aggregate-headroom-changed` when requested changes to £3,000,000. Use `aggregate-headroom-missing` when requested is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task compare-aggregate-headroom --preset aggregate-headroom --version 1.0.1
```

## Interpret

The original returns exit 0 and unfunded = £1,000,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much of the requested project allocation exceeds unused shared capacity? Check the fictional example and report any limit on the answer.
