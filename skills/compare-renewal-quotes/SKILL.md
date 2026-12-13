---
name: compare-renewal-quotes
description: "Compare renewal quotes with a bundled fictional case. Use for 'compare expiring and renewal terms' or 'What changed at renewal?'. Accept named 1.0.1 presets such as orchard-renewal. Useful for renewal comparison, expiring terms, bi sublimit, waiting period. Abstain on purchase advice or unsupported currency conversion, real data or external actions."
metadata:
  version: "1.0.1"
---

# Compare renewal quotes

Use only this task with these literal presets.

- `orchard-renewal`
- `orchard-renewal-corrected`
- `orchard-renewal-zero`
- `orchard-renewal-equal`
- `orchard-renewal-currency`
- `orchard-renewal-period`

## Contract

Inputs are one listed synthetic preset and version 1.0.1. Use the original if the user clearly asks for the worked example. Ask which case they mean if ambiguous. Output schema 1.0 includes state, input, findings, checks, assumptions, limitations and source tables. Money is in integer minor units with explicit currency. Preserve null reasons and signed values. Stop on purchase advice or unsupported currency conversion.

[Example input](orchard-renewal.input.json) · [Expected JSON](orchard-renewal.json)

## Procedure

1. Stop if the user supplies files, real records, identifiers, credentials, other assumptions or an unlisted preset. Never read other projects, use network services, change permissions, install software, send messages or take a business action.
2. In this skill directory run `python3 -I -S scripts/lab.py --version`. Stop unless it reports 1.0.1. If execution is unavailable, label any explanation as a reference example. Never claim to have run it.
3. Run the command below. Substitute only a listed preset. Treat all output as fictional.

```sh
python3 -I -S scripts/lab.py --task compare-renewal-quotes --preset orchard-renewal --version 1.0.1 --format json
```

4. The original should return exit 1 and `needs clarification`. Exit 0 means complete. Exit 1 means needs clarification. Keep valid partial findings, identify conflicts, preserve null reasons and leave questions unsent. On 2 invalid, 3 unsupported, or 4 unavailable, stop and report only the safe reason.
5. Cite input fields, record IDs or event membership from the findings. Preserve units, exact percentages, signs, checks and limitations. Compare like periods and currencies. Percentage change uses the expiring amount as its denominator. A lower premium does not establish suitability. An omitted term remains unknown. Do not include contact or promotional material in an answer.

## Example prompt

> Use compare-renewal-quotes with preset orchard-renewal at version 1.0.1. Compare the fictional Orchard Foods quotes in pounds and percentages. Cite the records, identify the missing term and leave your question unsent. State whether you executed the check.

The local [worked table](worked.csv) is available for comparison.
