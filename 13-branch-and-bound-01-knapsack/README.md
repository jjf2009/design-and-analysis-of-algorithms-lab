# 0/1 Knapsack (LC Branch and Bound)

**DAA Lab — Experiment 13: 0/1 Knapsack using Least-Cost (LC) Branch and Bound.**

Implementation of 0/1 Knapsack optimization using Least-Cost (LC) Branch and Bound with continuous knapsack relaxation bounding, priority queue node selection, and state space tree visualization.

## Branch and Bound Mechanics

1. **Node Evaluation:** Items are sorted by descending profit-to-weight ratio $p_i / w_i$.
2. **Bounding Function:** At node $k$, the upper bound $u$ and estimated cost $\hat{c}$ are computed using fractional knapsack relaxation for remaining items.
3. **LC Selection:** A min-heap priority queue extracts the live node with the most promising lower estimated cost $\hat{c}$ (negated bound).
4. **Pruning:** Any child node with bound $\hat{c} > U$ (where $U$ is current best upper bound) is pruned (KILLED). Infeasible nodes with weight $> m$ are eliminated immediately.

## How to Run

```bash
python3 main.py
```

Outputs the optimal subset vector, objective profit, and visual state space tree layout.

## Complexity Analysis

- **Worst Case:** $\mathcal{O}(2^n)$ nodes.
- **Empirical Average:** Sub-exponential due to tight fractional knapsack bounds.
- **Space Complexity:** $\mathcal{O}(2^n)$ in worst-case priority queue storage.
