---
name: calculate-rate-on-line
description: "Rate on line. Also known as ROL, annual layer cost. What gross rate on line follows the annual layer premium and full limit? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Rate on line

Use only for this question. What gross rate on line follows the annual layer premium and full limit?

Both amounts are at 100% participation. The denominator is layer limit, not attachment or subject premium. Never infer adequacy.

## Scope and selection

Use `rate-on-line` for the original. Use `rate-on-line-changed` when layer premium changes to £240,000. Use `rate-on-line-missing` when layer premium is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-rate-on-line --preset rate-on-line --version 1.0.1
```

## Interpret

The original returns exit 0 and rate on line = 6%. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What gross rate on line follows the annual layer premium and full limit? Check the fictional example and report any limit on the answer.
