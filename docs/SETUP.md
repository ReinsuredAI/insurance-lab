# Use one skill in a coding agent or IDE

The 100 folders in the [skill catalogue](../skills/README.md) are independent. Each contains SKILL.md, a human walkthrough, a worked CSV and the complete Python runner. Select one. Copy it into an empty, dedicated project for fictional exercises. No configuration change is required to run the [command line](CLI.md).

## Choose the client

| Client | Project directory | How to invoke |
|---|---|---|
| [Codex CLI or IDE](https://developers.openai.com/codex/skills/) | `.agents/skills` | Type `$` and choose the name, or inspect `/skills`. |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills` | In Agent chat type `/` and search for the skill name. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills` | Use `/compare-renewal-quotes` or the slash command for your chosen task. |
| [GitHub Copilot in VS Code](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills` | Open agent mode and ask for the named skill. Confirm which instructions it loaded. |

These are documentation-based paths. Folder copying and local scripts are tested independently of actual client discovery. No assistant version is certified. Check the official instructions for your version. Never send private inputs to an agent.

## Copy just one folder

From the repository root, review the selected SKILL.md and scripts. On macOS or Linux, run the following in a clean checkout. Set the first two variables to one literal skill and one project directory from this guide. The command refuses an existing destination. On Windows, copy the folder manually and use the Python launcher in a terminal.

```sh
skill=compare-renewal-quotes
destination=.agents/skills
mkdir -p "$destination" &&
test ! -e "$destination/$skill" &&
cp -R "skills/$skill" "$destination/" &&
python3 -I -S "$destination/$skill/scripts/lab.py" --version
```

Expect `1.0.1`. Reopen the isolated project if necessary. Check that the selected directory contains SKILL.md directly inside the skill name. Keep the original checkout unchanged when removing a skill. Delete only the individual copy you installed.

## Copy a prompt

These are starting points. Every skill folder contains its own runnable example and copyable prompt. Pick the matching skill from the [catalogue](../skills/README.md).

| Skill | Prompt |
|---|---|
| [check-submission](../skills/check-submission/README.md) | Run check-submission on orchard-intake at 1.0.1. Cite every missing or conflicting record and leave questions unsent. |
| [compare-renewal-quotes](../skills/compare-renewal-quotes/README.md) | Run compare-renewal-quotes on orchard-renewal at 1.0.1. Show the changes in GBP and percentages and name the missing term. |
| [reconcile-premium-bordereau](../skills/reconcile-premium-bordereau/README.md) | Run reconcile-premium-bordereau on orchard-premium at 1.0.1. Show the signed balance and disposition of every row. |
| [compare-occurrence-xol](../skills/compare-occurrence-xol/README.md) | Run compare-occurrence-xol on twelve-losses at 1.0.1. Check loss membership first and explain which grouping changes. |

Ask for the execution state and source IDs. If the client cannot execute the runner, use the terminal directly. Compare against the [saved examples](../examples/README.md). No credentials or commercial service are needed for those checks.
