import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, k, x = data[:3]

values = []
for i in range(n):
    required_height, value = data[3 + 2 * i], data[4 + 2 * i]
    if required_height <= x:
        values.append(value)

values.sort(reverse=True)
print(sum(values[:k]))