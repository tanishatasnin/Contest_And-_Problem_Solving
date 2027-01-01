import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
n, k, h = data[:3]

reservations = []
events = []

for i in range(n):
    l, r = data[3 + 2 * i], data[4 + 2 * i]
    reservations.append((l, r))
    events.append((l, 1))
    events.append((r, -1))

events.sort()

times = []
loads = []
active = 0
i = 0

while i < len(events):
    time = events[i][0]
    change = 0
    while i < len(events) and events[i][0] == time:
        change += events[i][1]
        i += 1
    active += change
    times.append(time)
    loads.append(active)

next_full = [h] * len(times)
next_time = h

for i in range(len(times) - 1, -1, -1):
    if times[i] < h and loads[i] == k:
        next_time = times[i]
    next_full[i] = next_time

answers = []
for _, r in reservations:
    j = bisect_left(times, r)
    answers.append(str(next_full[j] - r))

print("\n".join(answers))