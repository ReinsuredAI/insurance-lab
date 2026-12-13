# Surplus loss participation

Reinsurer · Fictional example · Dataset 1.0.1

**What proportional loss follows the amount actually ceded on the insured risk?**

Use the exact ceded to insured fraction on the eligible loss. Do not reapply a monetary retention to each loss.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-surplus-loss --preset surplus-loss --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What proportional loss follows the amount actually ceded on the insured risk? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | insured | £6,000,000 |
| R2 | ceded amount | £4,200,000 |
| R3 | covered loss | £180,000 |

## Worked answer

**recovery = £126,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| cession pct | rate(ceded_amount, insured) | 70% | R1, R2 |
| recovery | pro(covered_loss, ceded_amount, insured) | £126,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `pro(x, n, d)` multiplies x by n/d. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `surplus-loss` | ceded amount is £4,200,000 | recovery = £126,000 |
| `surplus-loss-changed` | ceded amount becomes £0 | recovery = £0 |
| `surplus-loss-missing` | ceded amount absent | Confirm ceded amount in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams linking original exposure cessions to later claim movements, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss linking original exposure cessions to later claim movements](https://www.reinsured.ai/contact)
