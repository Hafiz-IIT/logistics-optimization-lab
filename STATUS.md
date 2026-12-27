# Status

## Implemented
- weighted logistics graph with bidirectional edge support
- cost/time/risk edge attributes and configurable objective weights
- Dijkstra routing and route reconstruction
- route component totals and no-route handling
- non-dominated Pareto route analysis
- exhaustive simple-route oracle benchmark against weighted Dijkstra (100 graphs)
- scaling benchmark across 6/8/10/12 nodes with runtime, route-count and objective-gap reporting
- hop-cutoff boundary checks
- unit tests + CI, example fixtures and research documentation

## Not claimed
- real-world optimal routing
- live map integration or fleet telemetry
- carrier pricing or customs timing feeds
- learned/RL routing policy
- production dispatch

## Boundary
Synthetic network only. Dijkstra is optimal for the selected non-negative scalar edge weights; the Pareto module exposes non-dominated alternatives under the declared objectives. Neither establishes real-world routing optimality.


## Scaling benchmark result

The 30-seed-per-size exact-oracle scaling run evaluated 6, 8, 10 and 12-node sparse directed graphs (120 graphs total). Weighted Dijkstra matched exhaustive simple-route enumeration on 100% of cases at every size, with zero objective gap at the declared tolerance. All four hop-cutoff boundary checks behaved as expected. Mean enumeration time ranged from 0.000028 s (6 nodes) to 0.000222 s (12 nodes); these are CI-runner timings, not production latency guarantees. [CI run 52159271441](https://github.com/Hafiz-IIT/logistics-optimization-lab/actions/runs/52159271441).

The generated graphs remain sparse and contain few simple routes; this is correctness/scaling smoke evidence, not a dense-network scalability claim.
