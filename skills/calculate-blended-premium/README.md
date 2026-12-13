# Layer blended premium

Broker · Fictional example · Dataset 1.0.1

**What premium follows from different full-layer quotes at the signed participation of each market?**

Both quotes price 100% of the same layer. Weight once by participation. Stop for differing limits or inconsistent terms.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-blended-premium --preset blended-premium --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What premium follows from different full-layer quotes at the signed participation of each market? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | quote a | £120,000 |
| R2 | share a | 60% |
| R3 | quote b | £150,000 |
| R4 | share b | 40% |

## Worked answer

**blended = £132,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| cost a | part(quote_a, share_a) | £72,000 | R1, R2 |
| cost b | part(quote_b, share_b) | £60,000 | R3, R4 |
| blended | cost_a + cost_b | £132,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `blended-premium` | quote b is £150,000 | blended = £132,000 |
| `blended-premium-changed` | quote b becomes £120,000 | blended = £120,000 |
| `blended-premium-missing` | quote b absent | Confirm quote b in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams consolidating market quote versions into a placement comparison, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss consolidating market quote versions into a placement comparison](https://www.reinsured.ai/contact)
