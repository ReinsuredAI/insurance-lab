---
name: measure-site-accumulation
description: "Location accumulation. Also known as zone concentration, warehouse replacement. How far above the warehouse zone cap would the new risk take the portfolio? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Location accumulation

Use only for this question. How far above the warehouse zone cap would the new risk take the portfolio?

The old site is inside the zone total. Remove it once before adding the replacement. Confirm geocodes before grouping actual sites.

## Scope and selection

Use `site-accumulation` for the original. Use `site-accumulation-changed` when replacement site changes to £900,000. Use `site-accumulation-missing` when replacement site is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task measure-site-accumulation --preset site-accumulation --version 1.0.1
```

## Interpret

The original returns exit 0 and excess = £600,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How far above the warehouse zone cap would the new risk take the portfolio? Check the fictional example and report any limit on the answer.
