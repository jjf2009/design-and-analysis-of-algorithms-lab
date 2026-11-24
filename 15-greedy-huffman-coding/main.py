import heapq
from collections import Counter
import matplotlib.pyplot as plt

TEXT = ("the traveling salesperson problem asks for a minimum cost tour visiting every vertex exactly once")


class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right
        self.code = ""
        self.x = 0.0
        self.y = 0.0

    @property
    def is_leaf(self):
        return self.char is not None


def label(node):
    if node.is_leaf:
        return "SP" if node.char == " " else node.char
    return "T"


def build_huffman_tree(text, verbose=True):
    """Builds the tree and records the tree created in every pass."""
    freq = Counter(text)
    heap, counter = [], 0
    for ch, f in sorted(freq.items(), key=lambda kv: (kv[1], kv[0])):
        heapq.heappush(heap, (f, 0, counter, Node(f, char=ch)))
        counter += 1

    passes, step = [], 0
    while len(heap) > 1:
        f1, _, _, t1 = heapq.heappop(heap)
        f2, _, _, t2 = heapq.heappop(heap)
        parent = Node(f1 + f2, left=t1, right=t2)
        heapq.heappush(heap, (f1 + f2, 1, counter, parent))
        counter += 1
        step += 1
        if verbose:
            print(f"Pass {step:2d}: {label(t1):>4}({f1:>2}) + {label(t2):>4}({f2:>2})"
                  f" -> new tree ({f1 + f2})")
        passes.append({"step": step, "t1": t1, "t2": t2, "parent": parent})
    return heap[0][3], freq, passes


def assign_codes(node, code=""):
    node.code = code
    if node.is_leaf:
        return
    assign_codes(node.left, code + "0")
    assign_codes(node.right, code + "1")


def collect_leaves(node, out):
    if node.is_leaf:
        out.append(node)
    else:
        collect_leaves(node.left, out)
        collect_leaves(node.right, out)
    return out


def print_code_table(root, freq):
    leaves = collect_leaves(root, [])
    leaves.sort(key=lambda n: (-n.freq, len(n.code), n.code))
    print("\n" + "=" * 52)
    print(f"{'Char':<8}{'Freq':>6}{'Huffman code':>16}{'Len':>6}{'Freq*Len':>10}")
    print("-" * 52)
    total_bits = 0
    for n in leaves:
        name = "SPACE" if n.char == " " else n.char
        bits = n.freq * len(n.code)
        total_bits += bits
        print(f"{name:<8}{n.freq:>6}{n.code:>16}{len(n.code):>6}{bits:>10}")
    print("-" * 52)
    n_chars = sum(freq.values())
    print(f"{'Total':<8}{n_chars:>6}{'':>16}{'':>6}{total_bits:>10}")
    print("=" * 52)
    print(f"Distinct characters (d)  : {len(freq)}")
    print(f"Fixed 8-bit ASCII        : {8 * n_chars} bits")
    print(f"Huffman encoded          : {total_bits} bits")
    print(f"Average code length      : {total_bits / n_chars:.2f} bits/char")
    print(f"Space saved vs ASCII     : {100 * (1 - total_bits / (8 * n_chars)):.1f}%")


# ---------------------------------------------------------------- layout
def tree_depth(node):
    if node.is_leaf:
        return 0
    return 1 + max(tree_depth(node.left), tree_depth(node.right))


def layout(node, depth, counter):
    node.y = -depth
    if node.is_leaf:
        node.x = counter[0]
        counter[0] += 1
        return
    layout(node.left, depth + 1, counter)
    layout(node.right, depth + 1, counter)
    node.x = (node.left.x + node.right.x) / 2


# ---------------------------------------------------------------- drawing
def draw_edges(ax, node, fs):
    if node.is_leaf:
        return
    for child, bit in ((node.left, "0"), (node.right, "1")):
        ax.plot([node.x, child.x], [node.y, child.y], color="black", lw=0.7, zorder=1)
        mx = node.x + (child.x - node.x) * 0.5
        my = node.y + (child.y - node.y) * 0.5
        off = -0.25 if bit == "0" else 0.25
        ax.text(mx + off, my, bit, ha="center", va="center",
                fontsize=fs, color="crimson", zorder=4)
        draw_edges(ax, child, fs)


def draw_nodes(ax, node, ms, fs):
    if node.is_leaf:
        ch = "␣" if node.char == " " else node.char
        ax.scatter(node.x, node.y, s=ms, marker="s", facecolor="white",
                   edgecolor="black", lw=0.7, zorder=2)
        ax.text(node.x, node.y, ch, ha="center", va="center",
                fontsize=fs, fontweight="bold", zorder=3)
        ax.text(node.x, node.y - 0.5, str(node.freq), ha="center", va="center",
                fontsize=fs * 0.85, zorder=3)
        return
    ax.scatter(node.x, node.y, s=ms * 1.15, marker="o", facecolor="#eaf1fb",
               edgecolor="black", lw=0.7, zorder=2)
    ax.text(node.x, node.y, str(node.freq), ha="center", va="center",
            fontsize=fs, zorder=3)
    draw_nodes(ax, node.left, ms, fs)
    draw_nodes(ax, node.right, ms, fs)


def draw_pass_panel(ax, p, panel_w_in):
    """Draws ONLY the tree created in this pass."""
    par = p["parent"]
    layout(par, 0, [0.0])
    width = len(collect_leaves(par, [])) - 1
    depth = tree_depth(par)
    view_w = max(width, 3)                           # keep tiny trees from blowing up
    unit_pt = panel_w_in * 72 / (view_w + 2.0)       # points per x-unit
    diam = max(5.0, min(0.85 * unit_pt, 18.0))
    ms, fs = diam ** 2, max(4.5, min(9.0, diam * 0.55))

    draw_edges(ax, par, fs)
    draw_nodes(ax, par, ms, fs)

    t1, t2 = p["t1"], p["t2"]
    ax.set_title(f"Pass {p['step']}:  {label(t1)}({t1.freq}) + {label(t2)}({t2.freq})"
                 f"  →  {par.freq}", fontsize=10, loc="left")
    cx = width / 2
    ax.set_xlim(cx - view_w / 2 - 1, cx + view_w / 2 + 1)
    ax.set_ylim(-depth - 1.0, 0.7)
    ax.axis("off")


def draw_freq_table(ax, freq):
    items = sorted(freq.items(), key=lambda kv: (kv[1], kv[0]))     # starting order of the heap
    chars = ["SP" if c == " " else c for c, _ in items]
    freqs = [str(f) for _, f in items]
    table = ax.table(cellText=[chars, freqs],
                     rowLabels=["Character", "Frequency"],
                     loc="center", cellLoc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 1.7)
    ax.set_title("Frequency of each character (starting forest, SP = space)",
                 loc="left", fontsize=11)
    ax.axis("off")


def maximize(fig):
    try:
        mgr = fig.canvas.manager
        try:
            mgr.window.state("zoomed")          # TkAgg (Windows)
        except Exception:
            try:
                mgr.window.showMaximized()      # Qt
            except Exception:
                mgr.resize(*mgr.window.maxsize())
    except Exception:
        pass


def plot_all_passes(passes, freq, text, ncols=6, filename="huffman_all_passes.png"):
    """Frequency table on top, then one panel per pass showing the tree built in that pass."""
    n = len(passes)
    nrows = -(-n // ncols)

    fig_w, fig_h = 24, 1.7 + 3.4 * nrows
    fig = plt.figure(figsize=(fig_w, fig_h))
    gs = fig.add_gridspec(nrows + 1, ncols,
                          height_ratios=[1.7 / 3.4] + [1] * nrows,
                          hspace=0.3, wspace=0.08,
                          left=0.01, right=0.99, top=0.94, bottom=0.01)

    ax_tab = fig.add_subplot(gs[0, :])
    draw_freq_table(ax_tab, freq)

    for i, p in enumerate(passes):
        row, col = 1 + i // ncols, i % ncols
        span = (ncols - col) if i == n - 1 else 1     # last pass (full tree) takes the free slots
        ax = fig.add_subplot(gs[row, col:col + span])
        draw_pass_panel(ax, p, fig_w / ncols * span * 0.92)

    fig.suptitle(f'Huffman coding - tree created in each of the {n} passes for: "{text}"\n'
                 "(square = leaf, frequency below it; circle = merged node; "
                 "edges: left = 0, right = 1)", fontsize=11, y=0.995)
    fig.savefig(filename, dpi=200, bbox_inches="tight")
    print(f"\nAll passes saved as {filename}")
    maximize(fig)
    return fig


if __name__ == "__main__":
    root, freq, passes = build_huffman_tree(TEXT)
    assign_codes(root)
    print_code_table(root, freq)               # encoding goes to the terminal only
    plot_all_passes(passes, freq, TEXT)        # frequency table + every pass on one screen
    plt.show()