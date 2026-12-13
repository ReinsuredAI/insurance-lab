# Quote exposure normalisation

Broker · Fictional example · Dataset 1.0.1

**How far above or below the expiring price is the new quote at constant turnover?**

Assume premium scales linearly with turnover. Use equal policy periods and currencies. Minimum premiums invalidate the illustration.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task normalise-rating-base --preset rating-base --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How far above or below the expiring price is the new quote at constant turnover? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | quote | £60,000 |
| R2 | expiring turnover | £8,000,000 |
| R3 | renewal turnover | £10,000,000 |
| R4 | expiring cost | £50,000 |

## Worked answer

**like for like = −£2,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| normalised | pro(quote, expiring_turnover, renewal_turnover) | £48,000 | R1, R2, R3 |
| like for like | normalised - expiring_cost | −£2,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `rating-base` | renewal turnover is £10,000,000 | like for like = −£2,000 |
| `rating-base-changed` | renewal turnover becomes £8,000,000 | like for like = £10,000 |
| `rating-base-missing` | renewal turnover absent | Confirm renewal turnover in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams separating rate and exposure movement across renewals, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss separating rate and exposure movement across renewals](https://www.reinsured.ai/contact)
