# Merge Sort (Divide and Conquer)

**DAA Lab — Experiment 2 (Part A): Merge Sort.**

Complete 1-indexed Python implementation of the classic Merge Sort algorithm with step-by-step partition marker traces and empirical execution benchmark comparisons.

## Algorithm Overview

`MergeSort(low, high)` divides the array at `mid = (low + high) // 2`, sorts the sub-arrays recursively, and then invokes `Merge(low, mid, high)` to combine the sorted sub-arrays using an auxiliary buffer.

### Recurrence Relation

$$T(n) = 2T(n/2) + \mathcal{O}(n)$$

By Master Theorem Case 2: $T(n) = \Theta(n \log n)$ across best, average, and worst cases.

## File Structure

| File | Description |
|---|---|
| `main.py` | Core 1-indexed Merge Sort with step-by-step split markers (`\|`) |
| `benchmark.py` | Multi-type empirical runtime benchmark across dataset sizes |
| `merge_sort_iterative.py` | 0-indexed alternative implementation |
| `benchmark_results.png` | Empirical performance plot across input types |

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
| **Best Case** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Stable |
| **Average Case** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Stable |
| **Worst Case** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Stable |
