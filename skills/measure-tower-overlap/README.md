# Overlapping layer limits

Broker · Fictional example · Dataset 1.0.1

**How much vertical capacity has been counted twice between two quoted layers?**

Intersect the vertical intervals only. Touching layers have zero overlap. No priority of response or double recovery is inferred.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-tower-overlap --preset tower-overlap --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much vertical capacity has been counted twice between two quoted layers? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | a attach | £1,000,000 |
| R2 | a limit | £5,000,000 |
| R3 | b attach | £4,500,000 |
| R4 | b limit | £3,000,000 |

## Worked answer

**overlap = £1,500,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| common start | max(a_attach, b_attach) | £4,500,000 | R1, R3 |
| common end | min(a_attach + a_limit, b_attach + b_limit) | £6,000,000 | R1, R2, R3, R4 |
| overlap | max(0, common_end - common_start) | £1,500,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `tower-overlap` | b attach is £4,500,000 | overlap = £1,500,000 |
| `tower-overlap-changed` | b attach becomes £6,000,000 | overlap = £0 |
| `tower-overlap-missing` | b attach absent | Confirm b attach in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams resolving competing layers across signed tower documents, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss resolving competing layers across signed tower documents](https://www.reinsured.ai/contact)
