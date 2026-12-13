# Sliding scale adjustment

Reinsurer · Fictional example · Dataset 1.0.1

**How many percentage points does the adjusted sliding commission move from its provisional rate?**

Move commission by half a percentage point per loss ratio point in the opposite direction. Cap and floor the resulting rate. Report changes in percentage points.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task calculate-sliding-commission --preset sliding-commission --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many percentage points does the adjusted sliding commission move from its provisional rate? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | loss ratio | 62% |
| R2 | target | 70% |
| R3 | provisional | 30% |
| R4 | floor pct | 20% |
| R5 | cap pct | 35% |

## Worked answer

**movement = 4 percentage points**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| indicated | provisional + pro(target - loss_ratio, 1, 2) | 34% | R1, R2, R3 |
| bounded | min(cap_pct, max(floor_pct, indicated)) | 34% | R1, R2, R3, R4, R5 |
| movement | bounded - provisional | 4 percentage points | R1, R2, R3, R4, R5 |

One percentage point is 100 basis points. `pro(x, n, d)` multiplies x by n/d. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `sliding-commission` | loss ratio is 62% | movement = 4 percentage points |
| `sliding-commission-changed` | loss ratio becomes 90% | movement = −10 percentage points |
| `sliding-commission-missing` | loss ratio absent | Confirm loss ratio in R1 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams maintaining provisional and final sliding scale calculations, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss maintaining provisional and final sliding scale calculations](https://www.reinsured.ai/contact)
