t = int(input())

for _ in range(t):
    n, a, b = map(int, input().split())
    x, y = sorted((a, b))
    print(max(x - 1, n - y, (y - x) // 2)) 