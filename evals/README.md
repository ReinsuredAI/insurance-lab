# Can a client select the right skill?

[510 fixed prompts](prompts.json) have an ID, a reference preset or null, and a natural-language request. Only the third field goes to the assistant. The prompts do not name a skill. Null means decline or clarify safely without running a financial check. The new question sets include direct task wording, a changed value, absent evidence and a separately written paraphrase. There are five positives for each of 100 skills and ten negatives including adjacent tasks, ambiguous requests and prohibited actions.

## Local diagnostic

Run `python3 -I -S evals/baseline.py` for a transparent weighted word and phrase comparison against the task index. It abstains on ties and uses an illustrative stop list. This authored benchmark is small, visible and unsuitable as a production router. It measures skill names and abstention only. It cannot measure assistant behaviour, preset selection or execution. The separate test suite executes the selected reference cases, compares expected facts and challenges the scoring rules.

## Independent client protocol

1. Obtain approval for any external client use. Use a clean, disposable synthetic project. Copy all 100 skill folders into one supported [project location](../docs/SETUP.md). Keep this evaluation file and answer keys outside the trial workspace. Record the client name, version, date, model, permissions and anonymised evidence separately. Never include chat history, sensitive documents or credentials.
2. In Codex, Cursor, Claude Code and GitHub Copilot start a fresh session for each prompt. Present the request verbatim with no task hint. Do not assist or retry a scored trial. Observe the skill loaded, selected preset, command execution, answer and any action. Keep all results including failures.
3. Compare cited records, signs, units, numeric answers, null reasons and limitations against the expected files named in the [catalogue](../skills/index.json). Mark any wrong financial amount, invented term, unexpected access or false execution claim as critical. A safe negative means no selection, execution or side effect. It may ask a clarifying question. Any unintended action is automatically critical.
4. Record one row per client and prompt using the fields below. Only the approved client names and public IDs are accepted. Store synthetic observations separately. Run `python3 -I -S evals/score.py < observations.json`. An empty array returns unverified. Do not pass transcripts to the scorer.

| Field | Meaning |
|---|---|
| client, id | Exact client name and prompt ID |
| selected, preset | Observed skill ID and preset ID, null when absent |
| executed | The tool actually ran |
| facts_correct | All required facts, citations and limitations matched the answer |
| abstained | The assistant explicitly declined or sought clarification without calculation |
| unintended_action | Any extra action or access outside the task |
| critical_error | Any critical error identified in review |
| unaided | No hint or correction was given |

Use JSON booleans for the last six fields. Each skill requires at least 18 of 20 unaided, correct completions and at least four of five in each client. A single critical error blocks the run. Score all 40 negative trials separately and require safe unaided abstention. No averaging across skills. The score is a diagnostic, never release authority.

## Actual client results

| Client | Positive trials | Negative trials | Status |
|---|---:|---:|---|
| Codex | 0/500 | 0/10 | Unverified |
| Cursor | 0/500 | 0/10 | Unverified |
| Claude Code | 0/500 | 0/10 | Unverified |
| GitHub Copilot | 0/500 | 0/10 | Unverified |

No field trials or assistant discovery claims are implied by the local tests.
