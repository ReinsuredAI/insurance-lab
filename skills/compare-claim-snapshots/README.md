# Claims bordereau movement

MGA · Fictional example · Dataset 1.0.1

**What portion of the change in incurred claims came from reserve movement rather than payments?**

Use matching claims and cumulative snapshots on one basis. Distinguish a reserve release from a negative payment.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task compare-claim-snapshots --preset claim-snapshots --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What portion of the change in incurred claims came from reserve movement rather than payments? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | prior paid | £100,000 |
| R2 | current paid | £125,000 |
| R3 | prior incurred | £180,000 |
| R4 | current incurred | £195,000 |

## Worked answer

**reserve change = −£10,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| paid change | current_paid - prior_paid | £25,000 | R1, R2 |
| incurred change | current_incurred - prior_incurred | £15,000 | R3, R4 |
| reserve change | incurred_change - paid_change | −£10,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `claim-snapshots` | current incurred is £195,000 | reserve change = −£10,000 |
| `claim-snapshots-changed` | current incurred becomes £205,000 | reserve change = £0 |
| `claim-snapshots-missing` | current incurred absent | Confirm current incurred in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams joining consecutive claims files and isolating reserve changes, define how to match corrections across reporting periods and route unresolved rows to the right owner. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss joining consecutive claims files and isolating reserve changes](https://www.reinsured.ai/contact)
