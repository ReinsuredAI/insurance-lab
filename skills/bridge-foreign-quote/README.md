# Agreed exchange rate bridge

Broker · Fictional example · Dataset 1.0.1

**What part of the converted quote movement comes from the exchange rate alone?**

Use exactly the same foreign amount and two supplied fictional pence-per-unit rates. No live conversion or currency prediction.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task bridge-foreign-quote --preset foreign-quote --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What part of the converted quote movement comes from the exchange rate alone? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | foreign units | 100,000 |
| R2 | old pence | 78 |
| R3 | new pence | 81 |

## Worked answer

**fx movement = £3,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| old gbp | foreign_units * old_pence | £78,000 | R1, R2 |
| new gbp | foreign_units * new_pence | £81,000 | R1, R3 |
| fx movement | new_gbp - old_gbp | £3,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `foreign-quote` | new pence is 81 | fx movement = £3,000 |
| `foreign-quote-changed` | new pence becomes 78 | fx movement = £0 |
| `foreign-quote-missing` | new pence absent | Confirm new pence in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking approved exchange bases and quote timestamps, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking approved exchange bases and quote timestamps](https://www.reinsured.ai/contact)
