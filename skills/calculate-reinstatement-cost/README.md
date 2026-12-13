# Reinstatement premium

Reinsurer · Fictional example · Dataset 1.0.1

**What additional premium follows a restoration priced pro rata by amount and time?**

One paid reinstatement at 100% cost. Round the amount stage before applying time. No automatic right to restore cover is assumed.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-reinstatement-cost --preset reinstatement-cost --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What additional premium follows a restoration priced pro rata by amount and time? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | annual premium | £120,000 |
| R2 | restored | £400,000 |
| R3 | limit | £1,000,000 |
| R4 | days left | 90 |
| R5 | year days | 360 |

## Worked answer

**time charge = £12,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| amount charge | pro(annual_premium, restored, limit) | £48,000 | R1, R2, R3 |
| time charge | pro(amount_charge, days_left, year_days) | £12,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `reinstatement-cost` | restored is £400,000 | time charge = £12,000 |
| `reinstatement-cost-changed` | restored becomes £1,000,000 | time charge = £30,000 |
| `reinstatement-cost-missing` | restored absent | Confirm restored in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking event dates, restoration rights and additional premium, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking event dates, restoration rights and additional premium](https://www.reinsured.ai/contact)
