![Reinsured.AI Insurance Labs — 100 agent skills for insurers, reinsurers, MGAs and brokers](docs/insurance-lab.svg)

[**Browse all 100 skills**](skills/README.md) · [Set up Codex, Cursor, Claude Code or Copilot](docs/SETUP.md) · [Agent instructions](AGENTS.md)

# The premium fell 10%. What happened to the cover?

Run the fictional Orchard Foods renewal from the repository root with Python 3.9 or newer. No account, token, service or package installation is needed.

```sh
python3 -I -S example.py
```

```text
Orchard Foods | E1 to Q1 | needs clarification
Annual premium: GBP 40,000 to GBP 36,000 (-10%)
BI sublimit: GBP 500,000 to GBP 300,000 (-40%)
Waiting period: 24 hours to unknown. Ask for confirmation.
```

E1 and Q1 cover the same annual period in GBP. Divide the £4,000 reduction by £40,000 and the £200,000 reduction by £500,000. A lower premium comes with a smaller business interruption sublimit. Leave the question unsent. “Please confirm the Q1 waiting period and explain the lower sublimit.”

Try the same question in a coding agent with the [skills installed](docs/SETUP.md).

> Compare the fictional Orchard Foods expiring and renewal quotes. What changed in pounds and percentages? Cite both records and draft the missing question without sending it.

[Free CSV](examples/orchard-renewal.csv) · [Next free exercise](skills/check-submission/README.md) · [Review renewal terms with my team](https://www.reinsured.ai/contact)

## 100 skills for insurance and reinsurance teams

Each team has 25 skills. These short paths follow one question through related checks. Pick any step independently. All 305 presets use synthetic records.

| Team | Start with | Then check | When the work repeats |
|---|---|---|---|
| [Insurer](skills/README.md#insurer) | [Submission gaps](skills/check-submission/README.md) | [Property values](skills/audit-property-values/README.md) and [loss-run totals](skills/check-loss-run/README.md) | [Referral threshold](skills/check-risk-authority/README.md) |
| [Broker](skills/README.md#broker) | [Renewal changes](skills/compare-renewal-quotes/README.md) | [Unfilled order](skills/reconcile-signed-lines/README.md) and [layer gaps](skills/find-layer-gap/README.md) | [Outstanding subjectivities](skills/track-subjectivities/README.md) |
| [MGA](skills/README.md#mga) | [Premium exceptions](skills/reconcile-premium-bordereau/README.md) | [Capacity](skills/check-binder-capacity/README.md) and [referral evidence](skills/check-attachment-evidence/README.md) | [Carrier remittance](skills/reconcile-carrier-remittance/README.md) |
| [Reinsurer](skills/README.md#reinsurer) | [Event grouping](skills/compare-occurrence-xol/README.md) | [Inuring order](skills/model-inuring-order/README.md) and [aggregate erosion](skills/erode-annual-aggregate/README.md) | [Recovery collections](skills/bridge-recovery-ledger/README.md) |

Use the [team workflow guide](docs/WORKFLOWS.md) to decide when a standalone check is sufficient and when to discuss a managed process.

## Four starting points

| Team | Skill and common terms | Inspect and verify |
|---|---|---|
| Insurer | [Submission intake, statement of values, schedule completeness, turnover conflict](skills/check-submission/SKILL.md) | [Source](examples/orchard-intake.input.json) · [Answer](skills/check-submission/README.md) · [JSON](examples/orchard-intake.json) · [Tests](tests/reference.py) |
| Broker | [Renewal comparison, expiring terms, BI sublimit, waiting period](skills/compare-renewal-quotes/SKILL.md) | [Source](examples/orchard-renewal.input.json) · [Answer](skills/compare-renewal-quotes/README.md) · [JSON](examples/orchard-renewal.json) · [Tests](tests/reference.py) |
| MGA | [Premium bordereau, premium statement, duplicate transaction, signed cancellation, delegated reporting](skills/reconcile-premium-bordereau/SKILL.md) | [Source](examples/orchard-premium.input.json) · [Answer](skills/reconcile-premium-bordereau/README.md) · [JSON](examples/orchard-premium.json) · [Tests](tests/reference.py) |
| Reinsurer | [Occurrence XoL, per-event excess, retention, attachment, event grouping](skills/compare-occurrence-xol/SKILL.md) | [Source](examples/twelve-losses.input.json) · [Answer](skills/compare-occurrence-xol/README.md) · [JSON](examples/twelve-losses.json) · [Tests](tests/reference.py) |

[Machine-readable index](skills/index.json) · [17 introductory presets](examples/README.md) · [CLI contract](docs/CLI.md) · [Agent instructions](AGENTS.md) · [Discovery evaluation](evals/README.md)

Each folder runs independently. Copy just the folder for your task. The CLI returns 1 for missing evidence so scripts can handle partial answers. The [integration example](example.py) verifies the exact JSON before formatting it.

The [additional Python examples](examples/ADJACENT.md) cover loss runs, placement shares, proportional cessions and commissions. These small functions are available separately for integration tests.

All examples are fictional and free. Optional discussion links add no results, identifiers or prefilled fields. Keep private records out of prompts, issues and enquiries.

## Insurer · Check a submission

```sh
python3 -I -S lab.py --task check-submission --preset orchard-intake --version 1.0.1 --format json
```

Expected exit 1 (`needs clarification`).

Orchard Foods has **two open issues**.

| Evidence | Finding | Question to resolve |
|---|---|---|
| F1 and S1 | F1 declares two locations. S1 lists only A. | Can you provide the missing schedule entry? |
| F1 and B1 | The same annual GBP turnover is £4,000,000 in F1 and £4,500,000 in B1. | Which figure is correct? |

Leave both issues open. Do not infer an address or select a turnover. In `orchard-intake-corrected`, S1 adds B and B2 dated 12 December 2026 supersedes B1 at £4,000,000. Both checks then pass. B1 remains available for comparison. This says nothing about insurability or authority to quote.

[Free CSV](examples/orchard-intake.csv) · [Next free exercise](skills/reconcile-premium-bordereau/README.md) · [Discuss a submission review](https://www.reinsured.ai/contact)

## MGA · Reconcile a premium bordereau

```sh
python3 -I -S lab.py --task reconcile-premium-bordereau --preset orchard-premium --version 1.0.1 --format json
```

Expected exit 1 (`needs clarification`).

Five rows total **£2,400 received**. Check transaction ID and the complete signed payload before counting a duplicate.

| Row | Transaction | Policy | Premium | Disposition |
|---|---|---|---:|---|
| A | T1 | P1 | £1,000 | Accepted |
| B | T2 | P2 | £600 | Accepted |
| C | T2 | P2 | £600 | Duplicate of B |
| D | T3 | Missing | £300 | Held for a policy reference |
| E | T4 | P1 | −£100 | Accepted cancellation |

£1,500 accepted + £300 held + £600 duplicate = £2,400. The last two amounts explain the £900 gap. The earliest row label wins identical ties even after reordering. Conflicting versions hold all records for that transaction. Balance each currency separately. Never allocate held amounts or authorise posting.

[Free CSV](examples/orchard-premium.csv) · [Next free exercise](skills/compare-occurrence-xol/README.md) · [Explore delegated reporting](https://www.reinsured.ai/contact)

## Reinsurer · Compare occurrence excess of loss

```sh
python3 -I -S lab.py --task compare-occurrence-xol --preset twelve-losses --version 1.0.1 --format json
```

Expected exit 0 (`complete`).

Twelve eligible losses of £100,000 produce £1,200,000 gross. Each assumed event gets a fresh £500,000 limit at 100% share. Ignore annual constraints, expenses and other cover.

First verify that L01 through L12 appear exactly once in each alternative. For each event calculate `min(£500,000, max(0, event gross − attachment))`. Subtract summed recoveries from gross within that alternative.

| Alternative | Ceded at £600k | Retained at £600k | Ceded at £400k | Retained at £400k |
|---|---:|---:|---:|---:|
| One event | £500,000 | £700,000 | £500,000 | £700,000 |
| Two equal events | £0 | £1,200,000 | £400,000 | £800,000 |
| Twelve separate events | £0 | £1,200,000 | £0 | £1,200,000 |

**Only the two-event row changes.** Each £600,000 event recovers £200,000 at the lower attachment. A single event exhausts both limits and individual £100,000 events reach neither attachment. In `twelve-losses-faulty`, L11 replaces L12 and the two-event result is withheld. Never add alternatives or infer cause or entitlement.

[Free CSV](examples/twelve-losses.csv) · [Next free exercise](skills/compare-renewal-quotes/README.md) · [Discuss treaty scenarios](https://www.reinsured.ai/contact)

## Real work and existing customers

The free Lab covers complete fictional checks. Talk to Reinsured.AI about paid work on real portfolios, customer documents, integrations, managed workflows and approvals. This repository accepts only the included fictional presets and documented numeric choices. Existing customers should use their agreed service route. For general assistance, [email the published Reinsured.AI contact](mailto:hello@support.reinsured.ai). Do not attach customer data.

## Verification and rights

**Public preview.** The 100 skills run locally with 305 synthetic presets. Independent practitioner review and live trials in the four agent clients are pending. Run `python3 -I -S tests/check.py` from the repository root. See [verification and release status](docs/VERIFICATION.md) for coverage, limits and withdrawal policy. See the [MIT licence](LICENSE) for the original code, documentation and synthetic fixtures. The Reinsured.AI name and logo identify the publisher. No trademark rights are granted.

[Contribute an example](CONTRIBUTING.md) · [Release notes and roadmap](CHANGELOG.md)
