# Sum of Subsets (Backtracking)

**DAA Lab — Experiment 11: Sum of Subsets Problem using Backtracking.**

Backtracking solution to find all unique subsets of a set of positive integers that sum to a specified target value $m$. Generates a complete state space tree diagram with bounding evaluations.

## State Space Tree Diagram

![Sum of Subsets State Space Tree](state_space_tree.png)

## Bounding Functions

Elements are pre-sorted in non-decreasing order ($w_1 \le w_2 \le \dots \le w_n$):
1. **Left Branch (Include $w_k$):** Feasible only if $current + w_k \le m$.
2. **Right Branch (Exclude $w_k$):** Prune if remaining capacity cannot satisfy the target:
   $$current + \sum_{i=k+1}^n w_i \ge m \quad \text{and} \quad current + w_{k+1} \le m$$

## How to Run

```bash
python3 main.py
```

Running the script computes all valid subset vectors and outputs `state_space_tree.png`.

## Complexity Analysis

- **Worst Case Time:** $\mathcal{O}(2^n)$ full subset power set exploration.
- **Pruned Average Time:** Dramatically reduced by bounding conditions.
- **Space Complexity:** $\mathcal{O}(n)$ recursion depth.
