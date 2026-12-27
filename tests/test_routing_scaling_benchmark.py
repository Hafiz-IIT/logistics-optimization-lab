import unittest

from run_scaling_benchmark import run_scaling_benchmark


class RoutingScalingBenchmarkTests(unittest.TestCase):
    def test_scaling_benchmark_matches_exact_oracle_and_cutoff(self):
        result = run_scaling_benchmark(seeds=range(3), node_counts=(4, 5), extra_edge_factor=1)
        self.assertEqual(set(result["summary_by_node_count"]), {"4", "5"})
        for summary in result["summary_by_node_count"].values():
            self.assertEqual(summary["optimality_match_rate"], 1.0)
            self.assertLessEqual(summary["max_absolute_objective_gap"], 1e-9)
            self.assertGreaterEqual(summary["mean_dijkstra_seconds"], 0.0)
        for check in result["cutoff_checks"].values():
            self.assertTrue(check["cutoff_behaves_as_expected"])

    def test_scaling_benchmark_is_deterministic_except_timings(self):
        a = run_scaling_benchmark(seeds=range(2), node_counts=(4,), extra_edge_factor=1)
        b = run_scaling_benchmark(seeds=range(2), node_counts=(4,), extra_edge_factor=1)
        self.assertEqual(
            [(x["simple_route_count"], x["pareto_route_count"], x["objective_gap"])
             for x in a["per_instance"]],
            [(x["simple_route_count"], x["pareto_route_count"], x["objective_gap"])
             for x in b["per_instance"]],
        )

    def test_invalid_node_count_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scaling_benchmark(seeds=[1, 2], node_counts=(2,))


if __name__ == "__main__":
    unittest.main()
