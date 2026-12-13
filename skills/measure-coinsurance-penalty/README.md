# Underinsurance penalty

Insurer · Fictional example · Dataset 1.0.1

**How much of a partial loss is removed by the example coinsurance condition?**

Use the insured to required ratio capped at one, before deductibles. Stop if valuation dates or the contractual formula differ.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-coinsurance-penalty --preset coinsurance-penalty --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of a partial loss is removed by the example coinsurance condition? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | replacement | £1,000,000 |
| R2 | required share | 80% |
| R3 | insured | £600,000 |
| R4 | loss | £120,000 |

## Worked answer

**penalty = £30,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| required | part(replacement, required_share) | £800,000 | R1, R2 |
| scaled | pro(loss, min(insured, required), required) | £90,000 | R1, R2, R3, R4 |
| penalty | loss - scaled | £30,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `coinsurance-penalty` | insured is £600,000 | penalty = £30,000 |
| `coinsurance-penalty-changed` | insured becomes £800,000 | penalty = £0 |
| `coinsurance-penalty-missing` | insured absent | Confirm insured in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking valuation evidence against each policy condition, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking valuation evidence against each policy condition](https://www.reinsured.ai/contact)
