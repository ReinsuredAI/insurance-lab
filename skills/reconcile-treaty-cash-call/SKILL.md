---
name: reconcile-treaty-cash-call
description: "Treaty cash call threshold. Also known as cash loss advice, ceded paid. What unadvanced balance qualifies under a full-balance cash call trigger? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Treaty cash call threshold

Use only for this question. What unadvanced balance qualifies under a full-balance cash call trigger?

When the net balance strictly exceeds the trigger, the entire unadvanced amount qualifies under this example. Exclude reserves. Never make a demand or transfer.

## Scope and selection

Use `treaty-cash-call` for the original. Use `treaty-cash-call-changed` when advanced changes to £350,000. Use `treaty-cash-call-missing` when advanced is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-treaty-cash-call --preset treaty-cash-call --version 1.0.1
```

## Interpret

The original returns exit 0 and qualifying balance = £450,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What unadvanced balance qualifies under a full-balance cash call trigger? Check the fictional example and report any limit on the answer.
