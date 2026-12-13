# Treaty cash call threshold

Reinsurer · Fictional example · Dataset 1.0.1

**What unadvanced balance qualifies under a full-balance cash call trigger?**

When the net balance strictly exceeds the trigger, the entire unadvanced amount qualifies under this example. Exclude reserves. Never make a demand or transfer.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task reconcile-treaty-cash-call --preset treaty-cash-call --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> What unadvanced balance qualifies under a full-balance cash call trigger? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | paid loss | £1,200,000 |
| R2 | cession pct | 50% |
| R3 | advanced | £150,000 |
| R4 | trigger | £300,000 |

## Worked answer

**qualifying balance = £450,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| ceded paid | part(paid_loss, cession_pct) | £600,000 | R1, R2 |
| unadvanced | ceded_paid - advanced | £450,000 | R1, R2, R3 |
| above trigger | max(0, unadvanced - trigger) | £150,000 | R1, R2, R3, R4 |
| qualifying balance | unadvanced * int(above_trigger > 0) | £450,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP. One percentage point is 100 basis points. `part(x, b)` takes b basis points of x. `int` counts a true condition as 1 and a false one as 0. Round each scaled amount to the nearest integer, ties away from zero.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `treaty-cash-call` | advanced is £150,000 | qualifying balance = £450,000 |
| `treaty-cash-call-changed` | advanced becomes £350,000 | qualifying balance = £0 |
| `treaty-cash-call-missing` | advanced absent | Confirm advanced in R3 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams assembling eligible cash call evidence and approval records, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss assembling eligible cash call evidence and approval records](https://www.reinsured.ai/contact)
