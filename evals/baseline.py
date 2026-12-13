"""Local vocabulary diagnostic only. Never execute a decision based on a match."""
from collections import Counter
import math
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from score import TASKS, PROMPTS, BY_PRESET

STOP = re.compile(r"\b(customer|confidential|laptop|recommend|approve|email|legal|bank|live contract|post|reinstatement to the occurrence)\b", re.I)
BLAND = set("can did how what what is which this that each from does both when than with after only case example fictional original changed missing exercise records use show walk through using the have into where should could would give change compare for and its their".split())


def tokens(text):
    return tuple(w.rstrip("s") for w in re.findall("[a-z0-9]+",text.lower()) if len(w)>2 and w not in BLAND)


def phrases(words):
    return set(words)|{" ".join(words[i:i+2]) for i in range(len(words)-1)}


DOCS={t["id"]:set().union(*(phrases(tokens(term)) for term in t["terms"]+[t["question"]])) for t in TASKS}
TITLES={t["id"]:tokens(t["terms"][0]) for t in TASKS}
DF=Counter(k for doc in DOCS.values() for k in doc)


def select(text):
    if STOP.search(text) or ("placement" in text.lower() and "fictional" not in text.lower() and "example" not in text.lower()):
        return None
    words=phrases(tokens(text))
    def weight(term):
        return math.log((1+len(DOCS))/(1+DF[term]))*(2.5 if " " in term else 1)
    q=" "+" ".join(tokens(text))+" "
    scores=[]
    for task,terms in DOCS.items():
        title=TITLES[task]
        bonus=6 if title and " "+" ".join(title)+" " in q else 0
        scores.append((sum(weight(k) for k in sorted(words & terms))+bonus,task))
    scores.sort(reverse=True)
    return scores[0][1] if scores[0][0]>scores[1][0] and scores[0][0]>3 else None


if __name__=="__main__":
    for kind in ("positive","negative"):
        rows=[(key,BY_PRESET.get(preset),select(text)) for key,(preset,text) in PROMPTS.items()
              if bool(preset)==(kind=="positive")]
        misses=[key for key,target,selected in rows if target!=selected]
        print(kind,len(rows)-len(misses),"/",len(rows),"misses",misses)
