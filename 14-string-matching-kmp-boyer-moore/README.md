# String Matching: KMP & Boyer–Moore Algorithms

**DAA Lab — Experiment 14: Exact String Matching Algorithms.**

Complete implementations of the **Knuth–Morris–Pratt (KMP)** and **Boyer–Moore (BM)** string matching algorithms with failure function tables, bad character rule tables, and alignment comparison diagrams.

## Algorithms Covered

### 1. Knuth–Morris–Pratt (KMP)
- Precomputes the **Failure Function / LPS table** (Longest Proper Prefix that is also a Suffix).
- When a mismatch occurs at $P[j] \neq T[i]$, shifts the pattern to align $P[f(j-1)]$ with $T[i]$, guaranteeing the text pointer $i$ never moves backward.
- Time Complexity: $\mathcal{O}(n + m)$.

### 2. Boyer–Moore (Bad Character Heuristic)
- Aligns pattern from left to right, but compares characters from **right to left** ($j = m-1 \dots 0$).
- Uses a `last_occurrence` lookup table. Upon mismatch with character $T[i]$, jumps pattern ahead by:
  $$\text{shift} = \max(1, j - last(T[i]))$$
- Best/Typical Complexity: Sub-linear $\mathcal{O}(n/m)$. Worst case: $\mathcal{O}(nm)$.

## File Structure

| File | Description |
|---|---|
| `main.py` | Unified CLI runner executing both algorithms with benchmark comparisons |
| `kmp_matcher.py` | Standalone KMP algorithm with failure function table and trace |
| `boyer_moore_matcher.py` | Standalone Boyer-Moore algorithm with last-occurrence table and trace |
| `kmp_sliding_trace.py` | Sliding window visual comparison trace for KMP |
| `boyer_moore_sliding_trace.py` | Sliding window visual comparison trace for Boyer-Moore |

## How to Run

```bash
# Run full interactive comparison
python3 main.py

# Or run individual matchers
python3 kmp_matcher.py
python3 boyer_moore_matcher.py
```

## Complexity Comparison

| Algorithm | Preprocessing Time | Search Time (Average) | Search Time (Worst) | Space Complexity |
|---|---|---|---|---|
| **Knuth–Morris–Pratt** | $\mathcal{O}(m)$ | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ | $\mathcal{O}(m)$ |
| **Boyer–Moore** | $\mathcal{O}(m + \sigma)$ | Sub-linear $\mathcal{O}(n/m)$ | $\mathcal{O}(nm)$ | $\mathcal{O}(\sigma)$ |
