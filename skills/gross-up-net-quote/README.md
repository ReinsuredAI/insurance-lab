# Net-to-gross quote conversion

Broker · Fictional example · Dataset 1.0.1

**What gross premium leaves the specified market net after brokerage?**

Brokerage is a percentage of gross premium. Require a positive retained percentage. Do not add the brokerage rate directly to net.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task gross-up-net-quote --preset up-net-quote --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What gross premium leaves the specified market net after brokerage? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | market net | £85,000 |
| R2 | brokerage pct | 15% |

## Worked answer

**gross = £100,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| kept share | 10000 - brokerage_pct | 85% | R2 |
| gross | pro(market_net, 10000, kept_share) | £100,000 | R1, R2 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `up-net-quote` | brokerage pct is 15% | gross = £100,000 |
| `up-net-quote-changed` | brokerage pct becomes 0% | gross = £85,000 |
| `up-net-quote-missing` | brokerage pct absent | Confirm brokerage pct in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams standardising broker and carrier quote bases, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss standardising broker and carrier quote bases](https://www.reinsured.ai/contact)
