# Strassen's Matrix Multiplication (Divide and Conquer)

**DAA Lab — Experiment 3: Strassen's Sub-Cubic Matrix Multiplication.**

Implementation of Volker Strassen's revolutionary $\mathcal{O}(n^{2.807})$ divide-and-conquer matrix multiplication algorithm, reducing 8 standard recursive block multiplications to **7**.

## Mathematical Formulation

Dividing two $n \times n$ matrices into four $n/2 \times n/2$ quadrants:

$$\begin{aligned}
P &= (A_{11} + A_{22})(B_{11} + B_{22}) & C_{11} &= P + S - T + V \\
Q &= (A_{21} + A_{22})B_{11} & C_{12} &= R + T \\
R &= A_{11}(B_{12} - B_{22}) & C_{21} &= Q + S \\
S &= A_{22}(B_{21} - B_{11}) & C_{22} &= P + R - Q + U \\
T &= (A_{11} + A_{12})B_{22} \\
U &= (A_{21} - A_{11})(B_{11} + B_{12}) \\
V &= (A_{12} - A_{22})(B_{21} + B_{22})
\end{aligned}$$

## Recurrence & Complexity

$$T(n) = 7T(n/2) + \Theta(n^2) \implies T(n) = \Theta(n^{\log_2 7}) \approx \mathcal{O}(n^{2.807})$$

Standard block multiplication requires $\mathcal{O}(n^3)$. Strassen breaks this cubic bound asymptotically.

## File Structure

| File | Description |
|---|---|
| `main.py` | Interactive Strassen matrix multiplication solver |
| `benchmark.py` | Empirical benchmark comparing Strassen vs naive $\mathcal{O}(n^3)$ |

## How to Run

```bash
python3 main.py
```
