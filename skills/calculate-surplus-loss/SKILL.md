---
name: calculate-surplus-loss
description: "Surplus loss participation. Also known as surplus cession, proportional claim. What proportional loss follows the amount actually ceded on the insured risk? Use for the fictional reinsurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Surplus loss participation

Use only for this question. What proportional loss follows the amount actually ceded on the insured risk?

Use the exact ceded to insured fraction on the eligible loss. Do not reapply a monetary retention to each loss.

## Scope and selection

Use `surplus-loss` for the original. Use `surplus-loss-changed` when ceded amount changes to £0. Use `surplus-loss-missing` when ceded amount is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task calculate-surplus-loss --preset surplus-loss --version 1.0.1
```

## Interpret

The original returns exit 0 and recovery = £126,000. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> What proportional loss follows the amount actually ceded on the insured risk? Check the fictional example and report any limit on the answer.
