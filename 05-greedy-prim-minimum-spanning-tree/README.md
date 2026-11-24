# Prim's Minimum Spanning Tree (Greedy Method)

**DAA Lab — Experiment 5: Prim's Minimum Cost Spanning Tree.**

Implementation of Prim's algorithm based on the Horowitz & Sahni cost-matrix formulation with `near[]` vertex tracking.

## Algorithm Overview

Prim's algorithm maintains a growing tree starting from an arbitrary minimum edge:
1. Initialize the tree with the minimum cost edge $(k, l)$.
2. Maintain a `near[i]` array storing for each vertex outside the tree the closest in-tree attachment vertex.
3. In each step, pick the non-tree vertex $j$ with minimum $cost[j][near[j]]$, link it to the tree, and update the `near` array.

## Graph Run Visualization

![Prim's MST Output](prim_mst_graph.png)

## How to Run

```bash
python3 main.py
```

## Complexity Analysis

| Representation | Time Complexity | Best For |
|---|---|---|
| **Adjacency Matrix (near[] array)** | $\mathcal{O}(V^2)$ | Dense graphs ($E \approx V^2$) |
| **Binary Heap + Adjacency List** | $\mathcal{O}(E \log V)$ | Sparse graphs |
| **Fibonacci Heap** | $\mathcal{O}(E + V \log V)$ | Asymptotically optimal |
