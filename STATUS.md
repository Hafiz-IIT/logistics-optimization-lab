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
