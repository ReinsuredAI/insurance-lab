# Loss run incurred bridge

Insurer · Fictional example · Dataset 1.0.1

**Do paid claims plus outstanding reserves agree with the incurred loss total?**

Two distinct claim IDs share one valuation date. Exclude expenses and salvage. Ask for a reserve movement if the signed gap remains.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-loss-run --preset loss-run --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> Do paid claims plus outstanding reserves agree with the incurred loss total? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | paid a | £1,250 |
| R2 | reserve a | £500 |
| R3 | paid b | £500 |
| R4 | reserve b | £0 |
| R5 | reported | £2,300 |

## Worked answer

**unexplained = £50**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| claim a | paid_a + reserve_a | £1,750 | R1, R2 |
| claim b | paid_b + reserve_b | £500 | R3, R4 |
| unexplained | reported - claim_a - claim_b | £50 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `loss-run` | reported is £2,300 | unexplained = £50 |
| `loss-run-changed` | reported becomes £2,250 | unexplained = £0 |
| `loss-run-missing` | reported absent | Confirm reported in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling successive loss runs across a renewal book, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling successive loss runs across a renewal book](https://www.reinsured.ai/contact)
