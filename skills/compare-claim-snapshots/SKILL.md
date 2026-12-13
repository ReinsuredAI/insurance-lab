---
name: compare-claim-snapshots
description: "Claims bordereau movement. Also known as claims movement, reserve versus cash. What portion of the change in incurred claims came from reserve movement rather than payments? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Claims bordereau movement

Use only for this question. What portion of the change in incurred claims came from reserve movement rather than payments?

Use matching claims and cumulative snapshots on one basis. Distinguish a reserve release from a negative payment.

## Scope and selection

Use `claim-snapshots` for the original. Use `claim-snapshots-changed` when current incurred changes to £205,000. Use `claim-snapshots-missing` when current incurred is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task compare-claim-snapshots --preset claim-snapshots --version 1.0.1
```

## Interpret

The original returns exit 0 and reserve change = −£10,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What portion of the change in incurred claims came from reserve movement rather than payments? Check the fictional example and report any limit on the answer.
