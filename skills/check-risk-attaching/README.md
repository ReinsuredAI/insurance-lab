# Risks attaching versus losses occurring

Reinsurer · Fictional example · Dataset 1.0.1

**How much loss changes allocation when switching treaty year basis?**

Start is inclusive and end exclusive on one day scale. Compare alternative bases only. Signed cut-off or run-off terms may change the result.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-risk-attaching --preset risk-attaching --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much loss changes allocation when switching treaty year basis? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | year start | 100 |
| R2 | year end | 465 |
| R3 | risk start | 80 |
| R4 | loss day | 160 |
| R5 | loss | £650,000 |

## Worked answer

**difference = £650,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| risks attaching | loss * int(year_start <= risk_start < year_end) | £0 | R1, R2, R3, R5 |
| losses occurring | loss * int(year_start <= loss_day < year_end) | £650,000 | R1, R2, R4, R5 |
| difference | losses_occurring - risks_attaching | £650,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. `int` counts a true condition as 1 and a false one as 0.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `risk-attaching` | risk start is 80 | difference = £650,000 |
| `risk-attaching-changed` | risk start becomes 100 | difference = £0 |
| `risk-attaching-missing` | risk start absent | Confirm risk start in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams allocating policy and loss dates to the correct treaty year, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss allocating policy and loss dates to the correct treaty year](https://www.reinsured.ai/contact)
