A, B = map(int, input().split())
if B >= 2 * A:
    print(-1)
else:
    n = 1
    while A * (2**n - 1) < B * 2**(n - 1):
        n += 1
    print(n)