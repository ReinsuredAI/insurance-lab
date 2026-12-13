# Midterm endorsement premium

Broker · Fictional example · Dataset 1.0.1

**What additional premium follows a midyear increase in the insured limit?**

Use the difference in limits at a fixed annual rate with actual remaining days on a 360-day contract. Ignore minimum charges.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-endorsement-price --preset endorsement-price --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What additional premium follows a midyear increase in the insured limit? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | old limit | £2,000,000 |
| R2 | new limit | £3,000,000 |
| R3 | annual per mille | 8 |
| R4 | remaining days | 90 |
| R5 | period days | 360 |

## Worked answer

**endorsement = £2,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| added limit | new_limit - old_limit | £1,000,000 | R1, R2 |
| annual change | pro(added_limit, annual_per_mille, 1000) | £8,000 | R1, R2, R3 |
| endorsement | pro(annual_change, remaining_days, period_days) | £2,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `endorsement-price` | new limit is £3,000,000 | endorsement = £2,000 |
| `endorsement-price-changed` | new limit becomes £2,000,000 | endorsement = £0 |
| `endorsement-price-missing` | new limit absent | Confirm new limit in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling endorsement invoices to effective dates, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling endorsement invoices to effective dates](https://www.reinsured.ai/contact)
