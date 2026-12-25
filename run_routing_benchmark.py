"""Validate weighted Dijkstra against exhaustive simple-route enumeration."""
from __future__ import annotations

import json
import random
from pathlib import Path
from statistics import mean

from logistics_optimization_lab import LogisticsGraph
from pareto_routes import enumerate_simple_routes, pareto_front


def run_benchmark(seeds=range(100), node_count=6):
    seed_list = list(seeds)
    if len(seed_list) < 2 or len(set(seed_list)) != len(seed_list):
        raise ValueError("at least two unique seeds are required")
    if any(isinstance(seed, bool) or not isinstance(seed, int) for seed in seed_list):
        raise ValueError("seeds must be integers")
    if isinstance(node_count, bool) or not isinstance(node_count, int) or not 3 <= node_count <= 8:
        raise ValueError("node_count must be between 3 and 8")
    rows = []
    for seed in seed_list:
        rng = random.Random(seed)
        nodes = [f"N{i}" for i in range(node_count)]
        graph = LogisticsGraph()
        for left, right in zip(nodes, nodes[1:]):
            graph.add_edge(left, right, cost=rng.uniform(0.1, 5),
                           time=rng.uniform(0.1, 5), risk=rng.uniform(0, 2),
                           blocked=False, bidirectional=False)
        for _ in range(node_count * 2):
            left, right = rng.sample(nodes, 2)
            graph.add_edge(left, right, cost=rng.uniform(0.1, 5),
                           time=rng.uniform(0.1, 5), risk=rng.uniform(0, 2),
                           blocked=rng.random() < 0.1, bidirectional=False)
        weights = tuple(rng.uniform(0.1, 2.0) for _ in range(3))
        all_routes = enumerate_simple_routes(graph, nodes[0], nodes[-1], max_hops=node_count - 1)
        front = pareto_front(all_routes)
        chosen = graph.route(
            nodes[0], nodes[-1], cost_weight=weights[0],
            time_weight=weights[1], risk_weight=weights[2],
        )
        exact_objective = min(
            weights[0] * route.cost + weights[1] * route.time + weights[2] * route.risk
            for route in all_routes
        )
        gap = chosen["objective"] - exact_objective
        rows.append({
            "seed": seed, "weights": weights,
            "simple_route_count": len(all_routes), "pareto_route_count": len(front),
            "dijkstra_objective": chosen["objective"],
            "enumerated_min_objective": exact_objective,
            "objective_gap": gap,
            "optimality_match": abs(gap) <= 1e-9,
            "selected_path": chosen["path"],
        })
    return {
        "protocol": {
            "seeds": seed_list, "node_count": node_count,
            "graph": "directed chain plus 2*node_count random directed edges",
            "weights": "positive independently sampled cost/time/risk weights",
            "oracle": "exhaustive simple-route enumeration up to node_count-1 hops",
        },
        "summary": {
            "instances": len(rows),
            "optimality_matches": sum(row["optimality_match"] for row in rows),
            "optimality_match_rate": mean(float(row["optimality_match"]) for row in rows),
            "mean_simple_routes": mean(row["simple_route_count"] for row in rows),
            "mean_pareto_routes": mean(row["pareto_route_count"] for row in rows),
            "max_absolute_objective_gap": max(abs(row["objective_gap"]) for row in rows),
        },
        "per_instance": rows,
        "limitations": [
            "small synthetic directed graphs only",
            "exhaustive oracle is bounded by simple paths and graph size",
            "edge metrics are generated, not measured logistics data",
            "no time-dependent travel, capacity, stochastic disruption or multi-commodity flow",
        ],
    }


if __name__ == "__main__":
    result = run_benchmark()
    output = Path("results/dijkstra_vs_exhaustive_100_graphs.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], indent=2, sort_keys=True))
