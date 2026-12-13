# Certificate limit discrepancy

Broker · Fictional example · Dataset 1.0.1

**By how much does the certificate request exceed evidenced policy capacity?**

The endorsement narrows the relevant limit. A certificate cannot create coverage. Never issue or amend a certificate from this check.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-certificate-limit --preset certificate-limit --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> By how much does the certificate request exceed evidenced policy capacity? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | requested | £5,000,000 |
| R2 | policy limit | £6,000,000 |
| R3 | endorsement cap | £3,500,000 |

## Worked answer

**unsupported = £1,500,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| evidenced | min(policy_limit, endorsement_cap) | £3,500,000 | R2, R3 |
| unsupported | max(0, requested - evidenced) | £1,500,000 | R1, R2, R3 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `certificate-limit` | endorsement cap is £3,500,000 | unsupported = £1,500,000 |
| `certificate-limit-changed` | endorsement cap becomes £5,000,000 | unsupported = £0 |
| `certificate-limit-missing` | endorsement cap absent | Confirm endorsement cap in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching certificate requests to current endorsement evidence, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching certificate requests to current endorsement evidence](https://www.reinsured.ai/contact)
