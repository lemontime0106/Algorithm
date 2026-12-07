# 2512. 예산

N = int(input())
lst = list(map(int, input().split()))
M = int(input())

lst.sort()

left, right = 0, max(lst)

answer = 0

while left <= right:
    mid = (left + right) // 2

    total = 0

    for money in lst:
        total += min(money, mid)

    if total <= M:
        answer = mid
        left = mid + 1
    else:
        right = mid - 1

print(answer)
