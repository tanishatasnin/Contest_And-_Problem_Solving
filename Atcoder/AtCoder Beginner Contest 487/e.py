import math

MOD = 998244353

A, B, K = map(int, input().split())

def order_mod(n):
    if math.gcd(n, 10) != 1:
        return None

    x = 1
    for length in range(1, n + 1):
        x = x * 10 % n
        if x == 1:
            return length
    return None

d = order_mod(A)
if d is None:
    print(-1)
else:
    e = order_mod(B)

    if e is None:
        kth_candidate = K
    else:
        t = math.lcm(d, e) // d
        if t == 1:
            print(-1)
            raise SystemExit

        kth_candidate = K + (K - 1) // (t - 1)

    length = d * kth_candidate
    answer = (pow(10, length, MOD) - 1) % MOD
    print(answer)