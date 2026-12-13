# Check a submission

Insurer exercise · Dataset 1.0.1 · Fictional records only

Is the submission complete enough to review? Read [the skill instructions](SKILL.md). Choose one of `orchard-intake`, `orchard-intake-corrected`, `orchard-intake-missing-only`.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --version
python3 -I -S scripts/lab.py --task check-submission --preset orchard-intake --version 1.0.1 --format json
```

Expected exit 1 (`needs clarification`). Use `--format csv` for spreadsheet cells. Replace the preset with a listed variant to check the difference.

## Copy this prompt

> Use check-submission with preset orchard-intake at version 1.0.1. Check the fictional Orchard Foods submission. Cite each gap and conflict, then ask for clarification without guessing. State whether you executed the check.

## Worked answer

Orchard Foods has **two open issues**.

| Evidence | Finding | Question to resolve |
|---|---|---|
| F1 and S1 | F1 declares two locations. S1 lists only A. | Can you provide the missing schedule entry? |
| F1 and B1 | The same annual GBP turnover is £4,000,000 in F1 and £4,500,000 in B1. | Which figure is correct? |

Leave both issues open. Do not infer an address or select a turnover. In `orchard-intake-corrected`, S1 adds B and B2 dated 12 December 2026 supersedes B1 at £4,000,000. Both checks then pass. B1 remains available for comparison. This says nothing about insurability or authority to quote.

## Check the boundaries

In `orchard-intake-missing-only`, B2 resolves the turnover conflict but one schedule entry is still missing. Recount S1 independently of the turnover check. A matching count cannot establish the identity of a missing address. Stop at the checklist and ask for evidence.

Reproduce the original with the command above. Compare the [fixture](orchard-intake.input.json), the [full JSON answer](orchard-intake.json) and the CSV below. JSON money is in pennies or cents. A missing figure requires an explicit reason.

[Free CSV](worked.csv) · [Discuss a submission review](https://www.reinsured.ai/contact)

The optional link opens Reinsured.AI’s existing contact channel. No result or message is attached. Keep private records out of enquiries.
