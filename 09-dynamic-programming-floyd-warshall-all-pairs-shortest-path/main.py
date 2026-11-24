import math

INF = float('inf')

def AllPairsSP(cost, A, n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            A[i][j] = cost[i][j]

    P = [[i if (cost[i][j] != INF and i != j) else 0 for j in range(n + 1)] for i in range(n + 1)]

    print("--- Initial Matrices (k = 0) ---")
    print_matrix(A, "A^0 Matrix", n)
    print_p_matrix(P, "P^0 Matrix", n)

    changed_nodes = set()

    for k in range(1, n + 1):
        print(f"\n--- Iteration k = {k} ---")

        for i in range(1, n + 1):
            for j in range(1, n + 1):
                old_cost = A[i][j]
                A[i][j] = min(A[i][j], A[i][k] + A[k][j])
                
                if A[i][j] < old_cost:
                    P[i][j] = k
                    changed_nodes.add((i, j))

        print_matrix(A, f"A^{k} Matrix", n)
        print_p_matrix(P, f"P^{k} Matrix", n)

    print("\n" + "="*50) 
    print("FINAL PATHS FOR ALL CHANGED NODES:")
    print("="*50)
    for i, j in sorted(changed_nodes):
        path = construct_path(P, i, j)
        path_str = " -> ".join(map(str, path))
        print(f"Node ({i}, {j}): Final Shortest Cost = {A[i][j]:2d} | Path: {path_str}")

    return A, P

def construct_path(P, u, v):
    if u == v:
        return [u]
    if P[u][v] == u or P[u][v] == 0:
        return [u, v]
    intermediate = P[u][v]
    left_path = construct_path(P, u, intermediate)
    right_path = construct_path(P, intermediate, v)
    return left_path + right_path[1:]


def print_matrix(mat, name, n):
    print(f"\n{name}:")
    for i in range(1, n + 1):
        row_str = " ".join(
            f"{'INF':>4}" if mat[i][j] == INF else f"{int(mat[i][j]):4d}"
            for j in range(1, n + 1)
        )
        print(f"Row {i}: [{row_str}]")


def print_p_matrix(mat, name, n):
    print(f"\n{name}:")
    for i in range(1, n + 1):
        row_str = " ".join(f"{str(mat[i][j]) if mat[i][j] != 0 else '_':>4}" for j in range(1, n + 1))
        print(f"Row {i}: [{row_str}]")


cost = [
    [0, 0, 0, 0, 0, 0, 0],
    [INF, 0, 12, 43, 7, 24, 5],
    [INF, 9, 0, 42, 27, 8, 28],
    [INF, 31, 25, 0, 34, 20, 21],
    [INF, 7, 14, 15, 0, 29, 11],
    [INF, 21, 14, 15, 0, 29, 11],
    [INF, 20, 14, 12, 27, 14, 0],
]

n = 6

A_matrix = [[0] * (n + 1) for _ in range(n + 1)]

A_final, P_final = AllPairsSP(cost, A_matrix, n)
