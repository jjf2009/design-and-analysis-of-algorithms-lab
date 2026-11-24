# Fractional Knapsack Problem (Greedy Method)

**DAA Lab — Experiment 4: Fractional Knapsack using Greedy Method.**

Python implementation demonstrating why the **profit-to-weight ratio** ($\frac{p_i}{w_i}$) strategy guarantees global optimality for the fractional knapsack problem.

## Greedy Strategy Comparison

The script empirically evaluates three candidate greedy heuristics against the optimal ratio approach:

| Strategy | Ordering Rule | Optimality |
|---|---|---|
| **Max Profit First** | Descending profit $p_i$ | Sub-optimal |
| **Min Weight First** | Ascending weight $w_i$ | Sub-optimal |
| **Max Profit/Weight Ratio** | Descending ratio $p_i / w_i$ | **Provably Optimal** |

## How to Run

```bash
python3 main.py
```

Enter item count $n$, followed by weights, profits, and total knapsack capacity $m$.

## Complexity Analysis

- **Sorting Step:** $\mathcal{O}(n \log n)$ to sort objects by ratio.
- **Greedy Selection:** $\mathcal{O}(n)$ single pass fill.
- **Total Time Complexity:** $\mathcal{O}(n \log n)$.
- **Space Complexity:** $\mathcal{O}(n)$ auxiliary storage.
