# Loss ratio stop loss

Reinsurer · Fictional example · Dataset 1.0.1

**What annual recovery lies between the specified attachment and exhaustion loss ratios?**

Both points use the same subject earned premium. No other cover inures. Stop if the premium definition changes.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-stop-loss --preset stop-loss --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What annual recovery lies between the specified attachment and exhaustion loss ratios? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | subject earned | £5,000,000 |
| R2 | annual losses | £4,600,000 |
| R3 | attach pct | 80% |
| R4 | exit pct | 100% |

## Worked answer

**recovery = £600,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| floor | part(subject_earned, attach_pct) | £4,000,000 | R1, R3 |
| ceiling | part(subject_earned, exit_pct) | £5,000,000 | R1, R4 |
| recovery | max(0, min(annual_losses, ceiling) - floor) | £600,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `stop-loss` | annual losses is £4,600,000 | recovery = £600,000 |
| `stop-loss-changed` | annual losses becomes £6,000,000 | recovery = £1,000,000 |
| `stop-loss-missing` | annual losses absent | Confirm annual losses in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching annual loss and premium bases to signed stop loss wording, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching annual loss and premium bases to signed stop loss wording](https://www.reinsured.ai/contact)
