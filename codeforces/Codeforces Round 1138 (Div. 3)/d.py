import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))
    sunny_left = aubrey_left = 0
    for i in range(n - 1, -1, -1):
        diff = x[i] - y[i]
        next_sunny_left = max(diff + sunny_left, aubrey_left)
        next_aubrey_left = min(-diff + aubrey_left, sunny_left)
        sunny_left, aubrey_left = next_sunny_left, next_aubrey_left

    if sunny_left > 0:
        print("Sunny")
    elif sunny_left < 0:
        print("Aubrey")
    else:
        print("Draw")