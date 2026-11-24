# Floyd–Warshall All-Pairs Shortest Path (Dynamic Programming)

**DAA Lab — Experiment 9: Floyd–Warshall Algorithm.**

Dynamic programming algorithm computing all-pairs shortest paths in a directed weighted graph (allowing negative edge weights, provided no negative cycles exist). Features full matrix step traces for $A^{(k)}$ and predecessor matrix $P^{(k)}$.

## Dynamic Programming Formulation

Let $A^{(k)}[i][j]$ denote the shortest path distance from vertex $i$ to vertex $j$ using only intermediate vertices from the set $\{1, 2, \dots, k\}$:

$$A^{(k)}[i][j] = \min \left( A^{(k-1)}[i][j],\; A^{(k-1)}[i][k] + A^{(k-1)}[k][j] \right)$$

Base case: $A^{(0)}[i][j] = cost[i][j]$ (direct edges).

## How to Run

```bash
python3 main.py
```

## Complexity Analysis

- **Time Complexity:** $\mathcal{O}(V^3)$ via three nested loops over vertices $k, i, j$.
- **Space Complexity:** $\mathcal{O}(V^2)$ to store the distance matrix $A$ and predecessor matrix $P$.
