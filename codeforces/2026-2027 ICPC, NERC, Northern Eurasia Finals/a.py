# pressing a switch does not change the relationship between its own two lights, 
# but it can change the relationship of neighbouring switches.

import sys

data = sys.stdin.buffer.read().split()
t = int(data[0])
pos = 1
ans = []

for _ in range(t):
    n = int(data[pos])
    s, a, b = data[pos + 1:pos + 4]
    pos += 4

    mask = 0
    sums = [0, 0]

    for i in range(n):
        sign = 1 if i % 2 == 0 else -1
        sums[0] += sign * ((a[i] - 48) ^ mask)
        sums[1] += sign * ((b[i] - 48) ^ mask)

        if i < n - 1 and s[i] == ord('D'):
            mask ^= 1

    ans.append("YES" if sums[0] == sums[1] else "NO")

print("\n".join(ans))