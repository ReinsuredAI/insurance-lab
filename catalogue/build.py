"""Reproduce catalogue files from the reviewed rule sheets in a fresh output directory."""
import ast
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import pprint
import re
import sys
import types

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.insert(0,str(HERE))
import runner

ROLES={"Insurer":"Discuss a submission review","Broker":"Review renewal terms with my team",
       "MGA":"Explore delegated reporting","Reinsurer":"Discuss treaty scenarios"}
OP={"min","max","part","pro","rate","ceildiv","int"}
UNITS={"~":"percentage points (hundredths)","%":"basis points","#":"count","":"GBP minor"}
NODES=(ast.Name,ast.Load,ast.Call,ast.Constant,ast.BinOp,ast.Add,ast.Sub,ast.Mult,
       ast.Compare,ast.LtE,ast.Lt,ast.Gt,ast.GtE,ast.UnaryOp,ast.USub,ast.Expression)


def key_unit(raw):
    if not re.fullmatch("[a-z][a-z_]*[%#~]?",raw):
        raise ValueError(raw)
    key=raw.rstrip("%#~")
    if key in OP:
        raise ValueError(key)
    return key,UNITS[raw[len(key):]]


def numeric(raw,unit):
    val=Decimal(raw)*(1 if unit=="count" else 100)
    if val!=int(val):
        raise ValueError("Precision outside contract")
    return int(val)


def parse(line):
    task,title,question,fields,steps,answers,method,transition=line.split("|")
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)+",task) or len(task)>64:
        raise ValueError(task)
    base=task.split("-",1)[1]
    values={}
    units={}
    changed=[]
    for field in fields.split():
        raw,n=field.split("=")
        key,unit=key_unit(raw)
        if key in units:
            raise ValueError(key)
        units[key]=unit
        nums=[numeric(x,unit) for x in n.split("/")]
        if len(nums)>1:
            changed.append(key)
        values[key]=[nums[0],nums[-1],None if len(nums)>1 else nums[0]]
    if len(changed)!=1:
        raise ValueError(task)
    change=changed[0]
    rules=[]
    for step in steps.split(";"):
        raw,formula=step.split("=",1)
        key,unit=key_unit(raw)
        tree=ast.parse(formula,mode="eval")
        deps=[]
        for node in ast.walk(tree):
            if not isinstance(node,NODES):
                raise ValueError(formula)
            if isinstance(node,ast.Call) and (not isinstance(node.func,ast.Name) or node.func.id not in OP):
                raise ValueError(formula)
            if isinstance(node,ast.Name) and node.id not in OP:
                if node.id not in units:
                    raise ValueError(node.id)
                if node.id not in deps:
                    deps.append(node.id)
        if not deps or key in units:
            raise ValueError(key)
        units[key]=unit
        rules.append((key,ast.unparse(tree),deps))
    final=rules[-1][0]
    expected=[numeric(n,units[final]) for n in answers.split(",")]
    label=change.replace("_"," ")
    case=dict(id=task,presets=[base,base+"-changed",base+"-missing"],method=method,
              steps=rules,values=values,units=units,
              variants=["Original case",f"Change {label} only",f"Withhold {label}"])
    return case,title,question,transition,expected,change


def module(case):
    code=(HERE/"engine.py").read_text()+"\n\nCASE = "+pprint.pformat(case,sort_dicts=False,width=100)
    code+='\nTASKS = {CASE["id"]: CASE}\n\n\ndef compute('+', '.join(case["values"])+'):\n'
    for key,formula,deps in case["steps"]:
        code+='    '+key+' = None if None in ('+', '.join(deps)+',) else '+formula+'\n'
    code+='    return {\n'+''.join('        "' + k + '": '+k+',\n' for k,_,_ in case["steps"])+ '    }\n'
    result=types.ModuleType("exercise")
    exec(compile(code,"exercise","exec"),result.__dict__)
    return code,result


def render_table(t):
    headers=t["columns"]
    return "\n".join("| "+" | ".join(row)+" |" for row in [headers,["---"]*len(headers)]+t["rows"])


def explanation(case):
    expr=" ".join(formula for _,formula,_ in case["steps"])
    notes=[]
    if "GBP minor" in case["units"].values():
        notes.append("The rule uses pennies for GBP.")
    if "basis points" in case["units"].values():
        notes.append("One percentage point is 100 basis points.")
    for op,note in [("part","`part(x, b)` takes b basis points of x."),("pro","`pro(x, n, d)` multiplies x by n/d."),("rate","`rate(x, d)` returns the ratio in basis points."),("ceildiv","`ceildiv` rounds up."),("int","`int` counts a true condition as 1 and a false one as 0.")]:
        if op+"(" in expr:
            notes.append(note)
    if any(k+"(" in expr for k in ["pro","part","rate"]):
        notes.append("Round each scaled amount to the nearest integer, ties away from zero.")
    return " ".join(notes) or "Count each eligible record once."


def business_note(role,transition):
    need={
        "Insurer":"identify which source version a reviewer should trust and which exceptions need referral",
        "Broker":"agree how to compare revisions, flag open terms and record who checked each change",
        "MGA":"define how to match corrections across reporting periods and route unresolved rows to the right owner",
        "Reinsurer":"identify the governing wording, calculation basis and evidence reviewers need to reproduce a movement"
    }
    return (f"For teams {transition}, {need[role]}. "
            "You can discuss that workflow with Reinsured.AI’s paid platform team without sending any customer records.")


def make(out):
    def write(name,content):
        dest=out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        if isinstance(content,bytes):
            dest.write_bytes(content)
        else:
            dest.write_text(content.rstrip()+"\n",encoding="utf-8")

    index=json.loads((HERE/"core.json").read_bytes())
    prompts=json.loads((HERE/"core-prompts.json").read_bytes())
    questions=(HERE/"questions.txt").read_text().splitlines()
    if len(questions)!=96:
        raise ValueError("Expected one independent discovery question per new task")
    vocabulary=(HERE/"vocabulary.txt").read_text().splitlines()
    assert len(vocabulary)==len(questions)
    registry={}
    keys={}
    overview=["# Choose a task","", "Each row links to an independent skill. Read the answer or copy the folder. The source tables, arithmetic and free downloads work without a service. All cases are fictional.",""]
    for j,role in enumerate(ROLES):
        core=index["tasks"][j]
        overview += ["## "+role,"","| Practitioner question | Skill | Example |","|---|---|---|",
                     f'| [{core["question"]}]({core["id"]}/README.md) | [Instructions]({core["id"]}/SKILL.md) | [JSON]({core["id"]}/{core["presets"][0]}.json) |']
        lines=(HERE/(role.lower()+".txt")).read_text().splitlines()
        if len(lines)!=24:
            raise ValueError("Unexpected number of reviewed rules")
        for i,line in enumerate(lines,1):
            case,title,question,transition,expected,change=parse(line)
            task=case["id"]
            challenge=questions[j*24+i-1]
            aliases=vocabulary[j*24+i-1]
            if task in registry:
                raise ValueError("Duplicate skill")
            base,changed,missing=case["presets"]
            code,e=module(case)
            digest=hashlib.sha256(code.encode()).hexdigest()
            registry[task]=dict(digest=digest,presets=case["presets"])
            results=[e.evaluate(task,p,None) for p in case["presets"]]
            original,alternative,absent=results
            found=[x["findings"][-1]["value"] for x in results]
            if found!=expected+[None]:
                raise ValueError((task,expected,found))
            keys[task]=dict(field=original["findings"][-1]["field"],unit=original["findings"][-1]["unit"],answers=expected)
            d=Path("skills")/task
            write(d/"scripts/exercises.py",code)
            write(d/"scripts/engine.sha256",digest)
            write(d/"scripts/lab.py",(HERE/"runner.py").read_bytes())
            write(d/"worked.csv",runner.spreadsheet(original).encode())
            write(d/"cases.json",runner.encode({x["preset"]:{k:x[k] for k in ("task","input","input_units","variation","synthetic","dataset_version")} for x in results}))
            write(d/"expected.json",runner.encode({x["preset"]:x for x in results}))
            args=["python3","-I","-S","lab.py","--task",task,"--preset",base,"--version",e.VERSION]
            local=" ".join(args).replace("lab.py","scripts/lab.py")
            amount=lambda value:e.show(value,case["units"][change])
            before,after,_=case["values"][change]
            field=change.replace("_"," ")
            guide=f"""# {title}

{role} · Fictional example · Dataset {e.VERSION}

**{question}**

{case["method"]}

## Run from this folder

```sh
{local}
```

Use `--format csv` to export the trace. Check [the inputs](cases.json) and [the expected JSON](expected.json) without running anything.

## Copy a prompt

> {question} Use the original fictional case. Show the arithmetic, cite the source rows and state whether you ran it.

## Source records

{render_table(original["source_tables"][0])}

## Worked answer

**{original["headline"]}**

{render_table(original["tables"][0])}

{explanation(case)}

## Verify the result

| Preset | Evidence | Expected outcome |
|---|---|---|
| `{base}` | {field} is {amount(before)} | {original["headline"]} |
| `{changed}` | {field} becomes {amount(after)} | {alternative["headline"]} |
| `{missing}` | {field} absent | {absent["headline"]} |

Replace only the preset after `--preset`. A missing record returns exit 1. No real policy, quote or payment decision follows.

## When the work recurs

{business_note(role,transition)}

[Free CSV](worked.csv) · [Local instructions](SKILL.md) · [Discuss {transition}](https://www.reinsured.ai/contact)
"""
            write(d/"README.md",guide)
            description=f"{title}. Also known as {aliases}. {question} Use for the fictional {role.lower()} example and its changed or missing variant. Decline real records, decisions and unrelated methods."
            write(d/"SKILL.md",f"""---
name: {task}
description: {json.dumps(description,ensure_ascii=False)}
metadata:
  version: "{e.VERSION}"
---

# {title}

Use only for this question. {question}

{case["method"]}

## Scope and selection

Use `{base}` for the original. Use `{changed}` when {field} changes to {amount(after)}. Use `{missing}` when {field} is absent. Ask if the intended case is unclear. Decline real records, private inputs, altered assumptions or operational actions. Do not read other projects, use the network, send messages, install software or change permissions.

## Run locally

From this skill directory check `python3 -I -S scripts/lab.py --version` equals {e.VERSION}. Run the command with only a listed preset. No other arguments are needed.

```sh
{local}
```

## Interpret

The original returns exit 0 and {original["headline"]}. JSON schema 1.0 includes synthetic status, sources, findings, units, assumptions and checks. Cite rows and arithmetic. Preserve integer pennies, basis points and null reasons. Exit 1 means missing evidence. Give the precise question and withhold the dependent amount. Stop on 2 invalid, 3 unsupported or 4 unavailable. Without execution, label explanations as worked examples. No recommendations or contact links in output.

[Inputs](cases.json) · [Expected results](expected.json)

## Prompt

> {question} Check the fictional example and report any limit on the answer.
""")
            terms=[title,task.replace("-"," "),question]+aliases.split(", ")+[name.replace("_"," ") for name in case["values"]]
            index["tasks"].append(dict(id=task,audience=[role],terms=terms,question=question,
                abstain="Real data, decisions or assumptions outside the specified rule",
                instructions=str(d/"SKILL.md"),example=str(d/"cases.json"),expected=str(d/"expected.json"),
                presets=case["presets"],argv=args))
            overview.append(f"| [{question}]({task}/README.md) | [{title}]({task}/SKILL.md) | [JSON]({task}/expected.json) |")
            scenario=[
                (base,question+" Use the fictional original."),
                (base,f"Walk me through the {title.lower()} example using only the original records."),
                (changed,f"{question} In the changed example {field} is {amount(after)}."),
                (missing,f"In the fictional {title.lower()} example, {field} is missing. What should I ask for?"),
                (base,"Use the original fictional records. "+challenge)
            ]
            for n,(preset,msg) in enumerate(scenario,1):
                prompts.append([f"Q{j+1}{i:02}-{n}",preset,msg])
        overview.append("")
    write("skills/README.md","\n".join(overview))
    write("skills/index.json",runner.encode(index))
    write("catalogue/registry.json",runner.encode(registry))
    write("catalogue/keys.json",runner.encode(keys))
    write("evals/prompts.json",runner.encode(prompts))


if __name__=="__main__":
    if len(sys.argv)!=2:
        sys.exit("Supply a new output directory.")
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=False)
    make(out)
