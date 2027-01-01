n, length = map(int, input().split())

count = 0
for _ in range(n):
    max_length, occupied = map(int, input().split())
    if occupied == 0 and max_length >= length:
        count += 1

print(count)
