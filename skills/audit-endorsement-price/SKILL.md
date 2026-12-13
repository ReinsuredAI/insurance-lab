---
name: audit-endorsement-price
description: "Midterm endorsement premium. Also known as additional premium, midterm limit increase, pro rata adjustment, extra premium, limit increase. What additional premium follows a midyear increase in the insured limit? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Midterm endorsement premium

Use only for this question. What additional premium follows a midyear increase in the insured limit?

Use the difference in limits at a fixed annual rate with actual remaining days on a 360-day contract. Ignore minimum charges.

## Scope and selection

Use `endorsement-price` for the original. Use `endorsement-price-changed` when new limit changes to £2,000,000. Use `endorsement-price-missing` when new limit is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-endorsement-price --preset endorsement-price --version 1.0.1
```

## Interpret

The original returns exit 0 and endorsement = £2,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What additional premium follows a midyear increase in the insured limit? Check the fictional example and report any limit on the answer.
