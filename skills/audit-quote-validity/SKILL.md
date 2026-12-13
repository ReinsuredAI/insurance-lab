---
name: audit-quote-validity
description: "Quote validity window. Also known as market quote expiry, bind date, extension request. How many days does the requested binding date exceed the shorter of the quote and capacity hold? Use for the fictional broker example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Quote validity window

Use only for this question. How many days does the requested binding date exceed the shorter of the quote and capacity hold?

The quote and a separate market capacity hold are both required through the binding day. Use elapsed days in one year. Seek confirmation of any extension.

## Scope and selection

Use `quote-validity` for the original. Use `quote-validity-changed` when bind day changes to 119. Use `quote-validity-missing` when bind day is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task audit-quote-validity --preset quote-validity --version 1.0.1
```

## Interpret

The original returns exit 0 and extension days = 6. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many days does the requested binding date exceed the shorter of the quote and capacity hold? Check the fictional example and report any limit on the answer.
