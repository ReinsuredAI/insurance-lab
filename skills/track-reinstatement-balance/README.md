# Remaining reinstatement rights

Reinsurer · Fictional example · Dataset 1.0.1

**How much of the exhausted event limit can be restored from the remaining entitlement?**

The original limit is excluded from restoration rights. Use actual prior restoration amounts and stop before charging premium.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task track-reinstatement-balance --preset reinstatement-balance --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of the exhausted event limit can be restored from the remaining entitlement? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | base limit | £1,000,000 |
| R2 | reinstatements | 2 |
| R3 | used restoration | £1,750,000 |
| R4 | exhausted | £600,000 |

## Worked answer

**available = £250,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| total rights | base_limit * reinstatements | £2,000,000 | R1, R2 |
| unused | max(0, total_rights - used_restoration) | £250,000 | R1, R2, R3 |
| available | min(exhausted, unused) | £250,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `reinstatement-balance` | used restoration is £1,750,000 | available = £250,000 |
| `reinstatement-balance-changed` | used restoration becomes £2,000,000 | available = £0 |
| `reinstatement-balance-missing` | used restoration absent | Confirm used restoration in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams maintaining layer histories and reinstatement notices, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss maintaining layer histories and reinstatement notices](https://www.reinsured.ai/contact)
