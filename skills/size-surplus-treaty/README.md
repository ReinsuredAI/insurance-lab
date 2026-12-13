# Surplus lines capacity

Reinsurer · Fictional example · Dataset 1.0.1

**What amount of a large risk exceeds the cedent retention plus four surplus lines?**

Each surplus line equals the retention. Calculate on one insured amount. Do not assume facultative capacity for the excess.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task size-surplus-treaty --preset surplus-treaty --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What amount of a large risk exceeds the cedent retention plus four surplus lines? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | risk | £6,200,000 |
| R2 | retention | £1,000,000 |
| R3 | lines | 4 |

## Worked answer

**unplaced = £1,200,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| surplus limit | lines * retention | £4,000,000 | R2, R3 |
| above retention | max(0, risk - retention) | £5,200,000 | R1, R2 |
| unplaced | max(0, above_retention - surplus_limit) | £1,200,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `surplus-treaty` | risk is £6,200,000 | unplaced = £1,200,000 |
| `surplus-treaty-changed` | risk becomes £5,000,000 | unplaced = £0 |
| `surplus-treaty-missing` | risk absent | Confirm risk in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking surplus line usage against treaty schedules, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking surplus line usage against treaty schedules](https://www.reinsured.ai/contact)
