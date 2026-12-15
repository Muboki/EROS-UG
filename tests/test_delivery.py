import unittest
from src.parallel_processing import travel_times
from src.multi_stop import nearest_tour
from src.route_optimization import exact_tour


def sample_route(graph, start, end):
    # Points on a line form a small independent test fixture.
    if graph[start] is None or graph[end] is None:
        return {"travel_time": None}
    return {"travel_time": abs(graph[start] - graph[end])}


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.points = {"D": 0, "A": 1, "B": -2, "C": 5}
        self.stops = ["A", "B", "C"]
        self.costs = travel_times(self.points, "D", self.stops, sample_route)

    def test_same_costs_as_serial(self):
        serial = travel_times(self.points, "D", self.stops, sample_route, workers=1)
        self.assertEqual(self.costs, serial)
        self.assertEqual(len(serial), 12)

    def test_greedy_can_cost_more(self):
        greedy = nearest_tour("D", self.stops, self.costs)
        exact = exact_tour("D", self.stops, self.costs)
        self.assertEqual(greedy["travel_time"], 16)
        self.assertEqual(exact["travel_time"], 14)

    def test_unreachable_shelter(self):
        self.points["C"] = None
        costs = travel_times(self.points, "D", self.stops, sample_route)
        for planner in (nearest_tour, exact_tour):
            self.assertEqual(planner("D", self.stops, costs)["blocked"], ["C"])

    def test_no_stops(self):
        for planner in (nearest_tour, exact_tour):
            self.assertEqual(planner("D", [], {})["travel_time"], 0)

    def test_duplicate_stop(self):
        with self.assertRaises(ValueError):
            travel_times(self.points, "D", ["A", "A"], sample_route)
