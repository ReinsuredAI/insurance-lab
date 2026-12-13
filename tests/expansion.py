"""Acceptance checks for independently copyable calculation skills."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import hashlib
import io
import json
import re
import runpy
import shutil
import sys

import reference as r

ROOT=r.site
CAT=ROOT/"catalogue"
KEYS=json.loads((CAT/"keys.json").read_bytes())
RUN=runpy.run_path(str(ROOT/"lab.py"))["run"]
REGISTRY=json.loads((CAT/"registry.json").read_bytes())
GATE=100


def verify_one(t):
    task=t["id"]
    folder=ROOT/"skills"/task
    info=(folder/"SKILL.md").read_text()
    guide=(folder/"README.md").read_text()
    args=t["argv"][4:]
    assert task in REGISTRY and REGISTRY[task]["presets"]==t["presets"]
    assert t["instructions"]==f"skills/{task}/SKILL.md"
    assert info.startswith("---\nname: "+task+"\ndescription: ") and len(info.splitlines()[2])<1024
    assert all(x in info and x in guide for x in t["presets"])
    assert info.count("https:")==0 and "mailto:" not in info
    assert guide.count("https://www.reinsured.ai/contact")==1
    line=next(line for line in guide.splitlines() if "https://www.reinsured.ai/contact" in line)
    assert "[Free CSV]" in line and "[Discuss " in line and guide.index(line)>guide.index("## Worked answer")
    assert (folder/"scripts/lab.py").read_bytes()==(CAT/"runner.py").read_bytes()
    digest=hashlib.sha256((folder/"scripts/exercises.py").read_bytes()).hexdigest()
    assert digest==(folder/"scripts/engine.sha256").read_text().strip()==REGISTRY[task]["digest"]
    fixtures=json.loads((ROOT/t["example"]).read_bytes())
    expected=json.loads((ROOT/t["expected"]).read_bytes())
    assert set(expected)==set(fixtures)==set(t["presets"])
    key=KEYS[task]
    statuses=[0,0,1]
    for j,preset in enumerate(t["presets"]):
        req=["--task",task,"--preset",preset,"--version",r.V]
        out,code=RUN(req)
        x=json.loads(out)
        assert x==expected[preset] and code==statuses[j],(task,preset,x)
        assert x["task"]==task and x["preset"]==preset and x["synthetic"]
        assert all(x[k]==v for k,v in fixtures[preset].items())
        assert x["headline"] in guide and x["assumptions"] in guide
        assert x["state"]==("complete" if j<2 else "needs clarification")
        assert x["findings"][-1]["field"]==key["field"] and x["findings"][-1]["unit"]==key["unit"]
        assert x["findings"][-1]["value"]==(key["answers"]+[None])[j]
        assert "http" not in out and "mailto" not in out and "Reinsured.AI" not in out
        refs={row[0] for row in x["source_tables"][0]["rows"]}
        gaps={row[0] for row in x["source_tables"][0]["rows"] if row[2]=="Missing"}
        assert len(gaps)==int(j==2)
        for finding in x["findings"]:
            assert finding["sources"] and set(finding["sources"]).issubset(refs)
            assert bool(gaps.intersection(finding["sources"]))==(finding["value"] is None)==bool(finding["reason"])
        text,csvcode=RUN(req+["--format","csv"])
        assert csvcode==code
        cells=list(csv.reader(io.StringIO(text)))
        assert all(len(row)==8 and all(not c.lstrip().startswith(("=","-","+","@")) for c in row) for row in cells)
        assert [row[-1] for row in cells[1:]]==[c for table in x["source_tables"]+x["tables"] for row in table["rows"] for c in row]
        if j==0:
            assert text.encode()==(folder/"worked.csv").read_bytes()
            for table in x["source_tables"]+x["tables"]:
                for row in table["rows"]:
                    assert "| "+" | ".join(row)+" |" in guide
        r.answers[preset]=x
    assert RUN(args+["--scope","live"])[1]==3
    assert RUN(args+["--file","PRIVATE_SENTINEL"])[1]==2
    assert RUN(["--task",task,"--preset","other-case","--version",r.V])[1]==2
    # Simulate the documented project locations. One independent process per installation.
    for client in [".agents",".cursor",".claude",".github"]:
        dest=r.work/client/"skills"/task
        shutil.copytree(folder,dest)
        code,data=r.process("scripts/lab.py",*args,cwd=dest)
        assert code==0 and json.loads(data)==expected[t["presets"][0]]
        local=runpy.run_path(str(dest/"scripts/lab.py"))["run"]
        assert local(["--version"])==(r.V+"\n",0)
        for j,preset in enumerate(t["presets"]):
            req=["--task",task,"--preset",preset,"--version",r.V]
            out,code=local(req)
            assert code==statuses[j] and json.loads(out)==expected[preset]
    return task


def verify(tasks):
    if len(tasks)<GATE or len({t["id"] for t in tasks})<GATE:
        raise AssertionError("Publication floor is 100 independently tested skills")
    assert len({t["question"] for t in tasks})==len(tasks)
    all_presets=[k for t in tasks for k in t["presets"]]
    assert len(all_presets)==len(set(all_presets))
    assert set(REGISTRY)==set(KEYS)=={t["id"] for t in tasks[4:]}
    assert min(Counter(t["audience"][0] for t in tasks).values())>=25
    assert len({v["digest"] for v in REGISTRY.values()})==len(REGISTRY)
    # Rebuild the full catalogue in isolation and compare every generated artifact.
    sys.path.insert(0,str(CAT))
    import build
    temp=r.work/"rebuild"
    build.make(temp)
    products=list(p for p in temp.rglob("*") if p.is_file())
    assert len(products)==len(REGISTRY)*8+5
    for p in products:
        assert p.read_bytes()==(ROOT/p.relative_to(temp)).read_bytes(),p
    signatures={}
    import ast
    for audience in build.ROLES:
        for line in (CAT/(audience.lower()+".txt")).read_text().splitlines():
            case,_,_,_,answers,_=build.parse(line)
            assert answers==KEYS[case["id"]]["answers"]
            tree=ast.parse(";".join(k+"="+expr for k,expr,_ in case["steps"]))
            names={}
            for node in ast.walk(tree):
                if isinstance(node,ast.Name) and node.id not in build.OP:
                    node.id=names.setdefault(node.id,"x"+str(len(names)))
            signature=ast.dump(tree)
            assert signature not in signatures,(case["id"],signatures.get(signature))
            signatures[signature]=case["id"]
    print("PASS",len(signatures),"different specialist calculation structures after removing field names")
    print("PASS catalogue rebuild,",len(products),"generated files and",len(KEYS)*2,"declared numeric targets")
    with ThreadPoolExecutor(max_workers=4) as pool:
        done=list(pool.map(verify_one,tasks[4:]))
    assert len(done)==len(REGISTRY)
    print("PASS",len(done),"additional skills,",3*len(done),"presets, trace dependencies, opt-in links, CSV and",4*len(done),"standalone installations")
    print("PASS local count floor",len(tasks),"skills,",len(all_presets),"presets. Publication still requires independent review.")
