# Taxable base exception

MGA · Fictional example · Dataset 1.0.1

**What charge difference follows from wrongly including exempt premium in the fictional base?**

The rate and exemption are invented for reconciliation. They convey no jurisdictional tax rule. Seek an approved tax basis for real records.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-premium-tax-base --preset premium-tax-base --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What charge difference follows from wrongly including exempt premium in the fictional base? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | written | £100,000 |
| R2 | exempt | £18,000 |
| R3 | taxable fee | £2,000 |
| R4 | specimen rate | 8% |

## Worked answer

**difference = £1,440**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| wrong | part(written + taxable_fee, specimen_rate) | £8,160 | R1, R3, R4 |
| correct | part(written - exempt + taxable_fee, specimen_rate) | £6,720 | R1, R2, R3, R4 |
| difference | wrong - correct | £1,440 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `premium-tax-base` | exempt is £18,000 | difference = £1,440 |
| `premium-tax-base-changed` | exempt becomes £0 | difference = £0 |
| `premium-tax-base-missing` | exempt absent | Confirm exempt in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams validating approved charge mappings across multi-territory statements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss validating approved charge mappings across multi-territory statements](https://www.reinsured.ai/contact)
