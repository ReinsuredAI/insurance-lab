# Delegated line compliance

MGA · Fictional example · Dataset 1.0.1

**How much of a gross written risk exceeds the lesser of the binder line and risk-class restriction?**

Apply both gross caps before reinsurance. Never assume that a referral grants binding authority.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task test-delegated-line --preset delegated-line --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of a gross written risk exceeds the lesser of the binder line and risk-class restriction? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | binder max | £3,000,000 |
| R2 | class max | £1,800,000 |
| R3 | gross | £6,000,000 |
| R4 | line pct | 35% |

## Worked answer

**overrun = £300,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| effective cap | min(binder_max, class_max) | £1,800,000 | R1, R2 |
| line | part(gross, line_pct) | £2,100,000 | R3, R4 |
| overrun | max(0, line - effective_cap) | £300,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `delegated-line` | line pct is 35% | overrun = £300,000 |
| `delegated-line-changed` | line pct becomes 30% | overrun = £0 |
| `delegated-line-missing` | line pct absent | Confirm line pct in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking delegated limits against class and territory restrictions, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking delegated limits against class and territory restrictions](https://www.reinsured.ai/contact)
