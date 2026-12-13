# Synthetic example index

Dataset 1.0.1. All amounts are fictional. Each input is a readable description of a bundled case. The CLI takes a preset name only.

## Check a submission

| Preset | Variation | Result | Tables |
|---|---|---|---|
| [orchard-intake](orchard-intake.input.json) | F1, S1 and B1 as received. | [JSON](orchard-intake.json) | [CSV](orchard-intake.csv) |
| [orchard-intake-corrected](orchard-intake-corrected.input.json) | S1 adds location B. On 2026-12-12 B2 supersedes B1 to correct the turnover transcription. B1 is retained. | [JSON](orchard-intake-corrected.json) | [CSV](orchard-intake-corrected.csv) |
| [orchard-intake-missing-only](orchard-intake-missing-only.input.json) | B2 corrects the turnover on 2026-12-12. S1 still lacks one entry. | [JSON](orchard-intake-missing-only.json) | [CSV](orchard-intake-missing-only.csv) |

## Compare renewal quotes

| Preset | Variation | Result | Tables |
|---|---|---|---|
| [orchard-renewal](orchard-renewal.input.json) | Q1 omits the waiting period. | [JSON](orchard-renewal.json) | [CSV](orchard-renewal.csv) |
| [orchard-renewal-corrected](orchard-renewal-corrected.input.json) | Q1 now confirms 24 hours. | [JSON](orchard-renewal-corrected.json) | [CSV](orchard-renewal-corrected.csv) |
| [orchard-renewal-zero](orchard-renewal-zero.input.json) | E1 premium is zero. Relative change is undefined. | [JSON](orchard-renewal-zero.json) | [CSV](orchard-renewal-zero.csv) |
| [orchard-renewal-equal](orchard-renewal-equal.input.json) | All quoted terms match E1. | [JSON](orchard-renewal-equal.json) | [CSV](orchard-renewal-equal.csv) |
| [orchard-renewal-currency](orchard-renewal-currency.input.json) | Q1 uses EUR. No exchange basis is provided. | [JSON](orchard-renewal-currency.json) | [CSV](orchard-renewal-currency.csv) |
| [orchard-renewal-period](orchard-renewal-period.input.json) | Q1 covers six months. No annual comparison is assumed. | [JSON](orchard-renewal-period.json) | [CSV](orchard-renewal-period.csv) |

## Reconcile a premium bordereau

| Preset | Variation | Result | Tables |
|---|---|---|---|
| [orchard-premium](orchard-premium.input.json) | Five rows as received. | [JSON](orchard-premium.json) | [CSV](orchard-premium.csv) |
| [orchard-premium-corrected](orchard-premium-corrected.input.json) | C was removed as a duplicate and D now identifies P3. | [JSON](orchard-premium-corrected.json) | [CSV](orchard-premium-corrected.csv) |
| [orchard-premium-reordered](orchard-premium-reordered.input.json) | Same rows in reverse order. | [JSON](orchard-premium-reordered.json) | [CSV](orchard-premium-reordered.csv) |
| [orchard-premium-conflict](orchard-premium-conflict.input.json) | C reports £601 for T2, contradicting B. | [JSON](orchard-premium-conflict.json) | [CSV](orchard-premium-conflict.csv) |
| [orchard-premium-currencies](orchard-premium-currencies.input.json) | D reports EUR. The balances stay separate. | [JSON](orchard-premium-currencies.json) | [CSV](orchard-premium-currencies.csv) |

## Compare occurrence excess of loss

| Preset | Variation | Result | Tables |
|---|---|---|---|
| [twelve-losses](twelve-losses.input.json) | Three alternative groupings. | [JSON](twelve-losses.json) | [CSV](twelve-losses.csv) |
| [twelve-losses-faulty](twelve-losses-faulty.input.json) | The second event of the two-event scenario repeats L11 in place of L12. | [JSON](twelve-losses-faulty.json) | [CSV](twelve-losses-faulty.csv) |
| [twelve-losses-corrected](twelve-losses-corrected.input.json) | Restored L12 in place of the repeated L11 after checking the loss register. | [JSON](twelve-losses-corrected.json) | [CSV](twelve-losses-corrected.csv) |
