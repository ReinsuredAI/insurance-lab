# Unearned premium reserve

Insurer · Fictional example · Dataset 1.0.1

**What portion of the written premium remains unearned at the valuation date?**

Time is earned uniformly over a fixed 365-day term. Do not apply this illustration to seasonal earning patterns.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-earned-premium --preset earned-premium --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What portion of the written premium remains unearned at the valuation date? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | written | £36,500 |
| R2 | term days | 365 |
| R3 | earned days | 100 |

## Worked answer

**unearned = £26,500**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| unexpired days | term_days - earned_days | 265 | R2, R3 |
| unearned | pro(written, unexpired_days, term_days) | £26,500 | R1, R2, R3 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `earned-premium` | earned days is 100 | unearned = £26,500 |
| `earned-premium-changed` | earned days becomes 365 | unearned = £0 |
| `earned-premium-missing` | earned days absent | Confirm earned days in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling monthly earning schedules with policy movements, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling monthly earning schedules with policy movements](https://www.reinsured.ai/contact)
