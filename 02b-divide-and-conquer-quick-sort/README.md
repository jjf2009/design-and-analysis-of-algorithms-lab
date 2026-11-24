# Quick Sort (Divide and Conquer)

**DAA Lab — Experiment 2 (Part B): Quick Sort.**

Python implementation of 1-indexed Quick Sort using Hoare-style partitioning from Horowitz & Sahni, featuring dynamic pivot tracking and empirical runtime benchmarks.

## Algorithm Overview

`Partition(a, m, p)` designates `a[m]` as pivot $v$, scanning pointer $i$ forward while $a[i] < v$ and pointer $j$ backward while $a[j] > v$. Out-of-place pairs are swapped until pointers cross, placing pivot $v$ at position $j$. `QuickSort` then recursively solves left and right partitions.

## File Structure

| File | Description |
|---|---|
| `main.py` | Core Quick Sort with step-by-step partition trace and bold pivot tracking |
| `benchmark.py` | Empirical runtime benchmark comparing integer, float, and string inputs |

## How to Run

```bash
# Run step-by-step interactive trace
python3 main.py

# Run benchmark analysis
python3 benchmark.py
```

## Complexity Analysis

| Case | Time Complexity | Space Complexity | Stability |
|---|---|---|---|
| **Best Case** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(\log n)$ stack | Unstable |
| **Average Case** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(\log n)$ stack | Unstable |
| **Worst Case** | $\mathcal{O}(n^2)$ | $\mathcal{O}(n)$ stack | Unstable |
