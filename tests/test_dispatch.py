import unittest
from src.road_network import build_graph, read_rows
from src.resource_manager import Inventory
from src.prioritization import rank_incidents
from src.allocation import dispatch


def sample_route(graph, start, end):
    # Fixture for the two starter incidents. Emma supplies the real router.
    if not graph[end]:
        return {"status": "unreachable"}
    if end == "L003":
        return {"status": "reachable", "route": [start, "L002", end], "travel_time": 9}
    return {"status": "reachable", "route": [start, "L004", end], "travel_time": 14}


class DispatchTests(unittest.TestCase):
    def setUp(self):
        self.reports = read_rows("incidents.csv")
        self.stock = Inventory(read_rows("resources.csv"))

    def test_time_cutoff(self):
        ready, _ = rank_incidents(self.reports, 1)
        self.assertEqual([case["id"] for case in ready], ["I001"])

    def test_earlier_report_breaks_tie(self):
        self.reports[0]["severity"] = "critical"
        ready, _ = rank_incidents(reversed(self.reports), 2)
        self.assertEqual(ready[0]["id"], "I001")

    def test_missing_severity(self):
        self.reports[0]["severity"] = ""
        self.assertEqual(rank_incidents(self.reports, 2)[1], ["I001"])

    def test_no_double_assignment(self):
        args = (build_graph(), self.reports, self.stock, 2, sample_route)
        result = dispatch(*args)
        self.assertEqual(result[0]["case"], "I002")
        self.assertEqual(result[1]["status"], "waiting")
        dispatch(*args)
        self.assertEqual(self.stock.assignments, {"I002": "A01"})
        self.assertEqual(self.stock.units["V01"]["status"], "available")

    def test_blocked_case_stays_open(self):
        result = dispatch(build_graph({"R002", "R004"}), self.reports, self.stock, 2, sample_route)
        self.assertEqual(result[0]["status"], "waiting")
        self.assertEqual(self.stock.assignments, {"I001": "A01"})
