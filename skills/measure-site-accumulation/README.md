# Location accumulation

Insurer · Fictional example · Dataset 1.0.1

**How far above the warehouse zone cap would the new risk take the portfolio?**

The old site is inside the zone total. Remove it once before adding the replacement. Confirm geocodes before grouping actual sites.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-site-accumulation --preset site-accumulation --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How far above the warehouse zone cap would the new risk take the portfolio? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | current zone | £3,900,000 |
| R2 | expiring site | £800,000 |
| R3 | replacement site | £1,500,000 |
| R4 | zone cap | £4,000,000 |

## Worked answer

**excess = £600,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| other sites | current_zone - expiring_site | £3,100,000 | R1, R2 |
| projected | other_sites + replacement_site | £4,600,000 | R1, R2, R3 |
| excess | max(0, projected - zone_cap) | £600,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `site-accumulation` | replacement site is £1,500,000 | excess = £600,000 |
| `site-accumulation-changed` | replacement site becomes £900,000 | excess = £0 |
| `site-accumulation-missing` | replacement site absent | Confirm replacement site in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams maintaining geocoded accumulations during renewals, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss maintaining geocoded accumulations during renewals](https://www.reinsured.ai/contact)
