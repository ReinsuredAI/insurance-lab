# Rate on line

Reinsurer · Fictional example · Dataset 1.0.1

**What gross rate on line follows the annual layer premium and full limit?**

Both amounts are at 100% participation. The denominator is layer limit, not attachment or subject premium. Never infer adequacy.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-rate-on-line --preset rate-on-line --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What gross rate on line follows the annual layer premium and full limit? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | layer premium | £180,000 |
| R2 | limit | £3,000,000 |

## Worked answer

**rate on line = 6%**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| rate on line | rate(layer_premium, limit) | 6% | R1, R2 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `rate(x, d)` returns the ratio in basis points. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `rate-on-line` | layer premium is £180,000 | rate on line = 6% |
| `rate-on-line-changed` | layer premium becomes £240,000 | rate on line = 8% |
| `rate-on-line-missing` | layer premium absent | Confirm layer premium in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams comparing like-for-like layer pricing across renewal versions, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss comparing like-for-like layer pricing across renewal versions](https://www.reinsured.ai/contact)
