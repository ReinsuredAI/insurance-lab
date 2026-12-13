---
name: bridge-recovery-ledger
description: "Recoverable collections bridge. Also known as receivable roll forward, outstanding collections. What recovery balance remains after receipts, write-offs and revised estimates? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Recoverable collections bridge

Use only for this question. What recovery balance remains after receipts, write-offs and revised estimates?

Use distinct movements on one settlement currency and one reporting basis. No receivable is declared collectible. Check receipts against market references.

## Scope and selection

Use `recovery-ledger` for the original. Use `recovery-ledger-changed` when receipts changes to £600,000. Use `recovery-ledger-missing` when receipts is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task bridge-recovery-ledger --preset recovery-ledger --version 1.0.1
```

## Interpret

The original returns exit 0 and closing = £150,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What recovery balance remains after receipts, write-offs and revised estimates? Check the fictional example and report any limit on the answer.
