# Flood sublimit erosion

Insurer · Fictional example · Dataset 1.0.1

**What part of the new flood loss fits inside the unused annual sublimit?**

Prior payments erode only the flood sublimit. Apply the event excess first. Stop if other sections also consume the cap.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-flood-sublimit --preset flood-sublimit --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What part of the new flood loss fits inside the unused annual sublimit? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | annual cap | £300,000 |
| R2 | prior flood | £210,000 |
| R3 | new loss | £135,000 |
| R4 | event excess | £5,000 |

## Worked answer

**within sublimit = £90,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| unused | max(0, annual_cap - prior_flood) | £90,000 | R1, R2 |
| net event | max(0, new_loss - event_excess) | £130,000 | R3, R4 |
| within sublimit | min(unused, net_event) | £90,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `flood-sublimit` | prior flood is £210,000 | within sublimit = £90,000 |
| `flood-sublimit-changed` | prior flood becomes £300,000 | within sublimit = £0 |
| `flood-sublimit-missing` | prior flood absent | Confirm prior flood in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams keeping shared peril limits current across claims, identify which source version a reviewer should trust and which exceptions need referral. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss keeping shared peril limits current across claims](https://www.reinsured.ai/contact)
