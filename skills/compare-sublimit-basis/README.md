# Per-location versus blanket sublimits

Broker · Fictional example · Dataset 1.0.1

**How much more of a two-site loss fits under the quoted blanket wording?**

Both locations are assumed eligible under one event. Apply the stated caps only. Signed wording and other constraints require separate review.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task compare-sublimit-basis --preset sublimit-basis --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much more of a two-site loss fits under the quoted blanket wording? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | site a | £160,000 |
| R2 | site b | £40,000 |
| R3 | per site | £100,000 |
| R4 | blanket | £200,000 |

## Worked answer

**difference = £60,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| separate | min(site_a, per_site) + min(site_b, per_site) | £140,000 | R1, R2, R3 |
| pooled | min(site_a + site_b, blanket) | £200,000 | R1, R2, R4 |
| difference | pooled - separate | £60,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `sublimit-basis` | site b is £40,000 | difference = £60,000 |
| `sublimit-basis-changed` | site b becomes £100,000 | difference = £0 |
| `sublimit-basis-missing` | site b absent | Confirm site b in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams tracking coverage structure changes through quote revisions, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss tracking coverage structure changes through quote revisions](https://www.reinsured.ai/contact)
