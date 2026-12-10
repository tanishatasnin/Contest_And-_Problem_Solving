n, k = map(int, input().split())
s = input().strip()

answer = sum(
    s[i] == 'o' and (i < k or s[i - k] == '.')
    for i in range(n)
)

print(answer)