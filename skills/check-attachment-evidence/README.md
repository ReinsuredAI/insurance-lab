# Referral evidence coverage

MGA · Fictional example · Dataset 1.0.1

**How many referral decisions lack a complete evidence pair?**

A referral needs both rationale and sign-off for this internal check. Evidence presence alone does not confer authority.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-attachment-evidence --preset attachment-evidence --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many referral decisions lack a complete evidence pair? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | referred | 40 |
| R2 | rationale | 35 |
| R3 | signoff | 32 |
| R4 | both | 29 |

## Worked answer

**incomplete = 11**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| one only | rationale + signoff - 2 * both | 9 | R2, R3, R4 |
| neither | referred - rationale - signoff + both | 2 | R1, R2, R3, R4 |
| incomplete | one_only + neither | 11 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `attachment-evidence` | both is 29 | incomplete = 11 |
| `attachment-evidence-changed` | both becomes 32 | incomplete = 8 |
| `attachment-evidence-missing` | both absent | Confirm both in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams joining referral decisions with evidence and approval history, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss joining referral decisions with evidence and approval history](https://www.reinsured.ai/contact)
