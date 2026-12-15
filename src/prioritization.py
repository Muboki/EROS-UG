"""Proposed ordering for the synthetic flood exercise."""
from heapq import heapify, heappop

SEVERITY = {"critical": 0, "high": 1, "moderate": 2, "low": 3}


def rank_incidents(reports, now):
    """Return ready cases and review IDs. O(n log n) time, O(n) space."""
    queue = []
    review = []
    seen = set()
    for report in reports:
        case = report["id"]
        if case in seen:
            raise ValueError(f"Duplicate incident: {case}")
        seen.add(case)
        arrival = int(report["arrival_minute"])
        if arrival > now:
            continue
        severity = (report.get("severity") or "").strip().lower()
        if severity not in SEVERITY or not report.get("location"):
            review.append(case)
            continue
        queue.append((SEVERITY[severity], arrival, case, report))
    heapify(queue)
    ordered = []
    while queue:
        ordered.append(heappop(queue)[3])
    return ordered, review
