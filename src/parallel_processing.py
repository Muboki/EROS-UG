"""Independent read-only route queries on a single road snapshot."""
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations


def travel_times(graph, depot, stops, route, workers=4):
    """Compute k(k+1) directed costs for k shelters. O(k²) stored costs.

    Pass Emma's find_shortest_path as route. The caller owns the snapshot
    and must not modify it while the batch is running.
    """
    points = [depot, *stops]
    if len(set(points)) != len(points):
        raise ValueError("Use distinct shelters and a separate depot")
    if any(point not in graph for point in points):
        raise ValueError("Unknown depot or shelter")
    pairs = list(permutations(points, 2))

    def query(pair):
        start, end = pair
        return route(graph, start, end)["travel_time"]

    if workers == 1:
        return {pair: query(pair) for pair in pairs}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return dict(zip(pairs, pool.map(query, pairs)))
