# 2531. 회전 초밥

N, D, K, C = map(int, input().split())

lst = [int(input()) for _ in range(N)]

cnt = [0] * (D+1)

cnt[C] = 1
kind = 1

for i in range(K):
    if cnt[lst[i]] == 0:
        kind += 1

    cnt[lst[i]] += 1

answer = kind

for i in range(1, N):
    left = lst[i-1]
    cnt[left] -= 1

    if cnt[left] == 0:
        kind -= 1

    right = lst[(i+K-1) % N]

    if cnt[right] == 0:
        kind += 1

    cnt[right] += 1

    answer = max(answer, kind)

print(answer)