# Aged premium bucket

MGA · Fictional example · Dataset 1.0.1

**What outstanding premium lies strictly beyond the thirty-day collection bucket?**

Age is measured from the contractual due date. Exactly thirty days is outside the older bucket. No collection action is taken.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task age-delegated-debt --preset delegated-debt --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What outstanding premium lies strictly beyond the thirty-day collection bucket? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | balance a | £9,000 |
| R2 | age a | 45 |
| R3 | balance b | £4,000 |
| R4 | age b | 31 |
| R5 | cutoff | 30 |

## Worked answer

**overdue = £13,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| old a | balance_a * int(age_a > cutoff) | £9,000 | R1, R2, R5 |
| old b | balance_b * int(age_b > cutoff) | £4,000 | R3, R4, R5 |
| overdue | old_a + old_b | £13,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. `int` counts a true condition as 1 and a false one as 0.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `delegated-debt` | age b is 31 | overdue = £13,000 |
| `delegated-debt-changed` | age b becomes 30 | overdue = £9,000 |
| `delegated-debt-missing` | age b absent | Confirm age b in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams prioritising aged debt exceptions for authorised teams, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss prioritising aged debt exceptions for authorised teams](https://www.reinsured.ai/contact)
