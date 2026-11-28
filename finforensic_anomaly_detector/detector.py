"""Statistical anomaly detection for transaction amounts."""

from __future__ import annotations

import math

def _amount(row):
    value = row.get("amount", row.get("Amount", 0))
    return abs(float(value))

def analyze(rows, threshold=2.5):
    """Flag transactions whose amount deviates strongly from the median."""
    amounts = [_amount(r) for r in rows]
    if not amounts:
        return {"summary": "no transactions", "flagged": [], "count": 0}
    ordered = sorted(amounts)
    median = ordered[len(ordered) // 2]
    mad = sorted(abs(a - median) for a in amounts)[len(amounts) // 2] or 1e-9
    flagged = [
        {"index": i, "amount": a, "robust_z": round(0.6745 * (a - median) / mad, 3)}
        for i, a in enumerate(amounts)
        if abs(0.6745 * (a - median) / mad) >= threshold
    ]
    return {"summary": f"{len(flagged)} anomalies", "count": len(flagged),
            "median": round(median, 2), "flagged": flagged}
