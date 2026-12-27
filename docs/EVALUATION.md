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


## Scaling and hop-cutoff experiment

`run_scaling_benchmark.py` evaluates 30 seeded graphs at 6, 8, 10 and 12 nodes. For each graph it times exhaustive simple-route enumeration, Pareto filtering and weighted Dijkstra, then compares Dijkstra's objective with the exact enumerated minimum. A separate chain-only check confirms that a hop limit one below the required path length returns no route, while the exact required limit returns the route. CI archives per-instance results. Timings are runner-dependent and the oracle is bounded to small graphs.


## Scaling result

The scaling run evaluated 30 deterministic sparse graphs at each of 6, 8, 10 and 12 nodes. Dijkstra matched the exhaustive objective on all 120 instances; maximum absolute objective gap was zero at the configured tolerance. The mean simple-route count rose from 1.0 at six nodes to 2.03 at twelve nodes, so the workload remains sparse and does not stress worst-case path explosion. Mean enumeration time ranged from 28 microseconds to 222 microseconds on the CI runner. All hop-cutoff checks passed. [CI run 52159271441](https://github.com/Hafiz-IIT/logistics-optimization-lab/actions/runs/52159271441).
