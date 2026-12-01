# 10282. 해킹

import heapq

T = int(input())

def dijkstra(start):
    q = []
    heapq.heappush(q, (0, start))
    visited[start] = 0

    while q:
        cost, now = heapq.heappop(q)

        if visited[now] < cost:
            continue

        for next_node, weight in graph[now]:
            dist = weight + cost

            if dist < visited[next_node]:
                visited[next_node] = dist
                heapq.heappush(q, (dist, next_node))

for _ in range(T):
    N, D, C = map(int, input().split())

    graph = [[] for _ in range(N+1)]
    visited = [float("inf")] * (N+1)

    for _ in range(D):
        a, b, s = map(int, input().split())

        graph[b].append((a, s))

    dijkstra(C)

    cnt, max_time = 0, 0

    for time in visited:
        if time != float("inf"):
            cnt += 1
            max_time = max(time, max_time)

    print(cnt, max_time)
