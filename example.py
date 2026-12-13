"""Small subprocess integration. Compare a structured answer before displaying it."""
import json
from pathlib import Path
import subprocess
import sys


def renewal():
    root = Path(__file__).resolve().parent
    process = subprocess.run(
        [sys.executable, "-I", "-S", str(root / "lab.py"), "--task", "compare-renewal-quotes",
         "--preset", "orchard-renewal", "--version", "1.0.1", "--format", "json"],
        capture_output=True, timeout=10)
    answer = json.loads(process.stdout)
    if process.returncode not in (0, 1):
        raise RuntimeError(answer["reason"])
    expected = json.loads((root / "examples/orchard-renewal.json").read_bytes())
    if answer != expected or process.returncode != 1:
        raise ValueError("Unexpected response for the pinned renewal case.")
    return answer


def summary(answer):
    lines = [f"Orchard Foods | E1 to Q1 | {answer['state']}"]
    for title, item in zip(("Annual premium", "BI sublimit", "Waiting period"), answer["findings"]):
        if item["renewal"] is None:
            lines.append(f"{title}: {item['expiring']} hours to unknown. Ask for confirmation.")
        else:
            def gbp(key):
                return f"GBP {item[key] // 100:,}"
            lines.append(f"{title}: {gbp('expiring')} to {gbp('renewal')} ({item['percent']}%)")
    return "\n".join(lines)


if __name__ == "__main__":
    print(summary(renewal()))
