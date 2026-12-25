import unittest

from run_routing_benchmark import run_benchmark


class RoutingBenchmarkTests(unittest.TestCase):
    def test_dijkstra_matches_exhaustive_oracle(self):
        result = run_benchmark(seeds=range(5), node_count=5)
        self.assertEqual(result["summary"]["instances"], 5)
        self.assertEqual(result["summary"]["optimality_matches"], 5)
        self.assertLessEqual(result["summary"]["max_absolute_objective_gap"], 1e-9)

    def test_benchmark_is_reproducible(self):
        self.assertEqual(run_benchmark(seeds=range(3), node_count=4),
                         run_benchmark(seeds=range(3), node_count=4))

    def test_invalid_graph_size_is_rejected(self):
        with self.assertRaises(ValueError):
            run_benchmark(seeds=range(2), node_count=2)


if __name__ == "__main__":
    unittest.main()
