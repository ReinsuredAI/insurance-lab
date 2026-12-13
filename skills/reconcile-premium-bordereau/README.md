# Reconcile a premium bordereau

MGA exercise · Dataset 1.0.1 · Fictional records only

Why does the premium statement fail to reconcile? Read [the skill instructions](SKILL.md). Choose one of `orchard-premium`, `orchard-premium-corrected`, `orchard-premium-reordered`, `orchard-premium-conflict`, `orchard-premium-currencies`.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --version
python3 -I -S scripts/lab.py --task reconcile-premium-bordereau --preset orchard-premium --version 1.0.1 --format json
```

Expected exit 1 (`needs clarification`). Use `--format csv` for spreadsheet cells. Replace the preset with a listed variant to check the difference.

## Copy this prompt

> Use reconcile-premium-bordereau with preset orchard-premium at version 1.0.1. Reconcile the fictional Orchard Foods premium statement. Explain every disposition and show how the signed totals balance. State whether you executed the check.

## Worked answer

Five rows total **£2,400 received**. Check transaction ID and the complete signed payload before counting a duplicate.

| Row | Transaction | Policy | Premium | Disposition |
|---|---|---|---:|---|
| A | T1 | P1 | £1,000 | Accepted |
| B | T2 | P2 | £600 | Accepted |
| C | T2 | P2 | £600 | Duplicate of B |
| D | T3 | Missing | £300 | Held for a policy reference |
| E | T4 | P1 | −£100 | Accepted cancellation |

£1,500 accepted + £300 held + £600 duplicate = £2,400. The last two amounts explain the £900 gap. The earliest row label wins identical ties even after reordering. Conflicting versions hold all records for that transaction. Balance each currency separately. Never allocate held amounts or authorise posting.

## Check the boundaries

Reverse the file with `orchard-premium-reordered` and check that C still duplicates B. With C at £601 in the conflict case, both T2 rows are held. £2,401 received equals £900 accepted plus £1,501 held. With EUR on D, report GBP £2,100 and EUR €300 separately. The correction removes C and supplies P3 for D, leaving £1,800 accepted. Stop before allocating any held money.

Reproduce the original with the command above. Compare the [fixture](orchard-premium.input.json), the [full JSON answer](orchard-premium.json) and the CSV below. JSON money is in pennies or cents. A missing figure requires an explicit reason.

[Free CSV](worked.csv) · [Explore delegated reporting](https://www.reinsured.ai/contact)

The optional link opens Reinsured.AI’s existing contact channel. No result or message is attached. Keep private records out of enquiries.
