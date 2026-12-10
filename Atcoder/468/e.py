import sys

input = sys.stdin.readline
t = int(input())
answers = []

for _ in range(t):
    n, m = map(int, input().split())
    edges = []

    for _ in range(m):
        u, v, w = map(int, input().split())
        edges.append((w, u - 1, v - 1))

    edges.sort()
    best = [0] * n
    answer = 0

    i = 0
    while i < m:
        j = i
        updates = []

        while j < m and edges[j][0] == edges[i][0]:
            w, u, v = edges[j]
            total = w + max(best[u], best[v])
            updates.append((u, total))
            updates.append((v, total))
            answer = max(answer, total)
            j += 1

        for vertex, total in updates:
            best[vertex] = max(best[vertex], total)

        i = j

    answers.append(str(answer))

print("\n".join(answers))