# Per-risk excess recoveries

Reinsurer · Fictional example · Dataset 1.0.1

**How do two insured risks respond to a separate retention on each risk?**

Each loss belongs to a different verified risk with its own limit. Do not group by event or infer risk identity.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task apply-risk-excess --preset risk-excess --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How do two insured risks respond to a separate retention on each risk? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | risk a | £750,000 |
| R2 | risk b | £250,000 |
| R3 | retention | £300,000 |
| R4 | limit | £400,000 |

## Worked answer

**combined = £400,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| ceded a | min(limit, max(0, risk_a - retention)) | £400,000 | R1, R3, R4 |
| ceded b | min(limit, max(0, risk_b - retention)) | £0 | R2, R3, R4 |
| combined | ceded_a + ceded_b | £400,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `risk-excess` | risk b is £250,000 | combined = £400,000 |
| `risk-excess-changed` | risk b becomes £400,000 | combined = £500,000 |
| `risk-excess-missing` | risk b absent | Confirm risk b in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams reconciling risk identities and per-risk layer allocations, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss reconciling risk identities and per-risk layer allocations](https://www.reinsured.ai/contact)
