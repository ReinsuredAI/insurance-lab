# Claim frequency and severity

Insurer · Fictional example · Dataset 1.0.1

**What is the observed claim cost per insured year for this exposure cohort?**

Use a positive exposure and a fixed count including zero-cost claims. No credibility adjustment, trend or forecast is assumed.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-frequency-severity --preset frequency-severity --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What is the observed claim cost per insured year for this exposure cohort? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | insured years | 500 |
| R2 | claim count | 20 |
| R3 | incurred | £150,000 |

## Worked answer

**cost per year = £300**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| claim frequency | rate(claim_count, insured_years) | 4% | R1, R2 |
| mean severity | pro(incurred, 1, claim_count) | £7,500 | R2, R3 |
| cost per year | pro(incurred, 1, insured_years) | £300 | R1, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `pro(x, n, d)` multiplies x by n/d. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `frequency-severity` | incurred is £150,000 | cost per year = £300 |
| `frequency-severity-changed` | incurred becomes £0 | cost per year = £0 |
| `frequency-severity-missing` | incurred absent | Confirm incurred in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring changing claim mix and exposure quality, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring changing claim mix and exposure quality](https://www.reinsured.ai/contact)
