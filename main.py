"""Check the shared data before implementing the routing algorithm."""
from src.road_network import build_graph, read_rows


def main():
    graph = build_graph()
    names = {row["id"]: row["name"] for row in read_rows("locations.csv")}
    for filename in ("incidents.csv", "resources.csv", "stops.csv"):
        for row in read_rows(filename):
            if row["location"] not in graph:
                raise ValueError(f"Unknown location in {filename}: {row['location']}")
    print(f"{len(graph)} locations | {sum(map(len, graph.values())) // 2} open roads")
    print("Direct connections from Mulago Hospital")
    for destination, minutes in graph["L001"]:
        print(f"  {names[destination]}: {minutes} minutes")


if __name__ == "__main__":
    main() 
