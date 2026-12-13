# Facultative capacity requirement

Reinsurer · Fictional example · Dataset 1.0.1

**How much facultative protection is still needed after automatic capacity and a confirmed special acceptance?**

Assume disjoint signed capacities on the same risk basis. Pending quotes have no value. No placement is made.

## Run from this folder

```sh
python3 -I -S scripts/lab.py --task measure-facultative-need --preset facultative-need --version 1.0.1
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> How much facultative protection is still needed after automatic capacity and a confirmed special acceptance? Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

| Source | Field | Value |
| --- | --- | --- |
| R1 | gross line | £8,500,000 |
| R2 | retention | £1,500,000 |
| R3 | automatic | £5,000,000 |
| R4 | special | £500,000 |

## Worked answer

**need = £1,500,000**

| Step | Rule | Result | Evidence |
| --- | --- | --- | --- |
| ordinary | retention + automatic | £6,500,000 | R2, R3 |
| additional | max(0, gross_line - ordinary) | £2,000,000 | R1, R2, R3 |
| need | max(0, additional - special) | £1,500,000 | R1, R2, R3, R4 |

The rule uses pennies for GBP.

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `facultative-need` | special is £500,000 | need = £1,500,000 |
| `facultative-need-changed` | special becomes £2,000,000 | need = £0 |
| `facultative-need-missing` | special absent | Confirm special in R4 before calculating. |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

For teams coordinating facultative requirements with live treaty availability, identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement. You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss coordinating facultative requirements with live treaty availability](https://www.reinsured.ai/contact)
