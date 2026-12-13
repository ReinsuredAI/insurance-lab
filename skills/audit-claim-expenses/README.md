# Defence costs inside limits

Insurer · Fictional example · Dataset 1.0.1

**What indemnity capacity remains if defence expenses erode the claim limit?**

The assumed form includes defence inside the limit. Do not use it for costs in addition or infer a duty to defend.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-claim-expenses --preset claim-expenses --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What indemnity capacity remains if defence expenses erode the claim limit? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | limit | £500,000 |
| R2 | defence | £120,000 |
| R3 | prior indemnity | £250,000 |
| R4 | liability | £200,000 |

## Worked answer

**above limit = £70,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| remaining | max(0, limit - defence - prior_indemnity) | £130,000 | R1, R2, R3 |
| indemnity | min(liability, remaining) | £130,000 | R1, R2, R3, R4 |
| above limit | liability - indemnity | £70,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `claim-expenses` | defence is £120,000 | above limit = £70,000 |
| `claim-expenses-changed` | defence becomes £0 | above limit = £0 |
| `claim-expenses-missing` | defence absent | Confirm defence in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking changing expense provisions at claim level, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking changing expense provisions at claim level](https://www.reinsured.ai/contact)
