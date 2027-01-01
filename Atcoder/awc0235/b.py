n, coins = map(int, input().split())
successes = 0

for _ in range(n):
    price, payment_type = map(int, input().split())

    if payment_type == 1:
        coins += price // 10
        successes += 1
    else:
        change = (100 - price) // 10
        if coins >= change:
            coins -= change
            successes += 1

print(successes, coins)