# Underwriter referral threshold

Insurer · Fictional example · Dataset 1.0.1

**How much of the proposed line exceeds the underwriter's net authority?**

Only the specified eligible credit reduces the signed line. A zero excess does not grant authority or permit binding.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-risk-authority --preset risk-authority --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of the proposed line exceeds the underwriter's net authority? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | gross limit | £2,000,000 |
| R2 | line pct | 35% |
| R3 | facultative credit | £100,000 |
| R4 | authority | £400,000 |

## Worked answer

**referral excess = £200,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| written | part(gross_limit, line_pct) | £700,000 | R1, R2 |
| net line | written - facultative_credit | £600,000 | R1, R2, R3 |
| referral excess | max(0, net_line - authority) | £200,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `risk-authority` | line pct is 35% | referral excess = £200,000 |
| `risk-authority-changed` | line pct becomes 25% | referral excess = £0 |
| `risk-authority-missing` | line pct absent | Confirm line pct in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams routing referrals against changing authority matrices, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss routing referrals against changing authority matrices](https://www.reinsured.ai/contact)
