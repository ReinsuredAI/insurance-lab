---
name: reconcile-claims-count
description: "Open claim inventory. Also known as closure counts, reopened file bridge. How many claim files are unexplained by new notices, closures and reopenings? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Open claim inventory

Use only for this question. How many claim files are unexplained by new notices, closures and reopenings?

Count a reopened file once after closure. The bridge checks totals only. Request file-level histories before attributing a discrepancy.

## Scope and selection

Use `claims-count` for the original. Use `claims-count-changed` when reported changes to 72. Use `claims-count-missing` when reported is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-claims-count --preset claims-count --version 1.0.1
```

## Interpret

The original returns exit 0 and unexplained = 3. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many claim files are unexplained by new notices, closures and reopenings? Check the fictional example and report any limit on the answer.
