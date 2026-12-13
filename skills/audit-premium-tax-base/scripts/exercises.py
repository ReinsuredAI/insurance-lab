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


CASE = {'id': 'audit-premium-tax-base',
 'presets': ['premium-tax-base', 'premium-tax-base-changed', 'premium-tax-base-missing'],
 'method': 'The rate and exemption are invented for reconciliation. They convey no jurisdictional '
           'tax rule. Seek an approved tax basis for real records.',
 'steps': [('wrong',
            'part(written + taxable_fee, specimen_rate)',
            ['specimen_rate', 'written', 'taxable_fee']),
           ('correct',
            'part(written - exempt + taxable_fee, specimen_rate)',
            ['specimen_rate', 'taxable_fee', 'written', 'exempt']),
           ('difference', 'wrong - correct', ['wrong', 'correct'])],
 'values': {'written': [10000000, 10000000, 10000000],
            'exempt': [1800000, 0, None],
            'taxable_fee': [200000, 200000, 200000],
            'specimen_rate': [800, 800, 800]},
 'units': {'written': 'GBP minor',
           'exempt': 'GBP minor',
           'taxable_fee': 'GBP minor',
           'specimen_rate': 'basis points',
           'wrong': 'GBP minor',
           'correct': 'GBP minor',
           'difference': 'GBP minor'},
 'variants': ['Original case', 'Change exempt only', 'Withhold exempt']}
TASKS = {CASE["id"]: CASE}


def compute(written, exempt, taxable_fee, specimen_rate):
    wrong = None if None in (specimen_rate, written, taxable_fee,) else part(written + taxable_fee, specimen_rate)
    correct = None if None in (specimen_rate, taxable_fee, written, exempt,) else part(written - exempt + taxable_fee, specimen_rate)
    difference = None if None in (wrong, correct,) else wrong - correct
    return {
        "wrong": wrong,
        "correct": correct,
        "difference": difference,
    }
