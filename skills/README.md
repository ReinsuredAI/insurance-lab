# Choose a task

Each row links to an independent skill. Read the answer or copy the folder. The source tables, arithmetic and free downloads work without a service. All cases are fictional.

## Insurer

| Practitioner question | Skill | Example |
|---|---|---|
| [Is the submission complete enough to review?](check-submission/README.md) | [Instructions](check-submission/SKILL.md) | [JSON](check-submission/orchard-intake.json) |
| [Do paid claims plus outstanding reserves agree with the incurred loss total?](check-loss-run/README.md) | [Loss run incurred bridge](check-loss-run/SKILL.md) | [JSON](check-loss-run/expected.json) |
| [How far does the declared total fall short of the statement of values?](audit-property-values/README.md) | [Property schedule totals](audit-property-values/SKILL.md) | [JSON](audit-property-values/expected.json) |
| [How much of a partial loss is removed by the example coinsurance condition?](measure-coinsurance-penalty/README.md) | [Underinsurance penalty](measure-coinsurance-penalty/SKILL.md) | [JSON](measure-coinsurance-penalty/expected.json) |
| [What gross profit loss remains after saved costs and extra expense?](calculate-bi-indemnity/README.md) | [Business interruption shortfall](calculate-bi-indemnity/SKILL.md) | [JSON](calculate-bi-indemnity/expected.json) |
| [How much daily interruption loss falls after the time deductible?](review-waiting-period/README.md) | [Waiting period erosion](review-waiting-period/SKILL.md) | [JSON](review-waiting-period/expected.json) |
| [Does a franchise pay the full illustrative loss or nothing at the boundary?](apply-franchise-threshold/README.md) | [Franchise deductible](apply-franchise-threshold/SKILL.md) | [JSON](apply-franchise-threshold/expected.json) |
| [What deductible applies when the percentage has a floor and ceiling?](check-deductible-corridor/README.md) | [Percentage deductible corridor](check-deductible-corridor/SKILL.md) | [JSON](check-deductible-corridor/expected.json) |
| [What part of the new flood loss fits inside the unused annual sublimit?](check-flood-sublimit/README.md) | [Flood sublimit erosion](check-flood-sublimit/SKILL.md) | [JSON](check-flood-sublimit/expected.json) |
| [How far above the warehouse zone cap would the new risk take the portfolio?](measure-site-accumulation/README.md) | [Location accumulation](measure-site-accumulation/SKILL.md) | [JSON](measure-site-accumulation/expected.json) |
| [How much of the proposed line exceeds the underwriter's net authority?](check-risk-authority/README.md) | [Underwriter referral threshold](check-risk-authority/SKILL.md) | [JSON](check-risk-authority/expected.json) |
| [Does audited payroll trigger additional premium after the minimum premium floor?](reconcile-premium-audit/README.md) | [Audited payroll premium](reconcile-premium-audit/SKILL.md) | [JSON](reconcile-premium-audit/expected.json) |
| [What is the net rate per thousand of insured value after removing the policy fee?](derive-exposure-rate/README.md) | [Exposure rate per thousand](derive-exposure-rate/SKILL.md) | [JSON](derive-exposure-rate/expected.json) |
| [What portion of the written premium remains unearned at the valuation date?](measure-earned-premium/README.md) | [Unearned premium reserve](measure-earned-premium/SKILL.md) | [JSON](measure-earned-premium/expected.json) |
| [What return premium remains after a short-rate deduction on unearned premium?](calculate-short-rate-return/README.md) | [Short-rate cancellation](calculate-short-rate-return/SKILL.md) | [JSON](calculate-short-rate-return/expected.json) |
| [How much did the outstanding reserve change after payments and a revised ultimate estimate?](bridge-case-reserve/README.md) | [Case reserve movement](bridge-case-reserve/SKILL.md) | [JSON](bridge-case-reserve/expected.json) |
| [How much gross claim cost remains after net salvage and subrogation receipts?](reconcile-salvage/README.md) | [Salvage recovery waterfall](reconcile-salvage/SKILL.md) | [JSON](reconcile-salvage/expected.json) |
| [What indemnity capacity remains if defence expenses erode the claim limit?](audit-claim-expenses/README.md) | [Defence costs inside limits](audit-claim-expenses/SKILL.md) | [JSON](audit-claim-expenses/expected.json) |
| [By how many days does first notification exceed the internal reporting target?](measure-reporting-delay/README.md) | [Claim notification lag](measure-reporting-delay/SKILL.md) | [JSON](measure-reporting-delay/expected.json) |
| [What is the observed claim cost per insured year for this exposure cohort?](calculate-frequency-severity/README.md) | [Claim frequency and severity](calculate-frequency-severity/SKILL.md) | [JSON](calculate-frequency-severity/expected.json) |
| [What combined ratio results from losses and separately measured acquisition and operating costs?](measure-combined-ratio/README.md) | [Combined ratio bridge](measure-combined-ratio/SKILL.md) | [JSON](measure-combined-ratio/expected.json) |
| [How much invoiced premium is past due after credits and unapplied future instalments?](audit-premium-installments/README.md) | [Instalment arrears](audit-premium-installments/SKILL.md) | [JSON](audit-premium-installments/expected.json) |
| [How much does the building limit move between the base and current index?](check-property-indexation/README.md) | [Index-linked reinstatement value](check-property-indexation/SKILL.md) | [JSON](check-property-indexation/expected.json) |
| [What increase over the current loss is implied by the selected age-to-age factor?](measure-claims-development/README.md) | [Loss development factor](measure-claims-development/SKILL.md) | [JSON](measure-claims-development/expected.json) |
| [How many claim files are unexplained by new notices, closures and reopenings?](reconcile-claims-count/README.md) | [Open claim inventory](reconcile-claims-count/SKILL.md) | [JSON](reconcile-claims-count/expected.json) |

## Broker

| Practitioner question | Skill | Example |
|---|---|---|
| [What changed at renewal?](compare-renewal-quotes/README.md) | [Instructions](compare-renewal-quotes/SKILL.md) | [JSON](compare-renewal-quotes/orchard-renewal.json) |
| [How much of the order remains unplaced after final signed lines?](reconcile-signed-lines/README.md) | [Signed placement share](reconcile-signed-lines/SKILL.md) | [JSON](reconcile-signed-lines/expected.json) |
| [What share does follower A retain after protecting the lead and signing down the written lines?](scale-written-lines/README.md) | [Oversubscription signing down](scale-written-lines/SKILL.md) | [JSON](scale-written-lines/expected.json) |
| [What premium follows from different full-layer quotes at the signed participation of each market?](calculate-blended-premium/README.md) | [Layer blended premium](calculate-blended-premium/SKILL.md) | [JSON](calculate-blended-premium/expected.json) |
| [How much uninsured vertical space lies between two adjacent layers?](find-layer-gap/README.md) | [Tower continuity](find-layer-gap/SKILL.md) | [JSON](find-layer-gap/expected.json) |
| [How much vertical capacity has been counted twice between two quoted layers?](measure-tower-overlap/README.md) | [Overlapping layer limits](measure-tower-overlap/SKILL.md) | [JSON](measure-tower-overlap/expected.json) |
| [How many days does the requested binding date exceed the shorter of the quote and capacity hold?](audit-quote-validity/README.md) | [Quote validity window](audit-quote-validity/SKILL.md) | [JSON](audit-quote-validity/expected.json) |
| [How many mandatory items still need clearance after overlapping approvals and waivers?](track-subjectivities/README.md) | [Pre-bind subjectivities](track-subjectivities/SKILL.md) | [JSON](track-subjectivities/expected.json) |
| [How many previously included historical days fall outside the revised retroactive period?](check-retroactive-date/README.md) | [Retroactive date gap](check-retroactive-date/SKILL.md) | [JSON](check-retroactive-date/expected.json) |
| [How many identical losses exhaust the annual premium saving from a higher deductible?](compare-deductible-options/README.md) | [Deductible break-even](compare-deductible-options/SKILL.md) | [JSON](compare-deductible-options/expected.json) |
| [How far above or below the expiring price is the new quote at constant turnover?](normalise-rating-base/README.md) | [Quote exposure normalisation](normalise-rating-base/SKILL.md) | [JSON](normalise-rating-base/expected.json) |
| [How much does the illustrative fee arrangement change the total client outlay?](compare-brokerage-bases/README.md) | [Fee versus brokerage](compare-brokerage-bases/SKILL.md) | [JSON](compare-brokerage-bases/expected.json) |
| [What gross premium leaves the specified market net after brokerage?](gross-up-net-quote/README.md) | [Net-to-gross quote conversion](gross-up-net-quote/SKILL.md) | [JSON](gross-up-net-quote/expected.json) |
| [By how much does the certificate request exceed evidenced policy capacity?](check-certificate-limit/README.md) | [Certificate limit discrepancy](check-certificate-limit/SKILL.md) | [JSON](check-certificate-limit/expected.json) |
| [How many hours separate expiry from inception after applying the stated time offsets?](check-policy-interval/README.md) | [Inception continuity](check-policy-interval/SKILL.md) | [JSON](check-policy-interval/expected.json) |
| [What additional premium follows a midyear increase in the insured limit?](audit-endorsement-price/README.md) | [Midterm endorsement premium](audit-endorsement-price/SKILL.md) | [JSON](audit-endorsement-price/expected.json) |
| [What share of the placement sits with two markets in one parent group?](check-market-concentration/README.md) | [Market group concentration](check-market-concentration/SKILL.md) | [JSON](check-market-concentration/expected.json) |
| [What part of the converted quote movement comes from the exchange rate alone?](bridge-foreign-quote/README.md) | [Agreed exchange rate bridge](bridge-foreign-quote/SKILL.md) | [JSON](bridge-foreign-quote/expected.json) |
| [How much of the requested project allocation exceeds unused shared capacity?](compare-aggregate-headroom/README.md) | [Shared aggregate headroom](compare-aggregate-headroom/SKILL.md) | [JSON](compare-aggregate-headroom/expected.json) |
| [How much will the payment plan cost above the cash invoice?](reconcile-premium-finance/README.md) | [Premium finance cost](reconcile-premium-finance/SKILL.md) | [JSON](reconcile-premium-finance/expected.json) |
| [How late is notice under the specimen discovery and extended reporting deadlines?](check-tail-period/README.md) | [Extended reporting deadline](check-tail-period/SKILL.md) | [JSON](check-tail-period/expected.json) |
| [What is the unexplained difference between the broker invoice and its agreed components?](reconcile-client-invoice/README.md) | [Client invoice build-up](reconcile-client-invoice/SKILL.md) | [JSON](reconcile-client-invoice/expected.json) |
| [How many requested subsidiaries are missing from the revised schedule after removing duplicate rows?](check-named-insureds/README.md) | [Named entity schedule](check-named-insureds/SKILL.md) | [JSON](check-named-insureds/expected.json) |
| [How much extra nominal capacity is required when a client increases its placement order?](calculate-order-uplift/README.md) | [Order expansion capacity](calculate-order-uplift/SKILL.md) | [JSON](calculate-order-uplift/expected.json) |
| [How much more of a two-site loss fits under the quoted blanket wording?](compare-sublimit-basis/README.md) | [Per-location versus blanket sublimits](compare-sublimit-basis/SKILL.md) | [JSON](compare-sublimit-basis/expected.json) |

## MGA

| Practitioner question | Skill | Example |
|---|---|---|
| [Why does the premium statement fail to reconcile?](reconcile-premium-bordereau/README.md) | [Instructions](reconcile-premium-bordereau/SKILL.md) | [JSON](reconcile-premium-bordereau/orchard-premium.json) |
| [How much annual written premium capacity would remain after this batch?](check-binder-capacity/README.md) | [Binder capacity utilisation](check-binder-capacity/SKILL.md) | [JSON](check-binder-capacity/expected.json) |
| [How much of a gross written risk exceeds the lesser of the binder line and risk-class restriction?](test-delegated-line/README.md) | [Delegated line compliance](test-delegated-line/SKILL.md) | [JSON](test-delegated-line/expected.json) |
| [How many policy days extend past the permitted run-off horizon?](audit-binder-dates/README.md) | [Binder expiry run-off](audit-binder-dates/SKILL.md) | [JSON](audit-binder-dates/expected.json) |
| [How many active policies lack a matching risk bordereau record?](match-policy-register/README.md) | [Policy register completeness](match-policy-register/SKILL.md) | [JSON](match-policy-register/expected.json) |
| [How many sequence positions are missing between the first and last endorsement numbers?](audit-endorsement-sequence/README.md) | [Endorsement sequence holes](audit-endorsement-sequence/SKILL.md) | [JSON](audit-endorsement-sequence/expected.json) |
| [What residual premium remains after a cancellation and its reinstatement?](check-cancellation-reversal/README.md) | [Cancellation reversal pair](check-cancellation-reversal/SKILL.md) | [JSON](check-cancellation-reversal/expected.json) |
| [What rounding residual remains for the designated balancing market?](allocate-panel-rounding/README.md) | [Capacity panel rounding residual](allocate-panel-rounding/SKILL.md) | [JSON](allocate-panel-rounding/expected.json) |
| [What amount should be explained between gross premium and the carrier statement?](reconcile-carrier-remittance/README.md) | [Carrier net remittance](reconcile-carrier-remittance/SKILL.md) | [JSON](reconcile-carrier-remittance/expected.json) |
| [How much commission accrues when only premium above the breakpoint earns the higher rate?](calculate-tiered-commission/README.md) | [Marginal commission tiers](calculate-tiered-commission/SKILL.md) | [JSON](calculate-tiered-commission/expected.json) |
| [What illustrative profit share remains after expenses, claims and prior deficit?](calculate-profit-share/README.md) | [Binder profit commission](calculate-profit-share/SKILL.md) | [JSON](calculate-profit-share/expected.json) |
| [What part of the original commission would reverse on a partial cancellation?](audit-commission-clawback/README.md) | [Commission clawback](audit-commission-clawback/SKILL.md) | [JSON](audit-commission-clawback/expected.json) |
| [How much cash remains unidentified after matching exact premium references and refunds?](match-premium-cash/README.md) | [Cash allocation exceptions](match-premium-cash/SKILL.md) | [JSON](match-premium-cash/expected.json) |
| [What outstanding premium lies strictly beyond the thirty-day collection bucket?](age-delegated-debt/README.md) | [Aged premium bucket](age-delegated-debt/SKILL.md) | [JSON](age-delegated-debt/expected.json) |
| [How many reporting periods still lack an accepted file or valid nil return?](check-reporting-cadence/README.md) | [Bordereau reporting cadence](check-reporting-cadence/SKILL.md) | [JSON](check-reporting-cadence/expected.json) |
| [How many referral decisions lack a complete evidence pair?](check-attachment-evidence/README.md) | [Referral evidence coverage](check-attachment-evidence/SKILL.md) | [JSON](check-attachment-evidence/expected.json) |
| [How much additional domestic premium would dilute the overseas share to the internal ceiling?](measure-territory-mix/README.md) | [Territorial mix cap](measure-territory-mix/SKILL.md) | [JSON](measure-territory-mix/expected.json) |
| [What top-up would restore the fictional claims float to its target?](reconcile-claims-fund/README.md) | [Claims fund replenishment](reconcile-claims-fund/SKILL.md) | [JSON](reconcile-claims-fund/expected.json) |
| [How many of the separate claim and single-payment mandates are exceeded?](check-claims-mandate/README.md) | [Claims handling mandate](check-claims-mandate/SKILL.md) | [JSON](check-claims-mandate/expected.json) |
| [What portion of the change in incurred claims came from reserve movement rather than payments?](compare-claim-snapshots/README.md) | [Claims bordereau movement](compare-claim-snapshots/SKILL.md) | [JSON](compare-claim-snapshots/expected.json) |
| [What charge difference follows from wrongly including exempt premium in the fictional base?](audit-premium-tax-base/README.md) | [Taxable base exception](audit-premium-tax-base/SKILL.md) | [JSON](audit-premium-tax-base/expected.json) |
| [How much premium is earned after the monthly reporting cut-off?](check-split-periods/README.md) | [Reporting cut-off allocation](check-split-periods/SKILL.md) | [JSON](check-split-periods/expected.json) |
| [What percentage of risk rows fail at least one of two validation checks?](measure-data-defects/README.md) | [Unique defective rows](measure-data-defects/SKILL.md) | [JSON](measure-data-defects/expected.json) |
| [What shortfall to the annual delegated service fee remains after quarterly accruals?](reconcile-binder-fees/README.md) | [Minimum service fee adjustment](reconcile-binder-fees/SKILL.md) | [JSON](reconcile-binder-fees/expected.json) |
| [How many more files must be reviewed after the sample breach trigger is reached?](calculate-sample-expansion/README.md) | [Audit sample escalation](calculate-sample-expansion/SKILL.md) | [JSON](calculate-sample-expansion/expected.json) |

## Reinsurer

| Practitioner question | Skill | Example |
|---|---|---|
| [When does a lower attachment change retained losses?](compare-occurrence-xol/README.md) | [Instructions](compare-occurrence-xol/SKILL.md) | [JSON](compare-occurrence-xol/twelve-losses.json) |
| [What premium stays with the cedent after the cession and non-cedable charge?](calculate-quota-share/README.md) | [Quota share premium cession](calculate-quota-share/SKILL.md) | [JSON](calculate-quota-share/expected.json) |
| [How much ceded premium remains after a fixed commission on signed premium movements?](calculate-ceding-commission/README.md) | [Ceding commission net account](calculate-ceding-commission/SKILL.md) | [JSON](calculate-ceding-commission/expected.json) |
| [What amount of a large risk exceeds the cedent retention plus four surplus lines?](size-surplus-treaty/README.md) | [Surplus lines capacity](size-surplus-treaty/SKILL.md) | [JSON](size-surplus-treaty/expected.json) |
| [What proportional loss follows the amount actually ceded on the insured risk?](calculate-surplus-loss/README.md) | [Surplus loss participation](calculate-surplus-loss/SKILL.md) | [JSON](calculate-surplus-loss/expected.json) |
| [How much facultative protection is still needed after automatic capacity and a confirmed special acceptance?](measure-facultative-need/README.md) | [Facultative capacity requirement](measure-facultative-need/SKILL.md) | [JSON](measure-facultative-need/expected.json) |
| [How do two insured risks respond to a separate retention on each risk?](apply-risk-excess/README.md) | [Per-risk excess recoveries](apply-risk-excess/SKILL.md) | [JSON](apply-risk-excess/expected.json) |
| [How much of the latest otherwise eligible recovery fails against remaining annual capacity?](erode-annual-aggregate/README.md) | [Annual aggregate exhaustion](erode-annual-aggregate/SKILL.md) | [JSON](erode-annual-aggregate/expected.json) |
| [What incremental excess emerges when this batch crosses the accumulated deductible?](apply-aggregate-deductible/README.md) | [Annual aggregate deductible](apply-aggregate-deductible/SKILL.md) | [JSON](apply-aggregate-deductible/expected.json) |
| [What annual recovery lies between the specified attachment and exhaustion loss ratios?](calculate-stop-loss/README.md) | [Loss ratio stop loss](calculate-stop-loss/SKILL.md) | [JSON](calculate-stop-loss/expected.json) |
| [What additional premium follows a restoration priced pro rata by amount and time?](calculate-reinstatement-cost/README.md) | [Reinstatement premium](calculate-reinstatement-cost/SKILL.md) | [JSON](calculate-reinstatement-cost/expected.json) |
| [How much of the exhausted event limit can be restored from the remaining entitlement?](track-reinstatement-balance/README.md) | [Remaining reinstatement rights](track-reinstatement-balance/SKILL.md) | [JSON](track-reinstatement-balance/expected.json) |
| [How much does the excess layer recovery change when a proportional cession responds first?](model-inuring-order/README.md) | [Inuring order sensitivity](model-inuring-order/SKILL.md) | [JSON](model-inuring-order/expected.json) |
| [How much loss lies in the larger of two candidate time windows?](measure-hours-window/README.md) | [Hours clause sensitivity](measure-hours-window/SKILL.md) | [JSON](measure-hours-window/expected.json) |
| [How much of the layer recovery is unallocated after two signed market shares?](allocate-subscription-recovery/README.md) | [Reinsurer subscription shares](allocate-subscription-recovery/SKILL.md) | [JSON](allocate-subscription-recovery/expected.json) |
| [What unadvanced balance qualifies under a full-balance cash call trigger?](reconcile-treaty-cash-call/README.md) | [Treaty cash call threshold](reconcile-treaty-cash-call/SKILL.md) | [JSON](reconcile-treaty-cash-call/expected.json) |
| [What withheld funds balance remains after new withholding, releases and credited interest?](reconcile-funds-withheld/README.md) | [Funds withheld roll-forward](reconcile-funds-withheld/SKILL.md) | [JSON](reconcile-funds-withheld/expected.json) |
| [What secured shortfall remains after the assumed haircut on pledged assets?](measure-collateral-gap/README.md) | [Collateral haircut coverage](measure-collateral-gap/SKILL.md) | [JSON](measure-collateral-gap/expected.json) |
| [What gross rate on line follows the annual layer premium and full limit?](calculate-rate-on-line/README.md) | [Rate on line](calculate-rate-on-line/SKILL.md) | [JSON](calculate-rate-on-line/expected.json) |
| [How much additional treaty premium arises from the final subject premium declaration?](adjust-deposit-premium/README.md) | [Minimum deposit adjustment](adjust-deposit-premium/SKILL.md) | [JSON](adjust-deposit-premium/expected.json) |
| [How many percentage points does the adjusted sliding commission move from its provisional rate?](calculate-sliding-commission/README.md) | [Sliding scale adjustment](calculate-sliding-commission/SKILL.md) | [JSON](calculate-sliding-commission/expected.json) |
| [How far above the reporting point is the revised expected ultimate loss?](check-treaty-notice/README.md) | [Treaty notice trigger](check-treaty-notice/SKILL.md) | [JSON](check-treaty-notice/expected.json) |
| [What difference remains between a lump sum and the assumed settlement components?](reconcile-commutation/README.md) | [Commutation balance illustration](reconcile-commutation/SKILL.md) | [JSON](reconcile-commutation/expected.json) |
| [How much loss changes allocation when switching treaty year basis?](check-risk-attaching/README.md) | [Risks attaching versus losses occurring](check-risk-attaching/SKILL.md) | [JSON](check-risk-attaching/expected.json) |
| [What recovery balance remains after receipts, write-offs and revised estimates?](bridge-recovery-ledger/README.md) | [Recoverable collections bridge](bridge-recovery-ledger/SKILL.md) | [JSON](bridge-recovery-ledger/expected.json) |
