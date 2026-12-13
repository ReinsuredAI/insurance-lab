# Audited payroll premium

Insurer · Fictional example · Dataset 1.0.1

**Does audited payroll trigger additional premium after the minimum premium floor?**

Use one payroll class at a rate per thousand. Negative adjustments are illustrative credits only. Verify classification before combining payrolls.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-premium-audit --preset premium-audit --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> Does audited payroll trigger additional premium after the minimum premium floor? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | payroll | £840,000 |
| R2 | per mille | 15 |
| R3 | minimum | £8,000 |
| R4 | deposit | £10,000 |

## Worked answer

**adjustment = £2,600**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| audited | pro(payroll, per_mille, 1000) | £12,600 | R1, R2 |
| due | max(audited, minimum) | £12,600 | R1, R2, R3 |
| adjustment | due - deposit | £2,600 | R1, R2, R3, R4 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `premium-audit` | payroll is £840,000 | adjustment = £2,600 |
| `premium-audit-changed` | payroll becomes £400,000 | adjustment = −£2,000 |
| `premium-audit-missing` | payroll absent | Confirm payroll in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching payroll audits to policy and endorsement history, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching payroll audits to policy and endorsement history](https://www.reinsured.ai/contact)
