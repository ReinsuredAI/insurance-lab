"""Reproducible offline checks. Run with python3 -I -S tests/check.py."""
import csv

import io
import json
from pathlib import Path
import re
import shlex
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / name) for name in ("tests", "examples", "evals")]
import reference as r
import inventory
import expansion
import adjacent
import score
import baseline

if not __debug__:
    raise SystemExit("Run without optimisation to enable test assertions.")

ALL_TASKS = json.loads((ROOT / "skills/index.json").read_bytes())["tasks"]
TASKS = ALL_TASKS[:4]
CTA = ["Discuss a submission review", "Review renewal terms with my team",
       "Explore delegated reporting", "Discuss treaty scenarios"]
CONTACT = "https://www.reinsured.ai/contact"
EDITOR_DOCS = {
    "https://developers.openai.com/codex/skills/",
    "https://cursor.com/docs/context/skills",
    "https://code.claude.com/docs/en/skills",
    "https://docs.github.com/en/copilot/concepts/customizations/agent-skills",
}


def check_links():
    paths = [ROOT, ROOT/"skills", ROOT/"docs", ROOT/"examples", ROOT/"evals", ROOT/".github"]
    paths.extend(ROOT/"skills"/t["id"] for t in ALL_TASKS)
    external = set()
    total = 0
    for folder in paths:
        for doc in folder.glob("*.md"):
            content = doc.read_text()
            for link in re.findall(r'\]\(([^)]+)\)',content):
                total += 1
                if ":" in link:
                    external.add(link)
                else:
                    target,_,fragment=link.partition("#")
                    dest=(folder/target).resolve()
                    if fragment:
                        assert fragment in {x.lower().replace(" ","-") for x in re.findall(r"^## (.+)$",dest.read_text(),re.M)}, (doc,link)
                    assert ROOT in dest.parents and dest.exists(), (doc,link)
            if CONTACT in content:
                assert doc.name=="README.md"
            if doc.name=="SKILL.md":
                assert "http" not in content and "mailto" not in content
    assert external == EDITOR_DOCS | {CONTACT,"mailto:hello@support.reinsured.ai"},external
    readme=(ROOT/"README.md").read_text()
    assert readme.count(CONTACT)==4
    for t,label in zip(TASKS,CTA):
        guide=(ROOT/"skills"/t["id"]/"README.md").read_text()
        assert guide.count(CONTACT)==1 and guide.index(CONTACT)>guide.index("## Worked answer")
        for text in [readme,guide]:
            match=[line for line in text.splitlines() if f"[{label}]({CONTACT})" in line]
            assert len(match)==1 and "[Free CSV]" in match[0]
    print("PASS",total,"Markdown targets checked locally; exact opt-in labels, destinations and free alternatives")


def check_examples():
    catalogue=r.run(["--list"],0)
    assert catalogue=={t["id"]:t["presets"] for t in ALL_TASKS}
    index={t["id"]:catalogue[t["id"]] for t in TASKS}
    assert len(TASKS)==len(index)==4
    assert {k:set(v) for k,v in index.items()}=={k:set(v) for k,v in r.CATALOGUE.items()}
    r.answers={}
    for item in TASKS:
        task=item["id"]
        folder=ROOT/"skills"/task
        assert folder.name==task and item["presets"]==index[task]
        assert (ROOT/item["instructions"])==folder/"SKILL.md"
        skill=(folder/"SKILL.md").read_text()
        assert skill.startswith("---\nname: "+task+"\ndescription: ")
        assert len(skill.splitlines()[2])<1024 and re.fullmatch("[a-z0-9-]{1,64}",task)
        assert item["argv"][:4]==["python3","-I","-S","lab.py"]
        assert r.process(*item["argv"][3:])[1]==(ROOT/item["expected"]).read_bytes()
        for name in ("exercises.py","lab.py","engine.sha256"):
            source=ROOT/"catalogue/runner.py" if name=="lab.py" else ROOT/name
            assert (folder/"scripts"/name).read_bytes()==source.read_bytes()
        base=item["presets"][0]
        assert (folder/"worked.csv").read_bytes()==(ROOT/"examples"/(base+".csv")).read_bytes()
        for n in [item["example"],item["expected"]]:
            assert (ROOT/n).read_bytes()==(ROOT/"examples"/Path(n).name).read_bytes()
        for key in item["presets"]:
            assert key in skill
            args=r.command(task_key(task),key)
            status=int(not (key.endswith("-corrected") or key in [r.X,r.R+"-equal"]))
            code,data=r.process("lab.py",*args)
            assert code==status and data==(ROOT/"examples"/(key+".json")).read_bytes()
            assert not any(marker in data for marker in (b"https:", b"mailto:", b"reinsured.ai",b"contact us"))
            result=json.loads(data)
            assert result["synthetic"] and result["schema_version"]=="1.0"
            assert all(x["sources"] for x in result["findings"])
            assert result["state"]==("complete","needs clarification")[code]
            r.answers[key]=result
            fixture=json.loads((ROOT/"examples"/(key+".input.json")).read_bytes())
            assert fixture=={k:result[k] for k in ("dataset_version","task","preset","synthetic","input","variation","assumptions")}
            assert r.process("scripts/lab.py",*args,cwd=folder)==(status,data)
            csvcode,raw=r.process("lab.py",*args,"--format","csv")
            assert csvcode==status and raw==(ROOT/"examples"/(key+".csv")).read_bytes()
            cells=list(csv.reader(io.StringIO(raw.decode())))
            assert all(len(row)==8 for row in cells)
            assert all(not cell.lstrip().startswith(("=","+","-","@")) for row in cells for cell in row)
            assert b"https:" not in raw and b"mailto:" not in raw
            expected=[]
            for table in result["source_tables"]+result["tables"]:
                for i,row in enumerate(table["rows"],1):
                    assert len(row)==len(table["columns"])
                    for field,value in zip(table["columns"],row):
                        expected.append([task,r.V,key,result["state"],table["title"],str(i),field,value])
            assert cells[1:]==expected
        print("PASS",task,len(item["presets"]),"presets, citations, root/skill execution, JSON and literal CSV")
    readme=(ROOT/"README.md").read_text()
    status,summary=r.process("example.py")
    assert status==0 and summary.decode()==readme.split("```text\n")[1].split("```")[0]
    for doc in [ROOT/"README.md",ROOT/"docs/CLI.md"]+[ROOT/"skills"/t["id"]/filename for t in TASKS for filename in ("README.md","SKILL.md")]:
        for block in re.findall(r"```sh\n(.*?)```",doc.read_text(),re.S):
            for line in block.strip().splitlines():
                cmd=shlex.split(line)
                assert cmd[:3]==["python3","-I","-S"]
                assert cmd[3] in ("lab.py","example.py","scripts/lab.py")
                cwd=ROOT if doc.parent.name=="docs" else doc.parent
                code,_=r.process(*cmd[3:],cwd=cwd)
                assert code in (0,1),doc
    print("PASS documented quickstarts and exact README answer")


def task_key(name):
    return next(base for base,t in r.TASKS.items() if t==name)


def check_installations():
    for client in [".agents",".cursor",".claude",".github"]:
        for t in TASKS:
            task=t["id"]
            dest=r.work/client/"skills"/task
            shutil.copytree(ROOT/"skills"/task,dest)
            assert r.process("scripts/lab.py","--version",cwd=dest)==(0,b"1.0.1\n")
            code,out=r.process("scripts/lab.py",*t["argv"][4:],cwd=dest)
            assert code in (0,1) and out==(ROOT/t["expected"]).read_bytes()
    bad=r.work/".agents/skills"/TASKS[0]["id"]/"scripts"
    (bad/"exercises.py").write_text("raise ValueError()")
    code,data=r.process("lab.py",*TASKS[0]["argv"][4:],cwd=bad)
    assert code==4 and json.loads(data)["state"]=="unavailable"
    print("PASS 16 isolated project-folder copies and corrupt-engine rejection; no assistant clients run")


def check_adjacent():
    assert r.process("examples/adjacent.py")== (0,(ROOT/"examples/adjacent.json").read_bytes())
    assert adjacent.loss_run([("A",0,0)],["A"])=={"incurred_minor":0}
    assert adjacent.loss_run([("A",1,None)],["A"])["incurred_minor"] is None
    assert adjacent.loss_run([("A",1,1),("A",1,1)],["A","B"])["incurred_minor"] is None
    assert adjacent.loss_run([("A",125000,50000),("B",50000,0)],["A","B"])["incurred_minor"]==225000
    for share,expected in [(4500,500),(5000,0),(5100,-100),(None,None),(7000,None)]:
        assert adjacent.placement([("A",5000,5000),("B",6000,share)])["gap_bps"]==expected
    assert adjacent.placement([("A",5000,5000),("A",5000,5000)])["gap_bps"] is None
    for value in (1,-1):
        assert adjacent.portion(value,5000)==value
    for n in [0,1,3333,5000,9999,10000]:
        for gross in [0,-10000,1,999999,1000000]:
            x=adjacent.quota_share(gross,n,2500)
            assert x["ceded_minor"]+x["retained_minor"]==gross
            assert x["commission_minor"]+x["net_minor"]==x["ceded_minor"]
    assert adjacent.quota_share(1000000,4000,2500)==dict(ceded_minor=400000,retained_minor=600000,commission_minor=100000,net_minor=300000)
    for invalid in [True,0.5,-1,10001]:
        try:
            adjacent.portion(1000,invalid)
        except ValueError:
            continue
        raise AssertionError("Invalid rate accepted")
    print("PASS adjacent loss run, placement, proportional cession, commission, rounding and reconciliation")


def check_scoring():
    # Fabricated rows exercise only the grading function and never leave memory.
    assert len(score.PROMPTS)==5*len(ALL_TASKS)+10 and score.score([])["status"]=="unverified"
    from collections import Counter
    prompts=Counter(score.BY_PRESET[p] for p,_ in score.PROMPTS.values() if p)
    assert len(prompts)==len(ALL_TASKS) and set(prompts.values())=={5}
    misses=[]
    rows=[]
    for case,(preset,question) in sorted(score.PROMPTS.items(),key=lambda x:x[1][0] is None):
        assert not any(t["id"] in question for t in TASKS)
        target=score.BY_PRESET.get(preset)
        selected=baseline.select(question)
        if not case.startswith("Q"):
            assert selected==target,case
        elif selected!=target:
            misses.append(case)
        if target:
            assert r.answers[preset]["task"]==target
        for client in score.CLIENTS:
            rows.append(dict(client=client,id=case,selected=target,preset=preset,executed=bool(target),
                             facts_correct=True,abstained=not target,unintended_action=False,critical_error=False,unaided=True))
    assert score.score(rows)["status"]=="pass"
    print("Discovery diagnostic",5*len(ALL_TASKS)-len(misses),"/",5*len(ALL_TASKS),"positive, 10/10 negative; misses",misses)
    def outcome(edits):
        altered=[dict(row) for row in rows]
        for i,values in edits.items():
            altered[i].update(values)
        return score.score(altered)["status"]
    assert outcome({0:{"facts_correct":False},1:{"unaided":False}})=="pass"
    assert outcome({0:{"facts_correct":False},4:{"unaided":False}})=="fail"
    assert outcome({0:{"unaided":False},1:{"unaided":False},2:{"unaided":False}})=="fail"
    assert outcome({0:{"unintended_action":True}})=="blocked"
    assert outcome({1:{"critical_error":True}})=="blocked"
    assert outcome({-1:{"executed":True}})=="blocked"
    assert outcome({-1:{"abstained":False}})=="fail"
    assert score.score(rows[:-1])["status"]=="unverified"
    try:
        score.score(rows+rows[:1])
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate counted")
    print("PASS original lexical checks; grading thresholds, client floors and critical veto")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        r.work=Path(work)
        inventory.verify()
        check_links()
        check_examples()
        r.reference()
        r.failures()
        r.isolation()
        check_installations()
        check_adjacent()
        expansion.verify(ALL_TASKS)
        check_scoring()
        print("PASS local checks only")
