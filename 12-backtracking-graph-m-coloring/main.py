import matplotlib.pyplot as plt

n = 5

G = [
        [0, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 1, 0],
        [0, 1, 0, 1, 1, 1],
        [0, 0, 1, 0, 0, 1],
        [0, 1, 1, 0, 0, 0],
        [0, 0, 1, 1, 0, 0],
]

nodes = []
solutions = []


def add_node(text, parent, edge, depth, kind, color=0):
    nodes.append({
        "text": text,
        "parent": parent,
        "edge": edge,
        "depth": depth,
        "kind": kind,
        "color": color
    })
    return len(nodes) - 1


def NextValue(k):
    while True:
        x[k] = (x[k] + 1) % (m + 1)

        if x[k] == 0:
            return

        j = 1

        while j <= n:
            if G[k][j] != 0 and x[k] == x[j]:
                break
            j += 1

        if j == n + 1:
            return


def add_bounded(k, valid):
    for c in range(1, m + 1):
        if c not in valid:
            add_node(
                "", node_at[k - 1],
                f"x{k}={c}", k, "bounded", c
            )


def mColoring(k):
    valid = []

    while True:
        NextValue(k)

        if x[k] == 0:
            add_bounded(k, valid)
            return

        valid.append(x[k])

        kind = "solution" if k == n else "node"

        node_at[k] = add_node(
            "", node_at[k - 1],
            f"x{k}={x[k]}", k, kind, x[k]
        )

        if k == n:
            solutions.append(x[1:n + 1].copy())
        else:
            mColoring(k + 1)


def run(colors):
    global m, x, node_at

    m = colors
    x = [0] * (n + 2)

    nodes.clear()
    solutions.clear()

    node_at = [None] * (n + 1)
    node_at[0] = add_node("Start", None, "", 0, "root")

    mColoring(1)


def chromatic_number():
    for colors in range(1, n + 1):
        run(colors)

        if solutions:
            return colors


def print_result():
    print("Chromatic Number:", m)
    print("Total Colouring Solutions:", len(solutions))
    print("\nValid Colouring Paths:")

    for i, sol in enumerate(solutions, 1):
        print(f"Solution {i}: {tuple(sol)}")


def layout():
    children = {i: [] for i in range(len(nodes))}

    for i, nd in enumerate(nodes):
        if nd["parent"] is not None:
            children[nd["parent"]].append(i)

    for c in children.values():
        c.sort(key=lambda i: nodes[i]["color"])

    pos = {}
    counter = [0]

    def place(i):
        if not children[i]:
            pos[i] = counter[0]
            counter[0] += 1
        else:
            for c in children[i]:
                place(c)

            pos[i] = sum(pos[c] for c in children[i]) / len(children[i])

    place(0)

    return pos, children


def draw_tree():
    pos, children = layout()

    display_number = {}
    counter = [1]

    def number_nodes(i):
        display_number[i] = counter[0]
        counter[0] += 1

        for child in children[i]:
            number_nodes(child)

    number_nodes(0)

    width = max(10, (max(pos.values()) + 1) * 1.1)
    height = max(5, (n + 1) * 1.5)

    fig, ax = plt.subplots(figsize=(width, height))

    for i, nd in enumerate(nodes):
        if nd["parent"] is not None:
            x1 = pos[nd["parent"]]
            y1 = -nodes[nd["parent"]]["depth"]

            x2 = pos[i]
            y2 = -nd["depth"]

            ax.plot(
                [x1, x2],
                [y1, y2],
                color="black",
                linestyle="-",
                linewidth=0.9,
                zorder=1
            )

            ax.text(
                (x1 + x2) / 2,
                (y1 + y2) / 2,
                nd["edge"],
                fontsize=7,
                color="black",
                ha="center",
                va="center",
                bbox=dict(
                    facecolor="white",
                    edgecolor="none",
                    pad=0.5
                ),
                zorder=2
            )

    for i, nd in enumerate(nodes):
        cx = pos[i]
        cy = -nd["depth"]

        ax.scatter(
            cx,
            cy,
            s=450,
            facecolor="white",
            edgecolor="black",
            linewidths=1.0,
            zorder=3
        )

        ax.text(
            cx,
            cy,
            str(display_number[i]),
            ha="center",
            va="center",
            fontsize=8,
            color="black",
            zorder=4
        )

        if nd["kind"] == "bounded":
            ax.annotate(
                "B",
                xy=(cx, cy),
                xytext=(0, -17),
                textcoords="offset points",
                ha="center",
                va="top",
                fontsize=9,
                color="black",
                zorder=5
            )

    ax.set_title(
        f"m-Coloring State Space Tree (m = {m})",
        fontsize=12,
        color="black"
    )

    ax.axis("off")

    plt.tight_layout()
    plt.savefig("coloring_tree.png", dpi=120)
    plt.show()


def main():
    chromatic_number()
    print_result()
    draw_tree()


main()
