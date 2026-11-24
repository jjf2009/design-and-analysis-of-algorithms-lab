# Huffman Coding (Text Compression)

**DAA Lab — Experiment 15: Greedy Algorithm for Data Compression.**

Optimal prefix-free variable-length binary encoding using Huffman's greedy min-heap algorithm. The algorithm achieves provably optimal average code length for per-character text compression.

## Problem Statement

Given a string of characters, construct a binary prefix code that minimizes the total length of the encoded bitstream by assigning shorter codes to higher-frequency symbols and longer codes to lower-frequency symbols.

## Algorithm

1. **Frequency Calculation:** Compute frequency $f(c)$ for each distinct character $c$ in the input string.
2. **Priority Queue Initialization:** Insert all unique characters as leaf nodes into a min-heap keyed by frequency.
3. **Tree Construction:**
   - Repeatedly pop the two lowest-frequency nodes $T_1$ and $T_2$ from the min-heap.
   - Create an internal parent node with frequency $f(T_1) + f(T_2)$, setting $T_1$ as left child (`0`) and $T_2$ as right child (`1`).
   - Push the new parent node back into the min-heap.
   - Repeat until a single tree root remains ($n - 1$ merge steps for $n$ distinct characters).
4. **Code Generation:** Traverse root-to-leaf paths to extract prefix codes:
   - Left branch edge $\rightarrow 0$
   - Right branch edge $\rightarrow 1$

## Visualizations

The script visualizes the full merge sequence and the final tree:
- `huffman_tree.png`: Final hierarchical binary prefix code tree with character labels and branch bit annotations.
- `huffman_all_passes.png`: Step-by-step forest merge sequence across all greedy passes.

## Execution

```bash
python3 main.py
```

## Complexity Analysis

| Metric | Complexity | Notes |
|---|---|---|
| **Time Complexity** | $\mathcal{O}(n \log n)$ | Where $n$ is the number of distinct characters; min-heap operations dominate. |
| **Space Complexity** | $\mathcal{O}(n)$ | Storage for frequency table, heap, and binary tree nodes. |
| **Optimality** | Provably Optimal | Shannon-Fano lower bound compliant prefix-free code. |
