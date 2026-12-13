# Minimum deposit adjustment

Reinsurer · Fictional example · Dataset 1.0.1

**How much additional treaty premium arises from the final subject premium declaration?**

Remove excluded classes before calculating the adjustable premium. Apply the floor before deducting the deposit. A negative balance is an illustrative credit only.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task adjust-deposit-premium --preset deposit-premium --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much additional treaty premium arises from the final subject premium declaration? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | declared | £13,000,000 |
| R2 | excluded | £1,000,000 |
| R3 | treaty rate | 3% |
| R4 | minimum | £240,000 |
| R5 | deposit | £260,000 |

## Worked answer

**balance = £100,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| subject | declared - excluded | £12,000,000 | R1, R2 |
| calculated | part(subject, treaty_rate) | £360,000 | R1, R2, R3 |
| final | max(minimum, calculated) | £360,000 | R1, R2, R3, R4 |
| balance | final - deposit | £100,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `deposit-premium` | declared is £13,000,000 | balance = £100,000 |
| `deposit-premium-changed` | declared becomes £7,000,000 | balance = −£20,000 |
| `deposit-premium-missing` | declared absent | Confirm declared in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking annual declarations against provisional treaty accounts, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking annual declarations against provisional treaty accounts](https://www.reinsured.ai/contact)
