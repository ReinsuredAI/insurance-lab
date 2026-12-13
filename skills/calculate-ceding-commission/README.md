# Ceding commission net account

Reinsurer · Fictional example · Dataset 1.0.1

**How much ceded premium remains after a fixed commission on signed premium movements?**

Use a negative return and a fixed rate on net ceded written premium. Do not combine profit commission or taxes.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-ceding-commission --preset ceding-commission --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much ceded premium remains after a fixed commission on signed premium movements? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | ceded written | £50,000 |
| R2 | ceded return | −£10,000 |
| R3 | commission pct | 25% |

## Worked answer

**net ceded = £30,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| signed | ceded_written + ceded_return | £40,000 | R1, R2 |
| commission | part(signed, commission_pct) | £10,000 | R1, R2, R3 |
| net ceded | signed - commission | £30,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `ceding-commission` | commission pct is 25% | net ceded = £30,000 |
| `ceding-commission-changed` | commission pct becomes 0% | net ceded = £40,000 |
| `ceding-commission-missing` | commission pct absent | Confirm commission pct in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling treaty commissions to successive statements, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling treaty commissions to successive statements](https://www.reinsured.ai/contact)
