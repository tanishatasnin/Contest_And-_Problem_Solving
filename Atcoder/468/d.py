import sys

input = sys.stdin.readline
n = int(input())
monsters = [tuple(map(int, input().split())) for _ in range(n)]

inf = 10**30
dp = [inf] * (n + 1)
dp[0] = 0

for i in range(n - 1):
    level, stamina = monsters[i]

    for defeated in range(i, -1, -1):
        if defeated + 1 >= level:
            dp[defeated + 1] = min(
                dp[defeated + 1],
                dp[defeated] + stamina,
            )

last_level, last_stamina = monsters[-1]
answer = min(
    (dp[defeated] + last_stamina
     for defeated in range(n)
     if defeated + 1 >= last_level),
    default=inf,
)

print(-1 if answer == inf else answer)