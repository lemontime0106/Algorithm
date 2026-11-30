# 2343. 기타 레슨

N, M = map(int, input().split())

lst = list(map(int, input().split()))

left, right = max(lst), sum(lst)

answer = right

while left <= right:
    mid = (left + right) // 2

    cnt = 1
    temp = 0

    for time in lst:
        if temp + time > mid:
            cnt += 1
            temp = 0

        temp += time

    if cnt > M:
        left = mid + 1
    else:
        answer = mid
        right = mid - 1

print(answer)