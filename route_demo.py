"""Replay the synthetic Mulago Hospital to Bwaise scenarios."""
from src.road_network import build_graph, read_rows
from src.shortest_path import find_shortest_path


def main():
    names = {row["id"]: row["name"] for row in read_rows("locations.csv")}
    scenarios = [
        ("All roads open", set()),
        ("R002 closed", {"R002"}),
        ("R002 and R004 closed", {"R002", "R004"}),
        ("Both roads reopened", set()),
    ]
    for label, closed in scenarios:
        result = find_shortest_path(build_graph(closed), "L001", "L003")
        if result["status"] == "unreachable":
            print(f"{label}: Bwaise unreachable")
            continue
        path = " -> ".join(names[location] for location in result["route"])
        print(f"{label}: {path} ({result['travel_time']} minutes)")


if __name__ == "__main__":
    main()
