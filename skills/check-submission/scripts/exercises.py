"""Fictional data and deterministic calculations. No I/O."""
from collections import Counter, defaultdict
from fractions import Fraction

VERSION = "1.0.1"
SUB, REN, BDX, XOL = ("check-submission", "compare-renewal-quotes",
                      "reconcile-premium-bordereau", "compare-occurrence-xol")
TASKS = {
    SUB: ("orchard-intake", "Check a submission", "Is the submission complete enough to review?",
          ["Insurer", "Broker"], ["original", "corrected", "missing-only"],
          "F1 and the active broker record use annual GBP turnover for the same period and definition. Each location needs a schedule entry.",
          "Checklist completeness does not establish insurability or authority to quote.",
          "Check the fictional Orchard Foods submission. Cite each gap and conflict, then ask for clarification without guessing."),
    REN: ("orchard-renewal", "Compare renewal quotes", "What changed at renewal?",
          ["Broker", "Insurer"], ["original", "corrected", "zero", "equal", "currency", "period"],
          "Compare like periods and currencies. Percentage change uses the expiring amount as its denominator.",
          "A lower premium does not establish suitability. An omitted term remains unknown.",
          "Compare the fictional Orchard Foods quotes in pounds and percentages. Cite the records, identify the missing term and leave your question unsent."),
    BDX: ("orchard-premium", "Reconcile a premium bordereau", "Why does the premium statement fail to reconcile?",
          ["MGA", "Insurer"], ["original", "corrected", "reordered", "conflict", "currencies"],
          "Each transaction has one signed payload. The earliest alphabetical label wins identical ties. Balance each currency separately.",
          "This exercise cannot authorise posting or allocation of held amounts.",
          "Reconcile the fictional Orchard Foods premium statement. Explain every disposition and show how the signed totals balance."),
    XOL: ("twelve-losses", "Compare occurrence excess of loss", "When does a lower attachment change retained losses?",
          ["Reinsurer", "Insurer"], ["original", "faulty", "corrected"],
          "Twelve eligible fictional cyber losses. Each event has a fresh £500,000 limit and 100% share. No annual constraints, expenses or other cover.",
          "Each grouping is an alternative. Never sum the scenarios or infer common cause, coverage or entitlement.",
          "Compare the three fictional twelve-loss groupings. Check membership before calculating. Show event arithmetic and explain changes in retention.")
}
# Only these local overrides, in whole GBP pennies.
OPTIONS = {REN: ("premium-minor", 0, 10000000, 3600000),
           XOL: ("loss-minor", 1, 50000000, 10000000)}
CHANGES = {
    SUB: ["F1, S1 and B1 as received.", "S1 adds location B. On 2026-12-12 B2 supersedes B1 to correct the turnover transcription. B1 is retained.", "B2 corrects the turnover on 2026-12-12. S1 still lacks one entry."],
    REN: ["Q1 omits the waiting period.", "Q1 now confirms 24 hours.", "E1 premium is zero. Relative change is undefined.", "All quoted terms match E1.", "Q1 uses EUR. No exchange basis is provided.", "Q1 covers six months. No annual comparison is assumed."],
    BDX: ["Five rows as received.", "C was removed as a duplicate and D now identifies P3.", "Same rows in reverse order.", "C reports £601 for T2, contradicting B.", "D reports EUR. The balances stay separate."],
    XOL: ["Three alternative groupings.", "The second event of the two-event scenario repeats L11 in place of L12.", "Restored L12 in place of the repeated L11 after checking the loss register."]
}
STATE = ("complete", "needs clarification", "invalid", "unsupported", "unavailable")
GROUPS = ["One event", "Two equal events", "Twelve independent events"]


def presets(task):
    base, *rest = TASKS[task]
    return [base if v == "original" else base + "-" + v for v in rest[3]]


def table(title, columns, rows):
    return dict(title=title, columns=columns.split("|"), rows=rows)


def money(n, currency="GBP"):
    sign = "−" if n < 0 else ""
    major, minor = divmod(abs(n), 100)
    return sign + ("£" if currency == "GBP" else "€") + f"{major:,}" + (f".{minor:02d}" if minor else "")


def submission(v, _):
    f = dict(F1=dict(locations=2, turnover_minor=400000000),
             S1=["A", "B"] if v == "corrected" else ["A"],
             B1=dict(turnover_minor=450000000), currency="GBP")
    active = "B1"
    if v != "original":
        active = "B2"
        f[active] = dict(turnover_minor=400000000, supersedes="B1", date="2026-12-12")
    records = [["F1", "Declared locations", str(f["F1"]["locations"])],
               ["S1", "Scheduled locations", ", ".join(f["S1"])]]
    records += [[k, "Annual turnover", money(f[k]["turnover_minor"])] for k in ("F1", "B1", "B2") if k in f]
    missing = f["F1"]["locations"] - len(f["S1"])
    a, b = [f[k]["turnover_minor"] for k in ("F1", active)]
    gaps = []
    if missing:
        gaps.append(dict(issue="Missing location", sources=["F1.locations", "S1"], missing_count=missing,
                         question=f"Please supply the {missing} missing schedule entry."))
    if a != b:
        gaps.append(dict(issue="Turnover conflict", sources=["F1.turnover_minor", active+".turnover_minor"],
                         values_minor=[a, b], currency="GBP",
                         question=f"Which annual turnover is correct, {money(a)} or {money(b)}?"))
    rows = [[x["issue"], " · ".join(x["sources"]), x["question"]] for x in gaps]
    return (f, [table("Orchard Foods records", "Source|Field|Value", records)],
            gaps, [table("Checklist", "Finding|Sources|Clarification", rows or [["Complete", "F1 · S1 · "+active, "Both checks match."]])],
            dict(active_record=active, missing_count=missing, turnover_matches=a == b, open_issues=len(gaps)),
            f"{len(gaps)} open checklist issues", bool(gaps))


def renewal(v, premium):
    e = dict(currency="GBP", months=12, premium_minor=0 if v == "zero" else 4000000,
             sublimit_minor=50000000, waiting_hours=24)
    q = dict(currency="EUR" if v == "currency" else "GBP", months=6 if v == "period" else 12,
             premium_minor=premium, sublimit_minor=30000000, waiting_hours=24 if v == "corrected" else None)
    if v == "equal":
        q = e.copy()
    f = dict(E1=e, Q1=q)
    terms, output, results = [], [], []
    questions = []
    for key, name in [("premium_minor", "Premium"), ("sublimit_minor", "Business interruption sublimit"), ("waiting_hours", "Waiting period")]:
        hours = key == "waiting_hours"
        a, b = e[key], q[key]
        def show(value, record):
            if value is None:
                return "Unstated"
            return f"{value} hours" if hours else money(value, record["currency"])
        terms.append([name, show(a,e), show(b,q)])
        reason = None
        if b is None:
            reason = "Q1 does not state this term"
            questions.append("Please confirm the Q1 waiting period.")
        elif e["months"] != q["months"] or (not hours and e["currency"] != q["currency"]):
            reason = "Unlike periods or currencies"
            questions.append("Please supply comparable terms for " + name.lower() + ".")
        delta = None if reason else b-a
        pct = None if reason or not a else Fraction(100*delta, a)
        pct_reason = reason or ("Zero expiring baseline" if not a else None)
        results.append(dict(term=key, sources=["E1."+key, "Q1."+key], expiring=a, renewal=b,
                            unit="hours" if hours else "minor", expiring_currency=None if hours else e["currency"],
                            renewal_currency=None if hours else q["currency"], change=delta, reason=reason,
                            percent=str(pct) if pct is not None else None, percent_reason=pct_reason))
        output.append([name, "E1 → Q1", reason or show(delta,e), pct_reason or f"{pct}%".replace("-", "−")])
        if key == "sublimit_minor" and delta is not None and delta < 0:
            questions.append("Why has the business interruption sublimit fallen to " + show(b,q) + "?")
    src = table("Orchard Foods quotes", f"Term|E1 · {e['months']} months · GBP|Q1 · {q['months']} months · {q['currency']}", terms)
    tables = [table("Change from expiring terms", "Term|Sources|Difference|Change (%)", output)]
    if questions:
        tables.append(table("Unsent questions", "Draft for the broker", [[x] for x in questions]))
    unknown = sum(r["reason"] is not None for r in results)
    return (f, [src], results, tables, dict(unresolved=unknown, questions=questions),
            f"{3-unknown} comparable terms · {unknown} unresolved", bool(unknown))


def statement(v, _):
    raw = [["A","T1","P1",100000], ["B","T2","P2",60000], ["C","T2","P2",60100 if v=="conflict" else 60000],
           ["D","T3","P3" if v=="corrected" else None,30000], ["E","T4","P1",-10000]]
    if v=="reordered":
        raw.reverse()
    f = [dict(row=k, transaction=t, policy=p, premium_minor=n, currency="EUR" if v=="currencies" and k=="D" else "GBP")
         for k,t,p,n in raw if v!="corrected" or k!="C"]
    grouped = defaultdict(list)
    src = []
    for x in f:
        grouped[x["transaction"]].append(x)
        src.append([x["row"], x["transaction"], x["policy"] or "Missing", money(x["premium_minor"], x["currency"])])
    totals = {}
    results, rows = [], []
    for x in sorted(f, key=lambda z:z["row"]):
        peers = grouped[x["transaction"]]
        first = min(y["row"] for y in peers)
        payloads = {(y["currency"], y["policy"], y["premium_minor"]) for y in peers}
        status, reason = "accepted", "Cancellation" if x["premium_minor"]<0 else "Unique transaction"
        if len(payloads)>1:
            status,reason = "held","Conflicting versions"
        elif not x["policy"]:
            status,reason = "held","Missing policy"
        elif first != x["row"]:
            status,reason = "duplicate","Duplicate of "+first
        elif len(peers)>1:
            reason = "First label for identical records"
        c,n = x["currency"],x["premium_minor"]
        t = totals.setdefault(c, dict(received=0,accepted=0,held=0,duplicate=0))
        t["received"] += n
        t[status] += n
        refs = sorted(y["row"] for y in peers)
        results.append(dict(**x, status=status, reason=reason, sources=refs))
        rows.append([x["row"],status.title(),money(n,c),reason," · ".join(refs)])
    balances = []
    for c,t in sorted(totals.items()):
        if t["received"] != t["accepted"] + t["held"] + t["duplicate"]:
            raise ArithmeticError()
        balances.append([c]+[money(t[k], c) for k in ("received","accepted","held","duplicate")]+[money(t["received"]-t["accepted"],c)])
    count = Counter(x["status"] for x in results)
    return (f, [table("Signed statement", "Row|Transaction|Policy|Premium", src)], results,
            [table("Row decisions", "Row|Disposition|Premium|Reason|Sources", rows),
             table("Balance by currency", "Currency|Received|Accepted|Held|Duplicate|Difference",balances)],
            dict(balanced=True, totals_minor=totals, rows=dict(count)),
            f"{count['accepted']} accepted · {count['held']} held · {count['duplicate']} duplicate", bool(count["held"]))


def occurrence(v, amount):
    losses = {f"L{i:02d}":amount for i in range(1,13)}
    ids = list(losses)
    groups = {name:[ids[i:i+n] for i in range(0,12,n)] for name,n in zip(GROUPS,(12,6,1))}
    if v == "faulty":
        groups[GROUPS[1]][1][-1] = "L11"
    limit, attachments = 50000000, [60000000,40000000]
    f = dict(currency="GBP",losses_minor=losses,events=groups,limit_minor=limit,attachments_minor=attachments,share_percent=100)
    src = [table("Loss register · GBP", "Loss ID|Eligible loss", [[k,money(n)] for k,n in losses.items()]),
           table("Alternative events", "Grouping|Event|Loss IDs", [[g,str(i),", ".join(event)] for g,events in groups.items() for i,event in enumerate(events,1)])]
    results, report, traces, changed, blocked = [], [], [], [], []
    for g, events in groups.items():
        counts = Counter(k for event in events for k in event)
        valid = counts == Counter(ids)
        result = dict(grouping=g, sources=["events."+g, "losses_minor","limit_minor","attachments_minor","share_percent"],
                      exact_membership=valid, currency="GBP", calculations=None, reason=None)
        results.append(result)
        if not valid:
            missing = sorted(set(ids)-set(counts))
            repeated = sorted(k for k,n in counts.items() if n>1)
            reason = "Missing " + ", ".join(missing) + ". Repeated " + ", ".join(repeated) + ". Verify event membership."
            result.update(reason=reason, missing=missing, repeated=repeated)
            report.append([g]+["Withheld"]*4+[reason])
            blocked.append(g)
            continue
        result["calculations"] = []
        row = [g]
        trace = []
        gross = sum(losses.values())
        for a in attachments:
            steps = []
            for i,event in enumerate(events,1):
                total = sum(losses[k] for k in event)
                excess = max(total-a,0)
                ceded = min(limit,excess)
                steps.append(dict(event=i, sources=event, gross_minor=total, excess_minor=excess, ceded_minor=ceded))
                trace.append([str(i), money(total), money(a), money(excess), money(ceded)])
            recovery = sum(step["ceded_minor"] for step in steps)
            result["calculations"].append(dict(attachment_minor=a, gross_minor=gross, ceded_minor=recovery,
                                               retained_minor=gross-recovery, trace=steps))
            row += [money(recovery), money(gross-recovery)]
        delta = result["calculations"][0]["retained_minor"] - result["calculations"][1]["retained_minor"]
        if delta:
            changed.append(g)
        row.append(money(delta))
        report.append(row)
        traces.append(table(g+" · event trace", "Event|Gross|Attachment|Positive excess|Ceded", trace))
    title = "Retention falls for " + (", ".join(changed) if changed else "no verified grouping")
    if blocked:
        title = "Check membership before comparing all groupings"
    return (f,src,results,[table("Alternatives · never add rows","Grouping|Ceded at £600k|Retained at £600k|Ceded at £400k|Retained at £400k|Reduction",report)]+traces,
            dict(blocked=blocked, retention_falls=changed), title, bool(blocked))


def error(index, field, reason):
    return dict(schema_version="1.0", exercise_version=VERSION, dataset_version=VERSION, synthetic=True,
                state=STATE[index], field=field, reason=reason)


def evaluate(task, preset, value=None):
    variant = TASKS[task][4][presets(task).index(preset)]
    record, sources, findings, tables, checks, headline, open_items = {
        SUB:submission, REN:renewal, BDX:statement, XOL:occurrence
    }[task](variant, value if value is not None else OPTIONS.get(task, [None])[-1])
    return dict(schema_version="1.0", exercise_version=VERSION, dataset_version=VERSION, synthetic=True,
                task=task, preset=preset, variation=CHANGES[task][presets(task).index(preset)],
                assumptions=TASKS[task][5], limitations=TASKS[task][6], state=STATE[int(open_items)],
                input=record, source_tables=sources, findings=findings, checks=checks, headline=headline, tables=tables)
