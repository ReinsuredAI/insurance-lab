# Funds withheld roll-forward

Reinsurer · Fictional example · Dataset 1.0.1

**What withheld funds balance remains after new withholding, releases and credited interest?**

Apply one full period of simple interest to opening funds only. Exclude intraperiod interest and investment returns.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-funds-withheld --preset funds-withheld --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What withheld funds balance remains after new withholding, releases and credited interest? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | opening | £500,000 |
| R2 | additions | £120,000 |
| R3 | releases | £80,000 |
| R4 | interest pct | 4% |

## Worked answer

**closing = £560,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| interest | part(opening, interest_pct) | £20,000 | R1, R4 |
| closing | opening + additions + interest - releases | £560,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `funds-withheld` | interest pct is 4% | closing = £560,000 |
| `funds-withheld-changed` | interest pct becomes 0% | closing = £540,000 |
| `funds-withheld-missing` | interest pct absent | Confirm interest pct in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling funds withheld statements and release dates, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling funds withheld statements and release dates](https://www.reinsured.ai/contact)
