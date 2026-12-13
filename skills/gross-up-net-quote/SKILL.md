---
name: gross-up-net-quote
description: "Net-to-gross quote conversion. Also known as market net, gross equivalent. What gross premium leaves the specified market net after brokerage? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Net-to-gross quote conversion

Use only for this question. What gross premium leaves the specified market net after brokerage?

Brokerage is a percentage of gross premium. Require a positive retained percentage. Do not add the brokerage rate directly to net.

## Scope and selection

Use `up-net-quote` for the original. Use `up-net-quote-changed` when brokerage pct changes to 0%. Use `up-net-quote-missing` when brokerage pct is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task gross-up-net-quote --preset up-net-quote --version 1.0.1
```

## Interpret

The original returns exit 0 and gross = £100,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What gross premium leaves the specified market net after brokerage? Check the fictional example and report any limit on the answer.
