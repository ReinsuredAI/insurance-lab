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


CASE = {'id': 'compare-claim-snapshots',
 'presets': ['claim-snapshots', 'claim-snapshots-changed', 'claim-snapshots-missing'],
 'method': 'Use matching claims and cumulative snapshots on one basis. Distinguish a reserve '
           'release from a negative payment.',
 'steps': [('paid_change', 'current_paid - prior_paid', ['current_paid', 'prior_paid']),
           ('incurred_change',
            'current_incurred - prior_incurred',
            ['current_incurred', 'prior_incurred']),
           ('reserve_change', 'incurred_change - paid_change', ['incurred_change', 'paid_change'])],
 'values': {'prior_paid': [10000000, 10000000, 10000000],
            'current_paid': [12500000, 12500000, 12500000],
            'prior_incurred': [18000000, 18000000, 18000000],
            'current_incurred': [19500000, 20500000, None]},
 'units': {'prior_paid': 'GBP minor',
           'current_paid': 'GBP minor',
           'prior_incurred': 'GBP minor',
           'current_incurred': 'GBP minor',
           'paid_change': 'GBP minor',
           'incurred_change': 'GBP minor',
           'reserve_change': 'GBP minor'},
 'variants': ['Original case', 'Change current incurred only', 'Withhold current incurred']}
TASKS = {CASE["id"]: CASE}


def compute(prior_paid, current_paid, prior_incurred, current_incurred):
    paid_change = None if None in (current_paid, prior_paid,) else current_paid - prior_paid
    incurred_change = None if None in (current_incurred, prior_incurred,) else current_incurred - prior_incurred
    reserve_change = None if None in (incurred_change, paid_change,) else incurred_change - paid_change
    return {
        "paid_change": paid_change,
        "incurred_change": incurred_change,
        "reserve_change": reserve_change,
    }
