# 2468. 안전 영역
from collections import deque

direct = [(-1, 0), (1, 0), (0, -1), (0, 1)]

N = int(input())

MAP = [list(map(int, input().split())) for _ in range(N)]

max_height = max(map(max, MAP))

def bfs(x, y, height):
    q = deque()
    q.append((x, y))
    visited[x][y] = True

    while q:
        x, y = q.popleft()

        for dx, dy in direct:
            nx, ny = x + dx, y + dy

            if 0 <= nx < N and 0 <= ny < N:
                if MAP[nx][ny] > height and not visited[nx][ny]:
                    visited[nx][ny] = True
                    q.append((nx, ny))

answer = 0

for height in range(max_height):
    visited = [[False] * N for _ in range(N)]
    cnt = 0

    for i in range(N):
        for j in range(N):
            if MAP[i][j] > height and not visited[i][j]:
                bfs(i, j, height)
                cnt += 1

    answer = max(answer, cnt)

print(answer)