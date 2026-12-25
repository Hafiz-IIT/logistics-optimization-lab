# Evaluation

## Question
How do explicit cost/time/risk trade-offs change routing decisions under operational disruptions?

## Metrics
- Weighted objective
- Total cost
- Total time
- Total risk
- Route stability under weight changes

## Falsification
- The solver chooses a route with a higher objective when a lower one exists.
- Reported totals disagree with traversed edges.
- Unreachable destinations return a fake route.


## Exhaustive routing oracle

`run_routing_benchmark.py` compares weighted Dijkstra against exhaustive simple-route enumeration on 100 deterministic small directed graphs. Each graph includes a guaranteed chain route and additional random directed edges, with positive cost/time/risk weights and blocked edges. The experiment reports objective gaps and Pareto-front sizes; CI archives all per-instance results. This validates algorithmic correctness for small generated graphs, not real-world route quality or large-scale performance.
