"""Fastest routes on a snapshot produced by build_graph."""
from heapq import heappop, heappush
from math import inf


def find_shortest_path(graph, start, end):
    """Run Dijkstra on non-negative road times. The graph stays read-only.

    With V locations and E roads, the lazy heap uses O(V + E) extra
    space and worst-case time O((V + E) log(V + E + 1)).
    """
    for location in (start, end):
        if location not in graph:
            raise ValueError(f"Unknown location: {location}")

    best = {start: 0}
    previous = {}
    pending = [(0, start)]

    while pending:
        minutes, current = heappop(pending)
        if minutes > best[current]:
            continue  # A faster route replaced this queue entry.

        # Only now is the destination's shortest travel time final.
        if current == end:
            route = [end]
            while route[-1] != start:
                route.append(previous[route[-1]])
            route.reverse()
            return {"status": "reachable", "route": route, "travel_time": minutes}

        for neighbour, road_minutes in graph[current]:
            candidate = minutes + road_minutes
            if candidate < best.get(neighbour, inf):
                best[neighbour] = candidate
                previous[neighbour] = current
                heappush(pending, (candidate, neighbour))

    return {"status": "unreachable", "route": [], "travel_time": None}
