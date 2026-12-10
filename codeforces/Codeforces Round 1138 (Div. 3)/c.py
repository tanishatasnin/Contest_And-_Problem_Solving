import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()

    possible = n % 2 == 0 and any(s[i] == s[i + 1] for i in range(n - 1))
    print("YES" if possible else "NO")