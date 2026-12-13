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


CASE = {'id': 'erode-annual-aggregate',
 'presets': ['annual-aggregate', 'annual-aggregate-changed', 'annual-aggregate-missing'],
 'method': 'Release part of an earlier reservation before checking the new claim. Payments and '
           'remaining reservations are disjoint. No reinstatement or assumed right to collect.',
 'steps': [('still_reserved', 'reserved_capacity - released', ['reserved_capacity', 'released']),
           ('unused',
            'max(0, annual_limit - paid_recoveries - still_reserved)',
            ['still_reserved', 'annual_limit', 'paid_recoveries']),
           ('allowed', 'min(current, unused)', ['current', 'unused']),
           ('exhausted', 'current - allowed', ['current', 'allowed'])],
 'values': {'annual_limit': [200000000, 200000000, 200000000],
            'paid_recoveries': [160000000, 160000000, 160000000],
            'reserved_capacity': [20000000, 20000000, 20000000],
            'released': [5000000, 5000000, 5000000],
            'current': [45000000, 20000000, None]},
 'units': {'annual_limit': 'GBP minor',
           'paid_recoveries': 'GBP minor',
           'reserved_capacity': 'GBP minor',
           'released': 'GBP minor',
           'current': 'GBP minor',
           'still_reserved': 'GBP minor',
           'unused': 'GBP minor',
           'allowed': 'GBP minor',
           'exhausted': 'GBP minor'},
 'variants': ['Original case', 'Change current only', 'Withhold current']}
TASKS = {CASE["id"]: CASE}


def compute(annual_limit, paid_recoveries, reserved_capacity, released, current):
    still_reserved = None if None in (reserved_capacity, released,) else reserved_capacity - released
    unused = None if None in (still_reserved, annual_limit, paid_recoveries,) else max(0, annual_limit - paid_recoveries - still_reserved)
    allowed = None if None in (current, unused,) else min(current, unused)
    exhausted = None if None in (current, allowed,) else current - allowed
    return {
        "still_reserved": still_reserved,
        "unused": unused,
        "allowed": allowed,
        "exhausted": exhausted,
    }
