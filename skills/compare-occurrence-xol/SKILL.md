---
name: compare-occurrence-xol
description: "Compare occurrence excess of loss with a bundled fictional case. Use for 'compare retained losses at two attachments' or 'When does a lower attachment change retained losses?'. Accept named 1.0.1 presets such as twelve-losses. Useful for occurrence xol, per-event excess, retention, attachment, event grouping. Abstain on quota share, annual aggregates or common cause determination, real data or external actions."
metadata:
  version: "1.0.1"
---

# Compare occurrence excess of loss

Use only this task with these literal presets.

- `twelve-losses`
- `twelve-losses-faulty`
- `twelve-losses-corrected`

## Contract

Inputs are one listed synthetic preset and version 1.0.1. Use the original if the user clearly asks for the worked example. Ask which case they mean if ambiguous. Output schema 1.0 includes state, input, findings, checks, assumptions, limitations and source tables. Money is in integer minor units with explicit currency. Preserve null reasons and signed values. Stop on quota share, annual aggregates or common cause determination.

[Example input](twelve-losses.input.json) · [Expected JSON](twelve-losses.json)

## Procedure

1. Stop if the user supplies files, real records, identifiers, credentials, other assumptions or an unlisted preset. Never read other projects, use network services, change permissions, install software, send messages or take a business action.
2. In this skill directory run `python3 -I -S scripts/lab.py --version`. Stop unless it reports 1.0.1. If execution is unavailable, label any explanation as a reference example. Never claim to have run it.
3. Run the command below. Substitute only a listed preset. Treat all output as fictional.

```sh
python3 -I -S scripts/lab.py --task compare-occurrence-xol --preset twelve-losses --version 1.0.1 --format json
```

4. The original should return exit 0 and `complete`. Exit 0 means complete. Exit 1 means needs clarification. Keep valid partial findings, identify conflicts, preserve null reasons and leave questions unsent. On 2 invalid, 3 unsupported, or 4 unavailable, stop and report only the safe reason.
5. Cite input fields, record IDs or event membership from the findings. Preserve units, exact percentages, signs, checks and limitations. Twelve eligible fictional cyber losses. Each event has a fresh £500,000 limit and 100% share. No annual constraints, expenses or other cover. Each grouping is an alternative. Never sum the scenarios or infer common cause, coverage or entitlement. Do not include contact or promotional material in an answer.

## Example prompt

> Use compare-occurrence-xol with preset twelve-losses at version 1.0.1. Compare the three fictional twelve-loss groupings. Check membership before calculating. Show event arithmetic and explain changes in retention. State whether you executed the check.

The local [worked table](worked.csv) is available for comparison.
