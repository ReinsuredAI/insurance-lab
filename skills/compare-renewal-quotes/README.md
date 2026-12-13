# Compare renewal quotes

Broker exercise · Dataset 1.0.1 · Fictional records only

What changed at renewal? Read [the skill instructions](SKILL.md). Choose one of `orchard-renewal`, `orchard-renewal-corrected`, `orchard-renewal-zero`, `orchard-renewal-equal`, `orchard-renewal-currency`, `orchard-renewal-period`.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --version
python3 -I -S scripts/lab.py --task compare-renewal-quotes --preset orchard-renewal --version 1.0.1 --format json
```

Expected exit 1 (`needs clarification`). Use `--format csv` for spreadsheet cells. Replace the preset with a listed variant to check the difference.

## Copy this prompt

> Use compare-renewal-quotes with preset orchard-renewal at version 1.0.1. Compare the fictional Orchard Foods quotes in pounds and percentages. Cite the records, identify the missing term and leave your question unsent. State whether you executed the check.

## Worked answer

Compare matching annual terms in GBP. Subtract E1 from Q1 and divide by E1 to find the relative change.

| Term | Expiring E1 | Renewal Q1 | Change |
|---|---:|---:|---:|
| Premium | £40,000 | £36,000 | −£4,000 (−10%) |
| Business interruption sublimit | £500,000 | £300,000 | −£200,000 (−40%) |
| Waiting period | 24 hours | Unstated | Unknown |

**One term remains unresolved.** Leave this question unsent. “Please confirm the Q1 waiting period and explain why the business interruption sublimit fell to £300,000.”

Omission does not imply zero. A zero baseline prevents percentage comparison. Unlike currencies or periods need a comparable basis. The exercise makes no purchase recommendation.

## Check the boundaries

Compare `orchard-renewal-equal` with `orchard-renewal-zero`. Equal quotes have three zero deltas. A £0 expiring premium yields a £36,000 increase but no percentage. For the currency and period variants the monetary comparisons are withheld. In the corrected case both records specify 24 hours. Verify by dividing −4,000 by 40,000 and −200,000 by 500,000. Stop before choosing a quote.

Reproduce the original with the command above. Compare the [fixture](orchard-renewal.input.json), the [full JSON answer](orchard-renewal.json) and the CSV below. JSON money is in pennies or cents. A missing figure requires an explicit reason.

[Free CSV](worked.csv) · [Review renewal terms with my team](https://www.reinsured.ai/contact)

The optional link opens Reinsured.AI’s existing contact channel. No result or message is attached. Keep private records out of enquiries.
