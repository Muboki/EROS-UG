"""Serial dispatch for one pre-departure road snapshot."""
from src.prioritization import rank_incidents


def dispatch(graph, reports, inventory, now, route):
    """For n reports and u units, at most n*u route queries after ranking.

    Pass Emma's find_shortest_path as route. Reuse the inventory across
    calls to preserve reservations. Use a new one for independent scenarios.
    """
    ready, review = rank_incidents(reports, now)
    decisions = [{"case": case, "status": "review", "reason": "incomplete report"}
                 for case in review if case not in inventory.assignments]
    for report in ready:
        case = report["id"]
        if case in inventory.assignments:
            continue
        target = report["location"]
        if target not in graph:
            decisions.append({"case": case, "status": "review", "reason": "unknown location"})
            continue
        best = None
        reason = "no available ambulance"
        for unit in inventory.available_ambulances():
            result = route(graph, unit["location"], target)
            if result["status"] == "unreachable":
                reason = "unreachable from available ambulances"
                continue
            candidate = (result["travel_time"], unit["id"], result)
            if best is None or candidate[:2] < best[:2]:
                best = candidate
        if best is None:
            decisions.append({"case": case, "status": "waiting", "reason": reason})
            continue
        minutes, unit_id, result = best
        inventory.reserve(unit_id, case)
        decisions.append({"case": case, "status": "assigned", "unit": unit_id,
                          "travel_time": minutes, "route": result["route"],
                          "reason": "fastest available ambulance for ranked case"})
    return decisions
