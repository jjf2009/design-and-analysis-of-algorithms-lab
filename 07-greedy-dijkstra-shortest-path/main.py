INF = float('inf')

cost = [
    [0, INF, INF, 28, INF, 29, 29, 24],
    [INF, 0, 14, 30, 27, INF, 26, INF],
    [25, INF, 0, 31, 23, 17, 28, 17],
    [22, 34, 27, 0, 20, INF, 10, 17],
    [15, INF, 14, INF, 0, INF, INF, 23],
    [INF, INF, INF, 32, 23, 0, 29, INF],
    [INF, 32, 32, 13, 22, 11, 0, 23],
    [29, 14, 14, INF, INF, INF, INF, 0],
]

def Dijkstra(v,cost,dist,n):
    s = [False] * n

    for i in range(n):
        dist[i] = cost[v-1][i]

    s[v-1] = True
    dist[v-1] = 0.0

    parent = [-1] * n
    for i in range(n):
        if dist[i] != INF and i != v-1:
            parent[i] = v-1

    def print_state(step, u):
        print(f"({step}) {u}")
        print(" ".join(
            f"s[{i+1}]={'true' if s[i] else 'false'}"
            for i in range(n)
        ))
        print(" ".join(
            f"dist[{i+1}]={'INF' if dist[i] == INF else int(dist[i])}"
            for i in range(n)
        ))
        print("-" * 60)

    print_state(1, f"v = {v}")

    for num in range(2, n):
        u = -1
        for i in range(n):
            if not s[i] and (u == -1 or dist[i] < dist[u]):
                u = i
        if u == -1:
            break
        s[u] = True
        for w in range(n):
            if not s[w] and cost[u][w] != INF:
                if dist[w] > dist[u] + cost[u][w]:
                    dist[w] = dist[u] + cost[u][w]
                    parent[w] = u

        print_state(num, f"u = {u+1}")

    print("\n" + "="*50)
    print(f"{'Source':<8}{'Dest':<8}{'Length':<12}{'Path'}")
    print("="*50)

    for i in range(n):
        if dist[i] == INF:
            path_str = "No Path"
        else:
            path = []
            curr = i

            while curr != -1:
                path.append(str(curr+1))
                curr = parent[curr]

            path_str = " -> ".join(path[::-1])

        length = "INF" if dist[i] == INF else str(int(dist[i]))
        print(f"{v:<8}{i+1:<8}{length:<12}{path_str}")


n = 8
v = 1
dist = [0.0] * n

Dijkstra(v,cost,dist,n)
