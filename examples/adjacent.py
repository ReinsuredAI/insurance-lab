"""Four small reconciliation examples on fictional amounts. No file or network inputs."""
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
import json


def loss_run(rows, expected_ids):
    counts = Counter(r[0] for r in rows)
    if counts != Counter(expected_ids):
        return {"incurred_minor": None, "reason": "Claim membership mismatch"}
    if any(None in (paid, outstanding) for _, paid, outstanding in rows):
        return {"incurred_minor": None, "reason": "Missing component"}
    return {"incurred_minor": sum(paid + outstanding for _, paid, outstanding in rows)}


def placement(rows):
    if any(signed is None for _, _, signed in rows):
        return {"gap_bps": None, "reason": "Missing signed share"}
    if len(set(r[0] for r in rows)) != len(rows) or any(
        not 0 <= signed <= written <= 10000 for _, written, signed in rows
    ):
        return {"gap_bps": None, "reason": "Check line identity and share bounds"}
    # Positive = unplaced. Negative = oversigned. Never normalise automatically.
    return {"gap_bps": 10000 - sum(signed for _, _, signed in rows)}


def portion(minor, basis_points):
    if type(minor) is not int or type(basis_points) is not int or not 0 <= basis_points <= 10000:
        raise ValueError("Expected signed pennies and whole basis points in range.")
    return int((Decimal(minor) * basis_points / 10000).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def quota_share(gross, share, rate):
    ceded = portion(gross, share)
    commission = portion(ceded, rate)
    return dict(ceded_minor=ceded, retained_minor=gross-ceded,
                commission_minor=commission, net_minor=ceded-commission)


if __name__ == "__main__":
    print(json.dumps({
        "synthetic": True, "currency": "GBP",
        "loss_run": loss_run([("C1",125000,50000),("C2",50000,0)],["C1","C2"]),
        "placement": placement([("A",6000,5500),("B",5000,4000)]),
        "premium": quota_share(1000000,4000,2500),
        "cancellation": quota_share(-10000,4000,2500)
    }, indent=2, sort_keys=True))
