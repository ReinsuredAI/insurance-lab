# Hours clause sensitivity

Reinsurer · Fictional example · Dataset 1.0.1

**How much loss lies in the larger of two candidate time windows?**

Losses occur at hours 0, 48 and 84. Compare two half-open 72-hour windows starting at 0 and 48. The middle loss appears in both alternatives. Never add windows or infer common cause.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-hours-window --preset hours-window --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much loss lies in the larger of two candidate time windows? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | first | £400,000 |
| R2 | middle | £600,000 |
| R3 | last | £750,000 |

## Worked answer

**largest = £1,350,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| early | first + middle | £1,000,000 | R1, R2 |
| late | middle + last | £1,350,000 | R2, R3 |
| largest | max(early, late) | £1,350,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `hours-window` | last is £750,000 | largest = £1,350,000 |
| `hours-window-changed` | last becomes £200,000 | largest = £1,000,000 |
| `hours-window-missing` | last absent | Confirm last in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reviewing event timestamps and permissible windows against wording, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reviewing event timestamps and permissible windows against wording](https://www.reinsured.ai/contact)
