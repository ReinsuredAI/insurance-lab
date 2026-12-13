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


CASE = {'id': 'calculate-sliding-commission',
 'presets': ['sliding-commission', 'sliding-commission-changed', 'sliding-commission-missing'],
 'method': 'Move commission by half a percentage point per loss ratio point in the opposite '
           'direction. Cap and floor the resulting rate. Report changes in percentage points.',
 'steps': [('indicated',
            'provisional + pro(target - loss_ratio, 1, 2)',
            ['provisional', 'target', 'loss_ratio']),
           ('bounded',
            'min(cap_pct, max(floor_pct, indicated))',
            ['cap_pct', 'floor_pct', 'indicated']),
           ('movement', 'bounded - provisional', ['bounded', 'provisional'])],
 'values': {'loss_ratio': [6200, 9000, None],
            'target': [7000, 7000, 7000],
            'provisional': [3000, 3000, 3000],
            'floor_pct': [2000, 2000, 2000],
            'cap_pct': [3500, 3500, 3500]},
 'units': {'loss_ratio': 'basis points',
           'target': 'basis points',
           'provisional': 'basis points',
           'floor_pct': 'basis points',
           'cap_pct': 'basis points',
           'indicated': 'basis points',
           'bounded': 'basis points',
           'movement': 'percentage points (hundredths)'},
 'variants': ['Original case', 'Change loss ratio only', 'Withhold loss ratio']}
TASKS = {CASE["id"]: CASE}


def compute(loss_ratio, target, provisional, floor_pct, cap_pct):
    indicated = None if None in (provisional, target, loss_ratio,) else provisional + pro(target - loss_ratio, 1, 2)
    bounded = None if None in (cap_pct, floor_pct, indicated,) else min(cap_pct, max(floor_pct, indicated))
    movement = None if None in (bounded, provisional,) else bounded - provisional
    return {
        "indicated": indicated,
        "bounded": bounded,
        "movement": movement,
    }
