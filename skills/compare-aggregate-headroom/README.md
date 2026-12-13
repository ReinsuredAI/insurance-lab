# Shared aggregate headroom

Broker · Fictional example · Dataset 1.0.1

**How much of the requested project allocation exceeds unused shared capacity?**

Assume two distinct project allocations under a hard internal aggregate. These are commitments, not incurred losses. Do not reserve capacity.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task compare-aggregate-headroom --preset aggregate-headroom --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much of the requested project allocation exceeds unused shared capacity? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | aggregate | £10,000,000 |
| R2 | committed a | £4,500,000 |
| R3 | committed b | £2,500,000 |
| R4 | requested | £4,000,000 |

## Worked answer

**unfunded = £1,000,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| committed | committed_a + committed_b | £7,000,000 | R2, R3 |
| remaining | aggregate - committed | £3,000,000 | R1, R2, R3 |
| unfunded | max(0, requested - remaining) | £1,000,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `aggregate-headroom` | requested is £4,000,000 | unfunded = £1,000,000 |
| `aggregate-headroom-changed` | requested becomes £3,000,000 | unfunded = £0 |
| `aggregate-headroom-missing` | requested absent | Confirm requested in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams maintaining shared programme allocations across project teams, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss maintaining shared programme allocations across project teams](https://www.reinsured.ai/contact)
