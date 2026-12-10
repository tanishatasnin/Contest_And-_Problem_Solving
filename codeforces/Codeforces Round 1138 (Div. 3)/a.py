import math

t = int(input())
for _ in range(t):
    l, a, b = map(int, input().split())
    d1 = math.gcd(l, a)
    d2 = math.gcd(l, b)
    print(l // math.lcm(d1, d2))