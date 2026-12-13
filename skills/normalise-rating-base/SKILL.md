---
name: normalise-rating-base
description: "Quote exposure normalisation. Also known as constant turnover, turnover constant, like for like renewal, exposure adjusted price. How far above or below the expiring price is the new quote at constant turnover? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Quote exposure normalisation

Use only for this question. How far above or below the expiring price is the new quote at constant turnover?

Assume premium scales linearly with turnover. Use equal policy periods and currencies. Minimum premiums invalidate the illustration.

## Scope and selection

Use `rating-base` for the original. Use `rating-base-changed` when renewal turnover changes to £8,000,000. Use `rating-base-missing` when renewal turnover is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task normalise-rating-base --preset rating-base --version 1.0.1
```

## Interpret

The original returns exit 0 and like for like = −£2,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How far above or below the expiring price is the new quote at constant turnover? Check the fictional example and report any limit on the answer.
