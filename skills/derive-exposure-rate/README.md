# Exposure rate per thousand

Insurer · Fictional example · Dataset 1.0.1

**What is the net rate per thousand of insured value after removing the policy fee?**

The scaling factor is 100,000 pennies per £1,000. Use identical annual exposure and currency. Fee removal happens before dividing by the exposure. Do not infer an indicated price.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task derive-exposure-rate --preset exposure-rate --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What is the net rate per thousand of insured value after removing the policy fee? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | invoice | £25,400 |
| R2 | fee | £400 |
| R3 | declared | £5,000,000 |

## Worked answer

**per thousand = £5**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| risk premium | invoice - fee | £25,000 | R1, R2 |
| per thousand | pro(risk_premium, 100000, declared) | £5 | R1, R2, R3 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `exposure-rate` | fee is £400 | per thousand = £5 |
| `exposure-rate-changed` | fee becomes £1,400 | per thousand = £4.80 |
| `exposure-rate-missing` | fee absent | Confirm fee in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams comparing exposure rates across equivalent underwriting cohorts, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss comparing exposure rates across equivalent underwriting cohorts](https://www.reinsured.ai/contact)
