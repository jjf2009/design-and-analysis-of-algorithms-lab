# Dijkstra's Single Source Shortest Path (Greedy Method)

**DAA Lab — Experiment 7: Dijkstra's Algorithm for Shortest Paths.**

Greedy algorithm computing shortest paths from a single source vertex to all other vertices in a directed non-negative weighted graph. Includes step-by-step $S$ (settled set), $DIST$ array traces, and a final tabular path routing table.

## Algorithm Overview

Given source vertex $v$:
1. Initialize distance array $dist[i] = cost[v][i]$ and predecessor array $P[i] = v$. Mark $v$ as settled ($S[v] = \text{True}$).
2. For $n - 1$ iterations:
   - Select unsettled vertex $u$ with minimum $dist[u]$.
   - Mark $S[u] = \text{True}$.
   - **Relaxation:** For each unvisited neighbor $w$, update:
     $$dist[w] = \min(dist[w], dist[u] + cost[u][w])$$
3. Trace predecessors backwards to construct exact routing paths.

## Graph Run Visualization

![Dijkstra Run Graph](dijkstra_graph.png)

## How to Run

```bash
python3 main.py
```

## Complexity Analysis

- **Adjacency Matrix:** $\mathcal{O}(V^2)$
- **Min-Heap + Adjacency List:** $\mathcal{O}((V + E) \log V)$
- **Space Complexity:** $\mathcal{O}(V^2)$ matrix, $\mathcal{O}(V)$ tracking arrays.
