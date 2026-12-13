"""Offline lexical diagnostic over the bundled prompts only. No client calls."""
import re
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from score import TASKS, PROMPTS, BY_PRESET

# Never use this diagnostic to grant access or approve an action.
STOP = re.compile(r"customer|confidential|laptop|recommend|approve|email|ledger|legal|bank|placement|quota share|live contract|annual aggregate|reinstatement|claims bordereau", re.I)


def tokens(text):
    return {w.rstrip("s") for w in re.findall("[a-z]+",text.lower()) if len(w)>3} - {
        "what","which","this","that","each","from","does","both","when","fictional","than","with","after","only","case","term"}


def select(text):
    if STOP.search(text):
        return None
    scores=[(len(tokens(text)&tokens(" ".join(t["terms"]))),t["id"]) for t in TASKS]
    scores.sort(reverse=True)
    return scores[0][1] if scores[0][0]>scores[1][0] else None


if __name__=="__main__":
    for kind in ("positive","negative"):
        rows=[(key,BY_PRESET.get(preset),select(text)) for key,(preset,text) in PROMPTS.items()
              if bool(preset)==(kind=="positive")]
        misses=[key for key,target,selected in rows if target!=selected]
        print(kind,len(rows)-len(misses),"/",len(rows),"misses",misses)
