import unittest

from src.road_network import build_graph


class NetworkTests(unittest.TestCase):
    def test_two_way_road(self):
        graph = build_graph()
        self.assertIn(("L002", 4), graph["L001"])
        self.assertIn(("L001", 4), graph["L002"])

    def test_detour_available(self):
        graph = build_graph({"R002"})
        self.assertEqual(graph["L003"], [("L004", 6)])
        self.assertNotIn(("L003", 5), graph["L002"])

    def test_isolated_destination(self):
        graph = build_graph({"R002", "R004"})
        self.assertEqual(graph["L003"], [])
        self.assertEqual(len(build_graph()["L003"]), 2)
