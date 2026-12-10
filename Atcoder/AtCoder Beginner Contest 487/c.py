from collections import deque

n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

dist = [[-1] * n for _ in range(n)]
dist[0][0] = 1
q = deque([(0, 0)])

while q:
    r, c = q.popleft()

    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc

        if not (0 <= nr < n and 0 <= nc < n):
            continue
        if dist[nr][nc] != -1:
            continue

        if (r + c) % 2 == 0:
            valid = a[nr][nc] < a[r][c]
        else:
            valid = a[nr][nc] > a[r][c]

        if valid:
            dist[nr][nc] = dist[r][c] + 1
            q.append((nr, nc))

print(dist[n - 1][n - 1])