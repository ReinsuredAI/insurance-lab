# Oversubscription signing down

Broker · Fictional example · Dataset 1.0.1

**What share does follower A retain after protecting the lead and signing down the written lines?**

The lead is protected. The followers divide the residual order in proportion to their written lines. Do not scale up an underfilled order.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task scale-written-lines --preset written-lines --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What share does follower A retain after protecting the lead and signing down the written lines? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | protected | 40% |
| R2 | follow a | 45% |
| R3 | follow b | 30% |

## Worked answer

**signed a = 36%**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| remaining | 10000 - protected | 60% | R1 |
| follow pool | follow_a + follow_b | 75% | R2, R3 |
| signed a | pro(follow_a, remaining, follow_pool) | 36% | R1, R2, R3 |

One percentage point is 100 basis points. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `written-lines` | follow b is 30% | signed a = 36% |
| `written-lines-changed` | follow b becomes 15% | signed a = 45% |
| `written-lines-missing` | follow b absent | Confirm follow b in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams maintaining market-specific signing instructions and rounding exceptions, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss maintaining market-specific signing instructions and rounding exceptions](https://www.reinsured.ai/contact)
