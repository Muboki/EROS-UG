"""Read the group's synthetic, two-way road network."""
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data"


def read_rows(filename):
    with (DATA / filename).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def build_graph(closed_roads=()):
    """Create a new adjacency list for each scenario."""
    graph = {row["id"]: [] for row in read_rows("locations.csv")}
    for road in read_rows("roads.csv"):
        start, end = road["start"], road["end"]
        minutes = int(road["minutes"])
        if minutes < 0 or road["status"] not in {"open", "closed"}:
            raise ValueError(f"Invalid road: {road['id']}")
        if road["id"] in closed_roads or road["status"] == "closed":
            continue
        graph[start].append((end, minutes))
        graph[end].append((start, minutes))
    return graph
