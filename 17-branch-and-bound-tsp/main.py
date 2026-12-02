import heapq
import math

INF = math.inf


def print_matrix(matrix: list[list[float]], title: str) -> None:
    """Print a cost matrix with INF formatted as '∞'."""
    print(f"\n{title}:")
    n = len(matrix)
    header = "    " + " ".join(f"{j:>4}" for j in range(n))
    print(header)
    print("    " + "-" * (5 * n))
    for i, row in enumerate(matrix):
        cells = " ".join(
            f"{'∞':>4}" if val == INF else f"{int(val):>4}" for val in row
        )
        print(f"{i:>2} |{cells}")


def reduce_matrix(matrix: list[list[float]]) -> tuple[list[list[float]], float]:
    """Reduce rows and columns of a cost matrix and return (reduced_matrix, reduction_cost)."""
    n = len(matrix)
    reduced = [row[:] for row in matrix]
    cost = 0.0

    # Row reduction
    for i in range(n):
        row_min = min(reduced[i])
        if row_min != INF and row_min > 0:
            cost += row_min
            for j in range(n):
                if reduced[i][j] != INF:
                    reduced[i][j] -= row_min

    # Column reduction
    for j in range(n):
        col_min = min(reduced[i][j] for i in range(n))
        if col_min != INF and col_min > 0:
            cost += col_min
            for i in range(n):
                if reduced[i][j] != INF:
                    reduced[i][j] -= col_min

    return reduced, cost


def tsp_branch_and_bound(cost_matrix: list[list[float]]) -> tuple[list[int], float]:
    """Solve TSP using LC Branch and Bound, printing reduced matrices at each step and node."""
    n = len(cost_matrix)
    root_reduced, root_cost = reduce_matrix(cost_matrix)

    print_matrix(cost_matrix, "Initial Cost Matrix")
    print_matrix(root_reduced, f"Step 0 | Node 1 (Root, Path: [0]) | Reduced Matrix (LB = {int(root_cost)})")

    # Priority queue entries: (lower_bound, node_id, level, path, reduced_matrix)
    pq: list[tuple[float, int, int, list[int], list[list[float]]]] = []
    node_counter = 1
    heapq.heappush(pq, (root_cost, node_counter, 0, [0], root_reduced))

    best_cost = INF
    best_path: list[int] = []
    step = 0

    while pq:
        lb, node_id, level, path, curr_matrix = heapq.heappop(pq)

        if lb >= best_cost:
            print(f"\n[Pruned] Node {node_id} (Path: {path}) with LB = {int(lb)} >= Best Cost = {int(best_cost)}")
            continue

        if level == n - 1:
            last = path[-1]
            return_cost = curr_matrix[last][0]
            if cost_matrix[last][0] != INF:
                total_cost = lb + (return_cost if return_cost != INF else 0)
                full_path = path + [0]
                print(f"\n[Leaf] Node {node_id} | Tour: {' -> '.join(map(str, full_path))} | Total Cost = {int(total_cost)}")
                if total_cost < best_cost:
                    best_cost = total_cost
                    best_path = full_path
            continue

        step += 1
        u = path[-1]
        print(f"\n{'=' * 60}")
        print(f"Step {step}: Expanding Node {node_id} (Path: {' -> '.join(map(str, path))}, LB = {int(lb)})")
        print(f"{'=' * 60}")

        for v in range(n):
            if v in path or curr_matrix[u][v] == INF:
                continue

            # Create child matrix
            child_matrix = [row[:] for row in curr_matrix]
            for k in range(n):
                child_matrix[u][k] = INF
                child_matrix[k][v] = INF
            child_matrix[v][0] = INF  # Prevent premature subtour to start

            reduced_child, red_cost = reduce_matrix(child_matrix)
            child_lb = lb + curr_matrix[u][v] + red_cost
            node_counter += 1
            child_path = path + [v]

            print_matrix(
                reduced_child,
                f"Step {step} | Node {node_counter} (Path: {' -> '.join(map(str, child_path))}) | "
                f"Edge({u}->{v})={int(curr_matrix[u][v])}, Red={int(red_cost)}, LB = {int(child_lb)}"
            )

            if child_lb < best_cost:
                heapq.heappush(pq, (child_lb, node_counter, level + 1, child_path, reduced_child))
            else:
                print(f"-> Pruned Node {node_counter} (LB {int(child_lb)} >= Best {int(best_cost)})")

    return best_path, best_cost


def main() -> None:
    cost_matrix = [
        [INF,12,13,14],
        [10,INF,16,15],
        [11,13,INF,14],
        [12,15,13,INF],
    ]

    best_path, best_cost = tsp_branch_and_bound(cost_matrix)
    print("\n" + "=" * 60)
    print(f"Optimal Tour: {' -> '.join(map(str, best_path))}")
    print(f"Minimum Cost: {int(best_cost)}")
    print("=" * 60)


if __name__ == "__main__":
    main()
