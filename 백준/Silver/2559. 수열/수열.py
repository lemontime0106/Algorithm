# 2559. 수열

N, K = map(int, input().split())
lst = list(map(int, input().split()))

temp = sum(lst[:K])
answer = temp

for i in range(K, N):
    temp -= lst[i-K]
    temp += lst[i]

    answer = max(answer, temp)

print(answer)