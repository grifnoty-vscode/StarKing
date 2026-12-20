from collections import Counter

votes = Counter()
with open("input.txt") as file:
    for line in file:
        candidate, count = line.split()
        votes[candidate] += int(count)

for candidate in sorted(votes):
    print(candidate, votes[candidate])
