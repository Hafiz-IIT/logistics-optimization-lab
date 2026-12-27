"""Scaling and hop-cutoff benchmark for Pareto enumeration versus weighted Dijkstra."""
from __future__ import annotations

import json
import random
import time
from pathlib import Path
from statistics import mean

from logistics_optimization_lab import LogisticsGraph
from pareto_routes import enumerate_simple_routes, pareto_front


def _graph(seed: int, node_count: int, extra_edge_factor: int = 2) -> tuple[LogisticsGraph, list[str]]:
    rng = random.Random(seed * 1009 + node_count)
    nodes = [f"N{i}" for i in range(node_count)]
    graph = LogisticsGraph()
    for left, right in zip(nodes, nodes[1:]):
        graph.add_edge(left, right, cost=rng.uniform(0.1, 5), time=rng.uniform(0.1, 5),
                       risk=rng.uniform(0, 2), blocked=False, bidirectional=False)
    for _ in range(node_count * extra_edge_factor):
        left, right = rng.sample(nodes, 2)
        graph.add_edge(left, right, cost=rng.uniform(0.1, 5), time=rng.uniform(0.1, 5),
                       risk=rng.uniform(0, 2), blocked=rng.random() < 0.1, bidirectional=False)
    return graph, nodes


def _cutoff_check(node_count: int) -> dict:
    nodes = [f"C{i}" for i in range(node_count)]
    graph = LogisticsGraph()
    for left, right in zip(nodes, nodes[1:]):
        graph.add_edge(left, right, cost=1, time=1, risk=1, blocked=False, bidirectional=False)
    short = enumerate_simple_routes(graph, nodes[0], nodes[-1], max_hops=node_count - 2)
    full = enumerate_simple_routes(graph, nodes[0], nodes[-1], max_hops=node_count - 1)
    return {
        "max_hops_below_required": node_count - 2,
        "max_hops_required": node_count - 1,
        "short_cutoff_route_count": len(short),
        "full_cutoff_route_count": len(full),
        "cutoff_behaves_as_expected": len(short) == 0 and len(full) == 1,
    }


def run_scaling_benchmark(seeds=range(30), node_counts=(6, 8, 10, 12), extra_edge_factor=2):
    seed_list = list(seeds)
    sizes = list(node_counts)
    if len(seed_list) < 2 or len(set(seed_list)) != len(seed_list):
        raise ValueError("at least two unique seeds are required")
    if any(isinstance(seed, bool) or not isinstance(seed, int) for seed in seed_list):
        raise ValueError("seeds must be integers")
    if not sizes or any(isinstance(n, bool) or not isinstance(n, int) or not 3 <= n <= 14 for n in sizes):
        raise ValueError("node_counts must contain integers from 3 to 14")
    if isinstance(extra_edge_factor, bool) or not isinstance(extra_edge_factor, int) or extra_edge_factor < 0:
        raise ValueError("extra_edge_factor must be a non-negative integer")

    per_instance = []
    summary = {}
    cutoff_checks = {}
    for node_count in sizes:
        rows = []
        for seed in seed_list:
            graph, nodes = _graph(seed, node_count, extra_edge_factor)
            start = time.perf_counter()
            routes = enumerate_simple_routes(graph, nodes[0], nodes[-1], max_hops=node_count - 1)
            enumeration_seconds = time.perf_counter() - start
            start = time.perf_counter()
            front = pareto_front(routes)
            pareto_seconds = time.perf_counter() - start
            weights_rng = random.Random(seed * 2027 + node_count)
            weights = tuple(weights_rng.uniform(0.1, 2.0) for _ in range(3))
            start = time.perf_counter()
            chosen = graph.route(
                nodes[0], nodes[-1], cost_weight=weights[0],
                time_weight=weights[1], risk_weight=weights[2],
            )
            dijkstra_seconds = time.perf_counter() - start
            exact = min(
                weights[0] * route.cost + weights[1] * route.time + weights[2] * route.risk
                for route in routes
            ) if routes else float("inf")
            gap = chosen["objective"] - exact
            row = {
                "seed": seed,
                "node_count": node_count,
                "edge_count": sum(len(v) for v in graph.adj.values()),
                "simple_route_count": len(routes),
                "pareto_route_count": len(front),
                "enumeration_seconds": enumeration_seconds,
                "pareto_filter_seconds": pareto_seconds,
                "dijkstra_seconds": dijkstra_seconds,
                "objective_gap": gap,
                "optimality_match": abs(gap) <= 1e-9,
            }
            rows.append(row)
            per_instance.append(row)
        summary[str(node_count)] = {
            "instances": len(rows),
            "mean_edge_count": mean(row["edge_count"] for row in rows),
            "mean_simple_route_count": mean(row["simple_route_count"] for row in rows),
            "mean_pareto_route_count": mean(row["pareto_route_count"] for row in rows),
            "mean_enumeration_seconds": mean(row["enumeration_seconds"] for row in rows),
            "mean_pareto_filter_seconds": mean(row["pareto_filter_seconds"] for row in rows),
            "mean_dijkstra_seconds": mean(row["dijkstra_seconds"] for row in rows),
            "optimality_match_rate": mean(float(row["optimality_match"]) for row in rows),
            "max_absolute_objective_gap": max(abs(row["objective_gap"]) for row in rows),
        }
        cutoff_checks[str(node_count)] = _cutoff_check(node_count)

    return {
        "protocol": {
            "seeds": seed_list,
            "node_counts": sizes,
            "extra_edge_factor": extra_edge_factor,
            "graph": "directed chain plus random directed edges; positive cost/time/risk; 10% random blocks",
            "oracle": "exhaustive simple-route enumeration up to node_count-1 hops",
            "timing": "wall-clock perf_counter measurements in CI; descriptive and runner-dependent",
        },
        "summary_by_node_count": summary,
        "cutoff_checks": cutoff_checks,
        "per_instance": per_instance,
        "limitations": [
            "synthetic sparse directed graphs only",
            "exhaustive enumeration is bounded by simple paths and maximum graph size 14",
            "timings are CI-runner dependent and are not production latency guarantees",
            "edge metrics are generated, not measured logistics data",
        ],
    }


if __name__ == "__main__":
    result = run_scaling_benchmark()
    output = Path("results/routing_scaling_benchmark.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"summary_by_node_count": result["summary_by_node_count"],
                      "cutoff_checks": result["cutoff_checks"]}, indent=2, sort_keys=True))
