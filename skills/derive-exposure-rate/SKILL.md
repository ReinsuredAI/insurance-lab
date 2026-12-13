---
name: derive-exposure-rate
description: "Exposure rate per thousand. Also known as exposure pricing, risk premium, insurance rate. What is the net rate per thousand of insured value after removing the policy fee? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Exposure rate per thousand

Use only for this question. What is the net rate per thousand of insured value after removing the policy fee?

The scaling factor is 100,000 pennies per £1,000. Use identical annual exposure and currency. Fee removal happens before dividing by the exposure. Do not infer an indicated price.

## Scope and selection

Use `exposure-rate` for the original. Use `exposure-rate-changed` when fee changes to £1,400. Use `exposure-rate-missing` when fee is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task derive-exposure-rate --preset exposure-rate --version 1.0.1
```

## Interpret

The original returns exit 0 and per thousand = £5. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What is the net rate per thousand of insured value after removing the policy fee? Check the fictional example and report any limit on the answer.
