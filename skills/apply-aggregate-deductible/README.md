# Annual aggregate deductible

Reinsurer · Fictional example · Dataset 1.0.1

**What incremental excess emerges when this batch crosses the accumulated deductible?**

All losses are eligible on one annual basis. No upper limit is applied. Prior excess must not be counted twice.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task apply-aggregate-deductible --preset aggregate-deductible --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What incremental excess emerges when this batch crosses the accumulated deductible? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | prior eligible | £850,000 |
| R2 | batch | £260,000 |
| R3 | deductible | £1,000,000 |

## Worked answer

**increment = £110,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| prior above | max(0, prior_eligible - deductible) | £0 | R1, R3 |
| new above | max(0, prior_eligible + batch - deductible) | £110,000 | R1, R2, R3 |
| increment | new_above - prior_above | £110,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `aggregate-deductible` | batch is £260,000 | increment = £110,000 |
| `aggregate-deductible-changed` | batch becomes £150,000 | increment = £0 |
| `aggregate-deductible-missing` | batch absent | Confirm batch in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams maintaining an auditable deductible ledger across periods, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss maintaining an auditable deductible ledger across periods](https://www.reinsured.ai/contact)
