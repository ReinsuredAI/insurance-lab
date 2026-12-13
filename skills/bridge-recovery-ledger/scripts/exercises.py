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


CASE = {'id': 'bridge-recovery-ledger',
 'presets': ['recovery-ledger', 'recovery-ledger-changed', 'recovery-ledger-missing'],
 'method': 'Use distinct movements on one settlement currency and one reporting basis. No '
           'receivable is declared collectible. Check receipts against market references.',
 'steps': [('before_cash',
            'opening + new_recoverable + estimate_change',
            ['estimate_change', 'opening', 'new_recoverable']),
           ('after_cash', 'before_cash - receipts', ['before_cash', 'receipts']),
           ('closing', 'after_cash - write_off', ['after_cash', 'write_off'])],
 'values': {'opening': [50000000, 50000000, 50000000],
            'new_recoverable': [18000000, 18000000, 18000000],
            'estimate_change': [-3000000, -3000000, -3000000],
            'receipts': [45000000, 60000000, None],
            'write_off': [5000000, 5000000, 5000000]},
 'units': {'opening': 'GBP minor',
           'new_recoverable': 'GBP minor',
           'estimate_change': 'GBP minor',
           'receipts': 'GBP minor',
           'write_off': 'GBP minor',
           'before_cash': 'GBP minor',
           'after_cash': 'GBP minor',
           'closing': 'GBP minor'},
 'variants': ['Original case', 'Change receipts only', 'Withhold receipts']}
TASKS = {CASE["id"]: CASE}


def compute(opening, new_recoverable, estimate_change, receipts, write_off):
    before_cash = None if None in (estimate_change, opening, new_recoverable,) else opening + new_recoverable + estimate_change
    after_cash = None if None in (before_cash, receipts,) else before_cash - receipts
    closing = None if None in (after_cash, write_off,) else after_cash - write_off
    return {
        "before_cash": before_cash,
        "after_cash": after_cash,
        "closing": closing,
    }
