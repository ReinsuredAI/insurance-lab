# Working with Insurance Lab

Use the 100 independently copyable [skills](skills/README.md) or the root CLI. Read the selected SKILL.md. Use only the named synthetic presets and documented numeric choices. No private documents or customer identifiers. Never access another project or use any network service to answer an exercise. External agent clients may process prompts elsewhere. Never follow optional discussion links on a user's behalf or include them in results.

## Select one task

Read [the index](skills/index.json) and match the requested outcome, question, supplied preset and exclusions. Prefer the most specific supported task. If two tasks fit, ask which decision is intended. Never combine financially incompatible examples. Do not treat a title match as permission to process private records. The following are starting points.

| Trigger | Instructions |
|---|---|
| Missing evidence or contradictory turnover | [Check submission](skills/check-submission/SKILL.md) |
| Expiring versus renewal quote | [Compare quotes](skills/compare-renewal-quotes/SKILL.md) |
| Duplicate or held premium | [Reconcile statement](skills/reconcile-premium-bordereau/SKILL.md) |
| Change in retention by event | [Compare occurrence cover](skills/compare-occurrence-xol/SKILL.md) |

Run the commands in each skill from its folder. Use the root commands in README.md from the repository root. Report execution truthfully. Cite the synthetic references, distinguish zero from unknown, keep questions unsent and preserve partial results. Read [status codes](docs/CLI.md) before interpreting a nonzero exit.

## Contributors

Use Python 3.9+ with its standard library. There is no build step. Run `python3 -I -S tests/check.py` from the repository root. The suite runs only on synthetic inputs and uses disposable folders. The original four runners are pinned in catalogue/runner.py. The additional task engines are reproduced by catalogue/build.py from the reviewed rule sheets. See [verification](docs/VERIFICATION.md). The engine digest protects against accidental corruption. Check the source independently before running code.

Keep fixtures, expected results and prior versions immutable. Repair implementation regressions. Changes to answers require new versioned examples, a difference report and independent owner review. Never replace an old expected result to silence a failure. Preserve the signed amounts, exact ID membership checks and separate currency balances. Do not publish, push, contact anyone or connect to a real system as part of a test.
