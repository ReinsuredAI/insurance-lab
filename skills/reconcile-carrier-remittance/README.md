# Carrier net remittance

MGA · Fictional example · Dataset 1.0.1

**What amount should be explained between gross premium and the carrier statement?**

Commission applies to net written premium and the separate fee is deductible. Do not send a payment or allocate unmatched cash.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-carrier-remittance --preset carrier-remittance --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What amount should be explained between gross premium and the carrier statement? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | gross | £84,000 |
| R2 | cancellations | £4,000 |
| R3 | commission pct | 20% |
| R4 | fee | £1,500 |
| R5 | reported net | £62,000 |

## Worked answer

**shortfall = £500**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| basis | gross - cancellations | £80,000 | R1, R2 |
| deduction | part(basis, commission_pct) + fee | £17,500 | R1, R2, R3, R4 |
| expected | basis - deduction | £62,500 | R1, R2, R3, R4 |
| shortfall | expected - reported_net | £500 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `carrier-remittance` | reported net is £62,000 | shortfall = £500 |
| `carrier-remittance-changed` | reported net becomes £62,500 | shortfall = £0 |
| `carrier-remittance-missing` | reported net absent | Confirm reported net in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling delegated deductions to carrier statements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling delegated deductions to carrier statements](https://www.reinsured.ai/contact)
