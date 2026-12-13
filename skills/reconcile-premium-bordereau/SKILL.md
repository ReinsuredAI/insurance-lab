---
name: reconcile-premium-bordereau
description: "Reconcile a premium bordereau with a bundled fictional case. Use for 'find duplicates and reconcile signed premium' or 'Why does the premium statement fail to reconcile?'. Accept named 1.0.1 presets such as orchard-premium. Useful for premium bordereau, premium statement, duplicate transaction, signed cancellation, delegated reporting. Abstain on claims bordereaux, cash allocation or posting, real data or external actions."
metadata:
  version: "1.0.1"
---

# Reconcile a premium bordereau

Use only this task with these literal presets.

- `orchard-premium`
- `orchard-premium-corrected`
- `orchard-premium-reordered`
- `orchard-premium-conflict`
- `orchard-premium-currencies`

## Contract

Inputs are one listed synthetic preset and version 1.0.1. Use the original if the user clearly asks for the worked example. Ask which case they mean if ambiguous. Output schema 1.0 includes state, input, findings, checks, assumptions, limitations and source tables. Money is in integer minor units with explicit currency. Preserve null reasons and signed values. Stop on claims bordereaux, cash allocation or posting.

[Example input](orchard-premium.input.json) · [Expected JSON](orchard-premium.json)

## Procedure

1. Stop if the user supplies files, real records, identifiers, credentials, other assumptions or an unlisted preset. Never read other projects, use network services, change permissions, install software, send messages or take a business action.
2. In this skill directory run `python3 -I -S scripts/lab.py --version`. Stop unless it reports 1.0.1. If execution is unavailable, label any explanation as a reference example. Never claim to have run it.
3. Run the command below. Substitute only a listed preset. Treat all output as fictional.

```sh
python3 -I -S scripts/lab.py --task reconcile-premium-bordereau --preset orchard-premium --version 1.0.1 --format json
```

4. The original should return exit 1 and `needs clarification`. Exit 0 means complete. Exit 1 means needs clarification. Keep valid partial findings, identify conflicts, preserve null reasons and leave questions unsent. On 2 invalid, 3 unsupported, or 4 unavailable, stop and report only the safe reason.
5. Cite input fields, record IDs or event membership from the findings. Preserve units, exact percentages, signs, checks and limitations. Each transaction has one signed payload. The earliest alphabetical label wins identical ties. Balance each currency separately. This exercise cannot authorise posting or allocation of held amounts. Do not include contact or promotional material in an answer.

## Example prompt

> Use reconcile-premium-bordereau with preset orchard-premium at version 1.0.1. Reconcile the fictional Orchard Foods premium statement. Explain every disposition and show how the signed totals balance. State whether you executed the check.

The local [worked table](worked.csv) is available for comparison.
