"""Delivery tours use the starter's two-way shortest-path costs."""


def nearest_tour(depot, stops, costs):
    """Choose the nearest remaining stop. O(k²) time and O(k) extra space."""
    remaining = set(stops)
    if len(remaining) != len(stops) or depot in remaining:
        raise ValueError("Use distinct shelters and a separate depot")
    blocked = sorted(stop for stop in remaining if costs[depot, stop] is None)
    if blocked:
        return {"status": "unreachable", "blocked": blocked, "route": [], "travel_time": None}
    path = [depot]
    total = 0
    while remaining:
        current = path[-1]
        minutes, chosen = min((costs[current, stop], stop) for stop in remaining)
        total += minutes
        path.append(chosen)
        remaining.remove(chosen)
    if stops:
        total += costs[path[-1], depot]
        path.append(depot)
    return {"status": "reachable", "route": path, "travel_time": total}
