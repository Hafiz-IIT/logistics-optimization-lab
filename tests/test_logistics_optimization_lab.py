import unittest

from logistics_optimization_lab import LogisticsGraph


class LogisticsOptimizationTests(unittest.TestCase):
    def test_selects_lower_weighted_route(self):
        g = LogisticsGraph()
        g.add_edge("A", "C", cost=10, time=1, risk=0)
        g.add_edge("A", "B", cost=2, time=2, risk=0)
        g.add_edge("B", "C", cost=2, time=2, risk=0)
        self.assertEqual(g.route("A", "C", cost_weight=1, time_weight=0)["path"], ["A", "B", "C"])

    def test_time_weight_changes_choice(self):
        g = LogisticsGraph()
        g.add_edge("A", "C", cost=10, time=1)
        g.add_edge("A", "B", cost=1, time=5)
        g.add_edge("B", "C", cost=1, time=5)
        self.assertEqual(g.route("A", "C", cost_weight=0, time_weight=1)["path"], ["A", "C"])

    def test_no_route_raises(self):
        g = LogisticsGraph()
        with self.assertRaises(ValueError):
            g.route("A", "B")

    def test_negative_or_non_finite_objective_weights_are_rejected(self):
        g = LogisticsGraph()
        g.add_edge("A", "B", cost=1, time=1)
        for weight in (-1, float("nan"), float("inf"), True):
            with self.subTest(weight=weight), self.assertRaises(ValueError):
                g.route("A", "B", cost_weight=weight)

    def test_negative_edge_metrics_are_rejected(self):
        g = LogisticsGraph()
        for kwargs in ({"cost": -1, "time": 1}, {"cost": 1, "time": -1}, {"cost": 1, "time": 1, "risk": -1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                g.add_edge("A", "B", **kwargs)

    def test_blocked_edge_is_excluded_from_route(self):
        g = LogisticsGraph()
        g.add_edge("A", "B", cost=1, time=1, blocked=True)
        g.add_edge("A", "C", cost=2, time=2)
        g.add_edge("C", "B", cost=2, time=2)
        self.assertEqual(g.route("A", "B")["path"], ["A", "C", "B"])

    def test_non_bidirectional_edge_does_not_create_reverse_route(self):
        g = LogisticsGraph()
        g.add_edge("A", "B", cost=1, time=1, bidirectional=False)
        with self.assertRaises(ValueError):
            g.route("B", "A")


if __name__ == "__main__":
    unittest.main()
