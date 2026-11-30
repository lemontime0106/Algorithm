# 1916. 최소비용 구하기

import heapq

N = int(input())
M = int(input())

graph = [[] for _ in range(N+1)]

for _ in range(M):
    a, b, c = map(int, input().split())

    graph[a].append((b, c))

visited = [float("inf")] * (N+1)

start, end = map(int, input().split())

def dijkstra(start):
    q = []
    heapq.heappush(q, (0, start))
    visited[start] = 0

    while q:
        cost, now = heapq.heappop(q)

        if visited[now] < cost:
            continue

        for next_node, weight in graph[now]:
            dist = cost + weight

            if dist < visited[next_node]:
                visited[next_node] = dist
                heapq.heappush(q, (dist, next_node))

dijkstra(start)

print(visited[end])