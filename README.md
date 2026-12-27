# Logistics Optimization Lab

<p align="center"><strong>Routing Under Cost, Time and Risk Trade-offs</strong><br/><sub>A transparent multi-objective logistics simulation laboratory.</sub></p>

<p align="center"><img src="https://img.shields.io/badge/status-reproducible%20simulation-blue" alt="Simulation"/> <img src="https://img.shields.io/badge/objectives-cost%20%7C%20time%20%7C%20risk-orange" alt="Objectives"/></p>

## Question

**What happens when the “best” logistics route depends on which operational objective matters most?**

```
Network
 ↓
edge cost + time + risk
 ↓
objective / Pareto analysis
 ↓
candidate routes
 ↓
trade-off decision
```

## Try it

```bash
python logistics_optimization_lab.py
python -m unittest discover -s tests -v
```

The second-stage `pareto_routes.py` exposes non-dominated routes rather than collapsing everything into one arbitrary weight.

## Implemented

- weighted logistics graph
- bidirectional edges
- cost/time/risk objectives
- Dijkstra baseline
- route component totals
- Pareto-front analysis
- no-route handling
- deterministic CI

## Research boundary

This is a simulation laboratory. It does not claim optimization of a real carrier, port or fleet.

Related: [Port Operations Simulator](https://github.com/Hafiz-IIT/port-operations-simulator) · [Multi-Agent Logistics Simulator](https://github.com/Hafiz-IIT/multi-agent-logistics-sim) · [Traffic Incident Routing Lab](https://github.com/Hafiz-IIT/traffic-incident-routing-lab)


## Scaling and cutoff evaluation

The exact-oracle benchmark now also measures enumeration, Pareto filtering and Dijkstra runtime across 6-, 8-, 10- and 12-node synthetic directed graphs. It reports simple-route counts, Pareto-front sizes, objective gaps and explicit hop-cutoff checks. Runtime is descriptive CI-runner timing, not a production latency guarantee. The exhaustive oracle remains bounded to small graphs.


## Scaling and exact-oracle results

The 30-seed-per-size benchmark evaluated 6-, 8-, 10- and 12-node sparse directed graphs (120 total). Weighted Dijkstra matched exhaustive simple-route enumeration on 100% of cases with zero objective gap at the declared tolerance. All hop-cutoff boundary checks passed. Mean enumeration time increased from 0.000028 s at six nodes to 0.000222 s at twelve nodes. [CI run 52159271441](https://github.com/Hafiz-IIT/logistics-optimization-lab/actions/runs/52159271441).

The graphs are sparse and contain few simple routes. These results validate correctness on the tested instances; they do not establish dense-network or production-scale performance.
