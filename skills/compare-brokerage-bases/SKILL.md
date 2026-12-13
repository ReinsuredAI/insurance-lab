---
name: compare-brokerage-bases
description: "Fee versus brokerage. Also known as cash fee, embedded commission. How much does the illustrative fee arrangement change the total client outlay? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Fee versus brokerage

Use only for this question. How much does the illustrative fee arrangement change the total client outlay?

Assume the net premium is available unchanged. Ignore taxes and other charges. No representation of commission entitlement is made.

## Scope and selection

Use `brokerage-bases` for the original. Use `brokerage-bases-changed` when fee changes to £12,000. Use `brokerage-bases-missing` when fee is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task compare-brokerage-bases --preset brokerage-bases --version 1.0.1
```

## Interpret

The original returns exit 0 and difference = −£2,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How much does the illustrative fee arrangement change the total client outlay? Check the fictional example and report any limit on the answer.
