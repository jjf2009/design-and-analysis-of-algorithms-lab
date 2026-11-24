# Multistage Graph Shortest Path (Dynamic Programming)

**DAA Lab — Experiment 8: Multistage Graph using Dynamic Programming.**

Dynamic programming algorithm solving the single-source single-sink shortest path problem in a layered $k$-stage directed acyclic graph (DAG).

## Dynamic Programming Formulation

In a $k$-stage graph, vertices are partitioned into stages $V_1, V_2, \dots, V_k$ such that all edges $(u, v)$ run from stage $V_i$ to $V_{i+1}$.

### Forward Cost Recurrence

Let $cost(i, j)$ be the minimum cost from vertex $j$ in stage $i$ to the sink $t \in V_k$:

$$cost(i, j) = \min_{r \in V_{i+1}, (j, r) \in E} \{ c(j, r) + cost(i + 1, r) \}$$

Base condition: $cost(k, t) = 0$.

## Multistage Graph Diagram

![Multistage Graph Diagram](multistage_graph.png)

## How to Run

```bash
python3 main.py
```

## Complexity Analysis

- **Time Complexity:** $\mathcal{O}(V + E)$ — each directed edge is visited and relaxed exactly once in topological stage order.
- **Space Complexity:** $\mathcal{O}(V)$ for cost and decision arrays.
