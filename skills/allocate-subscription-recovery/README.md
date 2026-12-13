# Reinsurer subscription shares

Reinsurer · Fictional example · Dataset 1.0.1

**How much of the layer recovery is unallocated after two signed market shares?**

Shares apply to the whole layer recovery. Do not redistribute an unsigned share. Neither collection nor creditworthiness is implied.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task allocate-subscription-recovery --preset subscription-recovery --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of the layer recovery is unallocated after two signed market shares? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | layer recovery | £1,000,000 |
| R2 | market a | 45% |
| R3 | market b | 50% |

## Worked answer

**unallocated = £50,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| allocation a | part(layer_recovery, market_a) | £450,000 | R1, R2 |
| allocation b | part(layer_recovery, market_b) | £500,000 | R1, R3 |
| unallocated | layer_recovery - allocation_a - allocation_b | £50,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `subscription-recovery` | market b is 50% | unallocated = £50,000 |
| `subscription-recovery-changed` | market b becomes 55% | unallocated = £0 |
| `subscription-recovery-missing` | market b absent | Confirm market b in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching signed participations to market recovery statements, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching signed participations to market recovery statements](https://www.reinsured.ai/contact)
