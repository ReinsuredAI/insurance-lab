# Annual aggregate exhaustion

Reinsurer · Fictional example · Dataset 1.0.1

**How much of the latest otherwise eligible recovery fails against remaining annual capacity?**

Release part of an earlier reservation before checking the new claim. Payments and remaining reservations are disjoint. No reinstatement or assumed right to collect.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task erode-annual-aggregate --preset annual-aggregate --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of the latest otherwise eligible recovery fails against remaining annual capacity? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | annual limit | £2,000,000 |
| R2 | paid recoveries | £1,600,000 |
| R3 | reserved capacity | £200,000 |
| R4 | released | £50,000 |
| R5 | current | £450,000 |

## Worked answer

**exhausted = £200,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| still reserved | reserved_capacity - released | £150,000 | R3, R4 |
| unused | max(0, annual_limit - paid_recoveries - still_reserved) | £250,000 | R1, R2, R3, R4 |
| allowed | min(current, unused) | £250,000 | R1, R2, R3, R4, R5 |
| exhausted | current - allowed | £200,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `annual-aggregate` | current is £450,000 | exhausted = £200,000 |
| `annual-aggregate-changed` | current becomes £200,000 | exhausted = £0 |
| `annual-aggregate-missing` | current absent | Confirm current in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking aggregate erosion and reserved capacity across claims, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking aggregate erosion and reserved capacity across claims](https://www.reinsured.ai/contact)
