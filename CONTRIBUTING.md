# Contribute a reproducible insurance example

Start with a practitioner question. Search [the index](skills/index.json) for an existing task. Add a variant if the decision and calculation are the same. Use the [proposal template](docs/NEW_SKILL.md) for a genuinely new outcome.

1. Invent every record from scratch. Record the method, assumptions and redistribution rights. Do not anonymise a real customer pack or include personal details.
2. Write a small source table and calculate the answer independently. Include correction history, citations, units, a true zero, a missing input and a plausible near-match that must be rejected.
3. Use whole minor units and explicit currencies. Document rounding and the point where unresolved evidence blocks a calculation. Never act on a policy, contact anyone or use a remote dependency.
4. Provide a standalone folder, runnable example, machine fixture, expected JSON, literal CSV and tested plain-language prompts. Keep voluntary contact links in human walkthroughs only. Never put them in a skill instruction, command result or machine index.
5. Run `python3 -I -S tests/check.py` in a clean checkout. Include the exact test command and any failures in the proposed change. Record independent reviewer sign-off before release. Do not change prior answers under an existing version.

For sensitive concerns use an established private reporting route. Until a dedicated channel is confirmed, keep the details private. Do not put them into issue reports.
