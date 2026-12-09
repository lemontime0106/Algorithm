# 21736. 헌내기는 친구가 필요해

from collections import deque

direct = [(-1, 0), (1, 0), (0, -1), (0, 1)]

N, M = map(int, input().split())

MAP = [list(input().rstrip()) for _ in range(N)]

start_x, start_y = 0, 0

for i in range(N):
    for j in range(M):
        if MAP[i][j] == "I":
            start_x, start_y = i, j

visited = [[False] * M for _ in range(N)]

q = deque()
q.append((start_x, start_y))
visited[start_x][start_y] = True

answer = 0

while q:
    x, y = q.popleft()

    for dx, dy in direct:
        nx, ny = x + dx, y + dy

        if 0 <= nx < N and 0 <= ny < M:
            if MAP[nx][ny] != "X" and not visited[nx][ny]:
                if MAP[nx][ny] == "P":
                    answer += 1
                visited[nx][ny] = True
                q.append((nx, ny))

if answer:
    print(answer)
else:
    print("TT")