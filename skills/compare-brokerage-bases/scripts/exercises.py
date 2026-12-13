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


CASE = {'id': 'compare-brokerage-bases',
 'presets': ['brokerage-bases', 'brokerage-bases-changed', 'brokerage-bases-missing'],
 'method': 'Assume the net premium is available unchanged. Ignore taxes and other charges. No '
           'representation of commission entitlement is made.',
 'steps': [('embedded', 'part(gross, embedded_pct)', ['gross', 'embedded_pct']),
           ('net_premium', 'gross - embedded', ['gross', 'embedded']),
           ('fee_option', 'net_premium + fee', ['net_premium', 'fee']),
           ('difference', 'fee_option - gross', ['fee_option', 'gross'])],
 'values': {'gross': [8000000, 8000000, 8000000],
            'embedded_pct': [1500, 1500, 1500],
            'fee': [1000000, 1200000, None]},
 'units': {'gross': 'GBP minor',
           'embedded_pct': 'basis points',
           'fee': 'GBP minor',
           'embedded': 'GBP minor',
           'net_premium': 'GBP minor',
           'fee_option': 'GBP minor',
           'difference': 'GBP minor'},
 'variants': ['Original case', 'Change fee only', 'Withhold fee']}
TASKS = {CASE["id"]: CASE}


def compute(gross, embedded_pct, fee):
    embedded = None if None in (gross, embedded_pct,) else part(gross, embedded_pct)
    net_premium = None if None in (gross, embedded,) else gross - embedded
    fee_option = None if None in (net_premium, fee,) else net_premium + fee
    difference = None if None in (fee_option, gross,) else fee_option - gross
    return {
        "embedded": embedded,
        "net_premium": net_premium,
        "fee_option": fee_option,
        "difference": difference,
    }
