# Collateral haircut coverage

Reinsurer · Fictional example · Dataset 1.0.1

**What secured shortfall remains after the assumed haircut on pledged assets?**

The specimen haircut applies only to the specified securities. No legal eligibility, regulatory capital or credit opinion is given.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-collateral-gap --preset collateral-gap --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What secured shortfall remains after the assumed haircut on pledged assets? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | required | £1,500,000 |
| R2 | cash | £300,000 |
| R3 | securities | £1,250,000 |
| R4 | haircut pct | 12% |

## Worked answer

**gap = £100,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| eligible securities | securities - part(securities, haircut_pct) | £1,100,000 | R3, R4 |
| eligible | cash + eligible_securities | £1,400,000 | R2, R3, R4 |
| gap | max(0, required - eligible) | £100,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `collateral-gap` | haircut pct is 12% | gap = £100,000 |
| `collateral-gap-changed` | haircut pct becomes 4% | gap = £0 |
| `collateral-gap-missing` | haircut pct absent | Confirm haircut pct in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking collateral valuations, eligibility decisions and expiries, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking collateral valuations, eligibility decisions and expiries](https://www.reinsured.ai/contact)
