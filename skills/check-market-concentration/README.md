# Market group concentration

Broker · Fictional example · Dataset 1.0.1

**What share of the placement sits with two markets in one parent group?**

Assume documented common ownership and distinct signed amounts. Calculate on placed capacity. This is not a credit assessment.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-market-concentration --preset market-concentration --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What share of the placement sits with two markets in one parent group? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | affiliate a | £3,000,000 |
| R2 | affiliate b | £1,500,000 |
| R3 | other capacity | £5,500,000 |

## Worked answer

**group share = 45%**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| group capacity | affiliate_a + affiliate_b | £4,500,000 | R1, R2 |
| total | group_capacity + other_capacity | £10,000,000 | R1, R2, R3 |
| group share | rate(group_capacity, total) | 45% | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `market-concentration` | affiliate b is £1,500,000 | group share = 45% |
| `market-concentration-changed` | affiliate b becomes £0 | group share = 35.29% |
| `market-concentration-missing` | affiliate b absent | Confirm affiliate b in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring counterparty group exposure across placements, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring counterparty group exposure across placements](https://www.reinsured.ai/contact)
