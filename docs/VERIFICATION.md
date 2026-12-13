# Verification and release status

Local review candidate · 13 December 2026 · Dataset 1.0.1 · Schema 1.0

All examples are synthetic. The catalogue includes four introductory exercises and 96 specialist decision checks. The implementation uses signed addition, exact differences, transaction matching and per-event excess arithmetic. Results are educational and confer no authority.

## Reproduce the checks

Run `python3 -I -S tests/check.py` from a fresh checkout. The suite compares 305 presets with versioned fixtures, expected JSON and CSV. It checks the original arithmetic separately, including negative premiums, exact event membership and missing evidence. It checks invalid requests, execution failure, offline restrictions, local link targets, opt-in destinations and 400 skill and client-folder combinations. Tests do not open external links or run assistant clients.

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

The synthetic reference inputs for Orchard Foods and the twelve-loss scenario are adapted from the Insurance Lab exercise brief. Additional variants, adjacent examples and grading prompts were authored for this project. All Python modules use the standard library. The skills share a small local runner. Each additional calculation engine is generated from its own declared rule and evidence. The MIT text follows the SPDX licence template. Client guidance links to the corresponding vendor documentation. The CI workflow pins the checkout action by commit. No run of hosted CI or live agent integration is claimed.

## Publication floor

A minimum of 100 distinct, runnable, tested skills is required. A folder alone does not qualify. Each skill needs a unique decision, a complete standalone runner, source and expected fixtures, a usable answer, stops and a free download. A preset, alternate wording or second audience adds no count. The local test fails below 100. Reviewers must independently reject duplicated outcomes, implausible assumptions and incorrect answers even if the mechanics pass. All other approval requirements remain in force.

## Reproduce the specialist rules

The four text rule sheets under catalogue each contain 24 authored cases. Each row gives an ID, title, question, input values, calculation steps, two independently specified final targets, scope and recurring team problem. Mark counts with #, percentage rates with % and percentage point movements with ~. Other values use whole pounds or decimal pounds. A slash marks the one changed input. Its absence is the third case. Calculations use pennies, basis points and integers. Only arithmetic and a fixed set of helpers are accepted by the builder.

Use `python3 -I -S catalogue/build.py NEW_DIRECTORY` to reproduce the specialist packages and indexes in a new folder. This command never edits the checkout. Compare the output and resolve differences independently. Do not overwrite a published answer or change a declared target simply to match a result. Git preserves the original dataset and the original four skill folders.

## Selection evidence

The lexical matcher is an in-sample diagnostic over authored prompts, including phrasing from the index. It is not an agent or a source of authority. Run `python3 -I -S evals/baseline.py` to view remaining misses. The [evaluation protocol](../evals/README.md) requires 2,000 positive and 40 negative trials across four real clients. All are pending.
