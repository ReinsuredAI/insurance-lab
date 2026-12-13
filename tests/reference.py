"""Reference assertions for synthetic cases only."""
import json
import subprocess

import sys
from pathlib import Path


site=Path(__file__).resolve().parents[1]
CMD=[sys.executable,"-I","-S"]
V="1.0.1"
S,R,B,X="orchard-intake","orchard-renewal","orchard-premium","twelve-losses"
TASKS={S:"check-submission",R:"compare-renewal-quotes",B:"reconcile-premium-bordereau",X:"compare-occurrence-xol"}
SUFFIXES={S:["corrected","missing-only"],R:["corrected","equal","zero","currency","period"],B:["corrected","reordered","conflict","currencies"],X:["faulty","corrected"]}
CATALOGUE={task:[base]+[base+"-"+v for v in SUFFIXES[base]] for base,task in TASKS.items()}
def process(*args, cwd=None):
    p=subprocess.run(CMD+list(args),cwd=cwd or site,capture_output=True,timeout=15,
                     env={"HOME":str(work),"PATH":"/usr/bin:/bin","LC_ALL":"C"})
    assert not p.stderr,p.stderr
    return p.returncode,p.stdout


def command(base,preset=None):
    return ["--task",TASKS[base],"--preset",preset or base,"--version",V]


def run(args,code):
    status,data=process("lab.py",*args)
    assert status==code,(args,status,data[:200])
    assert b"PRIVATE_SENTINEL" not in data
    return json.loads(data)


def reference():
    sub=answers[S]
    assert sub["checks"]["open_issues"]==2
    gap,conflict=sub["findings"]
    assert gap["missing_count"]==1 and gap["sources"]==["F1.locations","S1"]
    assert conflict["values_minor"]==[400000000,450000000] and conflict["sources"]==["F1.turnover_minor","B1.turnover_minor"]
    assert answers[S+"-missing-only"]["findings"]==[gap]
    fixed=answers[S+"-corrected"]
    assert fixed["findings"]==[] and fixed["input"]["B1"]==sub["input"]["B1"]
    assert fixed["input"]["B2"]["supersedes"]=="B1" and fixed["input"]["B2"]["date"]
    assert fixed["input"]["S1"]==["A","B"] and fixed["checks"]["turnover_matches"]
    quote=answers[R]
    p,l,w=quote["findings"]
    assert [(x["expiring"],x["renewal"],x["change"],x["percent"]) for x in (p,l,w)]==[(4000000,3600000,-400000,"-10"),(50000000,30000000,-20000000,"-40"),(24,None,None,None)]
    assert w["reason"] and w["sources"]==["E1.waiting_hours","Q1.waiting_hours"]
    assert all(x["sources"]==["E1."+x["term"],"Q1."+x["term"]] for x in (p,l,w))
    assert len(quote["checks"]["questions"])==2
    assert answers[R+"-corrected"]["findings"][2]["change"]==0
    assert all(x["change"]==0 for x in answers[R+"-equal"]["findings"])
    zero=answers[R+"-zero"]["findings"][0]
    assert zero["percent"] is None and zero["percent_reason"] and zero["change"]==3600000
    for k in ("currency","period"):
        assert all(x["change"] is None and x["reason"] for x in answers[R+"-"+k]["findings"])
    b=answers[B]
    assert [(x["row"],x["status"]) for x in b["findings"]]==list(zip("ABCDE",["accepted","accepted","duplicate","held","accepted"]))
    assert b["findings"][2]["reason"]=="Duplicate of B" and b["findings"][-1]["premium_minor"]==-10000
    assert b["checks"]["totals_minor"]=={"GBP":dict(received=240000,accepted=150000,held=30000,duplicate=60000)}
    assert answers[B+"-reordered"]["findings"]==b["findings"]
    assert answers[B+"-corrected"]["checks"]["totals_minor"]["GBP"]["accepted"]==180000
    assert all(x["status"]=="held" for x in answers[B+"-conflict"]["findings"][1:4])
    assert answers[B+"-currencies"]["checks"]["totals_minor"]=={"GBP":dict(received=210000,accepted=150000,held=0,duplicate=60000),"EUR":dict(received=30000,accepted=0,held=30000,duplicate=0)}
    x=answers[X]
    assert x["findings"]==answers[X+"-corrected"]["findings"]
    faulty=answers[X+"-faulty"]["findings"]
    assert faulty[0]==x["findings"][0] and faulty[2]==x["findings"][2]
    assert faulty[1]["calculations"] is None and faulty[1]["missing"]==["L12"] and faulty[1]["repeated"]==["L11"]
    for case,expected in zip(x["findings"],[[(500,700),(500,700)],[(0,1200),(400,800)],[(0,1200),(0,1200)]]):
        assert case["exact_membership"]
        for calc,(ceded,retained) in zip(case["calculations"],expected):
            assert calc["ceded_minor"]==ceded*100000 and calc["retained_minor"]==retained*100000
            assert sorted(k for step in calc["trace"] for k in step["sources"])==[f"L{i:02}" for i in range(1,13)]
    print("PASS B · four reference keys, exact membership, signs, citations, balances, variants and withheld calculations")


def failures():
    bad=[[],["--task"],["--task","PRIVATE_SENTINEL"],command(S)+["--task",TASKS[S]],command(S)+["--format","PRIVATE_SENTINEL"],
         command(S,R),command(S)[:-1]+["2"],command(R)+["--loss-minor","1"],command(R,R+"-corrected")+["--premium-minor","2"],
         command(X)+["--scope","annual","--loss-minor","0"],command(X)+["--scope","PRIVATE_SENTINEL"],command(X)+["--file","PRIVATE_SENTINEL"]]
    bad += [command(X)+["--loss-minor",v] for v in ["-1","0","1.0","+1"," 1","01","50000001","1"*500,"١"]]
    for args in bad:
        err=run(args,2)
        assert err["state"]=="invalid" and err["field"] and "findings" not in err
    for scope in ["live","annual"]:
        assert run(command(X)+["--scope",scope],3)["state"]=="unsupported"
    for n in [0,1,10000000]:
        p=run(command(R)+["--premium-minor",str(n)],1)["findings"][0]
        assert p["change"]==n-4000000
    for n in [1,40000000,40000001,50000000]:
        result=run(command(X)+["--loss-minor",str(n)],0)
        for group,size in zip(result["findings"],(12,6,1)):
            for calc,a in zip(group["calculations"],(60000000,40000000)):
                total=n*size
                per_event=0 if total<=a else 50000000 if total>=a+50000000 else total-a
                assert calc["retained_minor"]==12*n-per_event*(12//size)
    print("PASS B ·",len(bad),"invalid inputs, scope precedence, exact pennies, limits and field bounds")


def isolation():
    script="""import sys,runpy
def guard(event,args):
    if event.startswith(('socket.','subprocess.','os.system','os.listdir','os.scandir')):
        raise RuntimeError('unexpected access '+event)
    if event=='open' and isinstance(args[0],str) and not (args[0].startswith(sys.base_prefix) or args[0].startswith(sys.argv[1]+'/')):
        raise RuntimeError('unexpected file')
import hashlib, csv, collections, json, fractions, pathlib, re
sys.addaudithook(guard)
runner=runpy.run_path(sys.argv[1]+'/lab.py')
for task,presets in json.loads(runner['run'](['--list'])[0]).items():
    for preset in presets:
        assert runner['run'](['--task',task,'--preset',preset,'--version','1.0.1'])[1]<2
"""
    assert process("-c",script,str(site))[0]==0
    print("PASS D · all presets under Python audit guard against outbound connections, directory discovery and extra file access")
