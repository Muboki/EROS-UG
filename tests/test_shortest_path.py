import unittest

from src.road_network import build_graph
from src.shortest_path import find_shortest_path


class RoutingTests(unittest.TestCase):
    def test_open_detour_and_reopening(self):
        for closed, via, minutes in [
            (set(), "L002", 9),
            ({"R002"}, "L004", 12),
            (set(), "L002", 9),
        ]:
            with self.subTest(closed=closed):
                result = find_shortest_path(build_graph(closed), "L001", "L003")
                self.assertEqual(result, {
                    "status": "reachable",
                    "route": ["L001", via, "L003"],
                    "travel_time": minutes,
                })

    def test_unreachable(self):
        graph = build_graph({"R002", "R004"})
        self.assertEqual(find_shortest_path(graph, "L001", "L003"), {
            "status": "unreachable", "route": [], "travel_time": None
        })

    def test_already_there(self):
        result = find_shortest_path(build_graph(), "L001", "L001")
        self.assertEqual(result["route"], ["L001"])
        self.assertEqual(result["travel_time"], 0)

    def test_unknown_id(self):
        with self.assertRaises(ValueError):
            find_shortest_path(build_graph(), "L001", "missing")

    def test_first_discovered_route_can_be_improved(self):
        graph = {"A": [("B", 10), ("C", 2)], "C": [("B", 1)], "B": []}
        result = find_shortest_path(graph, "A", "B")
        self.assertEqual(result["route"], ["A", "C", "B"])
        self.assertEqual(result["travel_time"], 3)
