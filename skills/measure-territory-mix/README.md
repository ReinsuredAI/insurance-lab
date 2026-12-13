# Territorial mix cap

MGA · Fictional example · Dataset 1.0.1

**How much additional domestic premium would dilute the overseas share to the internal ceiling?**

Keep overseas premium fixed and use positive domestic additions only. This is a mix sensitivity, never a recommendation to write business.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-territory-mix --preset territory-mix --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much additional domestic premium would dilute the overseas share to the internal ceiling? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | overseas | £300,000 |
| R2 | domestic | £700,000 |
| R3 | ceiling | 25% |

## Worked answer

**additional = £200,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| required total | ceildiv(overseas * 10000, ceiling) | £1,200,000 | R1, R3 |
| additional | max(0, required_total - overseas - domestic) | £200,000 | R1, R2, R3 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `ceildiv` rounds up.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `territory-mix` | domestic is £700,000 | additional = £200,000 |
| `territory-mix-changed` | domestic becomes £900,000 | additional = £0 |
| `territory-mix-missing` | domestic absent | Confirm domestic in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams monitoring portfolio composition against agreed binder limits, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss monitoring portfolio composition against agreed binder limits](https://www.reinsured.ai/contact)
