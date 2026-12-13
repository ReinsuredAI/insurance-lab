# Quote validity window

Broker · Fictional example · Dataset 1.0.1

**How many days does the requested binding date exceed the shorter of the quote and capacity hold?**

The quote and a separate market capacity hold are both required through the binding day. Use elapsed days in one year. Seek confirmation of any extension.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task audit-quote-validity --preset quote-validity --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How many days does the requested binding date exceed the shorter of the quote and capacity hold? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | quoted day | 100 |
| R2 | validity days | 21 |
| R3 | hold through | 119 |
| R4 | bind day | 125 |

## Worked answer

**extension days = 6**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| quote end | quoted_day + validity_days | 121 | R1, R2 |
| last day | min(quote_end, hold_through) | 119 | R1, R2, R3 |
| extension days | max(0, bind_day - last_day) | 6 | R1, R2, R3, R4 |

Count each eligible record once.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `quote-validity` | bind day is 125 | extension days = 6 |
| `quote-validity-changed` | bind day becomes 119 | extension days = 0 |
| `quote-validity-missing` | bind day absent | Confirm bind day in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams managing market deadlines and recording extensions, agree how to compare revisions, flag open terms and record who checked each change. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss managing market deadlines and recording extensions](https://www.reinsured.ai/contact)
