# Policy register completeness

MGA · Fictional example · Dataset 1.0.1

**How many active policies lack a matching risk bordereau record?**

All remaining unique roots have verified register matches. A transaction is not automatically a new risk. Investigate unmatched IDs separately.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task match-policy-register --preset policy-register --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many active policies lack a matching risk bordereau record? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | active | 550 |
| R2 | risk rows | 565 |
| R3 | endorsements | 20 |
| R4 | cancellations | 5 |
| R5 | duplicate roots | 3 |

## Worked answer

**unmatched = 13**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| roots | risk_rows - endorsements - cancellations | 540 | R2, R3, R4 |
| matched | roots - duplicate_roots | 537 | R2, R3, R4, R5 |
| unmatched | active - matched | 13 | R1, R2, R3, R4, R5 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `policy-register` | duplicate roots is 3 | unmatched = 13 |
| `policy-register-changed` | duplicate roots becomes 0 | unmatched = 10 |
| `policy-register-missing` | duplicate roots absent | Confirm duplicate roots in R5 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams matching policy roots across risk and transaction files, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss matching policy roots across risk and transaction files](https://www.reinsured.ai/contact)
