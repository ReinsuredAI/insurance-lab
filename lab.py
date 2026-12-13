"""Local, deterministic runner. Invoke with python3 -I -S lab.py."""
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
VERSION = "1.0.1"


def load_engine(folder=ROOT, pin=None):
    code = (folder / "exercises.py").read_bytes()
    expected = (folder / "engine.sha256").read_text().strip()
    if pin is not None and pin != expected:
        raise ValueError("Mismatched package")
    if hashlib.sha256(code).hexdigest() != expected:
        raise ValueError("Integrity check failed")
    import types
    engine = types.ModuleType("exercises")
    exec(compile(code, "exercises.py", "exec"), engine.__dict__)
    if engine.VERSION != VERSION:
        raise ValueError("Incompatible runner")
    return engine


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=2) + "\n"


def cells(row):
    for item in row:
        s = str(item)
        if s.lstrip().startswith(("=", "+", "-", "@")) or any(c in s for c in "\r\n\t"):
            raise ValueError("Unsafe spreadsheet cell")
        yield s


def spreadsheet(result):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\r\n")
    writer.writerow(["Synthetic exercise", "Version", "Preset", "State", "Table", "Row", "Field", "Value"])
    for t in result["source_tables"] + result["tables"]:
        for i, row in enumerate(t["rows"], 1):
            for key, val in zip(t["columns"], row):
                writer.writerow(cells([result["task"], VERSION, result["preset"], result["state"], t["title"], i, key, val]))
    return stream.getvalue()


def parse(e, args):
    fields = {}
    keys = ("task","preset","version","format","premium-minor","loss-minor","scope")
    if len(args)%2:
        return e.error(2,"arguments","Expected option and value pairs.")
    for k,v in zip(args[::2], args[1::2]):
        if k not in ["--"+key for key in keys] or k[2:] in fields:
            return e.error(2,"arguments","Unknown or repeated option.")
        fields[k[2:]]=v
    task = fields.get("task")
    if task not in e.TASKS:
        return e.error(2,"task","Choose a listed task.")
    preset = fields.get("preset")
    if preset not in e.presets(task):
        return e.error(2,"preset","Choose a preset for this task.")
    if fields.get("version") != VERSION:
        return e.error(2,"version","Use the installed dataset version.")
    if fields.get("format","json") not in ("json","csv"):
        return e.error(2,"format","Choose json or csv.")
    if fields.get("scope","fictional") not in ("fictional","live","annual"):
        return e.error(2,"scope","Unknown scope.")
    value = None
    for target,(key,low,high,_) in e.OPTIONS.items():
        if key in fields:
            raw = fields[key]
            if target != task or preset != e.TASKS[task][0]:
                return e.error(2,key,"Use this choice only on its original matching preset.")
            if not re.fullmatch("0|[1-9][0-9]{0,8}",raw) or not low <= int(raw) <= high:
                return e.error(2,key,f"Use whole GBP pennies from {low} to {high}.")
            value=int(raw)
    if fields.get("scope","fictional") != "fictional":
        return e.error(3,"scope","Only fictional examples under the stated assumptions are supported.")
    return e.evaluate(task,preset,value)


def run(args):
    try:
        e = load_engine()
        if args == ["--version"]:
            return VERSION+"\n",0
        registry = json.loads((ROOT / "catalogue/registry.json").read_bytes())
        if args == ["--list"]:
            return encode({**{k:e.presets(k) for k in e.TASKS},
                           **{k:v["presets"] for k,v in registry.items()}}),0
        positions = [i for i in range(0,len(args)-1,2) if args[i]=="--task"]
        if len(positions)==1:
            task=args[positions[0]+1]
            if task in registry and re.fullmatch(r"[a-z0-9-]{1,64}",task):
                e=load_engine(ROOT/"skills"/task/"scripts",registry[task]["digest"])
        result = parse(e,args)
        status = e.STATE.index(result["state"])
        if status < 2 and "--format" in args and args[args.index("--format")+1]=="csv":
            return spreadsheet(result),status
        return encode(result),status
    except Exception:
        return encode(dict(schema_version="1.0",exercise_version=VERSION,dataset_version=VERSION,
                           synthetic=True,state="unavailable",field="runner",
                           reason="Verify checksums and retry with a clean copy of this version.")),4


if __name__ == "__main__":
    output, status = run(sys.argv[1:])
    sys.stdout.buffer.write(output.encode("utf-8"))
    sys.exit(status)
