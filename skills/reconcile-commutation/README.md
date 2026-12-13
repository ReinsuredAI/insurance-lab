# Commutation balance illustration

Reinsurer · Fictional example · Dataset 1.0.1

**What difference remains between a lump sum and the assumed settlement components?**

Use a single illustrative reduction on outstanding amounts only. Exclude future uncertainty and never recommend a commutation or release.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-commutation --preset commutation --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What difference remains between a lump sum and the assumed settlement components? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | paid due | £125,000 |
| R2 | outstanding | £400,000 |
| R3 | discount pct | 10% |
| R4 | offset | £25,000 |
| R5 | offer | £475,000 |

## Worked answer

**difference = £15,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| discounted | outstanding - part(outstanding, discount_pct) | £360,000 | R2, R3 |
| benchmark | paid_due + discounted - offset | £460,000 | R1, R2, R3, R4 |
| difference | offer - benchmark | £15,000 | R1, R2, R3, R4, R5 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `commutation` | offer is £475,000 | difference = £15,000 |
| `commutation-changed` | offer becomes £460,000 | difference = £0 |
| `commutation-missing` | offer absent | Confirm offer in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams assembling commutation evidence for independent review, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss assembling commutation evidence for independent review](https://www.reinsured.ai/contact)
