# Property schedule totals

Insurer · Fictional example · Dataset 1.0.1

**How far does the declared total fall short of the statement of values?**

One site has three non-overlapping property classes. Compare like valuations only. A matching total does not verify individual asset identities.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-property-values --preset property-values --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How far does the declared total fall short of the statement of values? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | buildings | £650,000 |
| R2 | stock | £180,000 |
| R3 | equipment | £70,000 |
| R4 | declared | £830,000 |

## Worked answer

**shortfall = £70,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| material damage | buildings + stock | £830,000 | R1, R2 |
| scheduled | material_damage + equipment | £900,000 | R1, R2, R3 |
| shortfall | max(0, scheduled - declared) | £70,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `property-values` | declared is £830,000 | shortfall = £70,000 |
| `property-values-changed` | declared becomes £900,000 | shortfall = £0 |
| `property-values-missing` | declared absent | Confirm declared in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams mapping changing asset schedules to underwriting records, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss mapping changing asset schedules to underwriting records](https://www.reinsured.ai/contact)
