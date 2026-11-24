# Kruskal's Minimum Spanning Tree (Greedy Method)

**DAA Lab — Experiment 6: Kruskal's Minimum Cost Spanning Tree.**

Implementation of Kruskal's algorithm using a min-heap edge selector and Disjoint Set Union (DSU / Union-Find) with cycle detection and step-by-step $t$-table tracking.

## Algorithm Overview

1. Build a min-heap of all graph edges $E$.
2. Initialize each vertex as an independent disjoint set (`parent[i] = -1`).
3. Repeatedly extract the minimum-weight edge $(u, v)$:
   - Compute `Find(u)` and `Find(v)` to determine component roots.
   - If roots differ, add edge $(u, v)$ to the spanning forest $t$ and invoke `Union(u, v)`.
   - If roots match, discard the edge to prevent cycles.
4. Terminate when $n - 1$ edges are added or report disconnection.

## Graph Run Visualization

![Kruskal's MST Output](kruskal_mst_graph.png)

## How to Run

```bash
python3 main.py
```

## Complexity Analysis

- **Edge Sorting / Heapify:** $\mathcal{O}(E \log E) = \mathcal{O}(E \log V)$.
- **Disjoint-Set Operations:** $\mathcal{O}(E \alpha(V))$ with union-by-rank and path compression.
- **Total Time Complexity:** $\mathcal{O}(E \log E)$, ideal for sparse graphs.
