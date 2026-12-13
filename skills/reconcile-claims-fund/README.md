# Claims fund replenishment

MGA · Fictional example · Dataset 1.0.1

**What top-up would restore the fictional claims float to its target?**

Use cleared cash only. Outstanding reserves do not draw on this cash float. Never instruct a transfer.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-claims-fund --preset claims-fund --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What top-up would restore the fictional claims float to its target? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | opening | £100,000 |
| R2 | payments | £54,000 |
| R3 | recoveries | £9,000 |
| R4 | cash added | £15,000 |
| R5 | target | £100,000 |

## Worked answer

**top up = £30,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| after claims | opening - payments + recoveries | £55,000 | R1, R2, R3 |
| closing | after_claims + cash_added | £70,000 | R1, R2, R3, R4 |
| top up | max(0, target - closing) | £30,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `claims-fund` | cash added is £15,000 | top up = £30,000 |
| `claims-fund-changed` | cash added becomes £45,000 | top up = £0 |
| `claims-fund-missing` | cash added absent | Confirm cash added in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring delegated claims funds and cash movements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring delegated claims funds and cash movements](https://www.reinsured.ai/contact)
