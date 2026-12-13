# Deductible break-even

Broker · Fictional example · Dataset 1.0.1

**How many identical losses exhaust the annual premium saving from a higher deductible?**

Each hypothetical loss exceeds both deductibles. Round the count upward. Ignore loss probabilities and stop before recommending an option.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task compare-deductible-options --preset deductible-options --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many identical losses exhaust the annual premium saving from a higher deductible? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | old premium | £42,000 |
| R2 | new premium | £36,000 |
| R3 | old deductible | £1,000 |
| R4 | new deductible | £3,500 |

## Worked answer

**losses = 3**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| saving | old_premium - new_premium | £6,000 | R1, R2 |
| extra per loss | new_deductible - old_deductible | £2,500 | R3, R4 |
| losses | ceildiv(saving, extra_per_loss) | 3 | R1, R2, R3, R4 |

The rule uses pennies for GBP. `ceildiv` rounds up.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `deductible-options` | new premium is £36,000 | losses = 3 |
| `deductible-options-changed` | new premium becomes £42,000 | losses = 0 |
| `deductible-options-missing` | new premium absent | Confirm new premium in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams modelling alternative structures with authorised claims histories, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss modelling alternative structures with authorised claims histories](https://www.reinsured.ai/contact)
