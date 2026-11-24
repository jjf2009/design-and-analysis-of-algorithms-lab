# Graph $m$-Colouring Problem (Backtracking)

**DAA Lab — Experiment 12: Graph $m$-Colouring using Backtracking.**

Backtracking algorithm to assign at most $m$ distinct colors to the vertices of an undirected graph such that no two adjacent vertices share the same color. Features automated generation of the backtracking state space search tree.

## State Space Tree Diagram

![Graph Coloring State Space Tree](state_space_tree.png)

## Algorithm Overview

- `NextValue(k)`: Generates the next valid color for vertex $k$ in range $1 \dots m$, skipping any color currently assigned to an adjacent vertex.
- `mColouring(k)`: Recursively assigns colors to vertex $k$. If valid, advances to $k+1$. If $k = n$, records a valid coloring solution. If colors are exhausted, backtracks to $k-1$.

## How to Run

```bash
python3 main.py
```

Outputs all valid colorings and generates `state_space_tree.png`.

## Complexity Analysis

- **Worst Case Time:** $\mathcal{O}(m^n)$ where $m$ is the number of colors and $n$ is vertex count.
- **Pruned Performance:** Adjacency checks aggressively prune subtrees.
- **Space Complexity:** $\mathcal{O}(n)$ recursion depth.
