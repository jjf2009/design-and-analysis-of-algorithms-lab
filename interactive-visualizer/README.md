# Interactive DAA Algorithm Visualizer (Streamlit Web App)

**Interactive Web Application Visualizing All 15 Classic Algorithms from the Design and Analysis of Algorithms Lab.**

Built with [Streamlit](https://streamlit.io/), [Plotly](https://plotly.com/), and [Pandas](https://pandas.pydata.org/). Features rich interactive controls, live parameter tuning, step-by-step matrix steppers, and dynamic graph rendering.

## Key Features

- **No External Graphviz/Binary Dependency:** Layouts and graphs are rendered dynamically using Plotly coordinates and HTML canvases.
- **Pure Functional Core:** Every algorithm is isolated with zero console input requirements, updating instantaneously on parameter change.
- **Coverage of 6 Core Algorithmic Paradigms:**

| Algorithmic Paradigm | Algorithms Visualized |
|---|---|
| **Divide & Conquer** | MaxMin Recursion Tree, Merge Sort Stepper, Quick Sort Partitions, Strassen Matrix Multiplication |
| **Greedy Algorithms** | Fractional Knapsack Table, Prim's Minimum Spanning Tree, Kruskal's MST, Dijkstra's Shortest Path Tree, Huffman Prefix Tree |
| **Dynamic Programming** | Multistage Graph Shortest Path, Floyd–Warshall All-Pairs Step Matrix ($A^{(0)} \dots A^{(n)}$) |
| **Backtracking** | N-Queens Interactive Chessboard, Sum of Subsets Tree, Graph $m$-Colouring Interactive Node Colors |
| **Branch & Bound** | 0/1 Knapsack Branch & Bound State Space Search |
| **String Matching** | Knuth–Morris–Pratt & Boyer–Moore with character-by-character match highlighting and LPS tables |

## Installation & Launch

```bash
# Install visualizer dependencies
pip install -r requirements.txt

# Launch Streamlit web app
streamlit run app.py
```

Once running, navigate to `http://localhost:8501` in your browser. Select any paradigm and algorithm from the sidebar to visualize.
