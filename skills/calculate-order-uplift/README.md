# Order expansion capacity

Broker · Fictional example · Dataset 1.0.1

**How much extra nominal capacity is required when a client increases its placement order?**

Percentages refer to the full programme. Deduct separately confirmed extra capacity once. Do not assume markets will participate.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-order-uplift --preset order-uplift --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much extra nominal capacity is required when a client increases its placement order? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | programme | £20,000,000 |
| R2 | old order | 70% |
| R3 | new order | 90% |
| R4 | available extra | £1,500,000 |

## Worked answer

**remaining need = £2,500,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| increment | part(programme, new_order - old_order) | £4,000,000 | R1, R2, R3 |
| remaining need | max(0, increment - available_extra) | £2,500,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `order-uplift` | new order is 90% | remaining need = £2,500,000 |
| `order-uplift-changed` | new order becomes 70% | remaining need = £0 |
| `order-uplift-missing` | new order absent | Confirm new order in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams coordinating market responses to revised orders, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss coordinating market responses to revised orders](https://www.reinsured.ai/contact)
