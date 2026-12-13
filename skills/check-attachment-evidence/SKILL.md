---
name: check-attachment-evidence
description: "Referral evidence coverage. Also known as rationale and sign-off, referral documentation. How many referral decisions lack a complete evidence pair? Use for the fictional mga example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Referral evidence coverage

Use only for this question. How many referral decisions lack a complete evidence pair?

A referral needs both rationale and sign-off for this internal check. Evidence presence alone does not confer authority.

## Scope and selection

Use `attachment-evidence` for the original. Use `attachment-evidence-changed` when both changes to 32. Use `attachment-evidence-missing` when both is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task check-attachment-evidence --preset attachment-evidence --version 1.0.1
```

## Interpret

The original returns exit 0 and incomplete = 11. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> How many referral decisions lack a complete evidence pair? Check the fictional example and report any limit on the answer.
