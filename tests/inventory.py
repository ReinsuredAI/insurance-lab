"""Allow only the reviewed repository structure in the Git index."""
from pathlib import Path
from hashlib import sha256
import subprocess
import re

import json

ROOT=Path(__file__).resolve().parents[1]


def verify():
    paths=set(""".gitattributes .gitignore .github/ISSUE_TEMPLATE/synthetic-example.md .github/pull_request_template.md
.github/workflows/checks.yml README.md AGENTS.md CHANGELOG.md CONTRIBUTING.md LICENSE
docs/insurance-lab.svg docs/WORKFLOWS.md docs/SETUP.md docs/CLI.md docs/VERIFICATION.md docs/NEW_SKILL.md engine.sha256 exercises.py example.py lab.py
examples/README.md examples/adjacent.py examples/ADJACENT.md examples/adjacent.json
evals/README.md evals/baseline.py evals/score.py evals/prompts.json
skills/index.json skills/README.md tests/expansion.py
catalogue/broker.txt catalogue/insurer.txt catalogue/mga.txt catalogue/reinsurer.txt
catalogue/questions.txt catalogue/vocabulary.txt catalogue/build.py catalogue/engine.py
catalogue/runner.py catalogue/core.json catalogue/core-prompts.json catalogue/registry.json
catalogue/keys.json tests/check.py tests/reference.py tests/inventory.py""".split())
    for t in json.loads((ROOT/"skills/index.json").read_bytes())["tasks"]:
        key=t["id"]
        base=t["presets"][0]
        if t["expected"].endswith("/expected.json"):
            assert re.fullmatch("[a-z0-9-]+",key)
            paths.update(f"skills/{key}/{entry}" for entry in ["README.md","SKILL.md","worked.csv","cases.json","expected.json","scripts/lab.py","scripts/exercises.py","scripts/engine.sha256"])
            continue
        for name in t["presets"]:
            assert re.fullmatch("[a-z0-9-]+",name)
            paths.update(f"examples/{name}.{ext}" for ext in ("json","input.json","csv"))
        paths.update(f"skills/{key}/{entry}" for entry in ["README.md","SKILL.md","worked.csv",base+".json",base+".input.json","scripts/lab.py","scripts/exercises.py","scripts/engine.sha256"])
    if (ROOT/".git").exists():
        listed=set(subprocess.check_output(["git","ls-files"],cwd=ROOT,text=True).splitlines())
        assert listed==paths,"Unexpected tracked files or missing sources"
    # Pin the self-contained header so a changed image requires review.
    assert sha256((ROOT/"docs/insurance-lab.svg").read_bytes()).hexdigest()=="7d2448186e403de23ac82a806059f74dc4a50af7eff6a8a2a13747b81037812c"
    assert "](docs/insurance-lab.svg)" in (ROOT/"README.md").read_text()
    for name in paths:
        file=ROOT/name
        assert file.resolve()==file and file.is_file(),name
        text=file.read_text(encoding="utf-8")
        assert not re.search(r"(?i)/(?:Users|home|private|tmp)/[^\s/]+/|(?:BEGIN [A-Z ]*PRIVATE KEY-----)|(?:ghp_|sk-proj-)[A-Za-z0-9]{16,}",text),name
        if name.endswith((".json",".csv")) or name.endswith("SKILL.md"):
            assert not re.search(r"(?i)https?://|mailto:|@support|reinsured\.ai",text),name
    print("PASS",len(paths),"permitted project files; checks for paths, credential patterns and machine content")
