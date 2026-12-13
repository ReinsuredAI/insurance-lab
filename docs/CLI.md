# Command reference

Python 3.9+ standard library. From the root use `python3 -I -S lab.py --list` to list supported task and preset IDs. Use `--version` alone to check the installed dataset. In a skill directory replace `lab.py` with `scripts/lab.py`.

```sh
python3 -I -S lab.py --task compare-occurrence-xol --preset twelve-losses --version 1.0.1 --format json
python3 -I -S lab.py --task check-submission --preset orchard-intake-corrected --version 1.0.1 --format csv
```

Specify task, preset and version together. Format defaults to JSON. CSV contains UTF-8 literal cells with source, table, row and field labels. JSON schema 1.0 supports dataset 1.0.1. Signed money uses integer minor units with explicit currency. Waiting periods use hours. Percentages are exact strings including fractions. Treat null and a reason as unavailable. Read findings, checks, sources, assumptions and limitations together.

Only two optional local numeric choices are accepted, on the original matching preset only. Use whole GBP pennies with no leading zeros.

| Option | Preset | Allowed values | Effect |
|---|---|---|---|
| `--premium-minor` | orchard-renewal | 0 to 10000000 | Q1 premium |
| `--loss-minor` | twelve-losses | 1 to 50000000 | Each of twelve losses |

The runner accepts no file paths, network addresses or account identifiers. A named faulty example is valid input with unresolved evidence. Invalid caller input is rejected.

| Exit | State | Response |
|---|---|---|
| 0 | complete | Report the supported checks and assumptions. |
| 1 | needs clarification | Keep verified results. Return open questions and withheld calculations. |
| 2 | invalid | Correct the indicated field, such as an unknown preset or version. |
| 3 | unsupported | Stop. The reserved scopes `--scope live` and `--scope annual` are outside the exercise. |
| 4 | unavailable | Verify the trusted version and retry from a clean checkout. |

Exit codes 2–4 always return JSON. Never infer a zero, issue an approval or substitute a result after failure. Run [the Python example](../example.py) to see how to handle exit 1.
