t = int(input())
for _ in range(t):
    n, k, p = map(int, input().split())
    a = sorted(map(int, input().split()))

    total = sum(a)
    answer = total
    used = 0

    for i in range(k - 1, n, k):
        used += sum(a[i - k + 1:i + 1])
        answer = max(answer, total - used + ((i + 1) // k) * p)

    print(answer)