"""Exact comparison for small synthetic shelter sets."""
from itertools import permutations


def exact_tour(depot, stops, costs):
    """Enumerate k! orders in O(k*k!) time and O(k) extra space."""
    if len(stops) > 8:
        raise ValueError("Exact comparison is limited to eight shelters")
    if len(set(stops)) != len(stops) or depot in stops:
        raise ValueError("Use distinct shelters and a separate depot")
    blocked = sorted(stop for stop in stops if costs[depot, stop] is None)
    if blocked:
        return {"status": "unreachable", "blocked": blocked, "route": [], "travel_time": None}
    if not stops:
        return {"status": "reachable", "route": [depot], "travel_time": 0}
    best = None
    for order in permutations(stops):
        path = [depot, *order, depot]
        total = sum(costs[a, b] for a, b in zip(path, path[1:]))
        candidate = (total, path)
        if best is None or candidate < best:
            best = candidate
    return {"status": "reachable", "route": best[1], "travel_time": best[0]}
