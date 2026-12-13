# Capacity panel rounding residual

MGA · Fictional example · Dataset 1.0.1

**What rounding residual remains for the designated balancing market?**

Round each of three shares independently to pennies. Their shares total 100%. Show any residual separately and obtain balancing instructions.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task allocate-panel-rounding --preset panel-rounding --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What rounding residual remains for the designated balancing market? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | premium | £100.01 |
| R2 | share a | 33.33% |
| R3 | share b | 33.33% |
| R4 | share c | 33.34% |

## Worked answer

**residual = £0.01**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| a | part(premium, share_a) | £33.33 | R1, R2 |
| b | part(premium, share_b) | £33.33 | R1, R3 |
| c | part(premium, share_c) | £33.34 | R1, R4 |
| residual | premium - a - b - c | £0.01 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `panel-rounding` | premium is £100.01 | residual = £0.01 |
| `panel-rounding-changed` | premium becomes £100 | residual = £0 |
| `panel-rounding-missing` | premium absent | Confirm premium in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams allocating signed panel shares across large statements, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss allocating signed panel shares across large statements](https://www.reinsured.ai/contact)
