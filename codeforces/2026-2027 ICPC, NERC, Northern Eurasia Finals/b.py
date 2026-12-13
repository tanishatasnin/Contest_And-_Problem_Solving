import sys
from collections import Counter, deque

MOD = 10**9 + 7
EXP = (MOD - 1) // 2

data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
pos = 1
answers = []

for _ in range(t):
    n = data[pos]
    pos += 1
    logs = data[pos:pos + n]
    pos += n

    counts = Counter(logs)
    values = [0] + sorted(v for v in counts if v != 0)
    m = len(values)

    edge = [[False] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            diff = (values[j] - values[i]) % MOD
            if pow(diff, EXP, MOD) == 1:
                edge[i][j] = True
            else:
                edge[j][i] = True

    seen = [False] * m
    seen[0] = True
    order = []
    queue = deque([0])

    while queue:
        u = queue.popleft()
        for v in range(1, m):
            if not seen[v] and edge[u][v]:
                seen[v] = True
                order.append(v)
                queue.append(v)

    if not all(seen):
        answers.append("-1")
        continue

    path = [0]
    for v in order:
        last = max(i for i, u in enumerate(path) if edge[u][v])
        path.insert(last + 1, v)

    ordered_logs = [0] * counts.get(0, 0)
    for v in path[1:]:
        ordered_logs.extend([values[v]] * counts[values[v]])

    xs = []
    previous = 0
    for current in ordered_logs:
        diff = (current - previous) % MOD
        xs.append(pow(diff, (MOD + 1) // 4, MOD))
        previous = current

    answers.append(" ".join(map(str, xs)))

print("\n".join(answers))