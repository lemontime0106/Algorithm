# 2961. 도영이가 만든 맛있는 음식

N = int(input())

foods = [list(map(int, input().split())) for _ in range(N)]

answer = float("inf")

for i in range(1, 1 << N):
    sour = 1
    bitter = 0

    for j in range(N):
        if i & (1 << j):
            sour *= foods[j][0]
            bitter += foods[j][1]

    answer = min(answer, abs(sour - bitter))

print(answer)