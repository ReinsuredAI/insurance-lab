# Case reserve movement

Insurer · Fictional example · Dataset 1.0.1

**How much did the outstanding reserve change after payments and a revised ultimate estimate?**

Closing outstanding excludes all cumulative payments. A release is negative. Do not confuse the reserve movement with the cash paid in the period.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task bridge-case-reserve --preset case-reserve --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much did the outstanding reserve change after payments and a revised ultimate estimate? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | opening outstanding | £120,000 |
| R2 | paid to date | £90,000 |
| R3 | revised ultimate | £180,000 |

## Worked answer

**reserve movement = −£30,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| closing outstanding | max(0, revised_ultimate - paid_to_date) | £90,000 | R2, R3 |
| reserve movement | closing_outstanding - opening_outstanding | −£30,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `case-reserve` | revised ultimate is £180,000 | reserve movement = −£30,000 |
| `case-reserve-changed` | revised ultimate becomes £210,000 | reserve movement = £0 |
| `case-reserve-missing` | revised ultimate absent | Confirm revised ultimate in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracing reserve adjustments to dated adjuster reports, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracing reserve adjustments to dated adjuster reports](https://www.reinsured.ai/contact)
