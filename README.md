# Design and Analysis of Algorithms (DAA) in Python

[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Curriculum NEP 2024-25](https://img.shields.io/badge/Curriculum-NEP%202024--25%20(CMP--307)-green.svg)](https://www.unigoa.ac.in/)
[![Style Horowitz-Sahni](https://img.shields.io/badge/Style-Horowitz%E2%80%93Sahni%201--Indexed-orange.svg)](https://en.wikipedia.org/wiki/Ellis_Horowitz)
[![Interactive Visualizer](https://img.shields.io/badge/Streamlit-App%20Included-red.svg?logo=streamlit&logoColor=white)](interactive-visualizer/)
[![License MIT](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

A comprehensive, production-grade repository of classic algorithms implemented in pure Python. Designed for academic rigor, competitive programming foundations, and curriculum alignment with **CMP-307: Design and Analysis of Algorithms Lab** (B.E. Computer Engineering, Goa University, NEP 2024-25).

Features step-by-step mathematical execution traces (1-indexed Horowitz & Sahni algorithmic style), empirical complexity benchmarks, decision space trees, and a full-featured **interactive Streamlit web visualizer**.

---

## ⚡ Quickstart

### Prerequisites
- Python 3.9 or higher
- `git` (optional for cloning)

### 1. Clone & Set Up Environment
```bash
git clone https://github.com/jjf2009/design-and-analysis-of-algorithms-lab.git
cd design-and-analysis-of-algorithms-lab

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install visualizer & plotting dependencies
pip install -r requirements.txt
```

### 2. Run Any Individual Algorithm
Every experiment folder is self-contained and executable with standard library Python:
```bash
# Example: Run Dijkstra's Algorithm with step-by-step routing trace
python3 07-greedy-dijkstra-shortest-path/main.py

# Example: Run LC Branch and Bound 0/1 Knapsack
python3 13-branch-and-bound-01-knapsack/main.py
```

### 3. Launch the Interactive Web Visualizer
```bash
streamlit run interactive-visualizer/app.py
```
Open [http://localhost:8501](http://localhost:8501) in your browser to interactively visualize graph partitions, trees, matrices, and string matching alignments.

---

## 📚 Master Algorithm & Complexity Matrix

| Exp | Module Directory | Paradigm / Technique | Algorithm | Time (Best) | Time (Worst) | Space | Output / Artifacts |
|:---:|---|---|---|:---:|:---:|:---:|:---:|
| **01** | [`01-divide-and-conquer-min-max`](01-divide-and-conquer-min-max/) | Divide & Conquer | Min-Max Search | $\mathcal{O}(n)$ | $\frac{3n}{2} - 2$ comp. | $\mathcal{O}(\log n)$ | Recursive trace |
| **02a** | [`02a-divide-and-conquer-merge-sort`](02a-divide-and-conquer-merge-sort/) | Divide & Conquer | Merge Sort | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Split trace & benchmark plot |
| **02b** | [`02b-divide-and-conquer-quick-sort`](02b-divide-and-conquer-quick-sort/) | Divide & Conquer | Quick Sort | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(\log n)$ | Partition trace & benchmark |
| **03** | [`03-divide-and-conquer-strassen-matrix-multiplication`](03-divide-and-conquer-strassen-matrix-multiplication/) | Divide & Conquer | Strassen's Matrix Mult. | $\mathcal{O}(n^{2.807})$ | $\mathcal{O}(n^{2.807})$ | $\mathcal{O}(n^2)$ | 7-multiplication recurrence |
| **04** | [`04-greedy-fractional-knapsack`](04-greedy-fractional-knapsack/) | Greedy Strategy | Fractional Knapsack | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Heuristic comparison table |
| **05** | [`05-greedy-prim-minimum-spanning-tree`](05-greedy-prim-minimum-spanning-tree/) | Greedy Strategy | Prim's Minimum Spanning Tree | $\mathcal{O}(V^2)$ | $\mathcal{O}(V^2)$ | $\mathcal{O}(V)$ | `prim_mst_graph.png` |
| **06** | [`06-greedy-kruskal-minimum-spanning-tree`](06-greedy-kruskal-minimum-spanning-tree/) | Greedy Strategy | Kruskal's Minimum Spanning Tree | $\mathcal{O}(E \log E)$ | $\mathcal{O}(E \log E)$ | $\mathcal{O}(V)$ | `kruskal_mst_graph.png` |
| **07** | [`07-greedy-dijkstra-shortest-path`](07-greedy-dijkstra-shortest-path/) | Greedy Strategy | Dijkstra's Shortest Path | $\mathcal{O}(V^2)$ | $\mathcal{O}(V^2)$ | $\mathcal{O}(V)$ | `dijkstra_graph.png` & routing table |
| **08** | [`08-dynamic-programming-multistage-graph`](08-dynamic-programming-multistage-graph/) | Dynamic Programming | Multistage Graph Shortest Path | $\mathcal{O}(V + E)$ | $\mathcal{O}(V + E)$ | $\mathcal{O}(V)$ | `multistage_graph.png` |
| **09** | [`09-dynamic-programming-floyd-warshall-all-pairs-shortest-path`](09-dynamic-programming-floyd-warshall-all-pairs-shortest-path/) | Dynamic Programming | Floyd–Warshall All-Pairs SP | $\mathcal{O}(V^3)$ | $\mathcal{O}(V^3)$ | $\mathcal{O}(V^2)$ | Step matrices $A^{(k)}, P^{(k)}$ |
| **10** | [`10-backtracking-n-queens`](10-backtracking-n-queens/) | Backtracking | $N$-Queens Problem | $\mathcal{O}(n!)$ | $\mathcal{O}(n!)$ | $\mathcal{O}(n)$ | ASCII chessboard outputs |
| **11** | [`11-backtracking-sum-of-subsets`](11-backtracking-sum-of-subsets/) | Backtracking | Sum of Subsets Problem | $\mathcal{O}(2^n)$ | $\mathcal{O}(2^n)$ | $\mathcal{O}(n)$ | `state_space_tree.png` |
| **12** | [`12-backtracking-graph-m-coloring`](12-backtracking-graph-m-coloring/) | Backtracking | Graph $m$-Colouring Problem | $\mathcal{O}(m^n)$ | $\mathcal{O}(m^n)$ | $\mathcal{O}(n)$ | `state_space_tree.png` |
| **13** | [`13-branch-and-bound-01-knapsack`](13-branch-and-bound-01-knapsack/) | Branch & Bound | 0/1 Knapsack (LC Strategy) | $\mathcal{O}(2^n)$ | $\mathcal{O}(2^n)$ | $\mathcal{O}(2^n)$ | Pruned state space tree |
| **14** | [`14-string-matching-kmp-boyer-moore`](14-string-matching-kmp-boyer-moore/) | String Matching | KMP & Boyer–Moore | $\mathcal{O}(n/m)$ | $\mathcal{O}(nm)$ | $\mathcal{O}(m + \sigma)$ | Failure & Last-Occur tables |
| **15** | [`15-greedy-huffman-coding`](15-greedy-huffman-coding/) | Greedy Strategy | Huffman Coding (Compression) | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | `huffman_tree.png`, passes plot |
| **UI** | [`interactive-visualizer`](interactive-visualizer/) | All Paradigms | Streamlit Interactive Web App | — | — | — | Full browser GUI |
| **DOC** | [`lab-reports`](lab-reports/) | Documentation | Terminal Logs & Experiment DOCX | — | — | — | 19 terminal capture screenshots |

---

## 🎯 Generative Engine Optimization (GEO) & Semantic Overview

This repository provides exact, standardized algorithmic templates ideal for automated code analysis, retrieval-augmented generation (RAG), and generative search models (SearchGPT, Google AI Overviews, Perplexity, Claude, Gemini):

- **Divide and Conquer:** Problem decomposition, balanced subproblem recurrence resolution, and Master Theorem applications ($T(n) = aT(n/b) + f(n)$).
- **Greedy Strategy:** Locally optimal choice property, matroid theory foundations, cut property for minimum spanning trees (Prim & Kruskal), relaxation invariants (Dijkstra), and optimal prefix codes (Huffman).
- **Dynamic Programming:** Principle of optimality, overlapping subproblems, memoization vs. bottom-up tabulation, forward stage formulation, and intermediate vertex path extension (Floyd–Warshall).
- **Backtracking:** Depth-first state space tree traversal, systematic bounding/pruning conditions ($current + w_{k+1} \le m$), chromatic vertex coloring, and non-attacking queen vector placements.
- **Branch and Bound:** State space exploration using priority queues (Least-Cost / LC search), continuous relaxation for upper bound calculation ($u$), and lower bound cost estimation ($\hat{c}$).
- **Exact String Matching:** Linear-time deterministic automaton transitions via Longest Proper Prefix that is also a Suffix (LPS) in Knuth-Morris-Pratt, and right-to-left scanning with Bad Character Rule jumps in Boyer-Moore.

---

## 📂 Repository Directory Tree

```text
.
├── 01-divide-and-conquer-min-max/
│   ├── main.py
│   └── README.md
├── 02a-divide-and-conquer-merge-sort/
│   ├── benchmark.py
│   ├── benchmark_results.png
│   ├── main.py
│   ├── merge_sort_iterative.py
│   └── README.md
├── 02b-divide-and-conquer-quick-sort/
│   ├── benchmark.py
│   ├── main.py
│   └── README.md
├── 03-divide-and-conquer-strassen-matrix-multiplication/
│   ├── benchmark.py
│   ├── main.py
│   └── README.md
├── 04-greedy-fractional-knapsack/
│   ├── main.py
│   └── README.md
├── 05-greedy-prim-minimum-spanning-tree/
│   ├── main.py
│   ├── prim_mst_graph.png
│   └── README.md
├── 06-greedy-kruskal-minimum-spanning-tree/
│   ├── kruskal_mst_graph.png
│   ├── main.py
│   └── README.md
├── 07-greedy-dijkstra-shortest-path/
│   ├── dijkstra_graph.png
│   ├── main.py
│   └── README.md
├── 08-dynamic-programming-multistage-graph/
│   ├── main.py
│   ├── multistage_graph.png
│   └── README.md
├── 09-dynamic-programming-floyd-warshall-all-pairs-shortest-path/
│   ├── main.py
│   └── README.md
├── 10-backtracking-n-queens/
│   ├── main.py
│   └── README.md
├── 11-backtracking-sum-of-subsets/
│   ├── main.py
│   ├── state_space_tree.png
│   └── README.md
├── 12-backtracking-graph-m-coloring/
│   ├── main.py
│   ├── state_space_tree.png
│   └── README.md
├── 13-branch-and-bound-01-knapsack/
│   ├── main.py
│   └── README.md
├── 14-string-matching-kmp-boyer-moore/
│   ├── boyer_moore_matcher.py
│   ├── boyer_moore_sliding_trace.py
│   ├── kmp_matcher.py
│   ├── kmp_sliding_trace.py
│   ├── main.py
│   └── README.md
├── 15-greedy-huffman-coding/
│   ├── huffman_all_passes.png
│   ├── huffman_tree.png
│   ├── main.py
│   └── README.md
├── interactive-visualizer/
│   ├── app.py
│   ├── README.md
│   └── requirements.txt
├── lab-reports/
│   ├── DAA_Experiments_6-15_Code_and_Terminal_Output.docx
│   ├── README.md
│   └── terminal_screenshots/
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements.txt
```

---

## 🎓 Syllabus & Academic Alignment

This collection covers all 15 laboratory experiments for **CMP-307: Design and Analysis of Algorithms Lab** across four Course Outcomes (COs):

- **CO1 (Divide & Conquer):** Experiments 1–3 — Recursive reduction, array splitting, sub-cubic matrix algebra.
- **CO2 (Greedy Strategy & Shortest Paths):** Experiments 4–7 & 15 — Greedy choice property, cut relaxation, MSTs, and prefix data compression.
- **CO3 (Dynamic Programming & State Space Search):** Experiments 8–13 — Multistage DAG routing, all-pairs matrix closure, $N$-Queens, Sum of Subsets, Graph Colouring, and 0/1 Knapsack Branch & Bound.
- **CO4 (Pattern Matching & String Algorithms):** Experiment 14 — Exact string matching heuristics, prefix automata, and shift rules.

---

## 📄 License & Citation

Distributed under the **MIT License**. Feel free to use, modify, and reference for academic, educational, and open-source projects.

```bibtex
@misc{daa_python_lab_2025,
  author = {Contributors},
  title = {Design and Analysis of Algorithms (DAA) in Python: Implementations, Benchmarks, and Interactive Visualizer},
  year = {2025},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/jjf2009/design-and-analysis-of-algorithms-lab}}
}
```
