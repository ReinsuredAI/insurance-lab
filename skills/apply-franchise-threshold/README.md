# Franchise deductible

Insurer · Fictional example · Dataset 1.0.1

**Does a franchise pay the full illustrative loss or nothing at the boundary?**

The specimen pays the full loss strictly above the franchise. Equality fails. Never substitute an ordinary excess for this rule.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task apply-franchise-threshold --preset franchise-threshold --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> Does a franchise pay the full illustrative loss or nothing at the boundary? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | loss | £10,001 |
| R2 | franchise | £10,000 |

## Worked answer

**eligible = £10,001**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| above threshold | int(loss > franchise) | 1 | R1, R2 |
| eligible | loss * above_threshold | £10,001 | R1, R2 |

The rule uses pennies for GBP. `int` counts a true condition as 1 and a false one as 0.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `franchise-threshold` | loss is £10,001 | eligible = £10,001 |
| `franchise-threshold-changed` | loss becomes £10,000 | eligible = £0 |
| `franchise-threshold-missing` | loss absent | Confirm loss in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams checking deductible wording across policy versions, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss checking deductible wording across policy versions](https://www.reinsured.ai/contact)
