# Loss development factor

Insurer · Fictional example · Dataset 1.0.1

**What increase over the current loss is implied by the selected age-to-age factor?**

Use one positive historical cohort and apply the unrounded factor once. No tail or reserve recommendation. Keep valuation ages aligned.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-claims-development --preset claims-development --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What increase over the current loss is implied by the selected age-to-age factor? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | prior early | £400,000 |
| R2 | prior late | £500,000 |
| R3 | current early | £320,000 |

## Worked answer

**increment = £80,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| development | rate(prior_late, prior_early) | 125% | R1, R2 |
| projected | pro(current_early, prior_late, prior_early) | £400,000 | R1, R2, R3 |
| increment | projected - current_early | £80,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `pro(x, n, d)` multiplies x by n/d. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `claims-development` | current early is £320,000 | increment = £80,000 |
| `claims-development-changed` | current early becomes £0 | increment = £0 |
| `claims-development-missing` | current early absent | Confirm current early in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reviewing triangle changes and documenting selected factors, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reviewing triangle changes and documenting selected factors](https://www.reinsured.ai/contact)
