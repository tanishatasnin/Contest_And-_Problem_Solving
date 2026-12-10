n, m = map(int, input().split())
on_field = set(map(int, input().split()))

for _ in range(m):
    x, y = map(int, input().split())
    on_field.remove(x)
    on_field.add(y)

print(*sorted(on_field))