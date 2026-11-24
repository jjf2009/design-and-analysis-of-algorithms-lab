n = 15
k = 5

INF = float('inf')
c = [[INF] * (n + 1) for _ in range(n + 1)]
p = [0] * (k + 1)

edges = [
    (1, 2, 10), (1, 3, 3), (1, 4, 5), (1, 5, 9),
    (2, 6, 13), (2, 7, 14), (2, 8, 11), (2, 9, 6), (2, 10, 2),
    (3, 6, 9), (3, 8, 13), (3, 9, 8),
    (4, 6, 7), (4, 7, 15), (4, 8, 8),
    (5, 6, 7), (5, 7, 4), (5, 8, 2), (5, 9, 1), (5, 10, 2),
    (6, 11, 11), (6, 13, 3), (6, 14, 5),
    (7, 11, 14), (7, 12, 12), (7, 13, 10), (7, 14, 2),
    (8, 11, 4), (8, 12, 9), (8, 14, 7),
    (9, 11, 5), (9, 12, 2), (9, 13, 7), (9, 14, 10),
    (10, 11, 2), (10, 12, 8), (10, 13, 1), (10, 14, 10),
    (11, 15, 3), (12, 15, 1), (13, 15, 4), (14, 15, 3),
]

for u, v, w in edges:
    c[u][v] = w

def Fgraph(G, k, n, c):
    global p
    cost = [0.0] * (n + 1)
    d = [0] * (n + 1)
    
    cost[n] = 0.0
    print("--- Fgraph (Forward) Iterations ---")
    print(f"Initial: cost[{n}] = {cost[n]}")
    
    for j in range(n - 1, 0, -1):
        r = 0
        for i in range(1, n + 1):
            if c[j][i] != INF:
                if r == 0 or c[j][i] + cost[i] < cost[j]:
                    cost[j] = c[j][i] + cost[i]
                    r = i

        d[j] = r
            
        print(f"Vertex j = {j:2d}: cost[{j}] = {cost[j]:5.1f}, d[{j}] = {d[j]}")
        
    p[1] = 1
    p[k] = n
    for j in range(2, k):
        p[j] = d[p[j - 1]]
        
    return cost, d, p

def Bgraph(G, k, n, c):
    global p
    bcost = [0.0] * (n + 1)
    d = [0] * (n + 1)
    
    bcost[1] = 0.0
    print("\n--- Bgraph (Backward) Iterations ---")
    print(f"Vertex j =  1: bcost[1] = {bcost[1]:5.1f}")
    
    for j in range(2, n + 1):
        r = 0
        for i in range(1, n + 1):
            if c[i][j] != INF:
                if r == 0 or bcost[i] + c[i][j] < bcost[j]:
                    bcost[j] = bcost[i] + c[i][j]
                    r = i

        d[j] = r
            
        print(f"Vertex j = {j:2d}: bcost[{j}] = {bcost[j]:5.1f}, d[{j}] = {d[j]}")
        
    p[1] = 1
    p[k] = n
    for j in range(k - 1, 1, -1):
        p[j] = d[p[j + 1]]
        
    return bcost, d, p

def print_graph(c, n):
    print("\n--- Graph Structure (Adjacency & Edge Weights) ---")
    print(f"{'Source (u)':<12} -> {'Target (v)':<12} | {'Weight':<6}")
    print("-" * 38)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if c[i][j] != INF:
                print(f"Vertex {i:<5} -> Vertex {j:<5} | {c[i][j]:<6}")

print_graph(c, n)

cost_f, d_f, path_f = Fgraph(c, k, n, c)
print(f"\nForward Algorithm - Minimum Cost Path p[1:{k}]: {path_f}")
print(f"Total Minimum Cost: {cost_f[1]}")

bcost_b, d_b, path_b = Bgraph(c, k, n, c)
print(f"\nBackward Algorithm - Minimum Cost Path p[1:{k}]: {path_b}")
print(f"Total Minimum Cost: {bcost_b[n]}")
