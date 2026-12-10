n = int(input())
s = input().strip()

names = {'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie'}
print(*[names[ch] for ch in s])