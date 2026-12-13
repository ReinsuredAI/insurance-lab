# Retroactive date gap

Broker · Fictional example · Dataset 1.0.1

**How many previously included historical days fall outside the revised retroactive period?**

Use a common day origin and identical inception. An earlier date does not remove days. Do not determine whether an actual claim attaches.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task check-retroactive-date --preset retroactive-date --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many previously included historical days fall outside the revised retroactive period? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | old retro day | 30 |
| R2 | new retro day | 90 |
| R3 | inception day | 200 |

## Worked answer

**lost days = 60**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| old days | inception_day - old_retro_day | 170 | R1, R3 |
| new days | inception_day - new_retro_day | 110 | R2, R3 |
| lost days | max(0, old_days - new_days) | 60 | R1, R2, R3 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `retroactive-date` | new retro day is 90 | lost days = 60 |
| `retroactive-date-changed` | new retro day becomes 20 | lost days = 0 |
| `retroactive-date-missing` | new retro day absent | Confirm new retro day in R2 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams comparing retroactive dates and endorsements across renewal years, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss comparing retroactive dates and endorsements across renewal years](https://www.reinsured.ai/contact)
