# Commission clawback

MGA · Fictional example · Dataset 1.0.1

**What part of the original commission would reverse on a partial cancellation?**

Reverse only the refundable portion at the original premium fraction. The fixed protected fee remains untouched.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-commission-clawback --preset commission-clawback --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What part of the original commission would reverse on a partial cancellation? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | initial premium | £30,000 |
| R2 | original commission | £4,500 |
| R3 | return premium | £12,000 |
| R4 | protected fee | £300 |

## Worked answer

**clawback = £1,680**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| reversible | original_commission - protected_fee | £4,200 | R2, R4 |
| clawback | pro(reversible, return_premium, initial_premium) | £1,680 | R1, R2, R3, R4 |

The rule uses pennies for GBP. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `commission-clawback` | return premium is £12,000 | clawback = £1,680 |
| `commission-clawback-changed` | return premium becomes £30,000 | clawback = £4,200 |
| `commission-clawback-missing` | return premium absent | Confirm return premium in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching clawbacks to original producer entitlements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching clawbacks to original producer entitlements](https://www.reinsured.ai/contact)
