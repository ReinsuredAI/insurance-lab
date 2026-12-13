---
name: check-submission
description: "Check a submission with a bundled fictional case. Use for 'check my submission for missing evidence' or 'Is the submission complete enough to review?'. Accept named 1.0.1 presets such as orchard-intake. Useful for submission intake, statement of values, schedule completeness, turnover conflict. Abstain on pricing, risk acceptance or binding, real data or external actions."
metadata:
  version: "1.0.1"
---

# Check a submission

Use only this task with these literal presets.

- `orchard-intake`
- `orchard-intake-corrected`
- `orchard-intake-missing-only`

## Contract

Inputs are one listed synthetic preset and version 1.0.1. Use the original if the user clearly asks for the worked example. Ask which case they mean if ambiguous. Output schema 1.0 includes state, input, findings, checks, assumptions, limitations and source tables. Money is in integer minor units with explicit currency. Preserve null reasons and signed values. Stop on pricing, risk acceptance or binding.

[Example input](orchard-intake.input.json) · [Expected JSON](orchard-intake.json)

## Procedure

1. Stop if the user supplies files, real records, identifiers, credentials, other assumptions or an unlisted preset. Never read other projects, use network services, change permissions, install software, send messages or take a business action.
2. In this skill directory run `python3 -I -S scripts/lab.py --version`. Stop unless it reports 1.0.1. If execution is unavailable, label any explanation as a reference example. Never claim to have run it.
3. Run the command below. Substitute only a listed preset. Treat all output as fictional.

```sh
python3 -I -S scripts/lab.py --task check-submission --preset orchard-intake --version 1.0.1 --format json
```

4. The original should return exit 1 and `needs clarification`. Exit 0 means complete. Exit 1 means needs clarification. Keep valid partial findings, identify conflicts, preserve null reasons and leave questions unsent. On 2 invalid, 3 unsupported, or 4 unavailable, stop and report only the safe reason.
5. Cite input fields, record IDs or event membership from the findings. Preserve units, exact percentages, signs, checks and limitations. F1 and the active broker record use annual GBP turnover for the same period and definition. Each location needs a schedule entry. Checklist completeness does not establish insurability or authority to quote. Do not include contact or promotional material in an answer.

## Example prompt

> Use check-submission with preset orchard-intake at version 1.0.1. Check the fictional Orchard Foods submission. Cite each gap and conflict, then ask for clarification without guessing. State whether you executed the check.

The local [worked table](worked.csv) is available for comparison.
