import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

m = 528
weights = [44, 132, 220, 308, 352]
n = len(weights)

# 1-indexed so w[k] is the k-th item; sentinel at the end for w[k+1] when k == n
w = [0] + sorted(weights) + [float("inf")]

total_sum = sum(w[1:n + 1])

tree = {}
counter = [0]
solutions = []


def add_node(state, parent=None, decision="", is_solution=False, is_bound=False):
    counter[0] += 1
    node = counter[0]
    tree[node] = {"state": state, "children": [],
                  "solution": is_solution, "bound": is_bound}
    if parent is not None:
        tree[parent]["children"].append((node, decision))
    return node


def SumOfSub(s, k, r, chosen=(), parent=None, decision=""):
    node = add_node((s, k, r), parent=parent, decision=decision, is_solution=(s == m))

    if s == m:
        solutions.append(chosen)
        print("Subset found:", chosen)
        return node

    if k <= n:
        next_r = r - w[k]

        # left child: include w[k]
        if s + w[k] == m or s + w[k] + w[k + 1] <= m:
            SumOfSub(s + w[k], k + 1, next_r, chosen + (w[k],), node, 1)
        else:
            add_node((s + w[k], k + 1, next_r), parent=node, decision=1, is_bound=True)

        # right child: exclude w[k]
        if s + r - w[k] >= m and s + w[k + 1] <= m:
            SumOfSub(s, k + 1, next_r, chosen, node, 0)
        else:
            add_node((s, k + 1, next_r), parent=node, decision=0, is_bound=True)

    return node


root = SumOfSub(0, 1, total_sum)

positions = {}
leaf_counter = [0]


def set_positions(node, depth=0):
    children = tree[node]["children"]
    if not children:
        xpos = leaf_counter[0]
        leaf_counter[0] += 1
    else:
        child_x = [set_positions(c, depth + 1) for c, _ in children]
        xpos = sum(child_x) / len(child_x)
    positions[node] = (xpos, -depth * 1.45)
    return xpos


set_positions(root)

fig, ax = plt.subplots(figsize=(max(15, leaf_counter[0] * 1.3), 8))

for node, data in tree.items():
    px, py = positions[node]
    k = data["state"][1]
    for child, decision in data["children"]:
        cx, cy = positions[child]
        ax.plot([px, cx], [py - 0.18, cy + 0.18], color="black", linewidth=0.8)
        offset = -0.22 if decision == 1 else 0.22
        ax.text((px + cx) / 2 + offset, (py + cy) / 2, rf"$x_{{{k}}}={decision}$",
                fontsize=8, ha="center", color="black")

for node, data in tree.items():
    xpos, ypos = positions[node]
    s, k, r = data["state"]
    ax.text(xpos, ypos, f"{s}, {k}, {r}", ha="center", va="center", fontsize=8,
            color="black", zorder=3,
            bbox=dict(boxstyle="square,pad=0.3", facecolor="white",
                      edgecolor="black", linewidth=0.9))
    if data["solution"]:
        ax.text(xpos, ypos - 0.34, "Solution", ha="center", va="top", fontsize=7.5)
    if data["bound"]:
        ax.text(xpos, ypos - 0.34, "Bound", ha="center", va="top", fontsize=7.5)

ax.set_title(f"State Space Tree - Sum of Subsets (m={m}, w={w[1:n+1]})\n"
             "node = (s, k, r)", fontsize=12)
ax.axis("off")
plt.tight_layout()
plt.savefig("sos_tree.png", dpi=150)