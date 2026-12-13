---
name: reconcile-premium-audit
description: "Audited payroll premium. Also known as wage declaration, premium true-up. Does audited payroll trigger additional premium after the minimum premium floor? Use for the fictional insurer example and its changed or missing variant. Decline real records, decisions and unrelated methods."
metadata:
  version: "1.0.1"
---

# Audited payroll premium

Use only for this question. Does audited payroll trigger additional premium after the minimum premium floor?

Use one payroll class at a rate per thousand. Negative adjustments are illustrative credits only. Verify classification before combining payrolls.

## Scope and selection

Use `premium-audit` for the original. Use `premium-audit-changed` when payroll changes to £400,000. Use `premium-audit-missing` when payroll is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals 1.0.1. Run the command with only a listed preset. No other arguments are needed.

```sh
python3 -I -S scripts/lab.py --task reconcile-premium-audit --preset premium-audit --version 1.0.1
```

## Interpret

The original returns exit 0 and adjustment = £2,600. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> Does audited payroll trigger additional premium after the minimum premium floor? Check the fictional example and report any limit on the answer.
