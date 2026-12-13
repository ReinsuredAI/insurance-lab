# Cancellation reversal pair

MGA · Fictional example · Dataset 1.0.1

**What residual premium remains after a cancellation and its reinstatement?**

Both adjustments reference the same policy movement. Keep cancellation negative and do not treat the reinstatement as new business.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-cancellation-reversal --preset cancellation-reversal --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What residual premium remains after a cancellation and its reinstatement? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | original | £12,000 |
| R2 | cancellation | −£4,200 |
| R3 | reinstatement | £3,900 |

## Worked answer

**unreversed = £300**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| net change | cancellation + reinstatement | −£300 | R2, R3 |
| revised premium | original + net_change | £11,700 | R1, R2, R3 |
| unreversed | original - revised_premium | £300 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `cancellation-reversal` | reinstatement is £3,900 | unreversed = £300 |
| `cancellation-reversal-changed` | reinstatement becomes £4,200 | unreversed = £0 |
| `cancellation-reversal-missing` | reinstatement absent | Confirm reinstatement in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams pairing reversals and reinstatements across reporting periods, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss pairing reversals and reinstatements across reporting periods](https://www.reinsured.ai/contact)
