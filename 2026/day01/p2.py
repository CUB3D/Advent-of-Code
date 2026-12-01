from collections import defaultdict
inp = list([int(x) for x in open("input.txt").readlines()])

x = defaultdict(int)

for l in inp:
    x[l] += 1

x = sorted(x, key=lambda y: x[y])[-3:]
print(x[0] * x[1] * x[2])

