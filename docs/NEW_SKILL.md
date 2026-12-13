# New skill proposal

Copy this checklist into a proposal. Only runnable, reviewed tasks enter the skills directory.

- Give the decision a stable lowercase hyphenated ID, a practitioner question and three natural-language triggers.
- Identify the audience, existing alternatives, adjacent false matches and required abstentions.
- State fictional sources, date, units, currency, data rights, data version and correction history.
- Specify the hand-calculated answer with citations, arithmetic, rounding, checks, unknowns and limitations.
- Include a complete no-service command, one example prompt and expected exit status for each variant.
- Provide five positive discovery trials, two confusing negatives, and a clean-copy reproduction record.
- Assign an independent domain reviewer and technical reviewer. Include a rollback or withdrawal plan.

Suggested SKILL.md structure for a proposal only

```markdown
---
name: proposed-task-id
description: "Name the decision, typical wording, supported inputs and when to abstain."
---
# Practitioner question
## Accepted synthetic presets and non-goals
## Version check and exact local command
## Expected evidence, units and states
## Stop conditions
## Prompt and verification
```
