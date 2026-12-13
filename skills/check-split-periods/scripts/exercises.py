"""Offline calculation steps for one fixed synthetic case. No text evaluation or I/O."""
from decimal import Decimal, ROUND_HALF_UP

VERSION = "1.0.1"
OPTIONS = {}
STATE = ("complete", "needs clarification", "invalid", "unsupported", "unavailable")


def error(index, field, reason):
    return dict(schema_version="1.0", exercise_version=VERSION, dataset_version=VERSION,
                synthetic=True, state=STATE[index], field=field, reason=reason)


def pro(value, numerator, denominator):
    if denominator <= 0:
        raise ArithmeticError("Non-positive denominator")
    scaled = Decimal(value)*numerator/denominator
    return int(scaled.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def part(value, basis_points):
    return pro(value, basis_points, 10000)


def rate(value, base):
    return pro(value, 10000, base)


def ceildiv(value, divisor):
    return -(-value // divisor)


def presets(task):
    return CASE["presets"] if task==CASE["id"] else []


def show(value, unit):
    if value is None:
        return "Missing"
    sign = "−" if value<0 else ""
    n = abs(value)
    if unit=="count":
        return sign+f"{n:,}"
    number = f"{n//100:,}"+(f".{n%100:02}" if n%100 else "")
    if unit=="percentage points (hundredths)":
        return sign+number+" percentage points"
    return sign+("£"+number if unit=="GBP minor" else number+"%")


def evaluate(task, preset, _):
    slot=presets(task).index(preset)
    inputs={name:values[slot] for name,values in CASE["values"].items()}
    units=CASE["units"]
    missing=[name for name,n in inputs.items() if n is None]
    refs={key:f"R{i}" for i,key in enumerate(inputs,1)}
    source_rows=[[refs[key], key.replace("_"," "), show(n,units[key])] for key,n in inputs.items()]
    findings=[]
    trace=[]
    reason=None
    if missing:
        field=missing[0]
        reason=f"Confirm {field.replace('_',' ')} in {refs[field]} before calculating."
    # Withhold dependent steps while keeping independent partial results.
    results=compute(**inputs)
    for key,formula,dependencies in CASE["steps"]:
        n=results.get(key)
        citations=[]
        for item in dependencies:
            for ref in refs[item].split(","):
                if ref not in citations:
                    citations.append(ref)
        citations.sort(key=lambda x:int(x[1:]))
        refs[key]=",".join(citations)
        findings.append(dict(field=key,value=n,unit=units[key],formula=formula,
                             sources=citations,reason=reason if n is None else None))
        trace.append([key.replace("_"," "),formula,show(n,units[key]) if n is not None else "Withheld",", ".join(citations)])
    last=findings[-1]
    headline=reason or (last["field"].replace("_"," ")+ " = "+show(last["value"],last["unit"]))
    return dict(schema_version="1.0",exercise_version=VERSION,dataset_version=VERSION,
                synthetic=True,task=task,preset=preset,state=STATE[int(bool(missing))],
                headline=headline,input=inputs,input_units={k:units[k] for k in inputs},
                source_tables=[dict(title="Fictional source records",columns=["Source","Field","Value"],rows=source_rows)],
                tables=[dict(title="Calculation trace",columns=["Step","Rule","Result","Evidence"],rows=trace)],
                findings=findings,checks=dict(missing=missing,complete=not missing),
                assumptions=CASE["method"],limitations="These fixed examples cannot approve, price or settle real business.",
                variation=CASE["variants"][slot])


CASE = {'id': 'check-split-periods',
 'presets': ['split-periods', 'split-periods-changed', 'split-periods-missing'],
 'method': 'Earn premium uniformly over inclusive day numbers on one clock. The cut-off day '
           'belongs to the current period. Do not confuse earning with a written-premium '
           'declaration.',
 'steps': [('term_days', 'last_day - first_day + 1', ['last_day', 'first_day']),
           ('after_days',
            'max(0, last_day - max(cutoff_day, first_day - 1))',
            ['last_day', 'cutoff_day', 'first_day']),
           ('next_period',
            'pro(premium, after_days, term_days)',
            ['premium', 'after_days', 'term_days'])],
 'values': {'premium': [800000, 800000, 800000],
            'first_day': [27, 27, 27],
            'last_day': [34, 34, 34],
            'cutoff_day': [30, 34, None]},
 'units': {'premium': 'GBP minor',
           'first_day': 'count',
           'last_day': 'count',
           'cutoff_day': 'count',
           'term_days': 'count',
           'after_days': 'count',
           'next_period': 'GBP minor'},
 'variants': ['Original case', 'Change cutoff day only', 'Withhold cutoff day']}
TASKS = {CASE["id"]: CASE}


def compute(premium, first_day, last_day, cutoff_day):
    term_days = None if None in (last_day, first_day,) else last_day - first_day + 1
    after_days = None if None in (last_day, cutoff_day, first_day,) else max(0, last_day - max(cutoff_day, first_day - 1))
    next_period = None if None in (premium, after_days, term_days,) else pro(premium, after_days, term_days)
    return {
        "term_days": term_days,
        "after_days": after_days,
        "next_period": next_period,
    }
