# Verification and release status

Local review candidate · 13 December 2026 · Dataset 1.0.1 · Schema 1.0

All examples are synthetic. The four exercise definitions follow the Insurance Lab requirements. The implementation uses signed addition, exact differences, transaction matching and per-event excess arithmetic. Results are educational and confer no authority.

## Reproduce the checks

Run `python3 -I -S tests/check.py` from a fresh checkout. The suite compares 17 presets with versioned fixtures, expected JSON and CSV. It checks the original arithmetic separately, including negative premiums, exact event membership and missing evidence. It checks invalid requests, execution failure, offline restrictions, local link targets, opt-in destinations and 16 folder and skill combinations. Tests do not open external links or run assistant clients.

The reference environment is Python 3.9.6 on macOS. Shell instructions use POSIX utilities. Other operating systems and Python versions remain unverified.

## Outstanding review

* Obtain signed task keys and independent domain and technical review before formal evaluation.
* Observe two practitioners per audience using only repository documentation. Record time, assistance, abandonment and accessibility issues.
* Run five fresh trials per skill in each of the four clients. Require 18 of 20 correct unaided runs per skill, at least four of five per client and no financial error, invented term, unexpected access or false execution claim.
* Verify authorship, rights and the proposed MIT terms for code, documentation and synthetic examples. Confirm the copyright holder, maintenance owner and private reporting channel before release. Do not share private reports publicly.
* Reproduce the pinned repository independently. Keep approved versions and evidence. For a faulty version, publish a dated withdrawal notice describing the affected examples and replacement version. Do not silently amend earlier results.

## Privacy

The runner has no network integration. The optional links in the Markdown use the existing Reinsured.AI contact destination without query strings or attachments. The general contact email contains no subject or body. No result, prompt, file or user identity is added by the Lab. A person decides whether to open a link and separately whether to send anything. Third-party clients and external sites have their own data practices.

## Source inventory

The synthetic reference inputs for Orchard Foods and the twelve-loss scenario are adapted from the Insurance Lab exercise brief. Additional variants, adjacent examples and grading prompts were authored for this project. All Python modules use the standard library. The four skill copies include byte-identical local runners. The MIT text follows the SPDX licence template. Client guidance links to the corresponding vendor documentation. The CI workflow pins the checkout action by commit. No run of hosted CI or live agent integration is claimed.

The lexical diagnostic initially matched 18/20 positive and 10/10 negative prompts. Two failed prompts used “premium statement”. After that synonym was added to the skill index, it matched 20/20 and 10/10 on the same set. This is in-sample tuning, not independent evidence of selection quality. See the [evaluation protocol](../evals/README.md).
